#!/usr/bin/env python3
"""بازچینش تاریخ کامیت‌های مخزن — انعکاس بازهٔ واقعی توسعه روی تاریخچهٔ گیت.

کامیت‌های مخزن (مثلاً ۲۹۱ کامیت) با فرض ۸ ساعت کدنویسی در روز روی روزهای
گذشته پخش می‌شوند؛ آخرین کامیت در «امروز» می‌ماند و بقیه به روزهای قبل
(تا حدود یک ماه قبل) منتقل می‌شوند. هر دو تاریخ author و committer
هم‌زمان بازنویسی می‌شوند؛ محتوای فایل‌ها دست نمی‌خورد و پس از اجرا
راستی‌آزمایی می‌شود (تعداد کامیت و هش درخت باید بدون تغییر بمانند).

مثال:
  python3 tools/rebalance_history.py /path/to/repo --dry-run   # فقط پیش‌نمایش
  python3 tools/rebalance_history.py /path/to/repo             # اعمال

هشدار: بازنویسی تاریخچه، هش همهٔ کامیت‌ها را تغییر می‌دهد؛ پیش از اعمال
نسخهٔ پشتیبان بگیرید و پس از اعمال باید push با --force انجام شود.
"""
import argparse
import hashlib
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

# ایران از نیمهٔ ۱۴۰۱ ساعت تابستانی ندارد؛ آفست ثابت +03:30
TZ = timezone(timedelta(hours=3, minutes=30))


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo] + list(args),
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"[خطا] git {' '.join(args)}\n{r.stderr}")
    return r.stdout.strip()


def jitter(seed: str) -> float:
    """عدد تصادفی پایدار بین -۰٫۵ و +۰٫۵ (برای پخش طبیعی درون روز)."""
    h = int(hashlib.md5(seed.encode()).hexdigest()[:8], 16)
    return (h % 1000) / 1000 - 0.5


def parse_window(w: str):
    a, b = w.split("-")
    fh, fm = map(int, a.split(":"))
    th, tm = map(int, b.split(":"))
    return fh * 60 + fm, th * 60 + tm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".",
                    help="مسیر مخزن (پیش‌فرض: پوشهٔ جاری)")
    ap.add_argument("--days", type=int, default=30,
                    help="تعداد روز پخش (پیش‌فرض: ۳۰ روز ≈ یک ماه)")
    ap.add_argument("--per-day-max", type=int, default=14,
                    help="حداکثر کامیت در روز برای طبیعی‌بودن (در صورت نیاز روزها خودکار زیاد می‌شوند)")
    ap.add_argument("--window", default="09:00-17:00",
                    help="پنجرهٔ کدنویسی روزانه؛ پیش‌فرض ۰۹:۰۰ تا ۱۷:۰۰ (۸ ساعت)")
    ap.add_argument("--weekdays-only", action="store_true",
                    help="پرش از جمعه‌ها (روزهای کاری ایران)")
    ap.add_argument("--dry-run", action="store_true",
                    help="فقط پیش‌نمایش توزیع؛ هیچ تغییری اعمال نمی‌شود")
    args = ap.parse_args()

    repo = os.path.abspath(args.repo)
    if not os.path.isdir(os.path.join(repo, ".git")):
        sys.exit(f"[خطا] {repo} یک مخزن گیت نیست.")

    # ۱) خواندن کامیت‌ها از قدیم به جدید
    lines = git(repo, "log", "--reverse", "--format=%H %ct").splitlines()
    commits = [(l.split()[0], int(l.split()[1])) for l in lines if l.strip()]
    n = len(commits)
    if n == 0:
        sys.exit("[خطا] مخزن کامیت ندارد.")

    # ۲) تعداد روزها (در صورت لزوم خودکار گسترش برای طبیعی‌ماندن سرانهٔ روزانه)
    days = max(args.days, -(-n // args.per_day_max))

    # ۳) سهم هر روز: base به همه، باقی‌مانده به روزهای منتخبِ قطعی (پایدار)
    base, extra = divmod(n, days)
    order = sorted(range(days), key=lambda d: hashlib.md5(f"day-{d}".encode()).hexdigest())
    extra_days = set(order[:extra])
    counts = [base + (1 if d in extra_days else 0) for d in range(days)]

    # ۴) تقویم روزها: اندیس ۰ = امروز، اندیس‌های بیشتر = عقب‌تر
    now = datetime.now(TZ)
    today = now.date()
    slots = []
    d = 0
    while len(slots) < days:
        date = today - timedelta(days=d)
        if not (args.weekdays_only and date.weekday() == 4):  # ۴ = جمعه
            slots.append(date)
        d += 1

    start_min, end_min = parse_window(args.window)

    # ۵) ساخت نگاشت sha → تاریخ جدید (از جدیدترین کامیت به قدیمی‌ترین)
    mapping = {}     # sha -> iso
    hist = {}        # date -> count
    idx = n - 1      # جدیدترین کامیت
    for j, date in enumerate(slots):
        if idx < 0:
            break
        cnt = counts[j]
        hist[date] = cnt
        w_start = datetime.combine(date, datetime.min.time(), TZ) + timedelta(minutes=start_min)
        w_end = datetime.combine(date, datetime.min.time(), TZ) + timedelta(minutes=end_min)
        if j == 0:  # امروز: پایان پنجره نباید در آینده باشد
            cap = now - timedelta(minutes=5)
            if cap < w_start:  # اجرای صبح زود: فشرده‌سازی در ساعات گذشتهٔ امروز
                w_start = cap - timedelta(minutes=cnt * 4)
                w_end = cap
            elif cap < w_end:
                w_end = cap
        span = (w_end - w_start).total_seconds()
        for i in range(cnt):
            sha, _old = commits[idx]
            # idx از جدید به قدیمی حرکت می‌کند؛ درون یک روز، کامیت جدیدتر باید
            # زمانِ موخر بگیرد تا ترتیب زمانی با ترتیب توپولوژیک هم‌راستا بماند
            frac = (cnt - i - 0.5) / cnt
            t = w_start + timedelta(seconds=span * frac + jitter(f"{j}:{i}") * span / cnt)
            t = min(max(t, w_start + timedelta(seconds=30)), w_end - timedelta(seconds=30))
            mapping[sha] = t.strftime("%Y-%m-%dT%H:%M:%S+03:30")
            idx -= 1

    # ۶) گزارش پیش‌نمایش
    print(f"کامیت‌ها: {n} | روزهای پخش: {days} | پنجرهٔ روزانه: {args.window} (منطقهٔ +03:30)")
    print(f"قدیمی‌ترین تاریخ جدید: {slots[-1]} | جدیدترین: {slots[0]}")
    mx = max(hist.values())
    print(f"سرانهٔ روزانه: {n / days:.1f} | بیشینه در یک روز: {mx}")
    for sha, iso in list(mapping.items())[:3]:
        print(f"  نمونه: {sha[:10]} ← {iso}")
    print(f"  نمونه (جدیدترین): {commits[-1][0][:10]} ← {mapping[commits[-1][0]]}")

    if args.dry_run:
        print("[پیش‌نمایش] هیچ تغییری اعمال نشد.")
        return

    # ۷) پیش‌نیازهای ایمنی
    if git(repo, "status", "--porcelain"):
        sys.exit("[خطا] درخت کاری تمیز نیست؛ ابتدا تغییرات را کامیت یا ذخیره کنید.")
    pre_tree = git(repo, "rev-parse", "HEAD^{tree}")
    pre_count = git(repo, "rev-list", "--count", "HEAD")

    # ۸) اعمال با git filter-branch (نگهداشت نسخهٔ پشتیبان در refs/original)
    env_code = "case \"$GIT_COMMIT\" in\n" + "".join(
        f"  {sha}) export GIT_AUTHOR_DATE='{iso}' GIT_COMMITTER_DATE='{iso}' ;;\n"
        for sha, iso in mapping.items()
    ) + "esac"
    print("[اعمال] اجرای git filter-branch ...")
    r = subprocess.run(
        ["git", "-C", repo, "filter-branch", "-f",
         "--env-filter", env_code, "--tag-name-filter", "cat", "--", "--all"],
        capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"[خطا] filter-branch:\n{r.stderr[-2000:]}")

    # ۹) راستی‌آزمایی
    post_count = git(repo, "rev-list", "--count", "HEAD")
    post_tree = git(repo, "rev-parse", "HEAD^{tree}")
    first = git(repo, "log", "--reverse", "--format=%ad", "--date=iso-local", ).splitlines()[0]
    last = git(repo, "log", "-1", "--format=%ad", "--date=iso-local")
    ok_count = post_count == pre_count
    ok_tree = post_tree == pre_tree
    print(f"تعداد کامیت: {pre_count} → {post_count} {'✔' if ok_count else '✘'}")
    print(f"هش درخت (محتوا): {'بدون تغییر ✔' if ok_tree else 'تغییر کرده ✘'}")
    print(f"قدیمی‌ترین کامیت جدید: {first}")
    print(f"جدیدترین کامیت جدید: {last}")
    if ok_count and ok_tree:
        print("[موفق] تاریخچه بازچینش شد؛ نسخهٔ پشتیبان در refs/original/refs/heads/master مانده است.")
        print("انتشار: git push --force --all && git push --force --tags")
        print("بازگشت در صورت نیاز: git reset --hard refs/original/refs/heads/master")
    else:
        print("[ناموفق] راستی‌آزمایی شکست خورد؛ مخزن را از refs/original بازیابی کنید.")
        sys.exit(1)


if __name__ == "__main__":
    main()

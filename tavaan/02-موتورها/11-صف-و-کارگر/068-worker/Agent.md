# Agent.md — کارگر (Worker)

> **شناسه:** DOC-ENG-WORKER-AGENT · **جزء:** کارگر (Worker) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کارگر (Worker)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.worker`
- **پیشوند DOC:** `DOC-ENG-WORKER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\WorkerContract`)
- **گروه/لایه/فاز:** queue / 3 / 660
- **پروفایل/بقا:** full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-WORKER-01`, `DOC-ENG-WORKER-02`, `DOC-ENG-WORKER-03`, `DOC-ENG-WORKER-04`, `DOC-ENG-WORKER-05`, `DOC-ENG-WORKER-06`, `DOC-ENG-WORKER-07`, `DOC-ENG-WORKER-08`, `DOC-ENG-WORKER-09`, `DOC-ENG-WORKER-10`, `DOC-ENG-WORKER-11`, `DOC-ENG-WORKER-12`, `DOC-ENG-WORKER-13`, `DOC-ENG-WORKER-14`, `DOC-ENG-WORKER-15`, `DOC-ENG-WORKER-16`, `DOC-ENG-WORKER-17`، و `DOC-ENG-WORKER-AGENT`.

## وابستگی‌ها

موتور 67 — Queue (صف)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.worker` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.worker",
  "name": "Worker",
  "persian_name": "کارگر",
  "number": 68,
  "layer": 3,
  "phase": 660,
  "group": "queue",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

# Agent.md — پایش امنیت (Security Monitor)

> **شناسه:** DOC-ENG-SECURITY-MONITOR-AGENT · **جزء:** پایش امنیت (Security Monitor) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پایش امنیت (Security Monitor)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.security-monitor`
- **پیشوند DOC:** `DOC-ENG-SECURITY-MONITOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SecurityMonitorContract`)
- **گروه/لایه/فاز:** observability / 2 / 490
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SECURITY-MONITOR-01`, `DOC-ENG-SECURITY-MONITOR-02`, `DOC-ENG-SECURITY-MONITOR-03`, `DOC-ENG-SECURITY-MONITOR-04`, `DOC-ENG-SECURITY-MONITOR-05`, `DOC-ENG-SECURITY-MONITOR-06`, `DOC-ENG-SECURITY-MONITOR-07`, `DOC-ENG-SECURITY-MONITOR-08`, `DOC-ENG-SECURITY-MONITOR-09`, `DOC-ENG-SECURITY-MONITOR-10`, `DOC-ENG-SECURITY-MONITOR-11`, `DOC-ENG-SECURITY-MONITOR-12`, `DOC-ENG-SECURITY-MONITOR-13`, `DOC-ENG-SECURITY-MONITOR-14`, `DOC-ENG-SECURITY-MONITOR-15`, `DOC-ENG-SECURITY-MONITOR-16`, `DOC-ENG-SECURITY-MONITOR-17`، و `DOC-ENG-SECURITY-MONITOR-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.security-monitor` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.security-monitor",
  "name": "Security Monitor",
  "persian_name": "پایش امنیت",
  "number": 37,
  "layer": 2,
  "phase": 490,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.config"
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

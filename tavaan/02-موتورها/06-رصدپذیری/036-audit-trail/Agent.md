# Agent.md — رد ممیزی (Audit Trail)

> **شناسه:** DOC-ENG-AUDIT-TRAIL-AGENT · **جزء:** رد ممیزی (Audit Trail) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رد ممیزی (Audit Trail)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.audit-trail`
- **پیشوند DOC:** `DOC-ENG-AUDIT-TRAIL-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AuditTrailContract`)
- **گروه/لایه/فاز:** observability / 2 / 480
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-AUDIT-TRAIL-01`, `DOC-ENG-AUDIT-TRAIL-02`, `DOC-ENG-AUDIT-TRAIL-03`, `DOC-ENG-AUDIT-TRAIL-04`, `DOC-ENG-AUDIT-TRAIL-05`, `DOC-ENG-AUDIT-TRAIL-06`, `DOC-ENG-AUDIT-TRAIL-07`, `DOC-ENG-AUDIT-TRAIL-08`, `DOC-ENG-AUDIT-TRAIL-09`, `DOC-ENG-AUDIT-TRAIL-10`, `DOC-ENG-AUDIT-TRAIL-11`, `DOC-ENG-AUDIT-TRAIL-12`, `DOC-ENG-AUDIT-TRAIL-13`, `DOC-ENG-AUDIT-TRAIL-14`, `DOC-ENG-AUDIT-TRAIL-15`, `DOC-ENG-AUDIT-TRAIL-16`, `DOC-ENG-AUDIT-TRAIL-17`، و `DOC-ENG-AUDIT-TRAIL-AGENT`.

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)، موتور 30 — Audit (ممیزی)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.audit-trail` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.audit-trail",
  "name": "Audit Trail",
  "persian_name": "رد ممیزی",
  "number": 36,
  "layer": 2,
  "phase": 480,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger",
    "engine.audit"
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

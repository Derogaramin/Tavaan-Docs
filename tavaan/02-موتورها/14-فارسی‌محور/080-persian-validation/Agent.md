# Agent.md — اعتبارسنجی فارسی (Persian Validation)

> **شناسه:** DOC-ENG-PERSIAN-VALIDATION-AGENT · **جزء:** اعتبارسنجی فارسی (Persian Validation) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اعتبارسنجی فارسی (Persian Validation)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-validation`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-VALIDATION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianValidationContract`)
- **گروه/لایه/فاز:** persian-first / 1 / 830
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-VALIDATION-01`, `DOC-ENG-PERSIAN-VALIDATION-02`, `DOC-ENG-PERSIAN-VALIDATION-03`, `DOC-ENG-PERSIAN-VALIDATION-04`, `DOC-ENG-PERSIAN-VALIDATION-05`, `DOC-ENG-PERSIAN-VALIDATION-06`, `DOC-ENG-PERSIAN-VALIDATION-07`, `DOC-ENG-PERSIAN-VALIDATION-08`, `DOC-ENG-PERSIAN-VALIDATION-09`, `DOC-ENG-PERSIAN-VALIDATION-10`, `DOC-ENG-PERSIAN-VALIDATION-11`, `DOC-ENG-PERSIAN-VALIDATION-12`, `DOC-ENG-PERSIAN-VALIDATION-13`, `DOC-ENG-PERSIAN-VALIDATION-14`, `DOC-ENG-PERSIAN-VALIDATION-15`, `DOC-ENG-PERSIAN-VALIDATION-16`, `DOC-ENG-PERSIAN-VALIDATION-17`، و `DOC-ENG-PERSIAN-VALIDATION-AGENT`.

## وابستگی‌ها

موتور 117 — Validator (اعتبارسنج)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-validation` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-validation",
  "name": "Persian Validation",
  "persian_name": "اعتبارسنجی فارسی",
  "number": 80,
  "layer": 1,
  "phase": 830,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.validator"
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

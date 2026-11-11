# Agent.md — هش (Hashing)

> **شناسه:** DOC-ENG-HASHING-AGENT · **جزء:** هش (Hashing) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هش است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هش (Hashing)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.hashing`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-HASHING-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-HASHING-01`, `DOC-ENG-HASHING-02`, `DOC-ENG-HASHING-03`, `DOC-ENG-HASHING-04`, `DOC-ENG-HASHING-05`, `DOC-ENG-HASHING-06`, `DOC-ENG-HASHING-07`, `DOC-ENG-HASHING-08`, `DOC-ENG-HASHING-09`, `DOC-ENG-HASHING-10`, `DOC-ENG-HASHING-11`, `DOC-ENG-HASHING-12`, `DOC-ENG-HASHING-13`, `DOC-ENG-HASHING-14`, `DOC-ENG-HASHING-15`, `DOC-ENG-HASHING-16`, `DOC-ENG-HASHING-17`، و `DOC-ENG-HASHING-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.hashing",
  "name": "Hashing",
  "persian_name": "هش",
  "number": 22,
  "layer": 1,
  "phase": 310,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هش، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-HASHING-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

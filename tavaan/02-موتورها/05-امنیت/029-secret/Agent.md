# Agent.md — اسرار (Secret)

> **شناسه:** DOC-ENG-SECRET-AGENT · **جزء:** اسرار (Secret) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اسرار است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اسرار (Secret)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.secret`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SECRET-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SECRET-01`, `DOC-ENG-SECRET-02`, `DOC-ENG-SECRET-03`, `DOC-ENG-SECRET-04`, `DOC-ENG-SECRET-05`, `DOC-ENG-SECRET-06`, `DOC-ENG-SECRET-07`, `DOC-ENG-SECRET-08`, `DOC-ENG-SECRET-09`, `DOC-ENG-SECRET-10`, `DOC-ENG-SECRET-11`, `DOC-ENG-SECRET-12`, `DOC-ENG-SECRET-13`, `DOC-ENG-SECRET-14`, `DOC-ENG-SECRET-15`, `DOC-ENG-SECRET-16`, `DOC-ENG-SECRET-17`، و `DOC-ENG-SECRET-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.secret",
  "name": "Secret",
  "persian_name": "اسرار",
  "number": 29,
  "layer": 1,
  "phase": 380,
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

هنگام پیاده‌سازی یا ممیزی اسرار، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SECRET-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

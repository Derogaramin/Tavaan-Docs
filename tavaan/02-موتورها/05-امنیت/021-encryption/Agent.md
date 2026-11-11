# Agent.md — رمزنگاری (Encryption)

> **شناسه:** DOC-ENG-ENCRYPTION-AGENT · **جزء:** رمزنگاری (Encryption) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رمزنگاری است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رمزنگاری (Encryption)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.encryption`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ENCRYPTION-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ENCRYPTION-01`, `DOC-ENG-ENCRYPTION-02`, `DOC-ENG-ENCRYPTION-03`, `DOC-ENG-ENCRYPTION-04`, `DOC-ENG-ENCRYPTION-05`, `DOC-ENG-ENCRYPTION-06`, `DOC-ENG-ENCRYPTION-07`, `DOC-ENG-ENCRYPTION-08`, `DOC-ENG-ENCRYPTION-09`, `DOC-ENG-ENCRYPTION-10`, `DOC-ENG-ENCRYPTION-11`, `DOC-ENG-ENCRYPTION-12`, `DOC-ENG-ENCRYPTION-13`, `DOC-ENG-ENCRYPTION-14`, `DOC-ENG-ENCRYPTION-15`, `DOC-ENG-ENCRYPTION-16`, `DOC-ENG-ENCRYPTION-17`، و `DOC-ENG-ENCRYPTION-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.encryption",
  "name": "Encryption",
  "persian_name": "رمزنگاری",
  "number": 21,
  "layer": 1,
  "phase": 300,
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

هنگام پیاده‌سازی یا ممیزی رمزنگاری، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ENCRYPTION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

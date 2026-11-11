# Agent.md — رمز عبور (Password)

> **شناسه:** DOC-ENG-PASSWORD-AGENT · **جزء:** رمز عبور (Password) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رمز عبور است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رمز عبور (Password)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.password`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PASSWORD-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PASSWORD-01`, `DOC-ENG-PASSWORD-02`, `DOC-ENG-PASSWORD-03`, `DOC-ENG-PASSWORD-04`, `DOC-ENG-PASSWORD-05`, `DOC-ENG-PASSWORD-06`, `DOC-ENG-PASSWORD-07`, `DOC-ENG-PASSWORD-08`, `DOC-ENG-PASSWORD-09`, `DOC-ENG-PASSWORD-10`, `DOC-ENG-PASSWORD-11`, `DOC-ENG-PASSWORD-12`, `DOC-ENG-PASSWORD-13`, `DOC-ENG-PASSWORD-14`, `DOC-ENG-PASSWORD-15`, `DOC-ENG-PASSWORD-16`, `DOC-ENG-PASSWORD-17`، و `DOC-ENG-PASSWORD-AGENT` (این فایل).

## وابستگی‌ها

موتور 22 — Hashing (هش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.password",
  "name": "Password",
  "persian_name": "رمز عبور",
  "number": 23,
  "layer": 2,
  "phase": 320,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.hashing"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی رمز عبور، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PASSWORD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

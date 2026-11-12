# Agent.md — تلهٔ عسل (Honeypot)

> **شناسه:** DOC-ENG-HONEYPOT-AGENT · **جزء:** تلهٔ عسل (Honeypot) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تلهٔ عسل است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تلهٔ عسل (Honeypot)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.honeypot`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-HONEYPOT-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-HONEYPOT-01`, `DOC-ENG-HONEYPOT-02`, `DOC-ENG-HONEYPOT-03`, `DOC-ENG-HONEYPOT-04`, `DOC-ENG-HONEYPOT-05`, `DOC-ENG-HONEYPOT-06`, `DOC-ENG-HONEYPOT-07`, `DOC-ENG-HONEYPOT-08`, `DOC-ENG-HONEYPOT-09`, `DOC-ENG-HONEYPOT-10`, `DOC-ENG-HONEYPOT-11`, `DOC-ENG-HONEYPOT-12`, `DOC-ENG-HONEYPOT-13`, `DOC-ENG-HONEYPOT-14`, `DOC-ENG-HONEYPOT-15`, `DOC-ENG-HONEYPOT-16`, `DOC-ENG-HONEYPOT-17`، و `DOC-ENG-HONEYPOT-AGENT` (این فایل).

## وابستگی‌ها

موتور 38 — Request (درخواست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.honeypot",
  "name": "Honeypot",
  "persian_name": "تلهٔ عسل",
  "number": 121,
  "layer": 2,
  "phase": 375,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی تلهٔ عسل، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-HONEYPOT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

# Agent.md — محدودیت نرخ (Rate Limit)

> **شناسه:** DOC-ENG-RATE-LIMIT-AGENT · **جزء:** محدودیت نرخ (Rate Limit) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی محدودیت نرخ است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** محدودیت نرخ (Rate Limit)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.rate-limit`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RATE-LIMIT-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RATE-LIMIT-01`, `DOC-ENG-RATE-LIMIT-02`, `DOC-ENG-RATE-LIMIT-03`, `DOC-ENG-RATE-LIMIT-04`, `DOC-ENG-RATE-LIMIT-05`, `DOC-ENG-RATE-LIMIT-06`, `DOC-ENG-RATE-LIMIT-07`, `DOC-ENG-RATE-LIMIT-08`, `DOC-ENG-RATE-LIMIT-09`, `DOC-ENG-RATE-LIMIT-10`, `DOC-ENG-RATE-LIMIT-11`, `DOC-ENG-RATE-LIMIT-12`, `DOC-ENG-RATE-LIMIT-13`, `DOC-ENG-RATE-LIMIT-14`, `DOC-ENG-RATE-LIMIT-15`, `DOC-ENG-RATE-LIMIT-16`, `DOC-ENG-RATE-LIMIT-17`، و `DOC-ENG-RATE-LIMIT-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.rate-limit",
  "name": "Rate Limit",
  "persian_name": "محدودیت نرخ",
  "number": 27,
  "layer": 2,
  "phase": 360,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی محدودیت نرخ، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RATE-LIMIT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

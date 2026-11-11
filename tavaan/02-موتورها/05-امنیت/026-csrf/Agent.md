# Agent.md — محافظت CSRF (CSRF)

> **شناسه:** DOC-ENG-CSRF-AGENT · **جزء:** محافظت CSRF (CSRF) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی محافظت CSRF است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** محافظت CSRF (CSRF)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.csrf`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CSRF-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CSRF-01`, `DOC-ENG-CSRF-02`, `DOC-ENG-CSRF-03`, `DOC-ENG-CSRF-04`, `DOC-ENG-CSRF-05`, `DOC-ENG-CSRF-06`, `DOC-ENG-CSRF-07`, `DOC-ENG-CSRF-08`, `DOC-ENG-CSRF-09`, `DOC-ENG-CSRF-10`, `DOC-ENG-CSRF-11`, `DOC-ENG-CSRF-12`, `DOC-ENG-CSRF-13`, `DOC-ENG-CSRF-14`, `DOC-ENG-CSRF-15`, `DOC-ENG-CSRF-16`, `DOC-ENG-CSRF-17`، و `DOC-ENG-CSRF-AGENT` (این فایل).

## وابستگی‌ها

موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.csrf",
  "name": "CSRF",
  "persian_name": "محافظت CSRF",
  "number": 26,
  "layer": 2,
  "phase": 350,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی محافظت CSRF، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CSRF-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

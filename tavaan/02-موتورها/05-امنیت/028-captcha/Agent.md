# Agent.md — کپچا (Captcha)

> **شناسه:** DOC-ENG-CAPTCHA-AGENT · **جزء:** کپچا (Captcha) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کپچا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کپچا (Captcha)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.captcha`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CAPTCHA-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CAPTCHA-01`, `DOC-ENG-CAPTCHA-02`, `DOC-ENG-CAPTCHA-03`, `DOC-ENG-CAPTCHA-04`, `DOC-ENG-CAPTCHA-05`, `DOC-ENG-CAPTCHA-06`, `DOC-ENG-CAPTCHA-07`, `DOC-ENG-CAPTCHA-08`, `DOC-ENG-CAPTCHA-09`, `DOC-ENG-CAPTCHA-10`, `DOC-ENG-CAPTCHA-11`, `DOC-ENG-CAPTCHA-12`, `DOC-ENG-CAPTCHA-13`, `DOC-ENG-CAPTCHA-14`, `DOC-ENG-CAPTCHA-15`, `DOC-ENG-CAPTCHA-16`, `DOC-ENG-CAPTCHA-17`، و `DOC-ENG-CAPTCHA-AGENT` (این فایل).

## وابستگی‌ها

موتور 38 — Request (درخواست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.captcha",
  "name": "Captcha",
  "persian_name": "کپچا",
  "number": 28,
  "layer": 2,
  "phase": 370,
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

هنگام پیاده‌سازی یا ممیزی کپچا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CAPTCHA-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

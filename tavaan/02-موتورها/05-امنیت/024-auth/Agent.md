# Agent.md — احراز هویت (Auth)

> **شناسه:** DOC-ENG-AUTH-AGENT · **جزء:** احراز هویت (Auth) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی احراز هویت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** احراز هویت (Auth)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.auth`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-AUTH-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-AUTH-01`, `DOC-ENG-AUTH-02`, `DOC-ENG-AUTH-03`, `DOC-ENG-AUTH-04`, `DOC-ENG-AUTH-05`, `DOC-ENG-AUTH-06`, `DOC-ENG-AUTH-07`, `DOC-ENG-AUTH-08`, `DOC-ENG-AUTH-09`, `DOC-ENG-AUTH-10`, `DOC-ENG-AUTH-11`, `DOC-ENG-AUTH-12`, `DOC-ENG-AUTH-13`, `DOC-ENG-AUTH-14`, `DOC-ENG-AUTH-15`, `DOC-ENG-AUTH-16`, `DOC-ENG-AUTH-17`، و `DOC-ENG-AUTH-AGENT` (این فایل).

## وابستگی‌ها

موتور 23 — Password (رمز عبور)، موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.auth",
  "name": "Auth",
  "persian_name": "احراز هویت",
  "number": 24,
  "layer": 2,
  "phase": 330,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.password",
    "engine.session"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی احراز هویت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-AUTH-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

# Agent.md — نشست (Session)

> **شناسه:** DOC-ENG-SESSION-AGENT · **جزء:** نشست (Session) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی نشست است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** نشست (Session)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.session`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SESSION-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SESSION-01`, `DOC-ENG-SESSION-02`, `DOC-ENG-SESSION-03`, `DOC-ENG-SESSION-04`, `DOC-ENG-SESSION-05`, `DOC-ENG-SESSION-06`, `DOC-ENG-SESSION-07`, `DOC-ENG-SESSION-08`, `DOC-ENG-SESSION-09`, `DOC-ENG-SESSION-10`, `DOC-ENG-SESSION-11`, `DOC-ENG-SESSION-12`, `DOC-ENG-SESSION-13`, `DOC-ENG-SESSION-14`, `DOC-ENG-SESSION-15`, `DOC-ENG-SESSION-16`, `DOC-ENG-SESSION-17`، و `DOC-ENG-SESSION-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.session",
  "name": "Session",
  "persian_name": "نشست",
  "number": 31,
  "layer": 2,
  "phase": 400,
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

هنگام پیاده‌سازی یا ممیزی نشست، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SESSION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

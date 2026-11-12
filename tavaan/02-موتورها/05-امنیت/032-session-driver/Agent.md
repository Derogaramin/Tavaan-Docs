# Agent.md — درایور نشست (Session Driver)

> **شناسه:** DOC-ENG-SESSION-DRIVER-AGENT · **جزء:** درایور نشست (Session Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی درایور نشست است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** درایور نشست (Session Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.session-driver`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SESSION-DRIVER-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SESSION-DRIVER-01`, `DOC-ENG-SESSION-DRIVER-02`, `DOC-ENG-SESSION-DRIVER-03`, `DOC-ENG-SESSION-DRIVER-04`, `DOC-ENG-SESSION-DRIVER-05`, `DOC-ENG-SESSION-DRIVER-06`, `DOC-ENG-SESSION-DRIVER-07`, `DOC-ENG-SESSION-DRIVER-08`, `DOC-ENG-SESSION-DRIVER-09`, `DOC-ENG-SESSION-DRIVER-10`, `DOC-ENG-SESSION-DRIVER-11`, `DOC-ENG-SESSION-DRIVER-12`, `DOC-ENG-SESSION-DRIVER-13`, `DOC-ENG-SESSION-DRIVER-14`, `DOC-ENG-SESSION-DRIVER-15`, `DOC-ENG-SESSION-DRIVER-16`, `DOC-ENG-SESSION-DRIVER-17`، و `DOC-ENG-SESSION-DRIVER-AGENT` (این فایل).

## وابستگی‌ها

موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.session-driver",
  "name": "Session Driver",
  "persian_name": "درایور نشست",
  "number": 32,
  "layer": 2,
  "phase": 410,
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

هنگام پیاده‌سازی یا ممیزی درایور نشست، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SESSION-DRIVER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

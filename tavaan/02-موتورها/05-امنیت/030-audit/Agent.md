# Agent.md — ممیزی (Audit)

> **شناسه:** DOC-ENG-AUDIT-AGENT · **جزء:** ممیزی (Audit) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ممیزی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ممیزی (Audit)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.audit`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-AUDIT-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-AUDIT-01`, `DOC-ENG-AUDIT-02`, `DOC-ENG-AUDIT-03`, `DOC-ENG-AUDIT-04`, `DOC-ENG-AUDIT-05`, `DOC-ENG-AUDIT-06`, `DOC-ENG-AUDIT-07`, `DOC-ENG-AUDIT-08`, `DOC-ENG-AUDIT-09`, `DOC-ENG-AUDIT-10`, `DOC-ENG-AUDIT-11`, `DOC-ENG-AUDIT-12`, `DOC-ENG-AUDIT-13`, `DOC-ENG-AUDIT-14`, `DOC-ENG-AUDIT-15`, `DOC-ENG-AUDIT-16`, `DOC-ENG-AUDIT-17`، و `DOC-ENG-AUDIT-AGENT` (این فایل).

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.audit",
  "name": "Audit",
  "persian_name": "ممیزی",
  "number": 30,
  "layer": 2,
  "phase": 390,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی ممیزی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-AUDIT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

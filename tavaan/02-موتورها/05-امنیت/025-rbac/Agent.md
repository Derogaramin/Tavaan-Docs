# Agent.md — کنترل دسترسی مبتنی بر نقش (RBAC)

> **شناسه:** DOC-ENG-RBAC-AGENT · **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کنترل دسترسی مبتنی بر نقش است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.rbac`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RBAC-`
- **قرارداد:** `EngineContract`
- **گروه:** security · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RBAC-01`, `DOC-ENG-RBAC-02`, `DOC-ENG-RBAC-03`, `DOC-ENG-RBAC-04`, `DOC-ENG-RBAC-05`, `DOC-ENG-RBAC-06`, `DOC-ENG-RBAC-07`, `DOC-ENG-RBAC-08`, `DOC-ENG-RBAC-09`, `DOC-ENG-RBAC-10`, `DOC-ENG-RBAC-11`, `DOC-ENG-RBAC-12`, `DOC-ENG-RBAC-13`, `DOC-ENG-RBAC-14`, `DOC-ENG-RBAC-15`, `DOC-ENG-RBAC-16`, `DOC-ENG-RBAC-17`، و `DOC-ENG-RBAC-AGENT` (این فایل).

## وابستگی‌ها

موتور 24 — Auth (احراز هویت)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.rbac",
  "name": "RBAC",
  "persian_name": "کنترل دسترسی مبتنی بر نقش",
  "number": 25,
  "layer": 2,
  "phase": 340,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.auth"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی کنترل دسترسی مبتنی بر نقش، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RBAC-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

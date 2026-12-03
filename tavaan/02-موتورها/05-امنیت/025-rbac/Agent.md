# Agent.md — کنترل دسترسی مبتنی بر نقش (RBAC)

> **شناسه:** DOC-ENG-RBAC-AGENT · **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.rbac`
- **پیشوند DOC:** `DOC-ENG-RBAC-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RbacContract`)
- **گروه/لایه/فاز:** security / 2 / 340
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RBAC-01`, `DOC-ENG-RBAC-02`, `DOC-ENG-RBAC-03`, `DOC-ENG-RBAC-04`, `DOC-ENG-RBAC-05`, `DOC-ENG-RBAC-06`, `DOC-ENG-RBAC-07`, `DOC-ENG-RBAC-08`, `DOC-ENG-RBAC-09`, `DOC-ENG-RBAC-10`, `DOC-ENG-RBAC-11`, `DOC-ENG-RBAC-12`, `DOC-ENG-RBAC-13`, `DOC-ENG-RBAC-14`, `DOC-ENG-RBAC-15`, `DOC-ENG-RBAC-16`, `DOC-ENG-RBAC-17`، و `DOC-ENG-RBAC-AGENT`.

## وابستگی‌ها

موتور 24 — Auth (احراز هویت)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.rbac` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

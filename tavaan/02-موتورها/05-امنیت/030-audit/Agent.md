# Agent.md — ممیزی (Audit)

> **شناسه:** DOC-ENG-AUDIT-AGENT · **جزء:** ممیزی (Audit) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ممیزی (Audit)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.audit`
- **پیشوند DOC:** `DOC-ENG-AUDIT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AuditContract`)
- **گروه/لایه/فاز:** security / 2 / 390
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-AUDIT-01`, `DOC-ENG-AUDIT-02`, `DOC-ENG-AUDIT-03`, `DOC-ENG-AUDIT-04`, `DOC-ENG-AUDIT-05`, `DOC-ENG-AUDIT-06`, `DOC-ENG-AUDIT-07`, `DOC-ENG-AUDIT-08`, `DOC-ENG-AUDIT-09`, `DOC-ENG-AUDIT-10`, `DOC-ENG-AUDIT-11`, `DOC-ENG-AUDIT-12`, `DOC-ENG-AUDIT-13`, `DOC-ENG-AUDIT-14`, `DOC-ENG-AUDIT-15`, `DOC-ENG-AUDIT-16`, `DOC-ENG-AUDIT-17`، و `DOC-ENG-AUDIT-AGENT`.

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.audit` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

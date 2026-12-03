# Agent.md — رمزنگاری (Encryption)

> **شناسه:** DOC-ENG-ENCRYPTION-AGENT · **جزء:** رمزنگاری (Encryption) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رمزنگاری (Encryption)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.encryption`
- **پیشوند DOC:** `DOC-ENG-ENCRYPTION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EncryptionContract`)
- **گروه/لایه/فاز:** security / 1 / 300
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ENCRYPTION-01`, `DOC-ENG-ENCRYPTION-02`, `DOC-ENG-ENCRYPTION-03`, `DOC-ENG-ENCRYPTION-04`, `DOC-ENG-ENCRYPTION-05`, `DOC-ENG-ENCRYPTION-06`, `DOC-ENG-ENCRYPTION-07`, `DOC-ENG-ENCRYPTION-08`, `DOC-ENG-ENCRYPTION-09`, `DOC-ENG-ENCRYPTION-10`, `DOC-ENG-ENCRYPTION-11`, `DOC-ENG-ENCRYPTION-12`, `DOC-ENG-ENCRYPTION-13`, `DOC-ENG-ENCRYPTION-14`, `DOC-ENG-ENCRYPTION-15`, `DOC-ENG-ENCRYPTION-16`, `DOC-ENG-ENCRYPTION-17`، و `DOC-ENG-ENCRYPTION-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.encryption` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.encryption",
  "name": "Encryption",
  "persian_name": "رمزنگاری",
  "number": 21,
  "layer": 1,
  "phase": 300,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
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

# Agent.md — رمز عبور (Password)

> **شناسه:** DOC-ENG-PASSWORD-AGENT · **جزء:** رمز عبور (Password) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رمز عبور (Password)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.password`
- **پیشوند DOC:** `DOC-ENG-PASSWORD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PasswordContract`)
- **گروه/لایه/فاز:** security / 2 / 320
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PASSWORD-01`, `DOC-ENG-PASSWORD-02`, `DOC-ENG-PASSWORD-03`, `DOC-ENG-PASSWORD-04`, `DOC-ENG-PASSWORD-05`, `DOC-ENG-PASSWORD-06`, `DOC-ENG-PASSWORD-07`, `DOC-ENG-PASSWORD-08`, `DOC-ENG-PASSWORD-09`, `DOC-ENG-PASSWORD-10`, `DOC-ENG-PASSWORD-11`, `DOC-ENG-PASSWORD-12`, `DOC-ENG-PASSWORD-13`, `DOC-ENG-PASSWORD-14`, `DOC-ENG-PASSWORD-15`, `DOC-ENG-PASSWORD-16`, `DOC-ENG-PASSWORD-17`، و `DOC-ENG-PASSWORD-AGENT`.

## وابستگی‌ها

موتور 22 — Hashing (هش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.password` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.password",
  "name": "Password",
  "persian_name": "رمز عبور",
  "number": 23,
  "layer": 2,
  "phase": 320,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.hashing"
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

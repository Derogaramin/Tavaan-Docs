# Agent.md — احراز هویت (Auth)

> **شناسه:** DOC-ENG-AUTH-AGENT · **جزء:** احراز هویت (Auth) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** احراز هویت (Auth)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.auth`
- **پیشوند DOC:** `DOC-ENG-AUTH-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AuthContract`)
- **گروه/لایه/فاز:** security / 2 / 330
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-AUTH-01`, `DOC-ENG-AUTH-02`, `DOC-ENG-AUTH-03`, `DOC-ENG-AUTH-04`, `DOC-ENG-AUTH-05`, `DOC-ENG-AUTH-06`, `DOC-ENG-AUTH-07`, `DOC-ENG-AUTH-08`, `DOC-ENG-AUTH-09`, `DOC-ENG-AUTH-10`, `DOC-ENG-AUTH-11`, `DOC-ENG-AUTH-12`, `DOC-ENG-AUTH-13`, `DOC-ENG-AUTH-14`, `DOC-ENG-AUTH-15`, `DOC-ENG-AUTH-16`, `DOC-ENG-AUTH-17`، و `DOC-ENG-AUTH-AGENT`.

## وابستگی‌ها

موتور 23 — Password (رمز عبور)، موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.auth` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

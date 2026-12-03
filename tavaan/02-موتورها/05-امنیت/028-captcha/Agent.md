# Agent.md — کپچا (Captcha)

> **شناسه:** DOC-ENG-CAPTCHA-AGENT · **جزء:** کپچا (Captcha) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کپچا (Captcha)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.captcha`
- **پیشوند DOC:** `DOC-ENG-CAPTCHA-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CaptchaContract`)
- **گروه/لایه/فاز:** security / 2 / 370
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CAPTCHA-01`, `DOC-ENG-CAPTCHA-02`, `DOC-ENG-CAPTCHA-03`, `DOC-ENG-CAPTCHA-04`, `DOC-ENG-CAPTCHA-05`, `DOC-ENG-CAPTCHA-06`, `DOC-ENG-CAPTCHA-07`, `DOC-ENG-CAPTCHA-08`, `DOC-ENG-CAPTCHA-09`, `DOC-ENG-CAPTCHA-10`, `DOC-ENG-CAPTCHA-11`, `DOC-ENG-CAPTCHA-12`, `DOC-ENG-CAPTCHA-13`, `DOC-ENG-CAPTCHA-14`, `DOC-ENG-CAPTCHA-15`, `DOC-ENG-CAPTCHA-16`, `DOC-ENG-CAPTCHA-17`، و `DOC-ENG-CAPTCHA-AGENT`.

## وابستگی‌ها

موتور 38 — Request (درخواست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.captcha` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.captcha",
  "name": "Captcha",
  "persian_name": "کپچا",
  "number": 28,
  "layer": 2,
  "phase": 370,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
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

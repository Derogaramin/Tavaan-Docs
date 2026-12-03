# Agent.md — محافظت CSRF (CSRF)

> **شناسه:** DOC-ENG-CSRF-AGENT · **جزء:** محافظت CSRF (CSRF) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** محافظت CSRF (CSRF)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.csrf`
- **پیشوند DOC:** `DOC-ENG-CSRF-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CsrfContract`)
- **گروه/لایه/فاز:** security / 2 / 350
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CSRF-01`, `DOC-ENG-CSRF-02`, `DOC-ENG-CSRF-03`, `DOC-ENG-CSRF-04`, `DOC-ENG-CSRF-05`, `DOC-ENG-CSRF-06`, `DOC-ENG-CSRF-07`, `DOC-ENG-CSRF-08`, `DOC-ENG-CSRF-09`, `DOC-ENG-CSRF-10`, `DOC-ENG-CSRF-11`, `DOC-ENG-CSRF-12`, `DOC-ENG-CSRF-13`, `DOC-ENG-CSRF-14`, `DOC-ENG-CSRF-15`, `DOC-ENG-CSRF-16`, `DOC-ENG-CSRF-17`، و `DOC-ENG-CSRF-AGENT`.

## وابستگی‌ها

موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.csrf` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.csrf",
  "name": "CSRF",
  "persian_name": "محافظت CSRF",
  "number": 26,
  "layer": 2,
  "phase": 350,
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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

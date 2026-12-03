# Agent.md — اسرار (Secret)

> **شناسه:** DOC-ENG-SECRET-AGENT · **جزء:** اسرار (Secret) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اسرار (Secret)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.secret`
- **پیشوند DOC:** `DOC-ENG-SECRET-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SecretContract`)
- **گروه/لایه/فاز:** security / 1 / 380
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SECRET-01`, `DOC-ENG-SECRET-02`, `DOC-ENG-SECRET-03`, `DOC-ENG-SECRET-04`, `DOC-ENG-SECRET-05`, `DOC-ENG-SECRET-06`, `DOC-ENG-SECRET-07`, `DOC-ENG-SECRET-08`, `DOC-ENG-SECRET-09`, `DOC-ENG-SECRET-10`, `DOC-ENG-SECRET-11`, `DOC-ENG-SECRET-12`, `DOC-ENG-SECRET-13`, `DOC-ENG-SECRET-14`, `DOC-ENG-SECRET-15`, `DOC-ENG-SECRET-16`, `DOC-ENG-SECRET-17`، و `DOC-ENG-SECRET-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.secret` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.secret",
  "name": "Secret",
  "persian_name": "اسرار",
  "number": 29,
  "layer": 1,
  "phase": 380,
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

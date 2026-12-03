# Agent.md — هش (Hashing)

> **شناسه:** DOC-ENG-HASHING-AGENT · **جزء:** هش (Hashing) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هش (Hashing)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.hashing`
- **پیشوند DOC:** `DOC-ENG-HASHING-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\HashingContract`)
- **گروه/لایه/فاز:** security / 1 / 310
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-HASHING-01`, `DOC-ENG-HASHING-02`, `DOC-ENG-HASHING-03`, `DOC-ENG-HASHING-04`, `DOC-ENG-HASHING-05`, `DOC-ENG-HASHING-06`, `DOC-ENG-HASHING-07`, `DOC-ENG-HASHING-08`, `DOC-ENG-HASHING-09`, `DOC-ENG-HASHING-10`, `DOC-ENG-HASHING-11`, `DOC-ENG-HASHING-12`, `DOC-ENG-HASHING-13`, `DOC-ENG-HASHING-14`, `DOC-ENG-HASHING-15`, `DOC-ENG-HASHING-16`, `DOC-ENG-HASHING-17`، و `DOC-ENG-HASHING-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.hashing` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.hashing",
  "name": "Hashing",
  "persian_name": "هش",
  "number": 22,
  "layer": 1,
  "phase": 310,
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

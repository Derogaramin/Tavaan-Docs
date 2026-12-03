# Agent.md — محدودیت نرخ (Rate Limit)

> **شناسه:** DOC-ENG-RATE-LIMIT-AGENT · **جزء:** محدودیت نرخ (Rate Limit) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** محدودیت نرخ (Rate Limit)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.rate-limit`
- **پیشوند DOC:** `DOC-ENG-RATE-LIMIT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RateLimitContract`)
- **گروه/لایه/فاز:** security / 2 / 360
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RATE-LIMIT-01`, `DOC-ENG-RATE-LIMIT-02`, `DOC-ENG-RATE-LIMIT-03`, `DOC-ENG-RATE-LIMIT-04`, `DOC-ENG-RATE-LIMIT-05`, `DOC-ENG-RATE-LIMIT-06`, `DOC-ENG-RATE-LIMIT-07`, `DOC-ENG-RATE-LIMIT-08`, `DOC-ENG-RATE-LIMIT-09`, `DOC-ENG-RATE-LIMIT-10`, `DOC-ENG-RATE-LIMIT-11`, `DOC-ENG-RATE-LIMIT-12`, `DOC-ENG-RATE-LIMIT-13`, `DOC-ENG-RATE-LIMIT-14`, `DOC-ENG-RATE-LIMIT-15`, `DOC-ENG-RATE-LIMIT-16`, `DOC-ENG-RATE-LIMIT-17`، و `DOC-ENG-RATE-LIMIT-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.rate-limit` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.rate-limit",
  "name": "Rate Limit",
  "persian_name": "محدودیت نرخ",
  "number": 27,
  "layer": 2,
  "phase": 360,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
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

# Agent.md — نشست (Session)

> **شناسه:** DOC-ENG-SESSION-AGENT · **جزء:** نشست (Session) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** نشست (Session)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.session`
- **پیشوند DOC:** `DOC-ENG-SESSION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SessionContract`)
- **گروه/لایه/فاز:** security / 2 / 400
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SESSION-01`, `DOC-ENG-SESSION-02`, `DOC-ENG-SESSION-03`, `DOC-ENG-SESSION-04`, `DOC-ENG-SESSION-05`, `DOC-ENG-SESSION-06`, `DOC-ENG-SESSION-07`, `DOC-ENG-SESSION-08`, `DOC-ENG-SESSION-09`, `DOC-ENG-SESSION-10`, `DOC-ENG-SESSION-11`, `DOC-ENG-SESSION-12`, `DOC-ENG-SESSION-13`, `DOC-ENG-SESSION-14`, `DOC-ENG-SESSION-15`, `DOC-ENG-SESSION-16`, `DOC-ENG-SESSION-17`، و `DOC-ENG-SESSION-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.session` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.session",
  "name": "Session",
  "persian_name": "نشست",
  "number": 31,
  "layer": 2,
  "phase": 400,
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

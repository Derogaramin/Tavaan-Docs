# Agent.md — درایور نشست (Session Driver)

> **شناسه:** DOC-ENG-SESSION-DRIVER-AGENT · **جزء:** درایور نشست (Session Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درایور نشست (Session Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.session-driver`
- **پیشوند DOC:** `DOC-ENG-SESSION-DRIVER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SessionDriverContract`)
- **گروه/لایه/فاز:** security / 2 / 410
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SESSION-DRIVER-01`, `DOC-ENG-SESSION-DRIVER-02`, `DOC-ENG-SESSION-DRIVER-03`, `DOC-ENG-SESSION-DRIVER-04`, `DOC-ENG-SESSION-DRIVER-05`, `DOC-ENG-SESSION-DRIVER-06`, `DOC-ENG-SESSION-DRIVER-07`, `DOC-ENG-SESSION-DRIVER-08`, `DOC-ENG-SESSION-DRIVER-09`, `DOC-ENG-SESSION-DRIVER-10`, `DOC-ENG-SESSION-DRIVER-11`, `DOC-ENG-SESSION-DRIVER-12`, `DOC-ENG-SESSION-DRIVER-13`, `DOC-ENG-SESSION-DRIVER-14`, `DOC-ENG-SESSION-DRIVER-15`, `DOC-ENG-SESSION-DRIVER-16`, `DOC-ENG-SESSION-DRIVER-17`، و `DOC-ENG-SESSION-DRIVER-AGENT`.

## وابستگی‌ها

موتور 31 — Session (نشست)

## استثناهای اختصاصی

AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.session-driver` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.session-driver",
  "name": "Session Driver",
  "persian_name": "درایور نشست",
  "number": 32,
  "layer": 2,
  "phase": 410,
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

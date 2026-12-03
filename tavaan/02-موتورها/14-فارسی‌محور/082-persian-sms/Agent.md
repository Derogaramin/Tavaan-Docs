# Agent.md — پیامک فارسی (Persian SMS)

> **شناسه:** DOC-ENG-PERSIAN-SMS-AGENT · **جزء:** پیامک فارسی (Persian SMS) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پیامک فارسی (Persian SMS)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-sms`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-SMS-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianSmsContract`)
- **گروه/لایه/فاز:** persian-first / 2 / 850
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-SMS-01`, `DOC-ENG-PERSIAN-SMS-02`, `DOC-ENG-PERSIAN-SMS-03`, `DOC-ENG-PERSIAN-SMS-04`, `DOC-ENG-PERSIAN-SMS-05`, `DOC-ENG-PERSIAN-SMS-06`, `DOC-ENG-PERSIAN-SMS-07`, `DOC-ENG-PERSIAN-SMS-08`, `DOC-ENG-PERSIAN-SMS-09`, `DOC-ENG-PERSIAN-SMS-10`, `DOC-ENG-PERSIAN-SMS-11`, `DOC-ENG-PERSIAN-SMS-12`, `DOC-ENG-PERSIAN-SMS-13`, `DOC-ENG-PERSIAN-SMS-14`, `DOC-ENG-PERSIAN-SMS-15`, `DOC-ENG-PERSIAN-SMS-16`, `DOC-ENG-PERSIAN-SMS-17`، و `DOC-ENG-PERSIAN-SMS-AGENT`.

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-sms` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-sms",
  "name": "Persian SMS",
  "persian_name": "پیامک فارسی",
  "number": 82,
  "layer": 2,
  "phase": 850,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

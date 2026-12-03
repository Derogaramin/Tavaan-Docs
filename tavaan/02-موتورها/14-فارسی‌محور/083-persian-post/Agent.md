# Agent.md — پست فارسی (Persian Post)

> **شناسه:** DOC-ENG-PERSIAN-POST-AGENT · **جزء:** پست فارسی (Persian Post) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پست فارسی (Persian Post)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-post`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-POST-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianPostContract`)
- **گروه/لایه/فاز:** persian-first / 2 / 860
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-POST-01`, `DOC-ENG-PERSIAN-POST-02`, `DOC-ENG-PERSIAN-POST-03`, `DOC-ENG-PERSIAN-POST-04`, `DOC-ENG-PERSIAN-POST-05`, `DOC-ENG-PERSIAN-POST-06`, `DOC-ENG-PERSIAN-POST-07`, `DOC-ENG-PERSIAN-POST-08`, `DOC-ENG-PERSIAN-POST-09`, `DOC-ENG-PERSIAN-POST-10`, `DOC-ENG-PERSIAN-POST-11`, `DOC-ENG-PERSIAN-POST-12`, `DOC-ENG-PERSIAN-POST-13`, `DOC-ENG-PERSIAN-POST-14`, `DOC-ENG-PERSIAN-POST-15`, `DOC-ENG-PERSIAN-POST-16`, `DOC-ENG-PERSIAN-POST-17`، و `DOC-ENG-PERSIAN-POST-AGENT`.

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-post` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-post",
  "name": "Persian Post",
  "persian_name": "پست فارسی",
  "number": 83,
  "layer": 2,
  "phase": 860,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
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

# Agent.md — رشتهٔ فارسی (Persian String)

> **شناسه:** DOC-ENG-PERSIAN-STRING-AGENT · **جزء:** رشتهٔ فارسی (Persian String) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رشتهٔ فارسی (Persian String)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-string`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-STRING-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianStringContract`)
- **گروه/لایه/فاز:** persian-first / 0 / 820
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-STRING-01`, `DOC-ENG-PERSIAN-STRING-02`, `DOC-ENG-PERSIAN-STRING-03`, `DOC-ENG-PERSIAN-STRING-04`, `DOC-ENG-PERSIAN-STRING-05`, `DOC-ENG-PERSIAN-STRING-06`, `DOC-ENG-PERSIAN-STRING-07`, `DOC-ENG-PERSIAN-STRING-08`, `DOC-ENG-PERSIAN-STRING-09`, `DOC-ENG-PERSIAN-STRING-10`, `DOC-ENG-PERSIAN-STRING-11`, `DOC-ENG-PERSIAN-STRING-12`, `DOC-ENG-PERSIAN-STRING-13`, `DOC-ENG-PERSIAN-STRING-14`, `DOC-ENG-PERSIAN-STRING-15`, `DOC-ENG-PERSIAN-STRING-16`, `DOC-ENG-PERSIAN-STRING-17`، و `DOC-ENG-PERSIAN-STRING-AGENT`.

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-string` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-string",
  "name": "Persian String",
  "persian_name": "رشتهٔ فارسی",
  "number": 79,
  "layer": 0,
  "phase": 820,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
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

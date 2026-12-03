# Agent.md — اعداد فارسی (Persian Number)

> **شناسه:** DOC-ENG-PERSIAN-NUMBER-AGENT · **جزء:** اعداد فارسی (Persian Number) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اعداد فارسی (Persian Number)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-number`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-NUMBER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianNumberContract`)
- **گروه/لایه/فاز:** persian-first / 0 / 810
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-NUMBER-01`, `DOC-ENG-PERSIAN-NUMBER-02`, `DOC-ENG-PERSIAN-NUMBER-03`, `DOC-ENG-PERSIAN-NUMBER-04`, `DOC-ENG-PERSIAN-NUMBER-05`, `DOC-ENG-PERSIAN-NUMBER-06`, `DOC-ENG-PERSIAN-NUMBER-07`, `DOC-ENG-PERSIAN-NUMBER-08`, `DOC-ENG-PERSIAN-NUMBER-09`, `DOC-ENG-PERSIAN-NUMBER-10`, `DOC-ENG-PERSIAN-NUMBER-11`, `DOC-ENG-PERSIAN-NUMBER-12`, `DOC-ENG-PERSIAN-NUMBER-13`, `DOC-ENG-PERSIAN-NUMBER-14`, `DOC-ENG-PERSIAN-NUMBER-15`, `DOC-ENG-PERSIAN-NUMBER-16`, `DOC-ENG-PERSIAN-NUMBER-17`، و `DOC-ENG-PERSIAN-NUMBER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-number` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-number",
  "name": "Persian Number",
  "persian_name": "اعداد فارسی",
  "number": 78,
  "layer": 0,
  "phase": 810,
  "group": "persian-first",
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

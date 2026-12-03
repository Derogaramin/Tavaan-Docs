# Agent.md — تقویم جلالی (Persian Date)

> **شناسه:** DOC-ENG-PERSIAN-DATE-AGENT · **جزء:** تقویم جلالی (Persian Date) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تقویم جلالی (Persian Date)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-date`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-DATE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianDateContract`)
- **گروه/لایه/فاز:** persian-first / 1 / 800
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-DATE-01`, `DOC-ENG-PERSIAN-DATE-02`, `DOC-ENG-PERSIAN-DATE-03`, `DOC-ENG-PERSIAN-DATE-04`, `DOC-ENG-PERSIAN-DATE-05`, `DOC-ENG-PERSIAN-DATE-06`, `DOC-ENG-PERSIAN-DATE-07`, `DOC-ENG-PERSIAN-DATE-08`, `DOC-ENG-PERSIAN-DATE-09`, `DOC-ENG-PERSIAN-DATE-10`, `DOC-ENG-PERSIAN-DATE-11`, `DOC-ENG-PERSIAN-DATE-12`, `DOC-ENG-PERSIAN-DATE-13`, `DOC-ENG-PERSIAN-DATE-14`, `DOC-ENG-PERSIAN-DATE-15`, `DOC-ENG-PERSIAN-DATE-16`, `DOC-ENG-PERSIAN-DATE-17`، و `DOC-ENG-PERSIAN-DATE-AGENT`.

## وابستگی‌ها

موتور 119 — Clock (ساعت)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-date` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-date",
  "name": "Persian Date",
  "persian_name": "تقویم جلالی",
  "number": 77,
  "layer": 1,
  "phase": 800,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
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

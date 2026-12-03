# Agent.md — آدرس فارسی (Persian Address)

> **شناسه:** DOC-ENG-PERSIAN-ADDRESS-AGENT · **جزء:** آدرس فارسی (Persian Address) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** آدرس فارسی (Persian Address)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-address`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-ADDRESS-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianAddressContract`)
- **گروه/لایه/فاز:** persian-first / 1 / 870
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-ADDRESS-01`, `DOC-ENG-PERSIAN-ADDRESS-02`, `DOC-ENG-PERSIAN-ADDRESS-03`, `DOC-ENG-PERSIAN-ADDRESS-04`, `DOC-ENG-PERSIAN-ADDRESS-05`, `DOC-ENG-PERSIAN-ADDRESS-06`, `DOC-ENG-PERSIAN-ADDRESS-07`, `DOC-ENG-PERSIAN-ADDRESS-08`, `DOC-ENG-PERSIAN-ADDRESS-09`, `DOC-ENG-PERSIAN-ADDRESS-10`, `DOC-ENG-PERSIAN-ADDRESS-11`, `DOC-ENG-PERSIAN-ADDRESS-12`, `DOC-ENG-PERSIAN-ADDRESS-13`, `DOC-ENG-PERSIAN-ADDRESS-14`, `DOC-ENG-PERSIAN-ADDRESS-15`, `DOC-ENG-PERSIAN-ADDRESS-16`, `DOC-ENG-PERSIAN-ADDRESS-17`، و `DOC-ENG-PERSIAN-ADDRESS-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-address` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-address",
  "name": "Persian Address",
  "persian_name": "آدرس فارسی",
  "number": 84,
  "layer": 1,
  "phase": 870,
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

# Agent.md — شیء مقدار (Value Object)

> **شناسه:** DOC-ENG-VALUE-OBJECT-AGENT · **جزء:** شیء مقدار (Value Object) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی شیء مقدار است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** شیء مقدار (Value Object)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.value-object`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-VALUE-OBJECT-`
- **قرارداد:** `EngineContract`
- **گروه:** domain · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-VALUE-OBJECT-01`, `DOC-ENG-VALUE-OBJECT-02`, `DOC-ENG-VALUE-OBJECT-03`, `DOC-ENG-VALUE-OBJECT-04`, `DOC-ENG-VALUE-OBJECT-05`, `DOC-ENG-VALUE-OBJECT-06`, `DOC-ENG-VALUE-OBJECT-07`, `DOC-ENG-VALUE-OBJECT-08`, `DOC-ENG-VALUE-OBJECT-09`, `DOC-ENG-VALUE-OBJECT-10`, `DOC-ENG-VALUE-OBJECT-11`, `DOC-ENG-VALUE-OBJECT-12`, `DOC-ENG-VALUE-OBJECT-13`, `DOC-ENG-VALUE-OBJECT-14`, `DOC-ENG-VALUE-OBJECT-15`, `DOC-ENG-VALUE-OBJECT-16`, `DOC-ENG-VALUE-OBJECT-17`، و `DOC-ENG-VALUE-OBJECT-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

DomainException (Aggregate/ValueObject/BusinessRule/DomainEvent).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.value-object",
  "name": "Value Object",
  "persian_name": "شیء مقدار",
  "number": 98,
  "layer": 1,
  "phase": 1130,
  "group": "domain",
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

هنگام پیاده‌سازی یا ممیزی شیء مقدار، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-VALUE-OBJECT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

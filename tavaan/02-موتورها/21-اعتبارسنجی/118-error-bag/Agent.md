# Agent.md — کیسهٔ خطا (Error Bag)

> **شناسه:** DOC-ENG-ERROR-BAG-AGENT · **جزء:** کیسهٔ خطا (Error Bag) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کیسهٔ خطا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کیسهٔ خطا (Error Bag)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.error-bag`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ERROR-BAG-`
- **قرارداد:** `EngineContract`
- **گروه:** validation · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ERROR-BAG-01`, `DOC-ENG-ERROR-BAG-02`, `DOC-ENG-ERROR-BAG-03`, `DOC-ENG-ERROR-BAG-04`, `DOC-ENG-ERROR-BAG-05`, `DOC-ENG-ERROR-BAG-06`, `DOC-ENG-ERROR-BAG-07`, `DOC-ENG-ERROR-BAG-08`, `DOC-ENG-ERROR-BAG-09`, `DOC-ENG-ERROR-BAG-10`, `DOC-ENG-ERROR-BAG-11`, `DOC-ENG-ERROR-BAG-12`, `DOC-ENG-ERROR-BAG-13`, `DOC-ENG-ERROR-BAG-14`, `DOC-ENG-ERROR-BAG-15`, `DOC-ENG-ERROR-BAG-16`, `DOC-ENG-ERROR-BAG-17`، و `DOC-ENG-ERROR-BAG-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.error-bag",
  "name": "Error Bag",
  "persian_name": "کیسهٔ خطا",
  "number": 118,
  "layer": 1,
  "phase": 400,
  "group": "validation",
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

هنگام پیاده‌سازی یا ممیزی کیسهٔ خطا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ERROR-BAG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

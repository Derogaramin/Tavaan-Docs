# Agent.md — اعتبارسنج (Validator)

> **شناسه:** DOC-ENG-VALIDATOR-AGENT · **جزء:** اعتبارسنج (Validator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اعتبارسنج است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اعتبارسنج (Validator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.validator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-VALIDATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** validation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-VALIDATOR-01`, `DOC-ENG-VALIDATOR-02`, `DOC-ENG-VALIDATOR-03`, `DOC-ENG-VALIDATOR-04`, `DOC-ENG-VALIDATOR-05`, `DOC-ENG-VALIDATOR-06`, `DOC-ENG-VALIDATOR-07`, `DOC-ENG-VALIDATOR-08`, `DOC-ENG-VALIDATOR-09`, `DOC-ENG-VALIDATOR-10`, `DOC-ENG-VALIDATOR-11`, `DOC-ENG-VALIDATOR-12`, `DOC-ENG-VALIDATOR-13`, `DOC-ENG-VALIDATOR-14`, `DOC-ENG-VALIDATOR-15`, `DOC-ENG-VALIDATOR-16`, `DOC-ENG-VALIDATOR-17`، و `DOC-ENG-VALIDATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 118 — Error Bag (کیسهٔ خطا)

## استثناهای اختصاصی

ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.validator",
  "name": "Validator",
  "persian_name": "اعتبارسنج",
  "number": 117,
  "layer": 2,
  "phase": 390,
  "group": "validation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.error-bag"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی اعتبارسنج، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-VALIDATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

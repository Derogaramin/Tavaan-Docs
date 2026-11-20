# Agent.md — رویداد دامنه (Domain Event)

> **شناسه:** DOC-ENG-DOMAIN-EVENT-AGENT · **جزء:** رویداد دامنه (Domain Event) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رویداد دامنه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رویداد دامنه (Domain Event)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.domain-event`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DOMAIN-EVENT-`
- **قرارداد:** `EngineContract`
- **گروه:** domain · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-DOMAIN-EVENT-01`, `DOC-ENG-DOMAIN-EVENT-02`, `DOC-ENG-DOMAIN-EVENT-03`, `DOC-ENG-DOMAIN-EVENT-04`, `DOC-ENG-DOMAIN-EVENT-05`, `DOC-ENG-DOMAIN-EVENT-06`, `DOC-ENG-DOMAIN-EVENT-07`, `DOC-ENG-DOMAIN-EVENT-08`, `DOC-ENG-DOMAIN-EVENT-09`, `DOC-ENG-DOMAIN-EVENT-10`, `DOC-ENG-DOMAIN-EVENT-11`, `DOC-ENG-DOMAIN-EVENT-12`, `DOC-ENG-DOMAIN-EVENT-13`, `DOC-ENG-DOMAIN-EVENT-14`, `DOC-ENG-DOMAIN-EVENT-15`, `DOC-ENG-DOMAIN-EVENT-16`, `DOC-ENG-DOMAIN-EVENT-17`، و `DOC-ENG-DOMAIN-EVENT-AGENT` (این فایل).

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

DomainException (Aggregate/ValueObject/BusinessRule/DomainEvent).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.domain-event",
  "name": "Domain Event",
  "persian_name": "رویداد دامنه",
  "number": 97,
  "layer": 2,
  "phase": 1120,
  "group": "domain",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی رویداد دامنه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DOMAIN-EVENT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.

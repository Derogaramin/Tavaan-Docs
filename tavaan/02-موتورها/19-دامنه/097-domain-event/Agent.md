# Agent.md — رویداد دامنه (Domain Event)

> **شناسه:** DOC-ENG-DOMAIN-EVENT-AGENT · **جزء:** رویداد دامنه (Domain Event) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رویداد دامنه (Domain Event)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.domain-event`
- **پیشوند DOC:** `DOC-ENG-DOMAIN-EVENT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DomainEventContract`)
- **گروه/لایه/فاز:** domain / 2 / 1120
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DOMAIN-EVENT-01`, `DOC-ENG-DOMAIN-EVENT-02`, `DOC-ENG-DOMAIN-EVENT-03`, `DOC-ENG-DOMAIN-EVENT-04`, `DOC-ENG-DOMAIN-EVENT-05`, `DOC-ENG-DOMAIN-EVENT-06`, `DOC-ENG-DOMAIN-EVENT-07`, `DOC-ENG-DOMAIN-EVENT-08`, `DOC-ENG-DOMAIN-EVENT-09`, `DOC-ENG-DOMAIN-EVENT-10`, `DOC-ENG-DOMAIN-EVENT-11`, `DOC-ENG-DOMAIN-EVENT-12`, `DOC-ENG-DOMAIN-EVENT-13`, `DOC-ENG-DOMAIN-EVENT-14`, `DOC-ENG-DOMAIN-EVENT-15`, `DOC-ENG-DOMAIN-EVENT-16`, `DOC-ENG-DOMAIN-EVENT-17`، و `DOC-ENG-DOMAIN-EVENT-AGENT`.

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

DomainException (Aggregate/ValueObject/BusinessRule/DomainEvent).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.domain-event` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

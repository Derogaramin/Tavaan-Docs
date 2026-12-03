# Agent.md — شیء مقدار (Value Object)

> **شناسه:** DOC-ENG-VALUE-OBJECT-AGENT · **جزء:** شیء مقدار (Value Object) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** شیء مقدار (Value Object)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.value-object`
- **پیشوند DOC:** `DOC-ENG-VALUE-OBJECT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ValueObjectContract`)
- **گروه/لایه/فاز:** domain / 1 / 1130
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-VALUE-OBJECT-01`, `DOC-ENG-VALUE-OBJECT-02`, `DOC-ENG-VALUE-OBJECT-03`, `DOC-ENG-VALUE-OBJECT-04`, `DOC-ENG-VALUE-OBJECT-05`, `DOC-ENG-VALUE-OBJECT-06`, `DOC-ENG-VALUE-OBJECT-07`, `DOC-ENG-VALUE-OBJECT-08`, `DOC-ENG-VALUE-OBJECT-09`, `DOC-ENG-VALUE-OBJECT-10`, `DOC-ENG-VALUE-OBJECT-11`, `DOC-ENG-VALUE-OBJECT-12`, `DOC-ENG-VALUE-OBJECT-13`, `DOC-ENG-VALUE-OBJECT-14`, `DOC-ENG-VALUE-OBJECT-15`, `DOC-ENG-VALUE-OBJECT-16`, `DOC-ENG-VALUE-OBJECT-17`، و `DOC-ENG-VALUE-OBJECT-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

DomainException (Aggregate/ValueObject/BusinessRule/DomainEvent).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.value-object` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

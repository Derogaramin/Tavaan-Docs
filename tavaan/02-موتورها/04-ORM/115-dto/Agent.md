# Agent.md — شیء انتقال داده (DTO)

> **شناسه:** DOC-ENG-DTO-AGENT · **جزء:** شیء انتقال داده (DTO) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** شیء انتقال داده (DTO)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.dto`
- **پیشوند DOC:** `DOC-ENG-DTO-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DtoContract`)
- **گروه/لایه/فاز:** orm / 0 / 370
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DTO-01`, `DOC-ENG-DTO-02`, `DOC-ENG-DTO-03`, `DOC-ENG-DTO-04`, `DOC-ENG-DTO-05`, `DOC-ENG-DTO-06`, `DOC-ENG-DTO-07`, `DOC-ENG-DTO-08`, `DOC-ENG-DTO-09`, `DOC-ENG-DTO-10`, `DOC-ENG-DTO-11`, `DOC-ENG-DTO-12`, `DOC-ENG-DTO-13`, `DOC-ENG-DTO-14`, `DOC-ENG-DTO-15`, `DOC-ENG-DTO-16`, `DOC-ENG-DTO-17`، و `DOC-ENG-DTO-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.dto` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.dto",
  "name": "DTO",
  "persian_name": "شیء انتقال داده",
  "number": 115,
  "layer": 0,
  "phase": 370,
  "group": "orm",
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

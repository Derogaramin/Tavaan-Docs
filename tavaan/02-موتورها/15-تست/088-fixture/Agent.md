# Agent.md — فیچر (Fixture)

> **شناسه:** DOC-ENG-FIXTURE-AGENT · **جزء:** فیچر (Fixture) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** فیچر (Fixture)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.fixture`
- **پیشوند DOC:** `DOC-ENG-FIXTURE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\FixtureContract`)
- **گروه/لایه/فاز:** testing / 1 / 1030
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-FIXTURE-01`, `DOC-ENG-FIXTURE-02`, `DOC-ENG-FIXTURE-03`, `DOC-ENG-FIXTURE-04`, `DOC-ENG-FIXTURE-05`, `DOC-ENG-FIXTURE-06`, `DOC-ENG-FIXTURE-07`, `DOC-ENG-FIXTURE-08`, `DOC-ENG-FIXTURE-09`, `DOC-ENG-FIXTURE-10`, `DOC-ENG-FIXTURE-11`, `DOC-ENG-FIXTURE-12`, `DOC-ENG-FIXTURE-13`, `DOC-ENG-FIXTURE-14`, `DOC-ENG-FIXTURE-15`, `DOC-ENG-FIXTURE-16`, `DOC-ENG-FIXTURE-17`، و `DOC-ENG-FIXTURE-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.fixture` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.fixture",
  "name": "Fixture",
  "persian_name": "فیچر",
  "number": 88,
  "layer": 1,
  "phase": 1030,
  "group": "testing",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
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

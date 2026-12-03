# Agent.md — ماک (Mock)

> **شناسه:** DOC-ENG-MOCK-AGENT · **جزء:** ماک (Mock) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ماک (Mock)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.mock`
- **پیشوند DOC:** `DOC-ENG-MOCK-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MockContract`)
- **گروه/لایه/فاز:** testing / 1 / 1020
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MOCK-01`, `DOC-ENG-MOCK-02`, `DOC-ENG-MOCK-03`, `DOC-ENG-MOCK-04`, `DOC-ENG-MOCK-05`, `DOC-ENG-MOCK-06`, `DOC-ENG-MOCK-07`, `DOC-ENG-MOCK-08`, `DOC-ENG-MOCK-09`, `DOC-ENG-MOCK-10`, `DOC-ENG-MOCK-11`, `DOC-ENG-MOCK-12`, `DOC-ENG-MOCK-13`, `DOC-ENG-MOCK-14`, `DOC-ENG-MOCK-15`, `DOC-ENG-MOCK-16`, `DOC-ENG-MOCK-17`، و `DOC-ENG-MOCK-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.mock` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.mock",
  "name": "Mock",
  "persian_name": "ماک",
  "number": 87,
  "layer": 1,
  "phase": 1020,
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

# Agent.md — ادعا (Assertion)

> **شناسه:** DOC-ENG-ASSERTION-AGENT · **جزء:** ادعا (Assertion) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ادعا (Assertion)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.assertion`
- **پیشوند DOC:** `DOC-ENG-ASSERTION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AssertionContract`)
- **گروه/لایه/فاز:** testing / 0 / 1010
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ASSERTION-01`, `DOC-ENG-ASSERTION-02`, `DOC-ENG-ASSERTION-03`, `DOC-ENG-ASSERTION-04`, `DOC-ENG-ASSERTION-05`, `DOC-ENG-ASSERTION-06`, `DOC-ENG-ASSERTION-07`, `DOC-ENG-ASSERTION-08`, `DOC-ENG-ASSERTION-09`, `DOC-ENG-ASSERTION-10`, `DOC-ENG-ASSERTION-11`, `DOC-ENG-ASSERTION-12`, `DOC-ENG-ASSERTION-13`, `DOC-ENG-ASSERTION-14`, `DOC-ENG-ASSERTION-15`, `DOC-ENG-ASSERTION-16`, `DOC-ENG-ASSERTION-17`، و `DOC-ENG-ASSERTION-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.assertion` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.assertion",
  "name": "Assertion",
  "persian_name": "ادعا",
  "number": 86,
  "layer": 0,
  "phase": 1010,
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

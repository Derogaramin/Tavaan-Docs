# Agent.md — اجراکنندهٔ تست (Test Runner)

> **شناسه:** DOC-ENG-TEST-RUNNER-AGENT · **جزء:** اجراکنندهٔ تست (Test Runner) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اجراکنندهٔ تست (Test Runner)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.test-runner`
- **پیشوند DOC:** `DOC-ENG-TEST-RUNNER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TestRunnerContract`)
- **گروه/لایه/فاز:** testing / 1 / 1000
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TEST-RUNNER-01`, `DOC-ENG-TEST-RUNNER-02`, `DOC-ENG-TEST-RUNNER-03`, `DOC-ENG-TEST-RUNNER-04`, `DOC-ENG-TEST-RUNNER-05`, `DOC-ENG-TEST-RUNNER-06`, `DOC-ENG-TEST-RUNNER-07`, `DOC-ENG-TEST-RUNNER-08`, `DOC-ENG-TEST-RUNNER-09`, `DOC-ENG-TEST-RUNNER-10`, `DOC-ENG-TEST-RUNNER-11`, `DOC-ENG-TEST-RUNNER-12`, `DOC-ENG-TEST-RUNNER-13`, `DOC-ENG-TEST-RUNNER-14`, `DOC-ENG-TEST-RUNNER-15`, `DOC-ENG-TEST-RUNNER-16`, `DOC-ENG-TEST-RUNNER-17`، و `DOC-ENG-TEST-RUNNER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.test-runner` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.test-runner",
  "name": "Test Runner",
  "persian_name": "اجراکنندهٔ تست",
  "number": 85,
  "layer": 1,
  "phase": 1000,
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

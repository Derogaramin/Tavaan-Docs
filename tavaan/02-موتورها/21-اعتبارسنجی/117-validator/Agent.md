# Agent.md — اعتبارسنج (Validator)

> **شناسه:** DOC-ENG-VALIDATOR-AGENT · **جزء:** اعتبارسنج (Validator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اعتبارسنج (Validator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.validator`
- **پیشوند DOC:** `DOC-ENG-VALIDATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ValidatorContract`)
- **گروه/لایه/فاز:** validation / 2 / 390
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-VALIDATOR-01`, `DOC-ENG-VALIDATOR-02`, `DOC-ENG-VALIDATOR-03`, `DOC-ENG-VALIDATOR-04`, `DOC-ENG-VALIDATOR-05`, `DOC-ENG-VALIDATOR-06`, `DOC-ENG-VALIDATOR-07`, `DOC-ENG-VALIDATOR-08`, `DOC-ENG-VALIDATOR-09`, `DOC-ENG-VALIDATOR-10`, `DOC-ENG-VALIDATOR-11`, `DOC-ENG-VALIDATOR-12`, `DOC-ENG-VALIDATOR-13`, `DOC-ENG-VALIDATOR-14`, `DOC-ENG-VALIDATOR-15`, `DOC-ENG-VALIDATOR-16`, `DOC-ENG-VALIDATOR-17`، و `DOC-ENG-VALIDATOR-AGENT`.

## وابستگی‌ها

موتور 118 — Error Bag (کیسهٔ خطا)

## استثناهای اختصاصی

ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.validator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.

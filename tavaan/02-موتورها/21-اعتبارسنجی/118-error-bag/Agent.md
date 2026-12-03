# Agent.md — کیسهٔ خطا (Error Bag)

> **شناسه:** DOC-ENG-ERROR-BAG-AGENT · **جزء:** کیسهٔ خطا (Error Bag) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کیسهٔ خطا (Error Bag)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.error-bag`
- **پیشوند DOC:** `DOC-ENG-ERROR-BAG-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ErrorBagContract`)
- **گروه/لایه/فاز:** validation / 1 / 400
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ERROR-BAG-01`, `DOC-ENG-ERROR-BAG-02`, `DOC-ENG-ERROR-BAG-03`, `DOC-ENG-ERROR-BAG-04`, `DOC-ENG-ERROR-BAG-05`, `DOC-ENG-ERROR-BAG-06`, `DOC-ENG-ERROR-BAG-07`, `DOC-ENG-ERROR-BAG-08`, `DOC-ENG-ERROR-BAG-09`, `DOC-ENG-ERROR-BAG-10`, `DOC-ENG-ERROR-BAG-11`, `DOC-ENG-ERROR-BAG-12`, `DOC-ENG-ERROR-BAG-13`, `DOC-ENG-ERROR-BAG-14`, `DOC-ENG-ERROR-BAG-15`, `DOC-ENG-ERROR-BAG-16`, `DOC-ENG-ERROR-BAG-17`، و `DOC-ENG-ERROR-BAG-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.error-bag` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.error-bag",
  "name": "Error Bag",
  "persian_name": "کیسهٔ خطا",
  "number": 118,
  "layer": 1,
  "phase": 400,
  "group": "validation",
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

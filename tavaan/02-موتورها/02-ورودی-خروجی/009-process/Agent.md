# Agent.md — فرایند (Process)

> **شناسه:** DOC-ENG-PROCESS-AGENT · **جزء:** فرایند (Process) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** فرایند (Process)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.process`
- **پیشوند DOC:** `DOC-ENG-PROCESS-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ProcessContract`)
- **گروه/لایه/فاز:** io / 2 / 80
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PROCESS-01`, `DOC-ENG-PROCESS-02`, `DOC-ENG-PROCESS-03`, `DOC-ENG-PROCESS-04`, `DOC-ENG-PROCESS-05`, `DOC-ENG-PROCESS-06`, `DOC-ENG-PROCESS-07`, `DOC-ENG-PROCESS-08`, `DOC-ENG-PROCESS-09`, `DOC-ENG-PROCESS-10`, `DOC-ENG-PROCESS-11`, `DOC-ENG-PROCESS-12`, `DOC-ENG-PROCESS-13`, `DOC-ENG-PROCESS-14`, `DOC-ENG-PROCESS-15`, `DOC-ENG-PROCESS-16`, `DOC-ENG-PROCESS-17`، و `DOC-ENG-PROCESS-AGENT`.

## وابستگی‌ها

موتور 7 — Stream (جریان)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.process` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.process",
  "name": "Process",
  "persian_name": "فرایند",
  "number": 9,
  "layer": 2,
  "phase": 80,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.stream"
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

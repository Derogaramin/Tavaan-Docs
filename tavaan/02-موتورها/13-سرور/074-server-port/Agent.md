# Agent.md — پورت سرور (Server Port)

> **شناسه:** DOC-ENG-SERVER-PORT-AGENT · **جزء:** پورت سرور (Server Port) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پورت سرور (Server Port)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.server-port`
- **پیشوند DOC:** `DOC-ENG-SERVER-PORT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ServerPortContract`)
- **گروه/لایه/فاز:** server / 2 / 730
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SERVER-PORT-01`, `DOC-ENG-SERVER-PORT-02`, `DOC-ENG-SERVER-PORT-03`, `DOC-ENG-SERVER-PORT-04`, `DOC-ENG-SERVER-PORT-05`, `DOC-ENG-SERVER-PORT-06`, `DOC-ENG-SERVER-PORT-07`, `DOC-ENG-SERVER-PORT-08`, `DOC-ENG-SERVER-PORT-09`, `DOC-ENG-SERVER-PORT-10`, `DOC-ENG-SERVER-PORT-11`, `DOC-ENG-SERVER-PORT-12`, `DOC-ENG-SERVER-PORT-13`, `DOC-ENG-SERVER-PORT-14`, `DOC-ENG-SERVER-PORT-15`, `DOC-ENG-SERVER-PORT-16`, `DOC-ENG-SERVER-PORT-17`، و `DOC-ENG-SERVER-PORT-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.server-port` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.server-port",
  "name": "Server Port",
  "persian_name": "پورت سرور",
  "number": 74,
  "layer": 2,
  "phase": 730,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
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

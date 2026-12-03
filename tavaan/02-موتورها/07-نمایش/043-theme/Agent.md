# Agent.md — تم (Theme)

> **شناسه:** DOC-ENG-THEME-AGENT · **جزء:** تم (Theme) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تم (Theme)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.theme`
- **پیشوند DOC:** `DOC-ENG-THEME-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ThemeContract`)
- **گروه/لایه/فاز:** presentation / 2 / 550
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-THEME-01`, `DOC-ENG-THEME-02`, `DOC-ENG-THEME-03`, `DOC-ENG-THEME-04`, `DOC-ENG-THEME-05`, `DOC-ENG-THEME-06`, `DOC-ENG-THEME-07`, `DOC-ENG-THEME-08`, `DOC-ENG-THEME-09`, `DOC-ENG-THEME-10`, `DOC-ENG-THEME-11`, `DOC-ENG-THEME-12`, `DOC-ENG-THEME-13`, `DOC-ENG-THEME-14`, `DOC-ENG-THEME-15`, `DOC-ENG-THEME-16`, `DOC-ENG-THEME-17`، و `DOC-ENG-THEME-AGENT`.

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.theme` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.theme",
  "name": "Theme",
  "persian_name": "تم",
  "number": 43,
  "layer": 2,
  "phase": 550,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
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

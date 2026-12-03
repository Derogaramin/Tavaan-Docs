# Agent.md — منابع (Asset)

> **شناسه:** DOC-ENG-ASSET-AGENT · **جزء:** منابع (Asset) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** منابع (Asset)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.asset`
- **پیشوند DOC:** `DOC-ENG-ASSET-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AssetContract`)
- **گروه/لایه/فاز:** presentation / 2 / 560
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ASSET-01`, `DOC-ENG-ASSET-02`, `DOC-ENG-ASSET-03`, `DOC-ENG-ASSET-04`, `DOC-ENG-ASSET-05`, `DOC-ENG-ASSET-06`, `DOC-ENG-ASSET-07`, `DOC-ENG-ASSET-08`, `DOC-ENG-ASSET-09`, `DOC-ENG-ASSET-10`, `DOC-ENG-ASSET-11`, `DOC-ENG-ASSET-12`, `DOC-ENG-ASSET-13`, `DOC-ENG-ASSET-14`, `DOC-ENG-ASSET-15`, `DOC-ENG-ASSET-16`, `DOC-ENG-ASSET-17`، و `DOC-ENG-ASSET-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.asset` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.asset",
  "name": "Asset",
  "persian_name": "منابع",
  "number": 44,
  "layer": 2,
  "phase": 560,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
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

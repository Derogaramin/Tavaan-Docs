# 17. خوانای ماشین — ماژول

> **شناسه:** DOC-MOD-17 · **جزء:** ماژول (Module) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## خلاصهٔ ساختاریافتهٔ ماژول

```yaml
component: mod
name_fa: ماژول
name_en: Module
contract: ModuleContract
  type: module
  layer: 6
  contract: ModuleContract
  lifecycle: ['install', 'enable', 'disable', 'uninstall']
```

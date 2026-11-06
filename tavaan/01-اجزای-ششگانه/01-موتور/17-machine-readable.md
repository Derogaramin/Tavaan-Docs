# 17. خوانای ماشین — موتور

> **شناسه:** DOC-ENG-17 · **جزء:** موتور (Engine) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## خلاصهٔ ساختاریافتهٔ موتور

```yaml
component: eng
name_fa: موتور
name_en: Engine
contract: EngineContract
  type: engine
  layer: 0-5
  profile: shared|swappable|fixed
  contract: EngineContract
  lifecycle: ['register', 'boot', 'shutdown']
```

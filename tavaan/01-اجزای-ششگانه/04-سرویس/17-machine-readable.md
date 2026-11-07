# 17. خوانای ماشین — سرویس

> **شناسه:** DOC-SRV-17 · **جزء:** سرویس (Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## خلاصهٔ ساختاریافتهٔ سرویس

```yaml
component: srv
name_fa: سرویس
name_en: Service
contract: ServiceContract
  type: service
  layer: 5
  contract: ServiceContract
  swappable: True
  min_implementations: 2
```

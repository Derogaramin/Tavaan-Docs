# 17. خوانای ماشین — پلاگین

> **شناسه:** DOC-PLG-17 · **جزء:** پلاگین (Plugin) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## خلاصهٔ ساختاریافتهٔ پلاگین

```yaml
component: plg
name_fa: پلاگین
name_en: Plugin
contract: PluginContract
  type: plugin
  layer: 7
  contract: PluginContract
  lifecycle: ['install', 'enable', 'disable', 'uninstall']
  hooks: True
```

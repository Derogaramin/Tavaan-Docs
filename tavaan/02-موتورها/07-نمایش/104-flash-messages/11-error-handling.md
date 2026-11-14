# 11. مدیریت خطا — پیام‌های یک‌بارمصرف

> **شناسه:** DOC-ENG-FLASH-MESSAGES-11 · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد پیام‌های یک‌بارمصرف

استثناهای اختصاصی: ViewException (Render/Theme/Asset)؛ RouteException؛ FormException. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.

# 11. مدیریت خطا — پورت سرور

> **شناسه:** DOC-ENG-SERVER-PORT-11 · **جزء:** پورت سرور (Server Port) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد پورت سرور

استثناهای اختصاصی: ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.

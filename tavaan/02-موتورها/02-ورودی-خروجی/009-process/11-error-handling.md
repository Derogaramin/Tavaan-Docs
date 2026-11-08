# 11. مدیریت خطا — فرایند

> **شناسه:** DOC-ENG-PROCESS-11 · **جزء:** فرایند (Process) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد فرایند

استثناهای اختصاصی: FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.

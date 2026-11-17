# 11. مدیریت خطا — زمان‌بند

> **شناسه:** DOC-ENG-SCHEDULER-11 · **جزء:** زمان‌بند (Scheduler) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد زمان‌بند

استثناهای اختصاصی: QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.

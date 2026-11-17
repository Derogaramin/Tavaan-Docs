# 9. امنیت — زمان‌بند

> **شناسه:** DOC-ENG-SCHEDULER-09 · **جزء:** زمان‌بند (Scheduler) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد زمان‌بند

گروه queue؛ استثناهای اختصاصی: QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.

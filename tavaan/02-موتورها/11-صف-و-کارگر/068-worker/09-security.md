# 9. امنیت — کارگر

> **شناسه:** DOC-ENG-WORKER-09 · **جزء:** کارگر (Worker) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد کارگر

گروه queue؛ استثناهای اختصاصی: QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.

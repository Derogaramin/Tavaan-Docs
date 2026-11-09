# 4. API عمومی — استخر اتصال

> **شناسه:** DOC-ENG-CONNECTION-POOL-04 · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، سطح API عمومی جزء را مشخص می‌کند: قراردادها، متدها و امضاهایی که دیگر اجزا مجاز به فراخوانی‌شان هستند. ممیزی API تضمین می‌کند که فقط سطح عمومی پایدار و مستند است و جزئیات درونی پنهان می‌مانند.

## در مورد استخر اتصال

API عمومی این موتور قرارداد EngineContract است. پیاده‌سازی `EngineContract` با چرخهٔ `register` / `boot` / `shutdown`. قرارداد اختصاصی این موتور `Engine\\ConnectionPoolContract` نام دارد و در `Contracts/` هر …

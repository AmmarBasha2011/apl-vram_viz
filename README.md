Last updated: 2026-12-08

# مكتبة vram_viz للغة APL

مكتبة vram_viz للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vram_viz`.

## التثبيت

```
عمار مكتبة تحميل vram_viz
```

أو من داخل مشروعك:

```apl
استورد vram_viz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vram_viz`، فلازم تكون متسطبة:

```
pip install vram-viz
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 9، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فرام_فيز_سيرفير_شغّل_سيرفير` | `vram_viz.server.run_server` | دالة |
| `فرام_فيز_كوليكتور_بروسيس_جبو_ميم` | `vram_viz.collector.ProcessGpuMem` | دالة |
| `فرام_فيز_كوليكتور_جبو_معلومات` | `vram_viz.collector.GpuInfo` | دالة |
| `فرام_فيز_كوليكتور_جلب_بروسيس_جبو_ميموري` | `vram_viz.collector.get_process_gpu_memory` | دالة |
| `فرام_فيز_كوليكتور_جلب_جبو_معلومات` | `vram_viz.collector.get_gpu_info` | دالة |
| `فرام_فيز_كوليكتور_شورت_اسم` | `vram_viz.collector.short_name` | دالة |
| `فرام_فيز_كوليكتور_فمت_بايتات` | `vram_viz.collector.fmt_bytes` | دالة |
| `فرام_فيز_كوليكتور_كوليكت_سنابشوت` | `vram_viz.collector.collect_snapshot` | دالة |
| `فرام_فيز_كوليكتور_كيل_بروسيس` | `vram_viz.collector.kill_process` | دالة |
| `فرام_فيز_سيرفير_HTML` | `vram_viz.server.HTML` | ثابت |

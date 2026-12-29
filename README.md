Last updated: 2026-12-06

# مكتبة maseya_z3pr للغة APL

مكتبة maseya للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `maseya`.

## التثبيت

```
عمار مكتبة تحميل maseya_z3pr
```

أو من داخل مشروعك:

```apl
استورد maseya
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `maseya`، فلازم تكون متسطبة:

```
pip install maseya-z3pr
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 30، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماسيا_ز_3_بر_باليت_راندوميزير_ألحق_إلى_ملف_اسم` | `maseya.z3pr.palette_randomizer.append_to_file_name` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_بويلد_وفسيت_كوليكتيونس` | `maseya.z3pr.palette_randomizer.build_offset_collections` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_جينيرات_عشوائي_كولورس` | `maseya.z3pr.palette_randomizer.generate_random_colors` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_ذاكرة_مؤقتة_وفسيت_كوليكتيونس` | `maseya.z3pr.palette_randomizer.cache_offset_collections` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_راندوميز` | `maseya.z3pr.palette_randomizer.randomize` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_راندوميز_فروم_خيارات` | `maseya.z3pr.palette_randomizer.randomize_from_options` | دالة |
| `ماسيا_ز_3_بر_باليت_راندوميزير_كرر_مخزّن_وفسيت_كوليكتيونس` | `maseya.z3pr.palette_randomizer.iterate_cached_offset_collections` | دالة |
| `ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور` | `maseya.z3pr.palette_editor.PaletteEditor` | دالة |
| `ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_اكتب_إلى_روم` | `maseya.z3pr.palette_editor.PaletteEditor.write_to_rom` | دالة |
| `ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_بليند` | `maseya.z3pr.palette_editor.PaletteEditor.blend` | دالة |
| `ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_بليند_حسب_كولور` | `maseya.z3pr.palette_editor.PaletteEditor.blend_by_color` | دالة |
| `ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_جلب_كولور_جراوبس` | `maseya.z3pr.palette_editor.PaletteEditor.get_color_groups` | دالة |
| `ماسيا_ز_3_بر_خيارات_إنشاء_خيارات_فروم_ينبوت` | `maseya.z3pr.options.create_options_from_input` | دالة |
| `ماسيا_ز_3_بر_خيارات_جلب_خيارات` | `maseya.z3pr.options.get_options` | دالة |
| `ماسيا_ز_3_بر_خيارات_جلب_خيارات_فروم_انيوهير` | `maseya.z3pr.options.get_options_from_anywhere` | دالة |
| `ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور` | `maseya.z3pr.snes_color.SnesColor` | دالة |
| `ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_إلى_كولور_ف` | `maseya.z3pr.snes_color.SnesColor.to_color_f` | دالة |
| `ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_رجب` | `maseya.z3pr.snes_color.SnesColor.from_rgb` | دالة |
| `ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_كولور_ف` | `maseya.z3pr.snes_color.SnesColor.from_color_f` | دالة |
| `ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_هيغ_اند_لو` | `maseya.z3pr.snes_color.SnesColor.from_high_and_low` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F` | `maseya.z3pr.color_f.ColorF` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_تشروما_بليند` | `maseya.z3pr.color_f.ColorF.chroma_blend` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_جلب_أساس_رجب` | `maseya.z3pr.color_f.ColorF.get_base_rgb` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_كمي` | `maseya.z3pr.color_f.ColorF.from_cmy` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_هسل` | `maseya.z3pr.color_f.ColorF.from_hsl` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_هسي` | `maseya.z3pr.color_f.ColorF.from_hcy` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_لوما_بليند` | `maseya.z3pr.color_f.ColorF.luma_blend` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_كولور_F_هوي_بليند` | `maseya.z3pr.color_f.ColorF.hue_blend` | دالة |
| `ماسيا_ز_3_بر_ماث_هيلبير_قيّد` | `maseya.z3pr.math_helper.clamp` | دالة |
| `ماسيا_ز_3_بر_ماث_هيلبير_مجموعة_القوى` | `maseya.z3pr.math_helper.powerset` | دالة |
| `ماسيا_ز_3_بر_كولور_ف_LUMA_BLUE_ويغت` | `maseya.z3pr.color_f.LUMA_BLUE_WEIGHT` | ثابت |
| `ماسيا_ز_3_بر_كولور_ف_LUMA_GREEN_ويغت` | `maseya.z3pr.color_f.LUMA_GREEN_WEIGHT` | ثابت |
| `ماسيا_ز_3_بر_كولور_ف_LUMA_RED_ويغت` | `maseya.z3pr.color_f.LUMA_RED_WEIGHT` | ثابت |

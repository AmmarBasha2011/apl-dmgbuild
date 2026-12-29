Last updated: 2026-12-05

# مكتبة dmgbuild للغة APL

مكتبة dmgbuild للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dmgbuild`.

## التثبيت

```
عمار مكتبة تحميل dmgbuild
```

أو من داخل مشروعك:

```apl
استورد dmgbuild
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dmgbuild`، فلازم تكون متسطبة:

```
pip install dmgbuild
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 37، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دمجبويلد_كور_DMG_خطأ` | `dmgbuild.core.DMGError` | دالة |
| `دمجبويلد_كور_بويلد_دمج` | `dmgbuild.core.build_dmg` | دالة |
| `دمجبويلد_كور_حمّل_جسون` | `dmgbuild.core.load_json` | دالة |
| `دمجبويلد_كور_حمّل_سيتينجس` | `dmgbuild.core.load_settings` | دالة |
| `دمجبويلد_كور_شغّل_تول` | `dmgbuild.core.run_tool` | دالة |
| `دمجبويلد_كور_كويت_رد_نداء` | `dmgbuild.core.quiet_callback` | دالة |
| `دمجبويلد_كور_نيوفس_كوماند` | `dmgbuild.core.newfs_command` | دالة |
| `دمجبويلد_كور_يجيكت` | `dmgbuild.core.eject` | دالة |
| `دمجبويلد_كولورس_CMYK` | `dmgbuild.colors.CMYK` | دالة |
| `دمجبويلد_كولورس_CMYK_إلى_رجب` | `dmgbuild.colors.CMYK.to_rgb` | دالة |
| `دمجبويلد_كولورس_HSL` | `dmgbuild.colors.HSL` | دالة |
| `دمجبويلد_كولورس_HSL_إلى_رجب` | `dmgbuild.colors.HSL.to_rgb` | دالة |
| `دمجبويلد_كولورس_HWB` | `dmgbuild.colors.HWB` | دالة |
| `دمجبويلد_كولورس_HWB_إلى_رجب` | `dmgbuild.colors.HWB.to_rgb` | دالة |
| `دمجبويلد_كولورس_RGB` | `dmgbuild.colors.RGB` | دالة |
| `دمجبويلد_كولورس_RGB_إلى_رجب` | `dmgbuild.colors.RGB.to_rgb` | دالة |
| `دمجبويلد_كولورس_بارس_كولور` | `dmgbuild.colors.parseColor` | دالة |
| `دمجبويلد_كولورس_جري` | `dmgbuild.colors.Gray` | دالة |
| `دمجبويلد_كولورس_جري_إلى_رجب` | `dmgbuild.colors.Gray.to_rgb` | دالة |
| `دمجبويلد_كولورس_كولور` | `dmgbuild.colors.Color` | دالة |
| `دمجبويلد_كولورس_كولور_إلى_رجب` | `dmgbuild.colors.Color.to_rgb` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير` | `dmgbuild.colors.ColorParser` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_CMYK` | `dmgbuild.colors.ColorParser.parseCMYK` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_HSL` | `dmgbuild.colors.ColorParser.parseHSL` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_HWB` | `dmgbuild.colors.ColorParser.parseHWB` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_RGB` | `dmgbuild.colors.ColorParser.parseRGB` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_انجل` | `dmgbuild.colors.ColorParser.parseAngle` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_جري` | `dmgbuild.colors.ColorParser.parseGray` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_رقم` | `dmgbuild.colors.ColorParser.parseNumber` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_قيمة` | `dmgbuild.colors.ColorParser.parseValue` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_بارس_كولور` | `dmgbuild.colors.ColorParser.parseColor` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_جلب_توكين` | `dmgbuild.colors.ColorParser.getToken` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_سكيبوس` | `dmgbuild.colors.ColorParser.skipws` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_يكسبيكت` | `dmgbuild.colors.ColorParser.expect` | دالة |
| `دمجبويلد_كولورس_كولور_بارسير_يكسبيكت_نهاية` | `dmgbuild.colors.ColorParser.expectEnd` | دالة |
| `دمجبويلد_كولورس_هل_A_كولور` | `dmgbuild.colors.isAColor` | دالة |
| `دمجبويلد_ليسينسينج_بويلد_ليسينس` | `dmgbuild.licensing.build_license` | دالة |
| `دمجبويلد_كور_ديسكوتيل` | `dmgbuild.core.DISKUTIL` | ثابت |
| `دمجبويلد_كور_هديوتيل` | `dmgbuild.core.HDIUTIL` | ثابت |

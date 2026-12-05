"""مولّد تلقائياً — مكتبة dmgbuild لـ APL.

مكتبة dmgbuild للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dmgbuild، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DMGBUILD_FUNCS = {
    "دمجبويلد_كور_DMG_خطأ": "dmgbuild.core.DMGError",
    "دمجبويلد_كور_بويلد_دمج": "dmgbuild.core.build_dmg",
    "دمجبويلد_كور_حمّل_جسون": "dmgbuild.core.load_json",
    "دمجبويلد_كور_حمّل_سيتينجس": "dmgbuild.core.load_settings",
    "دمجبويلد_كور_شغّل_تول": "dmgbuild.core.run_tool",
    "دمجبويلد_كور_كويت_رد_نداء": "dmgbuild.core.quiet_callback",
    "دمجبويلد_كور_نيوفس_كوماند": "dmgbuild.core.newfs_command",
    "دمجبويلد_كور_يجيكت": "dmgbuild.core.eject",
    "دمجبويلد_كولورس_CMYK": "dmgbuild.colors.CMYK",
    "دمجبويلد_كولورس_CMYK_إلى_رجب": "dmgbuild.colors.CMYK.to_rgb",
    "دمجبويلد_كولورس_HSL": "dmgbuild.colors.HSL",
    "دمجبويلد_كولورس_HSL_إلى_رجب": "dmgbuild.colors.HSL.to_rgb",
    "دمجبويلد_كولورس_HWB": "dmgbuild.colors.HWB",
    "دمجبويلد_كولورس_HWB_إلى_رجب": "dmgbuild.colors.HWB.to_rgb",
    "دمجبويلد_كولورس_RGB": "dmgbuild.colors.RGB",
    "دمجبويلد_كولورس_RGB_إلى_رجب": "dmgbuild.colors.RGB.to_rgb",
    "دمجبويلد_كولورس_بارس_كولور": "dmgbuild.colors.parseColor",
    "دمجبويلد_كولورس_جري": "dmgbuild.colors.Gray",
    "دمجبويلد_كولورس_جري_إلى_رجب": "dmgbuild.colors.Gray.to_rgb",
    "دمجبويلد_كولورس_كولور": "dmgbuild.colors.Color",
    "دمجبويلد_كولورس_كولور_إلى_رجب": "dmgbuild.colors.Color.to_rgb",
    "دمجبويلد_كولورس_كولور_بارسير": "dmgbuild.colors.ColorParser",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_CMYK": "dmgbuild.colors.ColorParser.parseCMYK",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_HSL": "dmgbuild.colors.ColorParser.parseHSL",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_HWB": "dmgbuild.colors.ColorParser.parseHWB",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_RGB": "dmgbuild.colors.ColorParser.parseRGB",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_انجل": "dmgbuild.colors.ColorParser.parseAngle",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_جري": "dmgbuild.colors.ColorParser.parseGray",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_رقم": "dmgbuild.colors.ColorParser.parseNumber",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_قيمة": "dmgbuild.colors.ColorParser.parseValue",
    "دمجبويلد_كولورس_كولور_بارسير_بارس_كولور": "dmgbuild.colors.ColorParser.parseColor",
    "دمجبويلد_كولورس_كولور_بارسير_جلب_توكين": "dmgbuild.colors.ColorParser.getToken",
    "دمجبويلد_كولورس_كولور_بارسير_سكيبوس": "dmgbuild.colors.ColorParser.skipws",
    "دمجبويلد_كولورس_كولور_بارسير_يكسبيكت": "dmgbuild.colors.ColorParser.expect",
    "دمجبويلد_كولورس_كولور_بارسير_يكسبيكت_نهاية": "dmgbuild.colors.ColorParser.expectEnd",
    "دمجبويلد_كولورس_هل_A_كولور": "dmgbuild.colors.isAColor",
    "دمجبويلد_ليسينسينج_بويلد_ليسينس": "dmgbuild.licensing.build_license",
}

DMGBUILD_CONSTS = {
    "دمجبويلد_كور_ديسكوتيل": "dmgbuild.core.DISKUTIL",
    "دمجبويلد_كور_هديوتيل": "dmgbuild.core.HDIUTIL",
}

IMPORT_MODULES = ['dmgbuild', 'dmgbuild.colors', 'dmgbuild.core', 'dmgbuild.licensing']
IMPORT_CHECK = r"(?<![\w.])(?:dmgbuild)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DMGBUILD_HELP = [
    "# dmgbuild - مكتبة dmgbuild للغة APL",
]

_DMGBUILD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dmgbuild_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DMGBUILD_CONSTS:
        return DMGBUILD_CONSTS[word]
    if word in DMGBUILD_FUNCS:
        return DMGBUILD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DMGBUILD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DMGBUILD_TOKEN.sub(_dmgbuild_replace, text)

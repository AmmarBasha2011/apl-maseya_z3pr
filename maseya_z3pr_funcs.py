"""مولّد تلقائياً — مكتبة maseya_z3pr لـ APL.

مكتبة maseya للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maseya، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MASEYA_Z3PR_FUNCS = {
    "ماسيا_ز_3_بر_باليت_راندوميزير_ألحق_إلى_ملف_اسم": "maseya.z3pr.palette_randomizer.append_to_file_name",
    "ماسيا_ز_3_بر_باليت_راندوميزير_بويلد_وفسيت_كوليكتيونس": "maseya.z3pr.palette_randomizer.build_offset_collections",
    "ماسيا_ز_3_بر_باليت_راندوميزير_جينيرات_عشوائي_كولورس": "maseya.z3pr.palette_randomizer.generate_random_colors",
    "ماسيا_ز_3_بر_باليت_راندوميزير_ذاكرة_مؤقتة_وفسيت_كوليكتيونس": "maseya.z3pr.palette_randomizer.cache_offset_collections",
    "ماسيا_ز_3_بر_باليت_راندوميزير_راندوميز": "maseya.z3pr.palette_randomizer.randomize",
    "ماسيا_ز_3_بر_باليت_راندوميزير_راندوميز_فروم_خيارات": "maseya.z3pr.palette_randomizer.randomize_from_options",
    "ماسيا_ز_3_بر_باليت_راندوميزير_كرر_مخزّن_وفسيت_كوليكتيونس": "maseya.z3pr.palette_randomizer.iterate_cached_offset_collections",
    "ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور": "maseya.z3pr.palette_editor.PaletteEditor",
    "ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_اكتب_إلى_روم": "maseya.z3pr.palette_editor.PaletteEditor.write_to_rom",
    "ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_بليند": "maseya.z3pr.palette_editor.PaletteEditor.blend",
    "ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_بليند_حسب_كولور": "maseya.z3pr.palette_editor.PaletteEditor.blend_by_color",
    "ماسيا_ز_3_بر_باليت_يديتور_باليت_يديتور_جلب_كولور_جراوبس": "maseya.z3pr.palette_editor.PaletteEditor.get_color_groups",
    "ماسيا_ز_3_بر_خيارات_إنشاء_خيارات_فروم_ينبوت": "maseya.z3pr.options.create_options_from_input",
    "ماسيا_ز_3_بر_خيارات_جلب_خيارات": "maseya.z3pr.options.get_options",
    "ماسيا_ز_3_بر_خيارات_جلب_خيارات_فروم_انيوهير": "maseya.z3pr.options.get_options_from_anywhere",
    "ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور": "maseya.z3pr.snes_color.SnesColor",
    "ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_إلى_كولور_ف": "maseya.z3pr.snes_color.SnesColor.to_color_f",
    "ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_رجب": "maseya.z3pr.snes_color.SnesColor.from_rgb",
    "ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_كولور_ف": "maseya.z3pr.snes_color.SnesColor.from_color_f",
    "ماسيا_ز_3_بر_سنيس_كولور_سنيس_كولور_فروم_هيغ_اند_لو": "maseya.z3pr.snes_color.SnesColor.from_high_and_low",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F": "maseya.z3pr.color_f.ColorF",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_تشروما_بليند": "maseya.z3pr.color_f.ColorF.chroma_blend",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_جلب_أساس_رجب": "maseya.z3pr.color_f.ColorF.get_base_rgb",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_كمي": "maseya.z3pr.color_f.ColorF.from_cmy",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_هسل": "maseya.z3pr.color_f.ColorF.from_hsl",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_فروم_هسي": "maseya.z3pr.color_f.ColorF.from_hcy",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_لوما_بليند": "maseya.z3pr.color_f.ColorF.luma_blend",
    "ماسيا_ز_3_بر_كولور_ف_كولور_F_هوي_بليند": "maseya.z3pr.color_f.ColorF.hue_blend",
    "ماسيا_ز_3_بر_ماث_هيلبير_قيّد": "maseya.z3pr.math_helper.clamp",
    "ماسيا_ز_3_بر_ماث_هيلبير_مجموعة_القوى": "maseya.z3pr.math_helper.powerset",
}

MASEYA_Z3PR_CONSTS = {
    "ماسيا_ز_3_بر_كولور_ف_LUMA_BLUE_ويغت": "maseya.z3pr.color_f.LUMA_BLUE_WEIGHT",
    "ماسيا_ز_3_بر_كولور_ف_LUMA_GREEN_ويغت": "maseya.z3pr.color_f.LUMA_GREEN_WEIGHT",
    "ماسيا_ز_3_بر_كولور_ف_LUMA_RED_ويغت": "maseya.z3pr.color_f.LUMA_RED_WEIGHT",
}

IMPORT_MODULES = ['maseya', 'maseya.z3pr.color_f', 'maseya.z3pr.maseya_blend', 'maseya.z3pr.math_helper', 'maseya.z3pr.options', 'maseya.z3pr.palette_editor', 'maseya.z3pr.palette_randomizer', 'maseya.z3pr.snes_color']
IMPORT_CHECK = r"(?<![\w.])(?:maseya)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MASEYA_Z3PR_HELP = [
    "# maseya_z3pr - مكتبة maseya للغة APL",
]

_MASEYA_Z3PR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maseya_z3pr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MASEYA_Z3PR_CONSTS:
        return MASEYA_Z3PR_CONSTS[word]
    if word in MASEYA_Z3PR_FUNCS:
        return MASEYA_Z3PR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MASEYA_Z3PR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MASEYA_Z3PR_TOKEN.sub(_maseya_z3pr_replace, text)

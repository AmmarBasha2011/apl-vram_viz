"""مولّد تلقائياً — مكتبة vram_viz لـ APL.

مكتبة vram_viz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vram_viz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VRAM_VIZ_FUNCS = {
    "فرام_فيز_سيرفير_شغّل_سيرفير": "vram_viz.server.run_server",
    "فرام_فيز_كوليكتور_بروسيس_جبو_ميم": "vram_viz.collector.ProcessGpuMem",
    "فرام_فيز_كوليكتور_جبو_معلومات": "vram_viz.collector.GpuInfo",
    "فرام_فيز_كوليكتور_جلب_بروسيس_جبو_ميموري": "vram_viz.collector.get_process_gpu_memory",
    "فرام_فيز_كوليكتور_جلب_جبو_معلومات": "vram_viz.collector.get_gpu_info",
    "فرام_فيز_كوليكتور_شورت_اسم": "vram_viz.collector.short_name",
    "فرام_فيز_كوليكتور_فمت_بايتات": "vram_viz.collector.fmt_bytes",
    "فرام_فيز_كوليكتور_كوليكت_سنابشوت": "vram_viz.collector.collect_snapshot",
    "فرام_فيز_كوليكتور_كيل_بروسيس": "vram_viz.collector.kill_process",
}

VRAM_VIZ_CONSTS = {
    "فرام_فيز_سيرفير_HTML": "vram_viz.server.HTML",
}

IMPORT_MODULES = ['vram_viz', 'vram_viz.collector', 'vram_viz.server']
IMPORT_CHECK = r"(?<![\w.])(?:vram_viz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VRAM_VIZ_HELP = [
    "# vram_viz - مكتبة vram_viz للغة APL",
]

_VRAM_VIZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vram_viz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VRAM_VIZ_CONSTS:
        return VRAM_VIZ_CONSTS[word]
    if word in VRAM_VIZ_FUNCS:
        return VRAM_VIZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VRAM_VIZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VRAM_VIZ_TOKEN.sub(_vram_viz_replace, text)

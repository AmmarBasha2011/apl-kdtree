"""مولّد تلقائياً — مكتبة kdtree لـ APL.

مكتبة kdtree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kdtree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KDTREE_FUNCS = {
    "كدتري_KD_نود": "kdtree.KDNode",
    "كدتري_KD_نود_أضف": "kdtree.KDNode.add",
    "كدتري_KD_نود_إنشاء_سوبنود": "kdtree.KDNode.create_subnode",
    "كدتري_KD_نود_احذف": "kdtree.KDNode.remove",
    "كدتري_KD_نود_اكسيس_ديست": "kdtree.KDNode.axis_dist",
    "كدتري_KD_نود_جد_ريبلاسيمينت": "kdtree.KDNode.find_replacement",
    "كدتري_KD_نود_ديست": "kdtree.KDNode.dist",
    "كدتري_KD_نود_ريبالانك": "kdtree.KDNode.rebalance",
    "كدتري_KD_نود_سيرتش_كن": "kdtree.KDNode.search_knn",
    "كدتري_KD_نود_سيرتش_ن": "kdtree.KDNode.search_nn",
    "كدتري_KD_نود_سيرتش_ن_ديست": "kdtree.KDNode.search_nn_dist",
    "كدتري_KD_نود_شاولد_احذف": "kdtree.KDNode.should_remove",
    "كدتري_KD_نود_مدى_سيرتش": "kdtree.KDNode.range_search",
    "كدتري_KD_نود_هل_فاليد": "kdtree.KDNode.is_valid",
    "كدتري_KD_نود_يكستريم_تشيلد": "kdtree.KDNode.extreme_child",
    "كدتري_إنشاء": "kdtree.create",
    "كدتري_تشيك_ديمينسيوناليتي": "kdtree.check_dimensionality",
    "كدتري_ريكوير_اكسيس": "kdtree.require_axis",
    "كدتري_فيسواليز": "kdtree.visualize",
    "كدتري_ليفيل_وردير": "kdtree.level_order",
    "كدتري_نود": "kdtree.Node",
    "كدتري_نود_بريوردير": "kdtree.Node.preorder",
    "كدتري_نود_بوستوردير": "kdtree.Node.postorder",
    "كدتري_نود_جلب_تشيلد_بوس": "kdtree.Node.get_child_pos",
    "كدتري_نود_ضبط_تشيلد": "kdtree.Node.set_child",
    "كدتري_نود_هيغت": "kdtree.Node.height",
    "كدتري_نود_ينوردير": "kdtree.Node.inorder",
}

KDTREE_CONSTS = {
}

IMPORT_MODULES = ['kdtree']
IMPORT_CHECK = r"(?<![\w.])(?:kdtree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KDTREE_HELP = [
    "# kdtree - مكتبة kdtree للغة APL",
]

_KDTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kdtree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KDTREE_CONSTS:
        return KDTREE_CONSTS[word]
    if word in KDTREE_FUNCS:
        return KDTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KDTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KDTREE_TOKEN.sub(_kdtree_replace, text)

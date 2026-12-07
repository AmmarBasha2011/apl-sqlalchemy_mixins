"""مولّد تلقائياً — مكتبة sqlalchemy_mixins لـ APL.

مكتبة sqlalchemy_mixins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_mixins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_MIXINS_FUNCS = {
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين": "sqlalchemy_mixins.activerecord.ActiveRecordMixin",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_أول": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.first",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_إنشاء": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.create",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_احذف": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.delete",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_جد": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.find",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_جد_ور_فيل": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.find_or_fail",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_حدّث": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.update",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_ديستروي": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.destroy",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_ساف": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.save",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_فيل": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.fill",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_اكتيف_ريكورد_ميكسين_كل": "sqlalchemy_mixins.activerecord.ActiveRecordMixin.all",
    "سقلالتشيمي_ميكسينس_اكتيفيريكورد_موديل_نوت_فاوند_خطأ": "sqlalchemy_mixins.activerecord.ModelNotFoundError",
    "سقلالتشيمي_ميكسينس_تيميستامب_تيميستامبس_ميكسين": "sqlalchemy_mixins.timestamp.TimestampsMixin",
    "سقلالتشيمي_ميكسينس_ريبر_ريبر_ميكسين": "sqlalchemy_mixins.repr.ReprMixin",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري": "sqlalchemy_mixins.smartquery.smart_query",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين": "sqlalchemy_mixins.smartquery.SmartQueryMixin",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين_رتّب": "sqlalchemy_mixins.smartquery.SmartQueryMixin.sort",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين_سمارت_كويري": "sqlalchemy_mixins.smartquery.SmartQueryMixin.smart_query",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين_صفّي_يكسبر": "sqlalchemy_mixins.smartquery.SmartQueryMixin.filter_expr",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين_وردير_يكسبر": "sqlalchemy_mixins.smartquery.SmartQueryMixin.order_expr",
    "سقلالتشيمي_ميكسينس_سمارتكويري_سمارت_كويري_ميكسين_وهير": "sqlalchemy_mixins.smartquery.SmartQueryMixin.where",
    "سقلالتشيمي_ميكسينس_سيرياليز_سيرياليز_ميكسين": "sqlalchemy_mixins.serialize.SerializeMixin",
    "سقلالتشيمي_ميكسينس_سيرياليز_سيرياليز_ميكسين_إلى_قاموس": "sqlalchemy_mixins.serialize.SerializeMixin.to_dict",
    "سقلالتشيمي_ميكسينس_سيسيون_سيسيون_ميكسين": "sqlalchemy_mixins.session.SessionMixin",
    "سقلالتشيمي_ميكسينس_سيسيون_سيسيون_ميكسين_ضبط_سيسيون": "sqlalchemy_mixins.session.SessionMixin.set_session",
    "سقلالتشيمي_ميكسينس_سيسيون_نو_سيسيون_خطأ": "sqlalchemy_mixins.session.NoSessionError",
    "سقلالتشيمي_ميكسينس_كل_فيتوريس_ميكسين": "sqlalchemy_mixins.AllFeaturesMixin",
    "سقلالتشيمي_ميكسينس_وتيلس_جلب_ريلاتيونس": "sqlalchemy_mixins.utils.get_relations",
    "سقلالتشيمي_ميكسينس_وتيلس_كلاسبروبيرتي": "sqlalchemy_mixins.utils.classproperty",
    "سقلالتشيمي_ميكسينس_وتيلس_مسار_إلى_ريلاتيونس_قائمة": "sqlalchemy_mixins.utils.path_to_relations_list",
    "سقلالتشيمي_ميكسينس_يجيرلود_يجير_حمّل_ميكسين": "sqlalchemy_mixins.eagerload.EagerLoadMixin",
    "سقلالتشيمي_ميكسينس_يجيرلود_يجير_حمّل_ميكسين_ويث": "sqlalchemy_mixins.eagerload.EagerLoadMixin.with_",
    "سقلالتشيمي_ميكسينس_يجيرلود_يجير_حمّل_ميكسين_ويث_جوينيد": "sqlalchemy_mixins.eagerload.EagerLoadMixin.with_joined",
    "سقلالتشيمي_ميكسينس_يجيرلود_يجير_حمّل_ميكسين_ويث_سوبكويري": "sqlalchemy_mixins.eagerload.EagerLoadMixin.with_subquery",
    "سقلالتشيمي_ميكسينس_يجيرلود_يجير_يكسبر": "sqlalchemy_mixins.eagerload.eager_expr",
    "سقلالتشيمي_ميكسينس_ينسبيكتيون_ينسبيكتيون_ميكسين": "sqlalchemy_mixins.inspection.InspectionMixin",
}

SQLALCHEMY_MIXINS_CONSTS = {
    "سقلالتشيمي_ميكسينس_جوينيد": "sqlalchemy_mixins.JOINED",
    "سقلالتشيمي_ميكسينس_سمارتكويري_DESC_بريفيكس": "sqlalchemy_mixins.smartquery.DESC_PREFIX",
    "سقلالتشيمي_ميكسينس_سمارتكويري_ريلاتيون_سبليتير": "sqlalchemy_mixins.smartquery.RELATION_SPLITTER",
    "سقلالتشيمي_ميكسينس_سمارتكويري_وبيراتور_سبليتير": "sqlalchemy_mixins.smartquery.OPERATOR_SPLITTER",
    "سقلالتشيمي_ميكسينس_سوبكويري": "sqlalchemy_mixins.SUBQUERY",
    "سقلالتشيمي_ميكسينس_يجيرلود_جوينيد": "sqlalchemy_mixins.eagerload.JOINED",
    "سقلالتشيمي_ميكسينس_يجيرلود_سوبكويري": "sqlalchemy_mixins.eagerload.SUBQUERY",
}

IMPORT_MODULES = ['sqlalchemy_mixins', 'sqlalchemy_mixins.activerecord', 'sqlalchemy_mixins.eagerload', 'sqlalchemy_mixins.inspection', 'sqlalchemy_mixins.repr', 'sqlalchemy_mixins.serialize', 'sqlalchemy_mixins.session', 'sqlalchemy_mixins.smartquery', 'sqlalchemy_mixins.timestamp', 'sqlalchemy_mixins.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_mixins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_MIXINS_HELP = [
    "# sqlalchemy_mixins - مكتبة sqlalchemy_mixins للغة APL",
]

_SQLALCHEMY_MIXINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_mixins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_MIXINS_CONSTS:
        return SQLALCHEMY_MIXINS_CONSTS[word]
    if word in SQLALCHEMY_MIXINS_FUNCS:
        return SQLALCHEMY_MIXINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_MIXINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_MIXINS_TOKEN.sub(_sqlalchemy_mixins_replace, text)

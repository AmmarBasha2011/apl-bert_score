"""مولّد تلقائياً — مكتبة bert_score لـ APL.

مكتبة bert_score للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bert_score، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BERT_SCORE_FUNCS = {
    "بيرت_سكور_سكورير_BERT_سكورير": "bert_score.scorer.BERTScorer",
    "بيرت_سكور_سكورير_BERT_سكورير_بلوت_يكسامبل": "bert_score.scorer.BERTScorer.plot_example",
    "بيرت_سكور_سكورير_BERT_سكورير_سكور": "bert_score.scorer.BERTScorer.score",
    "بيرت_سكور_سكورير_BERT_سكورير_كومبوت_يدف": "bert_score.scorer.BERTScorer.compute_idf",
    "بيرت_سكور_وتيلس_بادينج": "bert_score.utils.padding",
    "بيرت_سكور_وتيلس_بروسيس": "bert_score.utils.process",
    "بيرت_سكور_وتيلس_بيرت_كوس_سكور_يدف": "bert_score.utils.bert_cos_score_idf",
    "بيرت_سكور_وتيلس_بيرت_ينكود": "bert_score.utils.bert_encode",
    "بيرت_سكور_وتيلس_جريدي_كوس_يدف": "bert_score.utils.greedy_cos_idf",
    "بيرت_سكور_وتيلس_جلب_بيرت_يمبيدينج": "bert_score.utils.get_bert_embedding",
    "بيرت_سكور_وتيلس_جلب_توكينيزير": "bert_score.utils.get_tokenizer",
    "بيرت_سكور_وتيلس_جلب_موديل": "bert_score.utils.get_model",
    "بيرت_سكور_وتيلس_جلب_هاش": "bert_score.utils.get_hash",
    "بيرت_سكور_وتيلس_جلب_يدف_قاموس": "bert_score.utils.get_idf_dict",
    "بيرت_سكور_وتيلس_ذاكرة_مؤقتة_سيبيرت": "bert_score.utils.cache_scibert",
    "بيرت_سكور_وتيلس_سينت_ينكود": "bert_score.utils.sent_encode",
    "بيرت_سكور_وتيلس_كولات_يدف": "bert_score.utils.collate_idf",
}

BERT_SCORE_CONSTS = {
}

IMPORT_MODULES = ['bert_score', 'bert_score.score', 'bert_score.scorer', 'bert_score.utils']
IMPORT_CHECK = r"(?<![\w.])(?:bert_score)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BERT_SCORE_HELP = [
    "# bert_score - مكتبة bert_score للغة APL",
]

_BERT_SCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bert_score_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BERT_SCORE_CONSTS:
        return BERT_SCORE_CONSTS[word]
    if word in BERT_SCORE_FUNCS:
        return BERT_SCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BERT_SCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BERT_SCORE_TOKEN.sub(_bert_score_replace, text)

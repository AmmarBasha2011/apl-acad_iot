"""مولّد تلقائياً — مكتبة acad_iot لـ APL.

مكتبة acad_iot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acad_iot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACAD_IOT_FUNCS = {
    "اكاد_يوت_انومالي_ديتيكتيون_ادابتيف_يسولاتيون_فوريست": "acad_iot.anomaly_detection.AdaptiveIsolationForest",
    "اكاد_يوت_انومالي_ديتيكتيون_ادابتيف_يسولاتيون_فوريست_انومالي_سكور": "acad_iot.anomaly_detection.AdaptiveIsolationForest.anomaly_score",
    "اكاد_يوت_انومالي_ديتيكتيون_ادابتيف_يسولاتيون_فوريست_بريديكت": "acad_iot.anomaly_detection.AdaptiveIsolationForest.predict",
    "اكاد_يوت_انومالي_ديتيكتيون_ادابتيف_يسولاتيون_فوريست_فيت": "acad_iot.anomaly_detection.AdaptiveIsolationForest.fit",
    "اكاد_يوت_بيانات_بريبروسيسينج_بيانات_بريبروسيسور": "acad_iot.data_preprocessing.DataPreprocessor",
    "اكاد_يوت_بيانات_بريبروسيسينج_بيانات_بريبروسيسور_ترانسفورم": "acad_iot.data_preprocessing.DataPreprocessor.transform",
    "اكاد_يوت_بيانات_بريبروسيسينج_بيانات_بريبروسيسور_فيت_ترانسفورم": "acad_iot.data_preprocessing.DataPreprocessor.fit_transform",
    "اكاد_يوت_ديمينسيوناليتي_ريدوكتيون_PCA_غلاف": "acad_iot.dimensionality_reduction.PCAWrapper",
    "اكاد_يوت_ديمينسيوناليتي_ريدوكتيون_PCA_غلاف_ترانسفورم": "acad_iot.dimensionality_reduction.PCAWrapper.transform",
    "اكاد_يوت_ديمينسيوناليتي_ريدوكتيون_PCA_غلاف_فيت_ترانسفورم": "acad_iot.dimensionality_reduction.PCAWrapper.fit_transform",
    "اكاد_يوت_ديمينسيوناليتي_ريدوكتيون_PCA_غلاف_يكسبلينيد_فاريانك_راتيو": "acad_iot.dimensionality_reduction.PCAWrapper.explained_variance_ratio",
    "اكاد_يوت_فيسواليزاتيون_فيسواليزير": "acad_iot.visualization.Visualizer",
    "اكاد_يوت_فيسواليزاتيون_فيسواليزير_بلوت_انوماليس": "acad_iot.visualization.Visualizer.plot_anomalies",
    "اكاد_يوت_فيسواليزاتيون_فيسواليزير_بلوت_كلوستيرس": "acad_iot.visualization.Visualizer.plot_clusters",
    "اكاد_يوت_كلوستيرينج_ادابتيف_K_مينس": "acad_iot.clustering.AdaptiveKMeans",
    "اكاد_يوت_كلوستيرينج_ادابتيف_K_مينس_بريديكت": "acad_iot.clustering.AdaptiveKMeans.predict",
    "اكاد_يوت_كلوستيرينج_ادابتيف_K_مينس_فيت": "acad_iot.clustering.AdaptiveKMeans.fit",
}

ACAD_IOT_CONSTS = {
}

IMPORT_MODULES = ['acad_iot', 'acad_iot.anomaly_detection', 'acad_iot.clustering', 'acad_iot.data_preprocessing', 'acad_iot.dimensionality_reduction', 'acad_iot.visualization']
IMPORT_CHECK = r"(?<![\w.])(?:acad_iot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACAD_IOT_HELP = [
    "# acad_iot - مكتبة acad_iot للغة APL",
]

_ACAD_IOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acad_iot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACAD_IOT_CONSTS:
        return ACAD_IOT_CONSTS[word]
    if word in ACAD_IOT_FUNCS:
        return ACAD_IOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACAD_IOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACAD_IOT_TOKEN.sub(_acad_iot_replace, text)

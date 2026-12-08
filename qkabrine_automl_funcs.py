"""مولّد تلقائياً — مكتبة qkabrine_automl لـ APL.

مكتبة qkabrine_automl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qkabrine_automl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QKABRINE_AUTOML_FUNCS = {
    "قكابرين_اوتومل_انساتز_التيرناتينج_ركس_ري": "qkabrine_automl.ansatz.alternating_rx_ry",
    "قكابرين_اوتومل_انساتز_بيانات_ريوبلودينج": "qkabrine_automl.ansatz.data_reuploading",
    "قكابرين_اوتومل_انساتز_رانك_انساتز": "qkabrine_automl.ansatz.rank_ansatze",
    "قكابرين_اوتومل_انساتز_رينج_من_كنوتس": "qkabrine_automl.ansatz.ring_of_cnots",
    "قكابرين_اوتومل_انساتز_سترونجلي_ينتانجلينج": "qkabrine_automl.ansatz.strongly_entangling",
    "قكابرين_اوتومل_انساتز_سيمبليفيد_تو_ديسيجن": "qkabrine_automl.ansatz.simplified_two_design",
    "قكابرين_اوتومل_انساتز_شالو_ركس": "qkabrine_automl.ansatz.shallow_rx",
    "قكابرين_اوتومل_انساتز_فول_روتاتيون": "qkabrine_automl.ansatz.full_rotation",
    "قكابرين_اوتومل_انساتز_كاسكادينج": "qkabrine_automl.ansatz.cascading",
    "قكابرين_اوتومل_انساتز_كريس_كروس": "qkabrine_automl.ansatz.criss_cross",
    "قكابرين_اوتومل_انساتز_كل_إلى_كل": "qkabrine_automl.ansatz.all_to_all",
    "قكابرين_اوتومل_انساتز_كومبوت_يكسبريسيبيليتي": "qkabrine_automl.ansatz.compute_expressibility",
    "قكابرين_اوتومل_انساتز_كومبوت_ينتانجلينج_كابابيليتي": "qkabrine_automl.ansatz.compute_entangling_capability",
    "قكابرين_اوتومل_انساتز_هادامارد_ينتانجلينج": "qkabrine_automl.ansatz.hadamard_entangling",
    "قكابرين_اوتومل_انساتز_هاردوار_يفيسينت": "qkabrine_automl.ansatz.hardware_efficient",
    "قكابرين_اوتومل_ديناميكس_DQFI_ميتريكس": "qkabrine_automl.dynamics.DQFIMetrics",
    "قكابرين_اوتومل_ديناميكس_بارين_بلاتيو_مونيتور": "qkabrine_automl.dynamics.BarrenPlateauMonitor",
    "قكابرين_اوتومل_ديناميكس_بارين_بلاتيو_مونيتور_جلب_سورجيري_ريكومينداتيون": "qkabrine_automl.dynamics.BarrenPlateauMonitor.get_surgery_recommendation",
    "قكابرين_اوتومل_ديناميكس_بارين_بلاتيو_مونيتور_حدّث": "qkabrine_automl.dynamics.BarrenPlateauMonitor.update",
    "قكابرين_اوتومل_ديناميكس_بارين_بلاتيو_مونيتور_سوماري": "qkabrine_automl.dynamics.BarrenPlateauMonitor.summary",
    "قكابرين_اوتومل_ديناميكس_بارين_بلاتيو_مونيتور_شاولد_تريجير_سورجيري": "qkabrine_automl.dynamics.BarrenPlateauMonitor.should_trigger_surgery",
    "قكابرين_اوتومل_ديناميكس_بيانات_كوانتوم_فيشير_متري": "qkabrine_automl.dynamics.DataQuantumFisherMetric",
    "قكابرين_اوتومل_ديناميكس_بيانات_كوانتوم_فيشير_متري_بريديكت_جينيراليزاتيون": "qkabrine_automl.dynamics.DataQuantumFisherMetric.predict_generalization",
    "قكابرين_اوتومل_ديناميكس_بيانات_كوانتوم_فيشير_متري_كومبوت_دقفيم": "qkabrine_automl.dynamics.DataQuantumFisherMetric.compute_dqfim",
    "قكابرين_اوتومل_ديناميكس_كوانتوم_طبيعي_جرادينت": "qkabrine_automl.dynamics.QuantumNaturalGradient",
    "قكابرين_اوتومل_ديناميكس_كوانتوم_طبيعي_جرادينت_ستيب": "qkabrine_automl.dynamics.QuantumNaturalGradient.step",
    "قكابرين_اوتومل_سيرتش_أساس_سيرتش": "qkabrine_automl.search.BaseSearch",
    "قكابرين_اوتومل_سيرتش_أساس_سيرتش_جينيرات_كانديداتيس": "qkabrine_automl.search.BaseSearch.generate_candidates",
    "قكابرين_اوتومل_سيرتش_أساس_سيرتش_حدّث": "qkabrine_automl.search.BaseSearch.update",
    "قكابرين_اوتومل_سيرتش_أساس_سيرتش_شاولد_إيقاف": "qkabrine_automl.search.BaseSearch.should_stop",
    "قكابرين_اوتومل_سيرتش_بيسيان_سيرتش": "qkabrine_automl.search.BayesianSearch",
    "قكابرين_اوتومل_سيرتش_بيسيان_سيرتش_التالي_كانديدات": "qkabrine_automl.search.BayesianSearch.next_candidate",
    "قكابرين_اوتومل_سيرتش_بيسيان_سيرتش_جينيرات_كانديداتيس": "qkabrine_automl.search.BayesianSearch.generate_candidates",
    "قكابرين_اوتومل_سيرتش_بيسيان_سيرتش_حدّث": "qkabrine_automl.search.BayesianSearch.update",
    "قكابرين_اوتومل_سيرتش_بيسيان_سيرتش_شاولد_إيقاف": "qkabrine_automl.search.BayesianSearch.should_stop",
    "قكابرين_اوتومل_سيرتش_جريد_سيرتش": "qkabrine_automl.search.GridSearch",
    "قكابرين_اوتومل_سيرتش_جريد_سيرتش_جينيرات_كانديداتيس": "qkabrine_automl.search.GridSearch.generate_candidates",
    "قكابرين_اوتومل_سيرتش_سوكسيسيف_هالفينج": "qkabrine_automl.search.SuccessiveHalving",
    "قكابرين_اوتومل_سيرتش_سوكسيسيف_هالفينج_جلب_كورينت_بودجيت": "qkabrine_automl.search.SuccessiveHalving.get_current_budget",
    "قكابرين_اوتومل_سيرتش_سوكسيسيف_هالفينج_جينيرات_كانديداتيس": "qkabrine_automl.search.SuccessiveHalving.generate_candidates",
    "قكابرين_اوتومل_سيرتش_سوكسيسيف_هالفينج_شاولد_إيقاف": "qkabrine_automl.search.SuccessiveHalving.should_stop",
    "قكابرين_اوتومل_سيرتش_سوكسيسيف_هالفينج_هالف": "qkabrine_automl.search.SuccessiveHalving.halve",
    "قكابرين_اوتومل_سيرتش_سيرتش_كانديدات": "qkabrine_automl.search.SearchCandidate",
    "قكابرين_اوتومل_سيرتش_سيرتش_كانديدات_إلى_قاموس": "qkabrine_automl.search.SearchCandidate.to_dict",
    "قكابرين_اوتومل_سيرتش_عشوائي_سيرتش": "qkabrine_automl.search.RandomSearch",
    "قكابرين_اوتومل_سيرتش_عشوائي_سيرتش_جينيرات_كانديداتيس": "qkabrine_automl.search.RandomSearch.generate_candidates",
    "قكابرين_اوتومل_سيرتش_ماك_سيرتش": "qkabrine_automl.search.make_search",
    "قكابرين_اوتومل_سيرتش_يفولوتيوناري_سيرتش": "qkabrine_automl.search.EvolutionarySearch",
    "قكابرين_اوتومل_سيرتش_يفولوتيوناري_سيرتش_جينيرات_كانديداتيس": "qkabrine_automl.search.EvolutionarySearch.generate_candidates",
    "قكابرين_اوتومل_سيرتش_يفولوتيوناري_سيرتش_حدّث": "qkabrine_automl.search.EvolutionarySearch.update",
    "قكابرين_اوتومل_سيرتش_يفولوتيوناري_سيرتش_شاولد_إيقاف": "qkabrine_automl.search.EvolutionarySearch.should_stop",
    "قكابرين_اوتومل_سيرتش_يفولوتيوناري_سيرتش_يفولف": "qkabrine_automl.search.EvolutionarySearch.evolve",
    "قكابرين_اوتومل_كور_ترينينج_فيلور_خطأ": "qkabrine_automl.core.TrainingFailureError",
    "قكابرين_اوتومل_كور_سيرتش_يكسهاوستيد_خطأ": "qkabrine_automl.core.SearchExhaustedError",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML": "qkabrine_automl.core.QkabrineAutoML",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_بريديكت": "qkabrine_automl.core.QkabrineAutoML.predict",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_بريديكت_بروبا": "qkabrine_automl.core.QkabrineAutoML.predict_proba",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_بيست_سيركويت_سوماري": "qkabrine_automl.core.QkabrineAutoML.best_circuit_summary",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_حمّل": "qkabrine_automl.core.QkabrineAutoML.load",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_ساف": "qkabrine_automl.core.QkabrineAutoML.save",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_سكور": "qkabrine_automl.core.QkabrineAutoML.score",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_فيت": "qkabrine_automl.core.QkabrineAutoML.fit",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_ليديربورد": "qkabrine_automl.core.QkabrineAutoML.leaderboard",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_يكسبورت_قاسم": "qkabrine_automl.core.QkabrineAutoML.export_qasm",
    "قكابرين_اوتومل_كور_قكابرين_اوتو_ML_يكسبورت_قاسم_إلى_ملف": "qkabrine_automl.core.QkabrineAutoML.export_qasm_to_file",
    "قكابرين_اوتومل_كور_قكابرين_خطأ": "qkabrine_automl.core.QkabrineError",
    "قكابرين_اوتومل_كور_ينفاليد_سيركويت_خطأ": "qkabrine_automl.core.InvalidCircuitError",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل": "qkabrine_automl.kernels.QuantumKernel",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_ريجريسور": "qkabrine_automl.kernels.QuantumKernelRegressor",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_ريجريسور_بريديكت": "qkabrine_automl.kernels.QuantumKernelRegressor.predict",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_ريجريسور_سكور": "qkabrine_automl.kernels.QuantumKernelRegressor.score",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_ريجريسور_فيت": "qkabrine_automl.kernels.QuantumKernelRegressor.fit",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كلاسيفير": "qkabrine_automl.kernels.QuantumKernelClassifier",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كلاسيفير_بريديكت": "qkabrine_automl.kernels.QuantumKernelClassifier.predict",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كلاسيفير_سكور": "qkabrine_automl.kernels.QuantumKernelClassifier.score",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كلاسيفير_فيت": "qkabrine_automl.kernels.QuantumKernelClassifier.fit",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كومبوت_كيرنيل_ماتريكس": "qkabrine_automl.kernels.QuantumKernel.compute_kernel_matrix",
    "قكابرين_اوتومل_كيرنيلس_كوانتوم_كيرنيل_كيرنيل_تارجيت_اليجنمينت": "qkabrine_automl.kernels.QuantumKernel.kernel_target_alignment",
    "قكابرين_اوتومل_وتيلس_إلى_قاسم": "qkabrine_automl.utils.to_qasm",
    "قكابرين_اوتومل_وتيلس_ابلي_جات": "qkabrine_automl.utils.apply_gate",
    "قكابرين_اوتومل_وتيلس_ابلي_نويس_لير": "qkabrine_automl.utils.apply_noise_layer",
    "قكابرين_اوتومل_وتيلس_برون_سيركويت": "qkabrine_automl.utils.prune_circuit",
    "قكابرين_اوتومل_وتيلس_بيانات_ينكودير": "qkabrine_automl.utils.DataEncoder",
    "قكابرين_اوتومل_وتيلس_بيانات_ينكودير_ينكود": "qkabrine_automl.utils.DataEncoder.encode",
    "قكابرين_اوتومل_وتيلس_جلب_نويسي_ديفيك": "qkabrine_automl.utils.get_noisy_device",
    "قكابرين_اوتومل_وتيلس_ريدوك_فيتوريس": "qkabrine_automl.utils.reduce_features",
    "قكابرين_اوتومل_وتيلس_سيمبليفي_سيركويت": "qkabrine_automl.utils.simplify_circuit",
    "قكابرين_اوتومل_وتيلس_عدد_بارامس": "qkabrine_automl.utils.count_params",
    "قكابرين_اوتومل_وتيلس_ينيت_بارامس": "qkabrine_automl.utils.init_params",
}

QKABRINE_AUTOML_CONSTS = {
}

IMPORT_MODULES = ['qkabrine_automl', 'qkabrine_automl.ansatz', 'qkabrine_automl.core', 'qkabrine_automl.dynamics', 'qkabrine_automl.kernels', 'qkabrine_automl.search', 'qkabrine_automl.utils']
IMPORT_CHECK = r"(?<![\w.])(?:qkabrine_automl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QKABRINE_AUTOML_HELP = [
    "# qkabrine_automl - مكتبة qkabrine_automl للغة APL",
]

_QKABRINE_AUTOML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qkabrine_automl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QKABRINE_AUTOML_CONSTS:
        return QKABRINE_AUTOML_CONSTS[word]
    if word in QKABRINE_AUTOML_FUNCS:
        return QKABRINE_AUTOML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QKABRINE_AUTOML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QKABRINE_AUTOML_TOKEN.sub(_qkabrine_automl_replace, text)

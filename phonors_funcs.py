"""مولّد تلقائياً — مكتبة phonors لـ APL.

مكتبة phonors للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phonors، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHONORS_FUNCS = {
    "فونورس_فونورس_أضف_إلى_نورمال_يكواتيون_رهس": "phonors.phonors.add_to_normal_equation_rhs",
    "فونورس_فونورس_ابلي_وقت_ريفيرسال_إلى_سبين_كومبونينتس": "phonors.phonors.apply_time_reversal_to_spin_components",
    "فونورس_فونورس_ابلي_ينفيرس_نورمال_ماتريكس": "phonors.phonors.apply_inverse_normal_matrix",
    "فونورس_فونورس_ب_كوليسيون": "phonors.phonors.pp_collision",
    "فونورس_فونورس_ب_كوليسيون_ويث_سيجما": "phonors.phonors.pp_collision_with_sigma",
    "فونورس_فونورس_بدّل_كومباكت_فك": "phonors.phonors.transpose_compact_fc",
    "فونورس_فونورس_بدّل_كومباكت_فك_3": "phonors.phonors.transpose_compact_fc3",
    "فونورس_فونورس_بدّل_كومباكت_فك_4": "phonors.phonors.transpose_compact_fc4",
    "فونورس_فونورس_بز_تريبليتس_عند_ق": "phonors.phonors.bz_triplets_at_q",
    "فونورس_فونورس_بز_جريد_ادريسيس": "phonors.phonors.bz_grid_addresses",
    "فونورس_فونورس_بيرم_ترانس_سيميتريز_فك": "phonors.phonors.perm_trans_symmetrize_fc",
    "فونورس_فونورس_بيرم_ترانس_سيميتريز_كومباكت_فك": "phonors.phonors.perm_trans_symmetrize_compact_fc",
    "فونورس_فونورس_بيرموتاتيون_سيميتري_فك_3": "phonors.phonors.permutation_symmetry_fc3",
    "فونورس_فونورس_بيرموتاتيون_سيميتري_فك_4": "phonors.phonors.permutation_symmetry_fc4",
    "فونورس_فونورس_بيرموتاتيون_سيميتري_كومباكت_فك_3": "phonors.phonors.permutation_symmetry_compact_fc3",
    "فونورس_فونورس_بيرموتاتيون_سيميتري_كومباكت_فك_4": "phonors.phonors.permutation_symmetry_compact_fc4",
    "فونورس_فونورس_بين_مرتب_سوبيرسيل_فاورير_كويفيسينتس": "phonors.phonors.bin_sorted_supercell_fourier_coefficients",
    "فونورس_فونورس_ترانسفورم_دينمات_إلى_فك": "phonors.phonors.transform_dynmat_to_fc",
    "فونورس_فونورس_ترانسفورم_روتاتيونس": "phonors.phonors.transform_rotations",
    "فونورس_فونورس_تريبليتس_ينتيجراتيون_ويغتس": "phonors.phonors.triplets_integration_weights",
    "فونورس_فونورس_تريبليتس_ينتيجراتيون_ويغتس_ويث_سيجما": "phonors.phonors.triplets_integration_weights_with_sigma",
    "فونورس_فونورس_تشارج_مجموع": "phonors.phonors.charge_sum",
    "فونورس_فونورس_تيتراهيدرا_ريلاتيف_جريد_ادريس": "phonors.phonors.tetrahedra_relative_grid_address",
    "فونورس_فونورس_ثم_يسوتوب_سترينجث": "phonors.phonors.thm_isotope_strength",
    "فونورس_فونورس_ج_بوينتس_كلوسيد_وندير_روتاتيون": "phonors.phonors.g_points_closed_under_rotation",
    "فونورس_فونورس_جر_جريد_ادريسيس": "phonors.phonors.gr_grid_addresses",
    "فونورس_فونورس_جريد_ينديسيس_فروم_ادريسيس": "phonors.phonors.grid_indices_from_addresses",
    "فونورس_فونورس_جسف_ضبط_سماليست_فيكتورس_دينس": "phonors.phonors.gsv_set_smallest_vectors_dense",
    "فونورس_فونورس_جسف_ضبط_سماليست_فيكتورس_سبارس": "phonors.phonors.gsv_set_smallest_vectors_sparse",
    "فونورس_فونورس_دوّر_بز_جريد_فهرس": "phonors.phonors.rotate_bz_grid_index",
    "فونورس_فونورس_دوّر_سبين_كومبونينتس": "phonors.phonors.rotate_spin_components",
    "فونورس_فونورس_دوّر_فرق_فك_2_س": "phonors.phonors.rotate_delta_fc2s",
    "فونورس_فونورس_دوّر_فرق_فك_3_س": "phonors.phonors.rotate_delta_fc3s",
    "فونورس_فونورس_ديتيليد_يماج_سيلف_ينيرجي_ويث_ج": "phonors.phonors.detailed_imag_self_energy_with_g",
    "فونورس_فونورس_ديريفاتيف_دينمات_عند_ق": "phonors.phonors.derivative_dynmat_at_q",
    "فونورس_فونورس_ديريفاتيف_دينماتس_عند_قبوينتس": "phonors.phonors.derivative_dynmats_at_qpoints",
    "فونورس_فونورس_ديريفاتيف_دينماتس_عند_قبوينتس_جونز": "phonors.phonors.derivative_dynmats_at_qpoints_gonze",
    "فونورس_فونورس_ديريفاتيف_ريسيب_ديبول_ديبول": "phonors.phonors.derivative_recip_dipole_dipole",
    "فونورس_فونورس_ديستريبوت_فك_2": "phonors.phonors.distribute_fc2",
    "فونورس_فونورس_ديستريبوت_فك_3": "phonors.phonors.distribute_fc3",
    "فونورس_فونورس_ديستريبوت_فك_4": "phonors.phonors.distribute_fc4",
    "فونورس_فونورس_ديناميكال_ماتريسيس_عند_جريدبوينتس": "phonors.phonors.dynamical_matrices_at_gridpoints",
    "فونورس_فونورس_ديناميكال_ماتريسيس_عند_جريدبوينتس_جونز": "phonors.phonors.dynamical_matrices_at_gridpoints_gonze",
    "فونورس_فونورس_ديناميكال_ماتريسيس_عند_قبوينتس": "phonors.phonors.dynamical_matrices_at_qpoints",
    "فونورس_فونورس_ديناميكال_ماتريسيس_عند_قبوينتس_جونز": "phonors.phonors.dynamical_matrices_at_qpoints_gonze",
    "فونورس_فونورس_ديناميكال_ماتريكس_عند_ق": "phonors.phonors.dynamical_matrix_at_q",
    "فونورس_فونورس_رتّب_ج_بوينتس_حسب_بين": "phonors.phonors.sort_g_points_by_bin",
    "فونورس_فونورس_ريدوسيبل_كوليسيون_ماتريكس": "phonors.phonors.reducible_collision_matrix",
    "فونورس_فونورس_ريسيب_ديبول_ديبول": "phonors.phonors.recip_dipole_dipole",
    "فونورس_فونورس_ريسيب_ديبول_ديبول_ق_0": "phonors.phonors.recip_dipole_dipole_q0",
    "فونورس_فونورس_ريسيبروكال_إلى_نورمال_سكواريد": "phonors.phonors.reciprocal_to_normal_squared",
    "فونورس_فونورس_ريسيبروكال_إلى_نورمال_فك_4": "phonors.phonors.reciprocal_to_normal_fc4",
    "فونورس_فونورس_ريسيبروكال_روتاتيونس": "phonors.phonors.reciprocal_rotations",
    "فونورس_فونورس_ريل_إلى_ريسيبروكال": "phonors.phonors.real_to_reciprocal",
    "فونورس_فونورس_ريل_إلى_ريسيبروكال_فك_4": "phonors.phonors.real_to_reciprocal_fc4",
    "فونورس_فونورس_ريل_سيلف_ينيرجي_عند_باندس": "phonors.phonors.real_self_energy_at_bands",
    "فونورس_فونورس_ريل_سيلف_ينيرجي_عند_فريكوينسي_بوينت": "phonors.phonors.real_self_energy_at_frequency_point",
    "فونورس_فونورس_ريليس_كوليسيون_سكراتش": "phonors.phonors.release_collision_scratch",
    "فونورس_فونورس_ريون_أقصى_ثريدس": "phonors.phonors.rayon_max_threads",
    "فونورس_فونورس_سنف_3_كس_3": "phonors.phonors.snf3x3",
    "فونورس_فونورس_سيميتريز_كوليسيون_ماتريكس": "phonors.phonors.symmetrize_collision_matrix",
    "فونورس_فونورس_كوليسيون_عند_جريد_بوينت": "phonors.phonors.collision_at_grid_point",
    "فونورس_فونورس_كوليسيون_عند_جريد_بوينتس_باتشيد": "phonors.phonors.collision_at_grid_points_batched",
    "فونورس_فونورس_كوليسيون_ماتريكس": "phonors.phonors.collision_matrix",
    "فونورس_فونورس_كومبوت_بيرموتاتيون": "phonors.phonors.compute_permutation",
    "فونورس_فونورس_مولتيبلي_حسب_فاس": "phonors.phonors.multiply_by_phase",
    "فونورس_فونورس_نيغبورينج_جريد_بوينتس": "phonors.phonors.neighboring_grid_points",
    "فونورس_فونورس_يجفالش_باتش": "phonors.phonors.eigvalsh_batch",
    "فونورس_فونورس_يجفالش_قيم_باتش": "phonors.phonors.eigvalsh_values_batch",
    "فونورس_فونورس_ير_تريبليتس_عند_ق": "phonors.phonors.ir_triplets_at_q",
    "فونورس_فونورس_ير_جريد_طبّق": "phonors.phonors.ir_grid_map",
    "فونورس_فونورس_يسوتوب_سترينجث": "phonors.phonors.isotope_strength",
    "فونورس_فونورس_يكسباند_كوليسيون_ماتريكس": "phonors.phonors.expand_collision_matrix",
    "فونورس_فونورس_يماج_سيلف_ينيرجي_ويث_ج": "phonors.phonors.imag_self_energy_with_g",
    "فونورس_فونورس_ينتيجراتيون_ويغتس_عند_جريد_بوينتس": "phonors.phonors.integration_weights_at_grid_points",
    "فونورس_فونورس_ينتيراكتيون": "phonors.phonors.interaction",
}

PHONORS_CONSTS = {
}

IMPORT_MODULES = ['phonors', 'phonors.phonors']
IMPORT_CHECK = r"(?<![\w.])(?:phonors)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHONORS_HELP = [
    "# phonors - مكتبة phonors للغة APL",
]

_PHONORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phonors_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHONORS_CONSTS:
        return PHONORS_CONSTS[word]
    if word in PHONORS_FUNCS:
        return PHONORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHONORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHONORS_TOKEN.sub(_phonors_replace, text)

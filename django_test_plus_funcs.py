"""مولّد تلقائياً — مكتبة django_test_plus لـ APL.

مكتبة test_plus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية test_plus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_TEST_PLUS_FUNCS = {
    "تيست_زائد_بلوجين_تيست_كاس": "test_plus.plugin.TestCase",
    "تيست_زائد_رونير_نو_تسجيل_رونير": "test_plus.runner.NoLoggingRunner",
    "تيست_زائد_رونير_نو_تسجيل_رونير_شغّل_تيستس": "test_plus.runner.NoLoggingRunner.run_tests",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين": "test_plus.status_codes.StatusCodeAssertionMixin",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_100_كونتينوي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_100_continue",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_101_سويتشينج_بروتوكولس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_101_switching_protocols",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_102_بروسيسينج": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_102_processing",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_103_يرلي_هينتس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_103_early_hints",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_200_وك": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_200_ok",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_201_كريتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_201_created",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_202_اكسيبتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_202_accepted",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_203_نون_اوثوريتاتيف_ينفورماتيون": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_203_non_authoritative_information",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_204_نو_كونتينت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_204_no_content",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_205_ريسيت_كونتينت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_205_reset_content",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_206_بارتيال_كونتينت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_206_partial_content",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_207_مولتي_ستاتوس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_207_multi_status",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_208_الريدي_ريبورتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_208_already_reported",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_226_يم_وسيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_226_im_used",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_300_مولتيبل_تشويسيس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_300_multiple_choices",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_301_موفيد_بيرمانينتلي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_301_moved_permanently",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_302_فاوند": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_302_found",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_303_سي_وثير": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_303_see_other",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_304_نوت_موديفيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_304_not_modified",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_305_وس_بروكسي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_305_use_proxy",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_306_ريسيرفيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_306_reserved",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_307_تيمبوراري_ريديريكت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_307_temporary_redirect",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_308_بيرمانينت_ريديريكت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_308_permanent_redirect",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_400_باد_ريكويست": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_400_bad_request",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_401_وناوثوريزيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_401_unauthorized",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_402_بيمينت_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_402_payment_required",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_403_فوربيدين": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_403_forbidden",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_404_نوت_فاوند": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_404_not_found",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_405_ميثود_نوت_الويد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_405_method_not_allowed",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_406_نوت_اكسيبتابل": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_406_not_acceptable",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_407_بروكسي_اوثينتيكاتيون_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_407_proxy_authentication_required",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_408_ريكويست_مهلة": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_408_request_timeout",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_409_كونفليكت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_409_conflict",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_410_جون": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_410_gone",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_411_طول_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_411_length_required",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_412_بريكونديتيون_فيليد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_412_precondition_failed",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_413_ريكويست_ينتيتي_تو_لارج": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_413_request_entity_too_large",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_414_ريكويست_وري_تو_لونج": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_414_request_uri_too_long",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_415_ونسوبورتيد_ميديا_نوع": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_415_unsupported_media_type",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_416_ريكويستيد_مدى_نوت_ساتيسفيابل": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_416_requested_range_not_satisfiable",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_417_يكسبيكتاتيون_فيليد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_417_expectation_failed",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_418_يم_ا_تيبوت": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_418_im_a_teapot",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_421_ميسديريكتيد_ريكويست": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_421_misdirected_request",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_422_ونبروسيسابل_ينتيتي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_422_unprocessable_entity",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_423_لوكيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_423_locked",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_424_فيليد_ديبيندينسي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_424_failed_dependency",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_425_تو_يرلي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_425_too_early",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_426_وبجراد_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_426_upgrade_required",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_428_بريكونديتيون_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_428_precondition_required",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_429_تو_كثير_ريكويستس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_429_too_many_requests",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_431_ريكويست_هيدير_فيلدس_تو_لارج": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_431_request_header_fields_too_large",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_451_ونافيلابل_فور_ليجال_ريسونس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_451_unavailable_for_legal_reasons",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_500_ينتيرنال_سيرفير_خطأ": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_500_internal_server_error",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_501_نوت_يمبليمينتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_501_not_implemented",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_502_باد_جاتيوي": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_502_bad_gateway",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_503_سيرفيك_ونافيلابل": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_503_service_unavailable",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_504_جاتيوي_مهلة": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_504_gateway_timeout",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_505_هتب_فيرسيون_نوت_سوبورتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_505_http_version_not_supported",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_506_فاريانت_السو_نيجوتياتيس": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_506_variant_also_negotiates",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_507_ينسوفيسينت_ستوراج": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_507_insufficient_storage",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_508_لوب_ديتيكتيد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_508_loop_detected",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_509_باندويدث_حد_يكسيديد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_509_bandwidth_limit_exceeded",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_510_نوت_يكستينديد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_510_not_extended",
    "تيست_زائد_ستاتوس_كوديس_ستاتوس_كود_اسيرتيون_ميكسين_اسيرت_هتب_511_نيتورك_اوثينتيكاتيون_ريكويريد": "test_plus.status_codes.StatusCodeAssertionMixin.assert_http_511_network_authentication_required",
    "تيست_زائد_كومبات_جلب_ابي_كلينت": "test_plus.compat.get_api_client",
}

DJANGO_TEST_PLUS_CONSTS = {
    "تيست_زائد_كومبات_DRF": "test_plus.compat.DRF",
}

IMPORT_MODULES = ['test_plus', 'test_plus.compat', 'test_plus.plugin', 'test_plus.runner', 'test_plus.status_codes']
IMPORT_CHECK = r"(?<![\w.])(?:test_plus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_TEST_PLUS_HELP = [
    "# django_test_plus - مكتبة test_plus للغة APL",
]

_DJANGO_TEST_PLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_test_plus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_TEST_PLUS_CONSTS:
        return DJANGO_TEST_PLUS_CONSTS[word]
    if word in DJANGO_TEST_PLUS_FUNCS:
        return DJANGO_TEST_PLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_TEST_PLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_TEST_PLUS_TOKEN.sub(_django_test_plus_replace, text)

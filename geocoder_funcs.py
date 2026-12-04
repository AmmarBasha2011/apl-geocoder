"""مولّد تلقائياً — مكتبة geocoder لـ APL.

مكتبة geocoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geocoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOCODER_FUNCS = {
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري": "geocoder.base.MultipleResultsQuery",
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري_أدرج": "geocoder.base.MultipleResultsQuery.insert",
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري_أضف": "geocoder.base.MultipleResultsQuery.add",
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري_ديبوج": "geocoder.base.MultipleResultsQuery.debug",
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري_ضبط_افتراضي_نتيجة": "geocoder.base.MultipleResultsQuery.set_default_result",
    "جيوكودير_أساس_مولتيبل_ريسولتس_كويري_معدل_ليميتيد_جلب": "geocoder.base.MultipleResultsQuery.rate_limited_get",
    "جيوكودير_أساس_واحد_نتيجة": "geocoder.base.OneResult",
    "جيوكودير_أساس_واحد_نتيجة_ديبوج": "geocoder.base.OneResult.debug",
    "جيوكودير_ابي_اركجيس": "geocoder.api.arcgis",
    "جيوكودير_ابي_اعكس": "geocoder.api.reverse",
    "جيوكودير_ابي_بلاسيس": "geocoder.api.places",
    "جيوكودير_ابي_بوستال": "geocoder.api.postal",
    "جيوكودير_ابي_بيدو": "geocoder.api.baidu",
    "جيوكودير_ابي_بينج": "geocoder.api.bing",
    "جيوكودير_ابي_تامو": "geocoder.api.tamu",
    "جيوكودير_ابي_تجوس": "geocoder.api.tgos",
    "جيوكودير_ابي_تومتوم": "geocoder.api.tomtom",
    "جيوكودير_ابي_تيميزون": "geocoder.api.timezone",
    "جيوكودير_ابي_جاود": "geocoder.api.gaode",
    "جيوكودير_ابي_جلب": "geocoder.api.get",
    "جيوكودير_ابي_جوجل": "geocoder.api.google",
    "جيوكودير_ابي_جيسجرافي": "geocoder.api.gisgraphy",
    "جيوكودير_ابي_جيوكوديفارم": "geocoder.api.geocodefarm",
    "جيوكودير_ابي_جيوليتيكا": "geocoder.api.geolytica",
    "جيوكودير_ابي_جيوناميس": "geocoder.api.geonames",
    "جيوكودير_ابي_ديستانك": "geocoder.api.distance",
    "جيوكودير_ابي_فريجيويب": "geocoder.api.freegeoip",
    "جيوكودير_ابي_كانادابوست": "geocoder.api.canadapost",
    "جيوكودير_ابي_كوموت": "geocoder.api.komoot",
    "جيوكودير_ابي_لوكاتيون": "geocoder.api.location",
    "جيوكودير_ابي_لوكاتيونيق": "geocoder.api.locationiq",
    "جيوكودير_ابي_مابزين": "geocoder.api.mapzen",
    "جيوكودير_ابي_مابكويست": "geocoder.api.mapquest",
    "جيوكودير_ابي_مابوكس": "geocoder.api.mapbox",
    "جيوكودير_ابي_ماكسميند": "geocoder.api.maxmind",
    "جيوكودير_ابي_نوكيا": "geocoder.api.nokia",
    "جيوكودير_ابي_هير": "geocoder.api.here",
    "جيوكودير_ابي_و_3_و": "geocoder.api.w3w",
    "جيوكودير_ابي_وبينكاج": "geocoder.api.opencage",
    "جيوكودير_ابي_وتاوا": "geocoder.api.ottawa",
    "جيوكودير_ابي_وسم": "geocoder.api.osm",
    "جيوكودير_ابي_وسينسوس": "geocoder.api.uscensus",
    "جيوكودير_ابي_يانديكس": "geocoder.api.yandex",
    "جيوكودير_ابي_ياهو": "geocoder.api.yahoo",
    "جيوكودير_ابي_يب": "geocoder.api.ip",
    "جيوكودير_ابي_يبينفو": "geocoder.api.ipinfo",
    "جيوكودير_ابي_يليفاتيون": "geocoder.api.elevation",
    "جيوكودير_اركجيس_اعكس_اركجيس_اعكس": "geocoder.arcgis_reverse.ArcgisReverse",
    "جيوكودير_اركجيس_اعكس_اركجيس_اعكس_نتيجة": "geocoder.arcgis_reverse.ArcgisReverseResult",
    "جيوكودير_بيدو_اعكس_بيدو_اعكس": "geocoder.baidu_reverse.BaiduReverse",
    "جيوكودير_بيدو_اعكس_بيدو_اعكس_نتيجة": "geocoder.baidu_reverse.BaiduReverseResult",
    "جيوكودير_بينج_اعكس_بينج_اعكس": "geocoder.bing_reverse.BingReverse",
    "جيوكودير_بينج_اعكس_بينج_اعكس_نتيجة": "geocoder.bing_reverse.BingReverseResult",
    "جيوكودير_بينج_باتش_اعكس_بينج_باتش_اعكس": "geocoder.bing_batch_reverse.BingBatchReverse",
    "جيوكودير_بينج_باتش_اعكس_بينج_باتش_اعكس_جينيرات_باتش": "geocoder.bing_batch_reverse.BingBatchReverse.generate_batch",
    "جيوكودير_بينج_باتش_اعكس_بينج_باتش_اعكس_نتيجة": "geocoder.bing_batch_reverse.BingBatchReverseResult",
    "جيوكودير_بينج_باتش_اعكس_بينج_باتش_اعكس_نتيجة_ديبوج": "geocoder.bing_batch_reverse.BingBatchReverseResult.debug",
    "جيوكودير_بينج_باتش_بينج_باتش": "geocoder.bing_batch.BingBatch",
    "جيوكودير_بينج_باتش_بينج_باتش_جلب_جوب_نتيجة": "geocoder.bing_batch.BingBatch.get_job_result",
    "جيوكودير_بينج_باتش_بينج_باتش_نتيجة": "geocoder.bing_batch.BingBatchResult",
    "جيوكودير_بينج_باتش_بينج_باتش_نتيجة_ديبوج": "geocoder.bing_batch.BingBatchResult.debug",
    "جيوكودير_بينج_باتش_بينج_باتش_هل_جوب_دون": "geocoder.bing_batch.BingBatch.is_job_done",
    "جيوكودير_بينج_باتش_بينج_باتش_يكستراكت_ريساورك_يد": "geocoder.bing_batch.BingBatch.extract_resource_id",
    "جيوكودير_بينج_باتش_فوروارد_بينج_باتش_فوروارد": "geocoder.bing_batch_forward.BingBatchForward",
    "جيوكودير_بينج_باتش_فوروارد_بينج_باتش_فوروارد_جينيرات_باتش": "geocoder.bing_batch_forward.BingBatchForward.generate_batch",
    "جيوكودير_بينج_باتش_فوروارد_بينج_باتش_فوروارد_نتيجة": "geocoder.bing_batch_forward.BingBatchForwardResult",
    "جيوكودير_بينج_باتش_فوروارد_بينج_باتش_فوروارد_نتيجة_ديبوج": "geocoder.bing_batch_forward.BingBatchForwardResult.debug",
    "جيوكودير_جاود_اعكس_جاود_اعكس": "geocoder.gaode_reverse.GaodeReverse",
    "جيوكودير_جاود_اعكس_جاود_اعكس_نتيجة": "geocoder.gaode_reverse.GaodeReverseResult",
    "جيوكودير_جوجل_اعكس_جوجل_اعكس": "geocoder.google_reverse.GoogleReverse",
    "جيوكودير_جوجل_اعكس_جوجل_اعكس_نتيجة": "geocoder.google_reverse.GoogleReverseResult",
    "جيوكودير_جوجل_بلاسيس_بلاسيس_كويري": "geocoder.google_places.PlacesQuery",
    "جيوكودير_جوجل_بلاسيس_بلاسيس_نتيجة": "geocoder.google_places.PlacesResult",
    "جيوكودير_جوجل_تيميزون_تيميزون_كويري": "geocoder.google_timezone.TimezoneQuery",
    "جيوكودير_جوجل_تيميزون_تيميزون_نتيجة": "geocoder.google_timezone.TimezoneResult",
    "جيوكودير_جوجل_يليفاتيون_يليفاتيون_كويري": "geocoder.google_elevation.ElevationQuery",
    "جيوكودير_جوجل_يليفاتيون_يليفاتيون_نتيجة": "geocoder.google_elevation.ElevationResult",
    "جيوكودير_جيسجرافي_اعكس_جيسجرافي_اعكس": "geocoder.gisgraphy_reverse.GisgraphyReverse",
    "جيوكودير_جيسجرافي_اعكس_جيسجرافي_اعكس_نتيجة": "geocoder.gisgraphy_reverse.GisgraphyReverseResult",
    "جيوكودير_جيوكوديفارم_اعكس_جيوكود_فارم_اعكس": "geocoder.geocodefarm_reverse.GeocodeFarmReverse",
    "جيوكودير_جيوناميس_تشيلدرين_جيوناميس_تشيلدرين": "geocoder.geonames_children.GeonamesChildren",
    "جيوكودير_جيوناميس_ديتيلس_جيوناميس_ديتيلس": "geocoder.geonames_details.GeonamesDetails",
    "جيوكودير_جيوناميس_ديتيلس_جيوناميس_فول_نتيجة": "geocoder.geonames_details.GeonamesFullResult",
    "جيوكودير_جيوناميس_هيرارتشي_جيوناميس_هيرارتشي": "geocoder.geonames_hierarchy.GeonamesHierarchy",
    "جيوكودير_كوموت_اعكس_كوموت_اعكس": "geocoder.komoot_reverse.KomootReverse",
    "جيوكودير_كوموت_اعكس_كوموت_اعكس_نتيجة": "geocoder.komoot_reverse.KomootReverseResult",
    "جيوكودير_لوكاتيونيق_اعكس_لوكاتيون_IQ_اعكس": "geocoder.locationiq_reverse.LocationIQReverse",
    "جيوكودير_مابزين_اعكس_مابزين_اعكس": "geocoder.mapzen_reverse.MapzenReverse",
    "جيوكودير_مابزين_اعكس_مابزين_اعكس_نتيجة": "geocoder.mapzen_reverse.MapzenReverseResult",
    "جيوكودير_مابكويست_اعكس_طبّق_كويست_اعكس_نتيجة": "geocoder.mapquest_reverse.MapQuestReverseResult",
    "جيوكودير_مابكويست_اعكس_مابكويست_اعكس": "geocoder.mapquest_reverse.MapquestReverse",
    "جيوكودير_مابكويست_باتش_طبّق_كويست_باتش_نتيجة": "geocoder.mapquest_batch.MapQuestBatchResult",
    "جيوكودير_مابكويست_باتش_مابكويست_باتش": "geocoder.mapquest_batch.MapquestBatch",
    "جيوكودير_مابوكس_اعكس_مابوكس_اعكس": "geocoder.mapbox_reverse.MapboxReverse",
    "جيوكودير_مابوكس_اعكس_مابوكس_اعكس_نتيجة": "geocoder.mapbox_reverse.MapboxReverseResult",
    "جيوكودير_مفاتيح_كانادابوست_مفتاح_كسول_سينجليتون": "geocoder.keys.CanadapostKeyLazySingleton",
    "جيوكودير_مفاتيح_كانادابوست_مفتاح_كسول_سينجليتون_ريتريف_مفتاح": "geocoder.keys.CanadapostKeyLazySingleton.retrieve_key",
    "جيوكودير_هير_اعكس_هير_اعكس": "geocoder.here_reverse.HereReverse",
    "جيوكودير_هير_اعكس_هير_اعكس_نتيجة": "geocoder.here_reverse.HereReverseResult",
    "جيوكودير_و_3_و_اعكس_W_3_W_اعكس": "geocoder.w3w_reverse.W3WReverse",
    "جيوكودير_و_3_و_اعكس_W_3_W_اعكس_نتيجة": "geocoder.w3w_reverse.W3WReverseResult",
    "جيوكودير_وبينكاج_اعكس_افتح_كاج_اعكس": "geocoder.opencage_reverse.OpenCageReverse",
    "جيوكودير_وبينكاج_اعكس_افتح_كاج_اعكس_نتيجة": "geocoder.opencage_reverse.OpenCageReverseResult",
    "جيوكودير_وتاوا_بارسيل_وتاوا_بارسيل_كويري": "geocoder.ottawa_parcel.OttawaParcelQuery",
    "جيوكودير_وتاوا_بارسيل_وتاوا_بارسيل_نتيجة": "geocoder.ottawa_parcel.OttawaParcelResult",
    "جيوكودير_وتاوا_بارسيل_وتاوا_بارسيل_يد_كويري": "geocoder.ottawa_parcel.OttawaParcelIdQuery",
    "جيوكودير_وتاوا_بارسيل_وتاوا_بارسيل_يد_نتيجة": "geocoder.ottawa_parcel.OttawaParcelIdResult",
    "جيوكودير_وسم_اعكس_وسم_اعكس": "geocoder.osm_reverse.OsmReverse",
    "جيوكودير_وسينسوس_اعكس_US_سينسوس_اعكس": "geocoder.uscensus_reverse.USCensusReverse",
    "جيوكودير_وسينسوس_اعكس_US_سينسوس_اعكس_نتيجة": "geocoder.uscensus_reverse.USCensusReverseResult",
    "جيوكودير_وسينسوس_باتش_US_سينسوس_باتش": "geocoder.uscensus_batch.USCensusBatch",
    "جيوكودير_وسينسوس_باتش_US_سينسوس_باتش_جينيرات_باتش": "geocoder.uscensus_batch.USCensusBatch.generate_batch",
    "جيوكودير_وسينسوس_باتش_US_سينسوس_باتش_نتيجة": "geocoder.uscensus_batch.USCensusBatchResult",
    "جيوكودير_يانديكس_اعكس_يانديكس_اعكس": "geocoder.yandex_reverse.YandexReverse",
    "جيوكودير_يانديكس_اعكس_يانديكس_اعكس_نتيجة": "geocoder.yandex_reverse.YandexReverseResult",
}

GEOCODER_CONSTS = {
    "جيوكودير_بينج_باتش_PY2": "geocoder.bing_batch.PY2",
    "جيوكودير_بينج_باتش_اعكس_PY2": "geocoder.bing_batch_reverse.PY2",
    "جيوكودير_بينج_باتش_فوروارد_PY2": "geocoder.bing_batch_forward.PY2",
    "جيوكودير_وسينسوس_باتش_PY2": "geocoder.uscensus_batch.PY2",
}

IMPORT_MODULES = ['geocoder', 'geocoder.api', 'geocoder.arcgis', 'geocoder.arcgis_reverse', 'geocoder.baidu', 'geocoder.baidu_reverse', 'geocoder.base', 'geocoder.bing', 'geocoder.bing_batch', 'geocoder.bing_batch_forward', 'geocoder.bing_batch_reverse', 'geocoder.bing_reverse', 'geocoder.canadapost', 'geocoder.distance', 'geocoder.freegeoip', 'geocoder.gaode', 'geocoder.gaode_reverse', 'geocoder.geocodefarm', 'geocoder.geocodefarm_reverse', 'geocoder.geolytica', 'geocoder.geonames', 'geocoder.geonames_children', 'geocoder.geonames_details', 'geocoder.geonames_hierarchy', 'geocoder.gisgraphy', 'geocoder.gisgraphy_reverse', 'geocoder.google', 'geocoder.google_elevation', 'geocoder.google_places', 'geocoder.google_reverse', 'geocoder.google_timezone', 'geocoder.here', 'geocoder.here_reverse', 'geocoder.ipinfo', 'geocoder.keys', 'geocoder.komoot', 'geocoder.komoot_reverse', 'geocoder.location', 'geocoder.locationiq', 'geocoder.locationiq_reverse', 'geocoder.mapbox', 'geocoder.mapbox_reverse', 'geocoder.mapquest', 'geocoder.mapquest_batch', 'geocoder.mapquest_reverse', 'geocoder.mapzen', 'geocoder.mapzen_reverse', 'geocoder.maxmind', 'geocoder.opencage', 'geocoder.opencage_reverse', 'geocoder.osm', 'geocoder.osm_reverse', 'geocoder.ottawa', 'geocoder.ottawa_parcel', 'geocoder.tamu', 'geocoder.tgos', 'geocoder.tomtom', 'geocoder.uscensus', 'geocoder.uscensus_batch', 'geocoder.uscensus_reverse', 'geocoder.w3w', 'geocoder.w3w_reverse', 'geocoder.yahoo', 'geocoder.yandex', 'geocoder.yandex_reverse']
IMPORT_CHECK = r"(?<![\w.])(?:geocoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOCODER_HELP = [
    "# geocoder - مكتبة geocoder للغة APL",
]

_GEOCODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geocoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOCODER_CONSTS:
        return GEOCODER_CONSTS[word]
    if word in GEOCODER_FUNCS:
        return GEOCODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOCODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOCODER_TOKEN.sub(_geocoder_replace, text)

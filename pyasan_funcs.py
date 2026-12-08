"""مولّد تلقائياً — مكتبة pyasan لـ APL.

مكتبة pyasan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyasan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYASAN_FUNCS = {
    "بياسان_إعداد_إعداد": "pyasan.config.Config",
    "بياسان_ابود_APOD_كلينت": "pyasan.apod.APODClient",
    "بياسان_ابود_APOD_كلينت_جلب_ابود": "pyasan.apod.APODClient.get_apod",
    "بياسان_ابود_APOD_كلينت_جلب_ابود_مدى": "pyasan.apod.APODClient.get_apod_range",
    "بياسان_ابود_APOD_كلينت_جلب_ريسينت_ابودس": "pyasan.apod.APODClient.get_recent_apods",
    "بياسان_ابود_APOD_كلينت_جلب_عشوائي_ابود": "pyasan.apod.APODClient.get_random_apod",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت": "pyasan.techtransfer.TechTransferClient",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_جلب_كاتيجوريس": "pyasan.techtransfer.TechTransferClient.get_categories",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_باتينتس": "pyasan.techtransfer.TechTransferClient.search_patents",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_سبينوفس": "pyasan.techtransfer.TechTransferClient.search_spinoffs",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_سوفتوار": "pyasan.techtransfer.TechTransferClient.search_software",
    "بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_كل": "pyasan.techtransfer.TechTransferClient.search_all",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت": "pyasan.techtransfer_models.TechTransferPatent",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت_بارس_تاريخ": "pyasan.techtransfer_models.TechTransferPatent.parse_date",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت_ريسبونس": "pyasan.techtransfer_models.TechTransferPatentResponse",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_ريسبونس": "pyasan.techtransfer_models.TechTransferResponse",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف": "pyasan.techtransfer_models.TechTransferSpinoff",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف_بارس_سنة": "pyasan.techtransfer_models.TechTransferSpinoff.parse_year",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف_ريسبونس": "pyasan.techtransfer_models.TechTransferSpinoffResponse",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار": "pyasan.techtransfer_models.TechTransferSoftware",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار_بارس_تاريخ": "pyasan.techtransfer_models.TechTransferSoftware.parse_date",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار_ريسبونس": "pyasan.techtransfer_models.TechTransferSoftwareResponse",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري": "pyasan.techtransfer_models.TechTransferCategory",
    "بياسان_كلي_برينت_ابود": "pyasan.cli.print_apod",
    "بياسان_كلي_برينت_ابود_باتش": "pyasan.cli.print_apod_batch",
    "بياسان_كلي_برينت_تيتشترانسفير_باتينت": "pyasan.cli.print_techtransfer_patent",
    "بياسان_كلي_برينت_تيتشترانسفير_باتينتس": "pyasan.cli.print_techtransfer_patents",
    "بياسان_كلي_برينت_تيتشترانسفير_سبينوف": "pyasan.cli.print_techtransfer_spinoff",
    "بياسان_كلي_برينت_تيتشترانسفير_سبينوفس": "pyasan.cli.print_techtransfer_spinoffs",
    "بياسان_كلي_برينت_تيتشترانسفير_سوفتوار": "pyasan.cli.print_techtransfer_software",
    "بياسان_كلي_برينت_تيتشترانسفير_سوفتوار_قائمة": "pyasan.cli.print_techtransfer_software_list",
    "بياسان_كلي_برينت_مارس_فوتو": "pyasan.cli.print_mars_photo",
    "بياسان_كلي_برينت_مارس_فوتوس": "pyasan.cli.print_mars_photos",
    "بياسان_كلي_برينت_مانيفيست": "pyasan.cli.print_manifest",
    "بياسان_كلينت_NASA_كلينت": "pyasan.client.NASAClient",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت": "pyasan.mars.MarsRoverPhotosClient",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_افيلابل_روفيرس": "pyasan.mars.MarsRoverPhotosClient.get_available_rovers",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_روفير_كاميراس": "pyasan.mars.MarsRoverPhotosClient.get_rover_cameras",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس": "pyasan.mars.MarsRoverPhotosClient.get_photos",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس_حسب_سول": "pyasan.mars.MarsRoverPhotosClient.get_photos_by_sol",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس_حسب_يرث_تاريخ": "pyasan.mars.MarsRoverPhotosClient.get_photos_by_earth_date",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_لاتيست_فوتوس": "pyasan.mars.MarsRoverPhotosClient.get_latest_photos",
    "بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_مانيفيست": "pyasan.mars.MarsRoverPhotosClient.get_manifest",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا": "pyasan.mars_models.PerseveranceCamera",
    "بياسان_مارس_موديلس_روفير": "pyasan.mars_models.Rover",
    "بياسان_مارس_موديلس_روفير_اسم": "pyasan.mars_models.RoverName",
    "بياسان_مارس_موديلس_روفير_بارس_تاريخ": "pyasan.mars_models.Rover.parse_date",
    "بياسان_مارس_موديلس_روفير_ستاتوس": "pyasan.mars_models.RoverStatus",
    "بياسان_مارس_موديلس_كاميرا": "pyasan.mars_models.Camera",
    "بياسان_مارس_موديلس_كومون_كاميرا": "pyasan.mars_models.CommonCamera",
    "بياسان_مارس_موديلس_مارس_فوتو": "pyasan.mars_models.MarsPhoto",
    "بياسان_مارس_موديلس_مارس_فوتو_بارس_تاريخ": "pyasan.mars_models.MarsPhoto.parse_date",
    "بياسان_مارس_موديلس_مارس_فوتوس_ريسبونس": "pyasan.mars_models.MarsPhotosResponse",
    "بياسان_مارس_موديلس_مانيفيست_ريسبونس": "pyasan.mars_models.ManifestResponse",
    "بياسان_مارس_موديلس_مانيفيست_فوتو": "pyasan.mars_models.ManifestPhoto",
    "بياسان_مارس_موديلس_مانيفيست_فوتو_بارس_تاريخ": "pyasan.mars_models.ManifestPhoto.parse_date",
    "بياسان_مارس_موديلس_ميسيون_مانيفيست": "pyasan.mars_models.MissionManifest",
    "بياسان_مارس_موديلس_ميسيون_مانيفيست_بارس_تاريخ": "pyasan.mars_models.MissionManifest.parse_date",
    "بياسان_موديلس_APOD_باتش": "pyasan.models.APODBatch",
    "بياسان_موديلس_APOD_ريسبونس": "pyasan.models.APODResponse",
    "بياسان_موديلس_APOD_ريسبونس_بارس_تاريخ": "pyasan.models.APODResponse.parse_date",
    "بياسان_يكسيبتيونس_API_خطأ": "pyasan.exceptions.APIError",
    "بياسان_يكسيبتيونس_اوثينتيكاتيون_خطأ": "pyasan.exceptions.AuthenticationError",
    "بياسان_يكسيبتيونس_بي_ASAN_خطأ": "pyasan.exceptions.PyASANError",
    "بياسان_يكسيبتيونس_فاليداتيون_خطأ": "pyasan.exceptions.ValidationError",
    "بياسان_يكسيبتيونس_كونفيجوراتيون_خطأ": "pyasan.exceptions.ConfigurationError",
    "بياسان_يكسيبتيونس_معدل_حد_خطأ": "pyasan.exceptions.RateLimitError",
}

PYASAN_CONSTS = {
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_باتينت": "pyasan.techtransfer_models.TechTransferCategory.PATENT",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_سبينوف": "pyasan.techtransfer_models.TechTransferCategory.SPINOFF",
    "بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_سوفتوار": "pyasan.techtransfer_models.TechTransferCategory.SOFTWARE",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_DDCAM": "pyasan.mars_models.PerseveranceCamera.EDL_DDCAM",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_RDCAM": "pyasan.mars_models.PerseveranceCamera.EDL_RDCAM",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_RUCAM": "pyasan.mars_models.PerseveranceCamera.EDL_RUCAM",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_بوكام1": "pyasan.mars_models.PerseveranceCamera.EDL_PUCAM1",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_بوكام2": "pyasan.mars_models.PerseveranceCamera.EDL_PUCAM2",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_FRONT_هازكام_LEFT_A": "pyasan.mars_models.PerseveranceCamera.FRONT_HAZCAM_LEFT_A",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_FRONT_هازكام_RIGHT_A": "pyasan.mars_models.PerseveranceCamera.FRONT_HAZCAM_RIGHT_A",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_MCZ_LEFT": "pyasan.mars_models.PerseveranceCamera.MCZ_LEFT",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_MCZ_RIGHT": "pyasan.mars_models.PerseveranceCamera.MCZ_RIGHT",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_REAR_هازكام_LEFT": "pyasan.mars_models.PerseveranceCamera.REAR_HAZCAM_LEFT",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_REAR_هازكام_RIGHT": "pyasan.mars_models.PerseveranceCamera.REAR_HAZCAM_RIGHT",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_سكيكام": "pyasan.mars_models.PerseveranceCamera.SKYCAM",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_شيرلوك_واتسون": "pyasan.mars_models.PerseveranceCamera.SHERLOC_WATSON",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_نافكام_LEFT": "pyasan.mars_models.PerseveranceCamera.NAVCAM_LEFT",
    "بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_نافكام_RIGHT": "pyasan.mars_models.PerseveranceCamera.NAVCAM_RIGHT",
    "بياسان_مارس_موديلس_روفير_اسم_بيرسيفيرانك": "pyasan.mars_models.RoverName.PERSEVERANCE",
    "بياسان_مارس_موديلس_روفير_اسم_سبيريت": "pyasan.mars_models.RoverName.SPIRIT",
    "بياسان_مارس_موديلس_روفير_اسم_كوريوسيتي": "pyasan.mars_models.RoverName.CURIOSITY",
    "بياسان_مارس_موديلس_روفير_اسم_وبورتونيتي": "pyasan.mars_models.RoverName.OPPORTUNITY",
    "بياسان_مارس_موديلس_روفير_ستاتوس_اكتيف": "pyasan.mars_models.RoverStatus.ACTIVE",
    "بياسان_مارس_موديلس_روفير_ستاتوس_كومبليت": "pyasan.mars_models.RoverStatus.COMPLETE",
    "بياسان_مارس_موديلس_كومون_كاميرا_FHAZ": "pyasan.mars_models.CommonCamera.FHAZ",
    "بياسان_مارس_موديلس_كومون_كاميرا_MAHLI": "pyasan.mars_models.CommonCamera.MAHLI",
    "بياسان_مارس_موديلس_كومون_كاميرا_MARDI": "pyasan.mars_models.CommonCamera.MARDI",
    "بياسان_مارس_موديلس_كومون_كاميرا_MAST": "pyasan.mars_models.CommonCamera.MAST",
    "بياسان_مارس_موديلس_كومون_كاميرا_RHAZ": "pyasan.mars_models.CommonCamera.RHAZ",
    "بياسان_مارس_موديلس_كومون_كاميرا_بانكام": "pyasan.mars_models.CommonCamera.PANCAM",
    "بياسان_مارس_موديلس_كومون_كاميرا_تشيمكام": "pyasan.mars_models.CommonCamera.CHEMCAM",
    "بياسان_مارس_موديلس_كومون_كاميرا_مينيتيس": "pyasan.mars_models.CommonCamera.MINITES",
    "بياسان_مارس_موديلس_كومون_كاميرا_نافكام": "pyasan.mars_models.CommonCamera.NAVCAM",
}

IMPORT_MODULES = ['pyasan', 'pyasan.apod', 'pyasan.cli', 'pyasan.client', 'pyasan.config', 'pyasan.exceptions', 'pyasan.mars', 'pyasan.mars_models', 'pyasan.models', 'pyasan.techtransfer', 'pyasan.techtransfer_models']
IMPORT_CHECK = r"(?<![\w.])(?:pyasan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYASAN_HELP = [
    "# pyasan - مكتبة pyasan للغة APL",
]

_PYASAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyasan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYASAN_CONSTS:
        return PYASAN_CONSTS[word]
    if word in PYASAN_FUNCS:
        return PYASAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYASAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYASAN_TOKEN.sub(_pyasan_replace, text)

Last updated: 2026-12-08

# مكتبة pyasan للغة APL

مكتبة pyasan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyasan`.

## التثبيت

```
عمار مكتبة تحميل pyasan
```

أو من داخل مشروعك:

```apl
استورد pyasan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyasan`، فلازم تكون متسطبة:

```
pip install pyasan
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 67، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بياسان_إعداد_إعداد` | `pyasan.config.Config` | دالة |
| `بياسان_ابود_APOD_كلينت` | `pyasan.apod.APODClient` | دالة |
| `بياسان_ابود_APOD_كلينت_جلب_ابود` | `pyasan.apod.APODClient.get_apod` | دالة |
| `بياسان_ابود_APOD_كلينت_جلب_ابود_مدى` | `pyasan.apod.APODClient.get_apod_range` | دالة |
| `بياسان_ابود_APOD_كلينت_جلب_ريسينت_ابودس` | `pyasan.apod.APODClient.get_recent_apods` | دالة |
| `بياسان_ابود_APOD_كلينت_جلب_عشوائي_ابود` | `pyasan.apod.APODClient.get_random_apod` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت` | `pyasan.techtransfer.TechTransferClient` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_جلب_كاتيجوريس` | `pyasan.techtransfer.TechTransferClient.get_categories` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_باتينتس` | `pyasan.techtransfer.TechTransferClient.search_patents` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_سبينوفس` | `pyasan.techtransfer.TechTransferClient.search_spinoffs` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_سوفتوار` | `pyasan.techtransfer.TechTransferClient.search_software` | دالة |
| `بياسان_تيتشترانسفير_تيتش_ترانسفير_كلينت_سيرتش_كل` | `pyasan.techtransfer.TechTransferClient.search_all` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت` | `pyasan.techtransfer_models.TechTransferPatent` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت_بارس_تاريخ` | `pyasan.techtransfer_models.TechTransferPatent.parse_date` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_باتينت_ريسبونس` | `pyasan.techtransfer_models.TechTransferPatentResponse` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_ريسبونس` | `pyasan.techtransfer_models.TechTransferResponse` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف` | `pyasan.techtransfer_models.TechTransferSpinoff` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف_بارس_سنة` | `pyasan.techtransfer_models.TechTransferSpinoff.parse_year` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سبينوف_ريسبونس` | `pyasan.techtransfer_models.TechTransferSpinoffResponse` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار` | `pyasan.techtransfer_models.TechTransferSoftware` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار_بارس_تاريخ` | `pyasan.techtransfer_models.TechTransferSoftware.parse_date` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_سوفتوار_ريسبونس` | `pyasan.techtransfer_models.TechTransferSoftwareResponse` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري` | `pyasan.techtransfer_models.TechTransferCategory` | دالة |
| `بياسان_كلي_برينت_ابود` | `pyasan.cli.print_apod` | دالة |
| `بياسان_كلي_برينت_ابود_باتش` | `pyasan.cli.print_apod_batch` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_باتينت` | `pyasan.cli.print_techtransfer_patent` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_باتينتس` | `pyasan.cli.print_techtransfer_patents` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_سبينوف` | `pyasan.cli.print_techtransfer_spinoff` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_سبينوفس` | `pyasan.cli.print_techtransfer_spinoffs` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_سوفتوار` | `pyasan.cli.print_techtransfer_software` | دالة |
| `بياسان_كلي_برينت_تيتشترانسفير_سوفتوار_قائمة` | `pyasan.cli.print_techtransfer_software_list` | دالة |
| `بياسان_كلي_برينت_مارس_فوتو` | `pyasan.cli.print_mars_photo` | دالة |
| `بياسان_كلي_برينت_مارس_فوتوس` | `pyasan.cli.print_mars_photos` | دالة |
| `بياسان_كلي_برينت_مانيفيست` | `pyasan.cli.print_manifest` | دالة |
| `بياسان_كلينت_NASA_كلينت` | `pyasan.client.NASAClient` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت` | `pyasan.mars.MarsRoverPhotosClient` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_افيلابل_روفيرس` | `pyasan.mars.MarsRoverPhotosClient.get_available_rovers` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_روفير_كاميراس` | `pyasan.mars.MarsRoverPhotosClient.get_rover_cameras` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس` | `pyasan.mars.MarsRoverPhotosClient.get_photos` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس_حسب_سول` | `pyasan.mars.MarsRoverPhotosClient.get_photos_by_sol` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_فوتوس_حسب_يرث_تاريخ` | `pyasan.mars.MarsRoverPhotosClient.get_photos_by_earth_date` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_لاتيست_فوتوس` | `pyasan.mars.MarsRoverPhotosClient.get_latest_photos` | دالة |
| `بياسان_مارس_مارس_روفير_فوتوس_كلينت_جلب_مانيفيست` | `pyasan.mars.MarsRoverPhotosClient.get_manifest` | دالة |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا` | `pyasan.mars_models.PerseveranceCamera` | دالة |
| `بياسان_مارس_موديلس_روفير` | `pyasan.mars_models.Rover` | دالة |
| `بياسان_مارس_موديلس_روفير_اسم` | `pyasan.mars_models.RoverName` | دالة |
| `بياسان_مارس_موديلس_روفير_بارس_تاريخ` | `pyasan.mars_models.Rover.parse_date` | دالة |
| `بياسان_مارس_موديلس_روفير_ستاتوس` | `pyasan.mars_models.RoverStatus` | دالة |
| `بياسان_مارس_موديلس_كاميرا` | `pyasan.mars_models.Camera` | دالة |
| `بياسان_مارس_موديلس_كومون_كاميرا` | `pyasan.mars_models.CommonCamera` | دالة |
| `بياسان_مارس_موديلس_مارس_فوتو` | `pyasan.mars_models.MarsPhoto` | دالة |
| `بياسان_مارس_موديلس_مارس_فوتو_بارس_تاريخ` | `pyasan.mars_models.MarsPhoto.parse_date` | دالة |
| `بياسان_مارس_موديلس_مارس_فوتوس_ريسبونس` | `pyasan.mars_models.MarsPhotosResponse` | دالة |
| `بياسان_مارس_موديلس_مانيفيست_ريسبونس` | `pyasan.mars_models.ManifestResponse` | دالة |
| `بياسان_مارس_موديلس_مانيفيست_فوتو` | `pyasan.mars_models.ManifestPhoto` | دالة |
| `بياسان_مارس_موديلس_مانيفيست_فوتو_بارس_تاريخ` | `pyasan.mars_models.ManifestPhoto.parse_date` | دالة |
| `بياسان_مارس_موديلس_ميسيون_مانيفيست` | `pyasan.mars_models.MissionManifest` | دالة |
| `بياسان_مارس_موديلس_ميسيون_مانيفيست_بارس_تاريخ` | `pyasan.mars_models.MissionManifest.parse_date` | دالة |
| `بياسان_موديلس_APOD_باتش` | `pyasan.models.APODBatch` | دالة |
| `بياسان_موديلس_APOD_ريسبونس` | `pyasan.models.APODResponse` | دالة |
| `بياسان_موديلس_APOD_ريسبونس_بارس_تاريخ` | `pyasan.models.APODResponse.parse_date` | دالة |
| `بياسان_يكسيبتيونس_API_خطأ` | `pyasan.exceptions.APIError` | دالة |
| `بياسان_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `pyasan.exceptions.AuthenticationError` | دالة |
| `بياسان_يكسيبتيونس_بي_ASAN_خطأ` | `pyasan.exceptions.PyASANError` | دالة |
| `بياسان_يكسيبتيونس_فاليداتيون_خطأ` | `pyasan.exceptions.ValidationError` | دالة |
| `بياسان_يكسيبتيونس_كونفيجوراتيون_خطأ` | `pyasan.exceptions.ConfigurationError` | دالة |
| `بياسان_يكسيبتيونس_معدل_حد_خطأ` | `pyasan.exceptions.RateLimitError` | دالة |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_باتينت` | `pyasan.techtransfer_models.TechTransferCategory.PATENT` | ثابت |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_سبينوف` | `pyasan.techtransfer_models.TechTransferCategory.SPINOFF` | ثابت |
| `بياسان_تيتشترانسفير_موديلس_تيتش_ترانسفير_كاتيجوري_سوفتوار` | `pyasan.techtransfer_models.TechTransferCategory.SOFTWARE` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_DDCAM` | `pyasan.mars_models.PerseveranceCamera.EDL_DDCAM` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_RDCAM` | `pyasan.mars_models.PerseveranceCamera.EDL_RDCAM` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_RUCAM` | `pyasan.mars_models.PerseveranceCamera.EDL_RUCAM` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_بوكام1` | `pyasan.mars_models.PerseveranceCamera.EDL_PUCAM1` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_EDL_بوكام2` | `pyasan.mars_models.PerseveranceCamera.EDL_PUCAM2` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_FRONT_هازكام_LEFT_A` | `pyasan.mars_models.PerseveranceCamera.FRONT_HAZCAM_LEFT_A` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_FRONT_هازكام_RIGHT_A` | `pyasan.mars_models.PerseveranceCamera.FRONT_HAZCAM_RIGHT_A` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_MCZ_LEFT` | `pyasan.mars_models.PerseveranceCamera.MCZ_LEFT` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_MCZ_RIGHT` | `pyasan.mars_models.PerseveranceCamera.MCZ_RIGHT` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_REAR_هازكام_LEFT` | `pyasan.mars_models.PerseveranceCamera.REAR_HAZCAM_LEFT` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_REAR_هازكام_RIGHT` | `pyasan.mars_models.PerseveranceCamera.REAR_HAZCAM_RIGHT` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_سكيكام` | `pyasan.mars_models.PerseveranceCamera.SKYCAM` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_شيرلوك_واتسون` | `pyasan.mars_models.PerseveranceCamera.SHERLOC_WATSON` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_نافكام_LEFT` | `pyasan.mars_models.PerseveranceCamera.NAVCAM_LEFT` | ثابت |
| `بياسان_مارس_موديلس_بيرسيفيرانك_كاميرا_نافكام_RIGHT` | `pyasan.mars_models.PerseveranceCamera.NAVCAM_RIGHT` | ثابت |
| `بياسان_مارس_موديلس_روفير_اسم_بيرسيفيرانك` | `pyasan.mars_models.RoverName.PERSEVERANCE` | ثابت |
| `بياسان_مارس_موديلس_روفير_اسم_سبيريت` | `pyasan.mars_models.RoverName.SPIRIT` | ثابت |
| `بياسان_مارس_موديلس_روفير_اسم_كوريوسيتي` | `pyasan.mars_models.RoverName.CURIOSITY` | ثابت |
| `بياسان_مارس_موديلس_روفير_اسم_وبورتونيتي` | `pyasan.mars_models.RoverName.OPPORTUNITY` | ثابت |
| `بياسان_مارس_موديلس_روفير_ستاتوس_اكتيف` | `pyasan.mars_models.RoverStatus.ACTIVE` | ثابت |
| `بياسان_مارس_موديلس_روفير_ستاتوس_كومبليت` | `pyasan.mars_models.RoverStatus.COMPLETE` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_FHAZ` | `pyasan.mars_models.CommonCamera.FHAZ` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_MAHLI` | `pyasan.mars_models.CommonCamera.MAHLI` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_MARDI` | `pyasan.mars_models.CommonCamera.MARDI` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_MAST` | `pyasan.mars_models.CommonCamera.MAST` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_RHAZ` | `pyasan.mars_models.CommonCamera.RHAZ` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_بانكام` | `pyasan.mars_models.CommonCamera.PANCAM` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_تشيمكام` | `pyasan.mars_models.CommonCamera.CHEMCAM` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_مينيتيس` | `pyasan.mars_models.CommonCamera.MINITES` | ثابت |
| `بياسان_مارس_موديلس_كومون_كاميرا_نافكام` | `pyasan.mars_models.CommonCamera.NAVCAM` | ثابت |

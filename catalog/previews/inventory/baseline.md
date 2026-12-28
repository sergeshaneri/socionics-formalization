# Инвентаризация · a2a7a4d4dfa5b3bab1c1bca70bb48d218c8ab64f

Git blobs без преобразования строк. Отчёты по kind=*report; списки документов шире (включая PDF, заметки и входы). Метки по пути и расширению, не по содержанию; пересекаются. Графика включает изображения. CRC проверен чтением файлов ZIP в памяти. Внутренние манифесты и ожидания — данные каталога, не новая проверка их требований. Запуска и извлечения на диск не было. Дубли — равные SHA-256, включая пустые файлы; !номер:путь — позиция с нуля.

Область: agent-researches, audits, formalization/equivariant-8T9, sources и административный манифест импорта. Прочие пути вне охвата.

```json
{
  "ids": 226,
  "files": 513,
  "bytes": 178140388,
  "types": {
    "artifact_file": 484,
    "excluded": 1,
    "administrative": 1,
    "source": 27
  },
  "report_ids": 117,
  "archives": 62,
  "nested": 1,
  "crc_passed": 61,
  "entries": 1793,
  "members": 1774,
  "member_tags": {
    "document": 394,
    "README": 58,
    "code": 175,
    "result_candidate": 967,
    "manifest": 36,
    "input": 137,
    "other": 17,
    "table": 262,
    "graphic": 146,
    "directory": 19,
    "zip": 1
  },
  "duplicate_groups": 319,
  "differences": 0,
  "import_entries": 338,
  "import_differences": 0,
  "import_checked": 334,
  "top_level_crc_passed": 60
}
```

## Расхождения и исключения

Вне области сверки импорта: formalization/aspect-patterns.md, tests/test_aspect_patterns.py, tools/audit_dichotomy_source.py, tools/verify_aspect_patterns.py

- ["agent-researches/2026-09-07-tencer-minaev-audit.zip", "BadZipFile('File is not a zip file')"]
- ["agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit.zip", "BadZipFile('File is not a zip file')"]
- {"id": "Q0001", "text": "В ZIP 2026-09-28 внутренний одноимённый Markdown и внешний отчёт различаются по байтам. Это редакции одного артефакта или самостоятельные версии? Какая редакция должна быть основной для ссылок?", "basis": ["A0002", "A0003"]}
- {"id": "Q0002", "text": "Повреждённый ZIP 2026-09-07 назван рядом с исправленным пакетом. Подтвердите, что исправленный архив получен именно из этого ZIP, а не из отдельной исходной папки.", "basis": ["A0005", "A0006"]}

## Ожидания из реестра

- M0001 A0010 → A0108 · resolved_found · 
- M0002 A0047 → A0044, A0184 · partial_candidate · catalogue.json
- M0003 A0050 → A0100 · resolved_found · 
- M0004 A0030 → A0034, A0118 · candidate_not_verified · побайтовое совпадение архивной и опубликованной редакций отчёта не установлено
- M0005 A0043 → A0036 · inputs_absent_from_scope · исходный Markdown-файл; tools/audit_dichotomy_source.py
- M0006 A0003 →  · incomplete_by_internal_manifest · data/catalog.json; data/tetrachotomies-source-text.md
- M0007 A0006 →  · incomplete_by_internal_manifest · sources/.codex-upload-6e1a86afa65a4cfabfbb397c01c0efd1 (нулевой размер по манифесту; путь отсутствует); sources/.codex-upload-6f77ab2b01c24b2dbf05a07e99139d62; statistics.json; verify_report.py

## Отчёты по типу реестра

- [A0002](#a0002) Полная конечная классификация тетрахотомий и тетрад в модели А
- [A0004](#a0004) Признаки Тенсера—Минаева: дихотомии, тетрахотомии и октохотомии
- [A0008](#a0008) Признаки Рейнина и группа отношений модели А
- [A0009](#a0009) Поправка к разности кодов: 2-коцикл и группа моделей А
- [A0010](#a0010) Множество систем признаков модели А: интерпретация, инварианты и алгебраическая программа
- [A0012](#a0012) Другие системы признаков, селекторы суперэго и модель А
- [A0015](#a0015) Произведения 16 систем признаков: вафельные восьмёрки и парность
- [A0016](#a0016) Перебор генераторов фрактального наследования
- [A0018](#a0018) Автоморфизмы модели А и орбиты 24 систем признаков
- [A0020](#a0020) Полнота инвариантов новых систем модели А
- [A0022](#a0022) Минимальные инварианты восьми новых систем признаков модели А
- [A0025](#a0025) Теория сплетения в соционике: результат и границы исследования
- [A0027](#a0027) Двойственность тетрахотомий социона: аннуляторы и орбиты
- [A0028](#a0028) Теория сплетения: ментал сверху и координаты тора
- [A0030](#a0030) Действия подгрупп социона на восьми функциях
- [A0033](#a0033) Ядро действия на орбите и распределение тетрахотомий
- [A0035](#a0035) Дихотомические инварианты и подгруппы 8T9
- [A0037](#a0037) От матрицы Адамара к группе перестановок модели А
- [A0039](#a0039) Чётность функций, действие 8T9 и связь группы отношений с признаками Рейнина
- [A0041](#a0041) Первый формальный слой: эквивариантная алгебра признаков на 8T9
- [A0047](#a0047) Инварианты дихотомий и тетрахотомий: формальное описание и полнота
- [A0048](#a0048) Соответствие 35 тетрахотомий Рейнина и Тенсера—Минаева
- [A0050](#a0050) Октохотомии социона: классификация и инварианты моделей А
- [A0051](#a0051) Зеркальные инварианты 2→4 в пространствах Рейнина и Тенсера—Минаева
- [A0053](#a0053) Финальный инструментарий и методология формализации инвариантов модели А
- [A0054](#a0054) Дополнительный циклический инвариант процесса/результата
- [A0055](#a0055) Аудит формализации связи признаков Рейнина с моделью А
- [A0057](#a0057) Четыре core-free стабилизатора и четыре маркированных действия 8T9 степени 8
- [A0059](#a0059) 8T9 как перестановочная группа функций модели А: воспроизводимый паспорт
- [A0063](#a0063) Расположения типов и признаков в матрице Адамара: суперэго и процесс/результат
- [A0065](#a0065) Суперэго, 2-коцикл, процесс/результат и двойственность систем Рейнина–Минаева
- [A0066](#a0066) Суперэго, 2-коцикл, процесс/результат и двойственность систем Рейнина–Минаева
- [A0069](#a0069) Орбиталы и ассоциативная схема действия 8T9 на функциях модели А
- [A0076](#a0076) Логическая формализация инвариантов АРП — черновик
- [A0077](#a0077) Cullinane’s Finite-Geometry Program and Its Relevance to Algebraic Socionics
- [A0079](#a0079) Формальная алгебра АРП: замыкание (E_{16}), семь разложений Пц/Рз и циклический инвариант (Дм/Арtimes Наль)
- [A0085](#a0085) Проверка формул АРП четвёртого поколения
- [A0089](#a0089) Аффинная реконструкция модели А и происхождение 2-коцикла суперэго
- [A0090](#a0090) Признаки Рейнина и перестановки модели А
- [A0093](#a0093) Торическое пространство функций: реконструкция диаграмм Andrew Joynton/Lao, связь Reinin/Minaiev и 8T9
- [A0094](#a0094) Торическое пространство функций: реконструкция диаграмм Andrew Joynton/Lao, связь Reinin/Minaiev и 8T9
- [A0097](#a0097) Кратия, нальность и группа трансляций модели А
- [A0102](#a0102) Полный перебор 35 тетрахотомий: происхождение новых 2→4-инвариантов
- [A0106](#a0106) Формализация инвариантов признаков Рейнина и Тенсера–Минаева в модели А
- [A0109](#a0109) Совместные инварианты модели А: минимальные формулы и квадратичное расширение кодов
- [A0113](#a0113) Темпераментная факторизация таблицы интертипных отношений
- [A0116](#a0116) Визуальная теория групп для структуры соционики
- [A0119](#a0119) Классификация тетрахотомий и связь инвариантов с подгруппами
- [A0121](#a0121) Системы импримитивности группы отношений на 16 типах
- [A0122](#a0122) Математическая соционика: начальный обзор публикаций
- [A0124](#a0124) Математическая соционика: обзор публикаций и проверок
- [A0126](#a0126) ИИ для маркетингового и образовательного контента
- [A0127](#a0127) Нейросети, MBTI и соционика
- [A0128](#a0128) Нейросети в психологических исследованиях
- [A0129](#a0129) Фрактальная психология и нелинейная динамика
- [A0130](#a0130) Юнгианские и постъюнгианские теории архетипов
- [A0131](#a0131) Математическая соционика: обзор публикаций и проверок
- [A0133](#a0133) Группы перестановок и инварианты
- [A0134](#a0134) Философия науки, эпистемология и формальная философия
- [A0135](#a0135) Формальная семантика, семиотика и соционика
- [A0136](#a0136) ИИ для контента и обучения — 20 ноября 2026
- [A0137](#a0137) Нейросети, MBTI и соционика — 20 ноября 2026
- [A0138](#a0138) Нейросети в психологии — 20 ноября 2026
- [A0139](#a0139) Фрактальная психология и динамика — 20 ноября 2026
- [A0140](#a0140) Юнгианские теории архетипов — 20 ноября 2026
- [A0141](#a0141) Математическая соционика: центральные сечения и исправление подсчёта систем
- [A0143](#a0143) Конечные транзитивные группы перестановок и инварианты — 20 ноября 2026
- [A0144](#a0144) Философия науки и эпистемология — 20 ноября 2026
- [A0145](#a0145) Семантика, семиотика и соционика — 20 ноября 2026
- [A0146](#a0146) Фрактальная психология и динамика — 27 ноября 2026
- [A0147](#a0147) Юнгианские теории архетипов — 27 ноября 2026
- [A0148](#a0148) Математическая соционика: координаты, порядок типов и каноническая форма операторов
- [A0150](#a0150) ИИ для контента и обучения — 4 декабря 2026
- [A0151](#a0151) Нейросети, MBTI и соционика — 4 декабря 2026
- [A0152](#a0152) Нейросети в психологии — 4 декабря 2026
- [A0153](#a0153) Фрактальная психология и динамика — 4 декабря 2026
- [A0154](#a0154) Юнгианские теории архетипов — 4 декабря 2026
- [A0155](#a0155) Математическая соционика: кристаллографическая реализация и стабилизаторы подмножеств
- [A0157](#a0157) Конечные транзитивные группы перестановок и инварианты — 4 декабря 2026
- [A0158](#a0158) Философия науки и эпистемология — 4 декабря 2026
- [A0159](#a0159) Семантика, семиотика и соционика — 4 декабря 2026
- [A0160](#a0160) ИИ для контента и обучения — 11 декабря 2026
- [A0161](#a0161) Нейросети, MBTI и соционика — 11 декабря 2026
- [A0162](#a0162) Нейросети в психологии — 11 декабря 2026
- [A0163](#a0163) Фрактальная психология и динамика — 11 декабря 2026
- [A0164](#a0164) Юнгианские теории архетипов — 11 декабря 2026
- [A0165](#a0165) Математическая соционика: модель V, маркированные действия и блочные системы
- [A0167](#a0167) Конечные транзитивные группы перестановок и инварианты — 11 декабря 2026
- [A0168](#a0168) Философия науки и эпистемология — 11 декабря 2026
- [A0169](#a0169) Семантика, семиотика и соционика — 11 декабря 2026
- [A0170](#a0170) 4 свежак
- [A0172](#a0172) Порядки АРП относительно базиса Юнга
- [A0173](#a0173) Логическое построение формул АРП
- [A0174](#a0174) Общая единообразная формализация соционики
- [A0175](#a0175) Общая единообразная формализация соционики
- [A0176](#a0176) Множество операторов ИТО как группа подстановок
- [A0178](#a0178) Каллинейн, Diamond Theorem и конечная геометрия соционических разбиений
- [A0186](#a0186) Реестр публикаций по математической соционике
- [A0189](#a0189) Октохотомии
- [A0190](#a0190) Инварианты признаков Рейнина: проверка и дополнения
- [A0192](#a0192) Аксиоматическое восстановление соционической структуры
- [A0194](#a0194) Формализация соционики с точки зрения теории моделей
- [A0195](#a0195) Tencer Minaev and Reinin dichotomies formulae
- [A0196](#a0196) Два вложения $E_8$ в группу операторов ИТО: призма, перестановки и действия на модели А
- [A0200](#a0200) Теория сплетения в соционике
- [A0201](#a0201) Действия подгрупп социона на восьми функциях
- [A0202](#a0202) Инварианты АРП в модели А: исследовательские и дидактические задачи
- [A0208](#a0208) Каталог дихотомических и тетрахотомических инвариантов
- [A0209](#a0209) Логическая формализация инвариантов АРП — черновик
- [A0210](#a0210) ОСНОВНЫЕ ЧАСТИ ЛЕКЦИИ
- [A0211](#a0211) Cullinane / Diamond Theorem ↔ socionics: reproducible computations
- [A0212](#a0212) Соответствие 35 тетрахотомий Рейнина и Тенсера—Минаева
- [A0213](#a0213) Инварианты восьми тетрахотомий с +/− и ?/!
- [A0219](#a0219) Два действия группы ИТО
- [A0220](#a0220) source_tables
- [A0223](#a0223) Два действия группы интертипных отношений: орбиты типов и функций модели А
- [A0225](#a0225) Два действия группы интертипных отношений: орбиты типов и функций модели А

## Отдельные источники и исключения

- `agent-researches/repair_zip.py` · 341 Б · code · `f30a85ae01ef6650d7e668e4c45168d61b673f083a6cdc140d530a2a7ad6c297`  excluded small archive-repair utility; operational tool rather than independent research artifact
- `provenance/import-manifest.json` · 86240 Б · manifest · `1a5010afc38d4beec48a1da50d8dd2835eaa103cc9f757bc3424642e89afd6a1`  administrative project import-provenance manifest; administrative record, not an AI research artifact
- `sources/context/gpt-output.md` · 51450 Б · document,input,result_candidate · `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf` D0315 SRC0001 
- `sources/primary/4-svezhak.md` · 180199 Б · document,input · `64ac625e8d4d4003a022a21e0d78b1f2feb70d2352fcff71c6d0f44a8f628517` D0116 SRC0002 
- `sources/primary/Minaev dichotomies - left right.md` · 3278 Б · document,input · `8fe5c0026acea440dfafb6ee0c39fc520ab80bdf7c78fc9470ed082423502956`  SRC0003 
- `sources/primary/Newman Dichotomies.md` · 3408 Б · document,input · `1c0561c217776c947fb68c5dfae228c9f7be55b0f4413bb37fd795359cfa9c2f`  SRC0004 
- `sources/primary/dichotomies-formulas.md` · 547756 Б · document,input · `ee6747c193e3427cde89ec5547ee4fe7ab5f34e019fa5b31d761eecede7afabf`  SRC0005 
- `sources/primary/formuly-dihotomij-arp.md` · 1742947 Б · document,input · `2fed6fecc5d04abb087bb74925a3ed4993fda6c2517c2050fb9536040d3a0b10` D0052 SRC0006 
- `sources/primary/generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238 SRC0007 
- `sources/primary/itr-dichotomies-formulae.md` · 4470 Б · document,input · `ee78a92ce151079313f7c86f500054e24d33ed375ca6ce766badcf1f44b9c40c`  SRC0008 
- `sources/primary/klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066 SRC0009 
- `sources/primary/klassifikaciya-tetrahotomij-po-formulam.md` · 7384 Б · document,input · `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e` D0111 SRC0010 
- `sources/primary/logicheskoe-postroenie-formul-arp.md` · 35316 Б · document,input · `3e8c45823a22b5c13466bd86ea6dc2797f46d5741bba2e700d7b059b20a02fe0` D0067 SRC0011 
- `sources/primary/markdown таблицы.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169 SRC0012 
- `sources/primary/metapriznaki.md` · 863739 Б · document,input · `1b551a1c85a07e4d083a73d38430b5f36c103bb5aae9499e86acd02635bf3954` D0029 SRC0013 
- `sources/primary/octa-chotomies-8.md` · 219900 Б · document,input · `8383e522d10072630bd2fee7fa73e7747f16595f0ef48771a6476f4952897ec3`  SRC0014 
- `sources/primary/oktohotomii.md` · 484914 Б · document,input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103 SRC0015 
- `sources/primary/rejnin-ito-formuly.md` · 15243 Б · document,input · `52b0c49afe9ed189eaa9eba7220274728f62351f6a2e38fcca4726465a46efbd`  SRC0016 
- `sources/primary/rejnin-oktohotomii-formuly.md` · 4508 Б · document,input · `2b3d052bc521fb864a07e48d1c75462c745e7902be5c4f0450268a4fc195a6a0`  SRC0017 
- `sources/primary/socion tetrachotomies _4 сlean.md` · 174088 Б · document,input · `2b686f65e5b8807f93122714db2161b4d22faf8be9debccaebca95cf52d75e5b`  SRC0018 
- `sources/primary/socionicheskie-sistemy-dihotomij-nyumana.md` · 7977 Б · document,input · `4dce52dfd10cf19d4140d94938384dcac186a7fad8a04926780f5b59e383ae2d`  SRC0019 
- `sources/primary/sootvetstvie-formul-arp-tmp.md` · 8767 Б · document,input · `7ba1178010d926c0f342327c006a6408bae1e227884e625b5c02bcf367616fd7` D0142 SRC0020 
- `sources/primary/spisok-formul-arp.md` · 8904 Б · document,input · `26e005a9fa33e238554581b054cd32c34ce8f718b07aea1c3e98d06f75876efd` D0043 SRC0021 
- `sources/primary/tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document,input · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117 SRC0022 
- `sources/primary/tetrachotomies-classes-v2.md` · 2634 Б · document,input · `099bada45c844777e76a6ae797a016c16d08fb178760bb2d5dd815bc0980756c`  SRC0023 
- `sources/primary/Обзор связи АРП и мА.md` · 1136724 Б · document,input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301 SRC0024 
- `sources/primary/Полная Формализация соционики.md` · 1961536 Б · document,input · `b1891d6caf6803ccaa40f3e856c00694ffb85aa33987622e7c8a27bef8d7a998` D0214 SRC0025 
- `sources/primary/Системы Импримитивности в Соционике.md` · 659186 Б · document,input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219 SRC0026 
- `sources/primary/классификация разбиений и подгрупп.md` · 4871 Б · document,input · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130 SRC0027 

## A0001

Действия подгрупп D8 × C2 на восьми функциях: постановка исследования · research_plan · found_readable

- `agent-researches/2026-09-24-d8xc2-actions-plan.md` · 15843 Б · document · `0e4d76433996cd88e00001480e2d782008ce284d6e311644e5bf7f00e6b24f3e` D0015 · primary_markdown

## A0002

Полная конечная классификация тетрахотомий и тетрад в модели А · research_report · found_readable

- `agent-researches/2026-09-28-tetrad-classification.md` · 53882 Б · document · `2a9cc20037270521e904317c063c0c81a968dafaa6953e1038a98b30e7d2bd18` D0048 · primary_markdown

## A0003

Вычислительный пакет классификации тетрахотомий и тетрад (2026-09-28) · computational_package · incomplete

- M0006 · incomplete_by_internal_manifest
- `agent-researches/2026-09-28-tetrad-classification.zip` · 3248636 Б · zip · `2c7bdebf652ac6b9a701a2099d86a3e5f8f12d0f89c16955d7656a2b25e32120`  · archive

### `agent-researches/2026-09-28-tetrad-classification.zip`

Записей: 63 · CRC: passed · 

- `0: 2026-09-28-tetrad-classification/2026-09-28-tetrad-classification.md` · 53168 Б · document · `8d06cc431f7b876bad263aa69aa75ea261036b2d58bef1098f25ab4a99b96769` 
- `1: 2026-09-28-tetrad-classification/2026-09-28-tetrad-classification.pdf` · 99194 Б · document · `a63c3a1d9af03f333d30ca59de3d743f3707b0c852069629a4d533c84d7bed92` 
- `2: 2026-09-28-tetrad-classification/CHECKSUMS.json` · 6457 Б · manifest · `ffe11e5b5ff87c9a95a660cb5726d1d60e24e33ce98f5e86fecea2720d9226da` 
- `3: 2026-09-28-tetrad-classification/README.md` · 3828 Б · README · `1d5461de2e0e3056359bc708bb997cad5249a0b043264fa65dff7b16ae6ef460` 
- `4: 2026-09-28-tetrad-classification/data/01-generations-list.md` · 508 Б · document · `e53398bef9324d2e689b751bdb179cc9bf4693e58a7341129012673033a39aec` D0285
- `5: 2026-09-28-tetrad-classification/data/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2521 Б · document · `c449d35e0fd90512cd433da8a1b8c4a8db8a5c82afc33a89de14c83d89ac4920` 
- `6: 2026-09-28-tetrad-classification/data/03-4-svezhak.md` · 137982 Б · document · `0f5efd750890cc42892cd779b17195ac1c3b7b1461d7f213b9765f48708c9347` 
- `7: 2026-09-28-tetrad-classification/data/04-oktohotomii.md` · 173179 Б · document · `12564f858cedaa3e19baf9ba9f075bed0be30ae7674615a31997d7f08943fc83` 
- `8: 2026-09-28-tetrad-classification/data/05-md` · 19618 Б · other · `5dd30ba336f837ba95168630e9d881455e32073530daefb243fb872e12880d50` 
- `9: 2026-09-28-tetrad-classification/data/06-md` · 29772 Б · other · `c8ecf8172a9bb04e0d1879f4652bf237ba104464433bac330da85af0b88964cb` 
- `10: 2026-09-28-tetrad-classification/data/07-formuly-dihotomij-arp.md` · 69611 Б · document · `6fe186314479aa49beee9078f93adb0babdb0dc478b049554530e0369c7dc4d7` D0129
- `11: 2026-09-28-tetrad-classification/data/08-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6468 Б · document · `eb7cccdeba8e6da1525bf9b44f006d6cdf75360b5915e07a739120957d51e2f0` 
- `12: 2026-09-28-tetrad-classification/data/09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `13: 2026-09-28-tetrad-classification/data/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4(1).md` · 15099 Б · document · `08238e0812d13f814f930e4ba3f213022c941b0b53224fd9178f2984ee689c87` D0007
- `14: 2026-09-28-tetrad-classification/data/dichotomies.json` · 1430 Б · result_candidate · `aaaab5a01e3c3dad739e12883d1bae8478a4a2414c79de06a4bfa2891ea91186` D0205
- `15: 2026-09-28-tetrad-classification/data/inclusions.json` · 4227 Б · result_candidate · `f54681e3be0fe3e1c2e3ecf2b970edec9c8890d2c24453f12413a8e3fdcaf698` D0309
- `16: 2026-09-28-tetrad-classification/data/klassifikaciya-tetrahotomij-po-formulam.md` · 7384 Б · document · `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e` D0111
- `17: 2026-09-28-tetrad-classification/data/manifest.json` · 386 Б · manifest · `e53b8ae595268e875489feaa765c60922f01775c28301f7a03f52d4f81caa730` D0286
- `18: 2026-09-28-tetrad-classification/data/multiplication.json` · 3278 Б · result_candidate · `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef` D0135
- `19: 2026-09-28-tetrad-classification/data/permutations.json` · 3255 Б · result_candidate · `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18` D0110
- `20: 2026-09-28-tetrad-classification/data/subgroups.json` · 99926 Б · result_candidate · `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4` D0163
- `21: 2026-09-28-tetrad-classification/data/summary.json` · 4382 Б · result_candidate · `02f5ef8ccd88482cd22d861212d849c0d357b20fdda717498af9b0bbc76b9930` D0003
- `22: 2026-09-28-tetrad-classification/data/tetrachotomies.json` · 99884 Б · result_candidate · `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e` D0212
- `23: 2026-09-28-tetrad-classification/data/type_to_relation.json` · 1093 Б · result_candidate · `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701` D0037
- `24: 2026-09-28-tetrad-classification/data/классификация разбиений и подгрупп.md` · 4871 Б · document · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130
- `25: 2026-09-28-tetrad-classification/originals/01-generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `26: 2026-09-28-tetrad-classification/originals/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `27: 2026-09-28-tetrad-classification/originals/03-4-svezhak.md` · 180169 Б · document,input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `28: 2026-09-28-tetrad-classification/originals/04-oktohotomii.md` · 484914 Б · document,input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `29: 2026-09-28-tetrad-classification/originals/05-md` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `30: 2026-09-28-tetrad-classification/originals/06-md` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `31: 2026-09-28-tetrad-classification/originals/07-formuly-dihotomij-arp.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006
- `32: 2026-09-28-tetrad-classification/originals/08-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document,input · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `33: 2026-09-28-tetrad-classification/originals/09-markdown-1-.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `34: 2026-09-28-tetrad-classification/originals/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4(1).md` · 15099 Б · document,input · `08238e0812d13f814f930e4ba3f213022c941b0b53224fd9178f2984ee689c87` D0007
- `35: 2026-09-28-tetrad-classification/originals/klassifikaciya-tetrahotomij-po-formulam.md` · 7384 Б · document,input · `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e` D0111
- `36: 2026-09-28-tetrad-classification/originals/классификация разбиений и подгрупп.md` · 4871 Б · document,input · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130
- `37: 2026-09-28-tetrad-classification/results/4-svezhak-corrected.md` · 137982 Б · document,result_candidate · `21ca41abb57f76da6151dec00cb117d9c5e0f3ca90e2391c36702da6aaa638e1` 
- `38: 2026-09-28-tetrad-classification/results/audit.log` · 5432 Б · result_candidate · `663159a32dc242dbc9c1d71c0cc3749fc72f9c1e0e8ee229bd9dbf8a36d84919` 
- `39: 2026-09-28-tetrad-classification/results/corrected-audit.log` · 4167 Б · result_candidate · `2c77136f91942ce1865f17d01c2c6686fe4861caf012317a0080b132a88359ad` 
- `40: 2026-09-28-tetrad-classification/results/corrected_formula_audit.json` · 375735 Б · result_candidate · `349d8d3426b9fd347e7c0389aef7c2245e0f50f36e47801df3f8a609d557e28e` 
- `41: 2026-09-28-tetrad-classification/results/corrected_formula_audit_conjunctions.json` · 23522 Б · result_candidate · `53da22b8babb978493db6083fbf81768e42e00b4c86e7813ffa8fb8ca5a0d440` 
- `42: 2026-09-28-tetrad-classification/results/corrections.log` · 1172 Б · result_candidate · `c6797a06ffe09391f7dea64149ec86a068e0fb49803dd076cff597be7ca4de0f` 
- `43: 2026-09-28-tetrad-classification/results/dichotomies.json` · 106008 Б · result_candidate · `b442149696709ba0b4ef0c37bf08b3cd017a10a9a90834bbc1acf23e622ce645` 
- `44: 2026-09-28-tetrad-classification/results/final_checks.json` · 154 Б · result_candidate · `8fa93eb04797e5914b913a71b15a398283fcf62bd383516a0062e67332796a9d` 
- `45: 2026-09-28-tetrad-classification/results/invariant_partitions.json` · 1405027 Б · result_candidate · `534a38fa411fede923f3e3c116dd3f71435c1d7f9514bce9accdaf2c5c912943` 
- `46: 2026-09-28-tetrad-classification/results/normalizer.json` · 8049 Б · result_candidate · `5be9c164291bad46000822e85d1cd7736333e57ee1f0f748e31c0cee54c63ebf` 
- `47: 2026-09-28-tetrad-classification/results/pair_orbits.json` · 117672 Б · result_candidate · `a3535af147de3a771ea4194209217999cb2dda87daa383fbde9c7d48a6618a57` 
- `48: 2026-09-28-tetrad-classification/results/relation_graphs.json` · 55274 Б · result_candidate · `ea2263a97a38988e672e5786dc1a0396cbb95cc367a9201372a0bc393485138f` 
- `49: 2026-09-28-tetrad-classification/results/run.log` · 3931 Б · result_candidate · `0fbf5f6b4f3ffdbc311ec1ee801f3a08fc900d4588b765d123d573f5a59e5797` 
- `50: 2026-09-28-tetrad-classification/results/source_corrections.json` · 3156 Б · result_candidate · `61c2b38e3f21c9a0ca7835fae87db0aa720d35ade56c3a352d9be4d5266ddb97` 
- `51: 2026-09-28-tetrad-classification/results/source_formula_audit.json` · 371572 Б · result_candidate · `b6d46528af870ac91471b06846733d884fa9b6586124c459f2d2d08fd75364d1` 
- `52: 2026-09-28-tetrad-classification/results/source_header_corrections.json` · 1171 Б · result_candidate · `74ddea72efe33621ffff9e21d5fac285327deb845ab4d22228dbed683be367c4` 
- `53: 2026-09-28-tetrad-classification/results/summary.json` · 3500 Б · result_candidate · `94b903acd152543a805a28f49d63b91e5834a1cdf64b07f42b02ab83ebb372d8` 
- `54: 2026-09-28-tetrad-classification/results/tetrachotomies.csv` · 2339 Б · table,result_candidate · `bb242e4517debf7fe2891e72821fdd57c0de7e686112b517a179f5ccec855a80` 
- `55: 2026-09-28-tetrad-classification/results/tetrachotomies.json` · 44019 Б · result_candidate · `b3ece7b9804d1681d05c41f1a77d02762f59d121d19dfbfa19b3c0b0b45b32b5` 
- `56: 2026-09-28-tetrad-classification/results/tetrads.csv` · 12215 Б · table,result_candidate · `1d230b68c16f79d552b2fbfea0969ef9f3b90fca444d482970282bb5e7cccd92` 
- `57: 2026-09-28-tetrad-classification/results/tetrads.json` · 508118 Б · result_candidate · `4d62610bea858e4821dd54c5137324dc5ac10e539088a6fb8cde7e36a202a725` 
- `58: 2026-09-28-tetrad-classification/src/audit.py` · 3327 Б · code · `8d2b4850072c21345c28a0ff41e63adacde3b8b58249d29dbec265932dd6c617` 
- `59: 2026-09-28-tetrad-classification/src/classify.py` · 11493 Б · code · `fbccb15812ba195d7271752fb754b60b85923aab18a26d7b07e2d24391c77d78` 
- `60: 2026-09-28-tetrad-classification/src/pdf_report.py` · 3859 Б · code · `6f6f94b4807b229f8c2750391073299248e8eb7c1cb762df32dba9a752db18cf` 
- `61: 2026-09-28-tetrad-classification/src/report.py` · 30919 Б · code · `19558ccb2e8f73ec357161c096d86413cc1f8cd9ad0f320b2037dbcf5b513f3e` 
- `62: 2026-09-28-tetrad-classification/src/source_corrections.py` · 4088 Б · code · `608cfb81a4ff0f430600f7db4d3ae8bd5315938c13acc540214c412139c6aca9` 

## A0004

Признаки Тенсера—Минаева: дихотомии, тетрахотомии и октохотомии · research_report · found_readable

- `agent-researches/2026-09-07-tencer-minaev-invariants.md` · 121571 Б · document · `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e` D0061 · primary_markdown
- `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md` · 121571 Б · document · `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e` D0061 · byte_identical_package_copy
- `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf` · 164282 Б · document · `831e8e3c1792f5c04027615a895a515f808208fea9067358cb3aabc4a3b7effc` D0154 · pdf_presentation_named_by_package_readme

## A0005

Повреждённый ZIP пакета аудита Тенсера—Минаева · damaged_archive · damaged

- `agent-researches/2026-09-07-tencer-minaev-audit.zip` · 4590395 Б · zip · `97f68454e801c7db2349e9df1c46aeff24142d3d20e30c78816e87ec276705a9`  · original_archive_candidate

### `agent-researches/2026-09-07-tencer-minaev-audit.zip`

Записей: 0 · CRC: not_checked · BadZipFile('File is not a zip file')


## A0006

Исправленный пакет аудита Тенсера—Минаева · computational_package · incomplete

- M0007 · incomplete_by_internal_manifest
- `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip` · 4312080 Б · zip · `c87aab3fae1d90ee64aae8ed811a73c015c2e218591da793b2aac4041ed2a524`  · archive
- `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md` · 121571 Б · document · `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e` D0061 · unpacked_representation
- `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf` · 164282 Б · document · `831e8e3c1792f5c04027615a895a515f808208fea9067358cb3aabc4a3b7effc` D0154 · unpacked_representation
- `agent-researches/tencer-minaev-audit/README.md` · 10498 Б · README · `2a650c621040a94a1d3fcfd3928d3a50b4859e8f8a5ef3f6a0feb0bfe5997c2a` D0047 · unpacked_representation
- `agent-researches/tencer-minaev-audit/audit.py` · 25534 Б · code · `e08eaf24aea0067ac8198938ad54fedb053512661cca0ec73e8db6d17fca44f4` D0282 · unpacked_representation
- `agent-researches/tencer-minaev-audit/build_pdf.py` · 1033 Б · code · `8eee055ab449be323ade2b1aeac3c0afb68b12119e3d19e5929950b292fdbc4d` D0164 · unpacked_representation
- `agent-researches/tencer-minaev-audit/build_report.py` · 52212 Б · code · `7ac9772fe7ad5df99d3ba131bafbba60211d8af967515b7e6af4808cd5f3a2b1` D0140 · unpacked_representation
- `agent-researches/tencer-minaev-audit/catalogue.json` · 9419788 Б · result_candidate · `4c9e5976c3d01646562ef306c92fc493fb6bfa7992d2c4fa875cf7c04b42359a` D0085 · unpacked_representation
- `agent-researches/tencer-minaev-audit/emitted-formulas.json` · 42908 Б · result_candidate · `0ad087889491f422e6544dd14afcc3fe3d02139a47ef0355465f1ff2d724acae` D0008 · unpacked_representation
- `agent-researches/tencer-minaev-audit/inputs.json` · 238228 Б · result_candidate · `f5c7d5a3cdc40f8557fa927d3e284130d57f97b35fd1e6f4317e148a6140eb61` D0311 · unpacked_representation
- `agent-researches/tencer-minaev-audit/package-manifest.json` · 3785 Б · manifest · `d527f1ee3fa34a59dc57898aeb861e231ae282442aca620d950fb46007dce66e` D0261 · unpacked_representation
- `agent-researches/tencer-minaev-audit/pdf-header.tex` · 743 Б · document · `4f87dc4b442f96d5f8d0ddb83540b1213d3c2dfa587eac7a0464ca772f507c52` D0092 · unpacked_representation
- `agent-researches/tencer-minaev-audit/pdf-layout.lua` · 2740 Б · code · `16707d21078af85cc06831c4ddb5a3efb73a6752b5126480411cd175b4378ced` D0023 · unpacked_representation
- `agent-researches/tencer-minaev-audit/report-verification.json` · 299 Б · result_candidate · `f33f00c9f65a46c6aa17a41f88d35260ce8b1ee98de36b7bfd8e160b4763eddc` D0302 · unpacked_representation
- `agent-researches/tencer-minaev-audit/source-manifest.json` · 2223 Б · manifest · `c5d0b6d10de8a814bdf47f5f8452b7a10f76bb707fd7c158b33f2ab105c6f5b3` D0239 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f` · 131072 Б · input · `aa1e7a0aebb1ffda0a97d8d6679240efab05ba0c55ffdde9457377473f3a8098` D0204 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59` · 196608 Б · input · `99978e1ece668a7aac1dd9e9072bde56091cc3be35eb2b9e139dca1a20b631be` D0176 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532` · 180169 Б · input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056 · unpacked_representation
- `agent-researches/tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219 · unpacked_representation

### `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip`

Записей: 20 · CRC: passed · 

- `0: tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md` · 121571 Б · document · `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e` D0061
- `1: tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf` · 164282 Б · document · `831e8e3c1792f5c04027615a895a515f808208fea9067358cb3aabc4a3b7effc` D0154
- `2: tencer-minaev-audit/README.md` · 10498 Б · README · `2a650c621040a94a1d3fcfd3928d3a50b4859e8f8a5ef3f6a0feb0bfe5997c2a` D0047
- `3: tencer-minaev-audit/audit.py` · 25534 Б · code · `e08eaf24aea0067ac8198938ad54fedb053512661cca0ec73e8db6d17fca44f4` D0282
- `4: tencer-minaev-audit/build_pdf.py` · 1033 Б · code · `8eee055ab449be323ade2b1aeac3c0afb68b12119e3d19e5929950b292fdbc4d` D0164
- `5: tencer-minaev-audit/build_report.py` · 52212 Б · code · `7ac9772fe7ad5df99d3ba131bafbba60211d8af967515b7e6af4808cd5f3a2b1` D0140
- `6: tencer-minaev-audit/catalogue.json` · 9419788 Б · result_candidate · `4c9e5976c3d01646562ef306c92fc493fb6bfa7992d2c4fa875cf7c04b42359a` D0085
- `7: tencer-minaev-audit/emitted-formulas.json` · 42908 Б · result_candidate · `0ad087889491f422e6544dd14afcc3fe3d02139a47ef0355465f1ff2d724acae` D0008
- `8: tencer-minaev-audit/inputs.json` · 238228 Б · result_candidate · `f5c7d5a3cdc40f8557fa927d3e284130d57f97b35fd1e6f4317e148a6140eb61` D0311
- `9: tencer-minaev-audit/package-manifest.json` · 3785 Б · manifest · `d527f1ee3fa34a59dc57898aeb861e231ae282442aca620d950fb46007dce66e` D0261
- `10: tencer-minaev-audit/pdf-header.tex` · 743 Б · document · `4f87dc4b442f96d5f8d0ddb83540b1213d3c2dfa587eac7a0464ca772f507c52` D0092
- `11: tencer-minaev-audit/pdf-layout.lua` · 2740 Б · code · `16707d21078af85cc06831c4ddb5a3efb73a6752b5126480411cd175b4378ced` D0023
- `12: tencer-minaev-audit/report-verification.json` · 299 Б · result_candidate · `f33f00c9f65a46c6aa17a41f88d35260ce8b1ee98de36b7bfd8e160b4763eddc` D0302
- `13: tencer-minaev-audit/source-manifest.json` · 2223 Б · manifest · `c5d0b6d10de8a814bdf47f5f8452b7a10f76bb707fd7c158b33f2ab105c6f5b3` D0239
- `14: tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `15: tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f` · 131072 Б · input · `aa1e7a0aebb1ffda0a97d8d6679240efab05ba0c55ffdde9457377473f3a8098` D0204
- `16: tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `17: tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59` · 196608 Б · input · `99978e1ece668a7aac1dd9e9072bde56091cc3be35eb2b9e139dca1a20b631be` D0176
- `18: tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532` · 180169 Б · input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `19: tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219

## A0007

Воспроизводимый пакет: признаки Рейнина и отношения модели А · computational_package · found_readable

- `agent-researches/2026-09-07_reinin_relations_reproducible.zip` · 3528711 Б · zip · `2644744c47d5f6947975965efc1fa769b4a4238a5343309c4652f3aee1671563`  · archive
- `agent-researches/2026-09-07_reinin_relations_reproducible/2026-09-07_reinin_relations_research.md` · 166654 Б · document · `0cb200186a379c68e3cb6424ae3db61f9de1d51b54d0737e25edb893c511a047` D0012 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/README.md` · 7321 Б · README · `4dd1d0e4776510133d6cedf5585a4f60d10131f8af6060b4d4fde3490ecbb83d` D0088 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/SHA256SUMS.json` · 6856 Б · result_candidate · `4254c38e790bfd5a70cc55473aa81f2c146f8c86a5d1efe6d93aafda8199de5c` D0073 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/01-generations-list.md` · 509 Б · document · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/03-markdown-.md` · 6029 Б · document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/04-4-svezhak.md` · 180169 Б · document · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/05-oktohotomii.md` · 484914 Б · document · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/06-md` · 659186 Б · other · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/07-md` · 1136724 Б · other · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/08-formuly-dihotomij-arp.md` · 1742947 Б · document · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-2fa897d46d0e4b43b7c47942e54a09d5.clean.txt` · 65538 Б · document · `59e09ca22d9dd8ccc5f2c51d78aec7d8fbcb938854958eb21efbc06876e1b6b8` D0100 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-43f4140529764d56be77c6c0641bb95c.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-614b735688994bbb847faab1bcdf2bf2.clean.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-c2bf6d54dfcf41f6a27a11193d0cbaeb.clean.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-dadbd0fdb09443e78e22f1e3c333fadc.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/01-generations-list.md.clean.txt` · 509 Б · document · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/02-klassifikaciya-pravilnyh-razbienij-sociona.md.clean.txt` · 2522 Б · document · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/03-markdown-.md.clean.txt` · 6029 Б · document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/04-4-svezhak.md.clean.txt` · 138007 Б · document · `1bde849c80b0f219f535c44a0ed695ea39ebbb04f4abbdb871b59e12423da2e2` D0033 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/05-oktohotomii.md.clean.txt` · 173204 Б · document · `73f4e0903ac34aa4d44f8bb4cafaca846fe2af1b15472d47a93123cc96c9dca9` D0132 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/06-md.clean.txt` · 19718 Б · document · `1c2580f482d0ad910d7f4dd15475200ef4f81b91d8f70a6a7ca78794fc19cdd9` D0034 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/07-md.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/08-formuly-dihotomij-arp.md.clean.txt` · 69811 Б · document · `386f91f93789ff08611cedd1dd298a73ceab752e3c13b228e22ff6551f5f3859` D0057 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/09-tencer-minaev-and-reinin-dichotomies-formulae.md.clean.txt` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/Pasted markdown.md.clean.txt` · 28230 Б · document · `796e8d46c320a7b4618ec7338f6e73f023f022d490d3adbcb38f5888d5a86522` D0137 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/atoms.json` · 91041 Б · result_candidate · `47ca45feb5d8a615cfb3648deb446d3c98741b33afd26f55df998d795b5f02e2` D0081 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/audit_sources.py` · 3943 Б · code · `7c0879c07c9c502774e4143517ce918fe790a859a19247478a2c3544ccab955f` D0143 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/audit_sources_final_run.txt` · 5263 Б · document · `1b6225f3e5759a2a7ec6a8b355acd2a900f2da546c2ed1b7f1680ba38d367218` D0030 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue.json` · 921466 Б · result_candidate · `40f82b9f772394bec0f72164b436d6d7bd673667355025c7eaeb958340592fdf` D0071 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue.py` · 5719 Б · code · `9e2ef540b023d7a12b8d09ecc30ad989f955919c25cf748c5be6fada62bfef55` D0185 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue_final_run.txt` · 1949 Б · document · `a5646cbb43220a44e4c823e11de49ca50d66227deea398d02e8cd75b0bcd16d6` D0198 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/compute.py` · 17725 Б · code · `a2ce24b455914e87a5aefc9d19889e02c916bc75dd7d6f841026aee084b25ae9` D0191 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/compute_final_run.txt` · 6202 Б · document · `7ece175bfecb37297a1ce4495b425f86035b25a787046e8acd47a0f08792e2d8` D0148 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/export_tables.py` · 11629 Б · table,code · `e7d22971430d80ff377c5dc79bd817ed079f3fe93ac91ea8dcc5eb916dfed860` D0289 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/export_tables_final_run.txt` · 50 Б · table,document · `b02596e1c0cc911d1ec09503dacb5a08d4f60d2242296a76dd9627dadaedc889` D0210 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/full_input_manifest.json` · 1844 Б · manifest · `45e5c8d3ae1a446c4ffa2a917bd6d3ec83d29d0641ac1b8e04abee11d37ea2f3` D0077 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/input_manifest.json` · 4410 Б · manifest · `3c8d3fbf64f524d29be22a1d0fb91f6c97746f220e6f065fa43e50fdc9c51a0b` D0062 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/matching_predicates.json` · 60830 Б · result_candidate · `a42fa78e3d2149f2274b9821692e41a82ba92fde49f275cc7375347c36da0a9c` D0195 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/normalized_data.json` · 209774 Б · result_candidate · `7eeb4cef7768ff8b42ce3af644f05c28c991dbf63f3a993e1b15754fcf53efed` D0149 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/source_audit.json` · 1073097 Б · result_candidate · `6caea292d8e27ce422006672beebd67d1934fc091402b0e7f5b8541ea59ee93b` D0126 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/blocks.csv` · 36661 Б · table,result_candidate · `53544b54316668e2d05b89449e2966c75fb297434cdc023d5a5430f2ac8476fb` D0097 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/cayley.csv` · 715 Б · table,result_candidate · `4019d99f5515f5dd6664a978998204eb55b61da47d71f698e1094a60f98214f5` D0069 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/missing_pairs.csv` · 439 Б · table,result_candidate · `b193df9f10a5e1a3f47de7fdfa333729bdd0db535386f27d1eea53af1c81f47d` D0215 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/models.csv` · 836 Б · table,result_candidate · `6a31bc2ac4f98cf7c6b2be3ae971bb7132e9c202976516602dcebd0682666fe9` D0123 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/operator_dictionary.csv` · 1073 Б · table,result_candidate · `f59a134cd20f0dbb2868e5abe26361b7633aa1e7a0654190a9bff69c338f8192` D0310 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/partition_orbits.csv` · 2856 Б · table,result_candidate · `8aae6b51040cbc9dd46831a83b42554134df92b75f2aadb5abd8a66e305e9b4a` D0161 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/partitions.csv` · 2498 Б · table,result_candidate · `f6d961d4b19a60d35dd4e7ebd4c1bad351ebc7620ac6054a7fd329ec010c0f46` D0312 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/positional_bounds.csv` · 96205 Б · table,result_candidate · `271f79136855a5b4aca3306e5aca166957d7c06314b2253c99801da0ca3248e7` D0044 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/reinin.csv` · 1001 Б · table,result_candidate · `6faa293a8687fe80ebd7d6c673880d9244287f291b6fbd62d2b30051f800881e` D0128 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/relative_operators.csv` · 866 Б · table,result_candidate · `66729c7c03a39781976034103fa25fc2b6f09591f11f8e92622675a50531879d` D0119 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/source_all_formulas.csv` · 395350 Б · table,result_candidate · `8086c94e3e7891e2c52e4f9b813c3c22e223734abcadc94b45ec776882f63122` D0151 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/source_errors.csv` · 15071 Б · table,result_candidate · `63269ebcbbeae613c357728a7e3853fee1c8b4184d0e3f613ca08efbd17d3d14` D0113 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/trait_dictionary.csv` · 590 Б · table,result_candidate · `d40dd664dcd2acb31d1ad1d8357e1013e4e2ed7e4403f0b50f0897fa4065420b` D0260 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/trans8.grp` · 7284 Б · other · `10e680dab894370ae8e9cb4a556f621779cbdee5b57740cf289c751d3caf8563` D0020 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verification_results.json` · 3882 Б · result_candidate · `63447a47b7ab29bf9e0b72782d5d5c5abeca38ef8915420ade7e5f452685e8bb` D0114 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verify.py` · 6487 Б · code · `1eaf24f1ad7dc522c1f29fff46a5e1034472dba0ba58c8d12cb3dd2f73b1704c` D0036 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verify_final_run.txt` · 3883 Б · document · `b57620ec4bf97873ca1c869a0668e69b56711efefbf0bfbd11db516bfd712fb5` D0222 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/upload/Pasted markdown.md` · 28230 Б · document · `796e8d46c320a7b4618ec7338f6e73f023f022d490d3adbcb38f5888d5a86522` D0137 · unpacked_package
- `agent-researches/2026-09-07_reinin_relations_reproducible/upload/Twisting Elementary Abelian Groups via Cocycles_ From E16 to D8 x C2.pdf` · 420154 Б · document · `18b23e56695fd7a57b9213fd7ec4d8e92374335cbfeef758d4d13a1dd8bfa24a` D0025 · unpacked_package

### `agent-researches/2026-09-07_reinin_relations_reproducible.zip`

Записей: 61 · CRC: passed · 

- `0: project_sources/01-generations-list.md` · 509 Б · document · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `1: project_sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `2: project_sources/03-markdown-.md` · 6029 Б · document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `3: project_sources/04-4-svezhak.md` · 180169 Б · document · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `4: project_sources/05-oktohotomii.md` · 484914 Б · document · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `5: project_sources/06-md` · 659186 Б · other · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `6: project_sources/07-md` · 1136724 Б · other · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `7: project_sources/08-formuly-dihotomij-arp.md` · 1742947 Б · document · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006
- `8: project_sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `9: upload/Pasted markdown.md` · 28230 Б · document · `796e8d46c320a7b4618ec7338f6e73f023f022d490d3adbcb38f5888d5a86522` D0137
- `10: upload/Twisting Elementary Abelian Groups via Cocycles_ From E16 to D8 x C2.pdf` · 420154 Б · document · `18b23e56695fd7a57b9213fd7ec4d8e92374335cbfeef758d4d13a1dd8bfa24a` D0025
- `11: research_work/.codex-upload-2fa897d46d0e4b43b7c47942e54a09d5.clean.txt` · 65538 Б · document · `59e09ca22d9dd8ccc5f2c51d78aec7d8fbcb938854958eb21efbc06876e1b6b8` D0100
- `12: research_work/.codex-upload-43f4140529764d56be77c6c0641bb95c.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243
- `13: research_work/.codex-upload-614b735688994bbb847faab1bcdf2bf2.clean.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `14: research_work/.codex-upload-c2bf6d54dfcf41f6a27a11193d0cbaeb.clean.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `15: research_work/.codex-upload-dadbd0fdb09443e78e22f1e3c333fadc.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243
- `16: research_work/01-generations-list.md.clean.txt` · 509 Б · document · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `17: research_work/02-klassifikaciya-pravilnyh-razbienij-sociona.md.clean.txt` · 2522 Б · document · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `18: research_work/03-markdown-.md.clean.txt` · 6029 Б · document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `19: research_work/04-4-svezhak.md.clean.txt` · 138007 Б · document · `1bde849c80b0f219f535c44a0ed695ea39ebbb04f4abbdb871b59e12423da2e2` D0033
- `20: research_work/05-oktohotomii.md.clean.txt` · 173204 Б · document · `73f4e0903ac34aa4d44f8bb4cafaca846fe2af1b15472d47a93123cc96c9dca9` D0132
- `21: research_work/06-md.clean.txt` · 19718 Б · document · `1c2580f482d0ad910d7f4dd15475200ef4f81b91d8f70a6a7ca78794fc19cdd9` D0034
- `22: research_work/07-md.clean.txt` · 20344 Б · document · `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c` D0243
- `23: research_work/08-formuly-dihotomij-arp.md.clean.txt` · 69811 Б · document · `386f91f93789ff08611cedd1dd298a73ceab752e3c13b228e22ff6551f5f3859` D0057
- `24: research_work/09-tencer-minaev-and-reinin-dichotomies-formulae.md.clean.txt` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `25: research_work/Pasted markdown.md.clean.txt` · 28230 Б · document · `796e8d46c320a7b4618ec7338f6e73f023f022d490d3adbcb38f5888d5a86522` D0137
- `26: research_work/compute.py` · 17725 Б · code · `a2ce24b455914e87a5aefc9d19889e02c916bc75dd7d6f841026aee084b25ae9` D0191
- `27: research_work/audit_sources.py` · 3943 Б · code · `7c0879c07c9c502774e4143517ce918fe790a859a19247478a2c3544ccab955f` D0143
- `28: research_work/catalogue.py` · 5719 Б · code · `9e2ef540b023d7a12b8d09ecc30ad989f955919c25cf748c5be6fada62bfef55` D0185
- `29: research_work/verify.py` · 6487 Б · code · `1eaf24f1ad7dc522c1f29fff46a5e1034472dba0ba58c8d12cb3dd2f73b1704c` D0036
- `30: research_work/export_tables.py` · 11629 Б · table,code · `e7d22971430d80ff377c5dc79bd817ed079f3fe93ac91ea8dcc5eb916dfed860` D0289
- `31: research_work/normalized_data.json` · 209774 Б · result_candidate · `7eeb4cef7768ff8b42ce3af644f05c28c991dbf63f3a993e1b15754fcf53efed` D0149
- `32: research_work/catalogue.json` · 921466 Б · result_candidate · `40f82b9f772394bec0f72164b436d6d7bd673667355025c7eaeb958340592fdf` D0071
- `33: research_work/source_audit.json` · 1073097 Б · result_candidate · `6caea292d8e27ce422006672beebd67d1934fc091402b0e7f5b8541ea59ee93b` D0126
- `34: research_work/verification_results.json` · 3882 Б · result_candidate · `63447a47b7ab29bf9e0b72782d5d5c5abeca38ef8915420ade7e5f452685e8bb` D0114
- `35: research_work/atoms.json` · 91041 Б · result_candidate · `47ca45feb5d8a615cfb3648deb446d3c98741b33afd26f55df998d795b5f02e2` D0081
- `36: research_work/matching_predicates.json` · 60830 Б · result_candidate · `a42fa78e3d2149f2274b9821692e41a82ba92fde49f275cc7375347c36da0a9c` D0195
- `37: research_work/input_manifest.json` · 4410 Б · manifest · `3c8d3fbf64f524d29be22a1d0fb91f6c97746f220e6f065fa43e50fdc9c51a0b` D0062
- `38: research_work/full_input_manifest.json` · 1844 Б · manifest · `45e5c8d3ae1a446c4ffa2a917bd6d3ec83d29d0641ac1b8e04abee11d37ea2f3` D0077
- `39: research_work/trans8.grp` · 7284 Б · other · `10e680dab894370ae8e9cb4a556f621779cbdee5b57740cf289c751d3caf8563` D0020
- `40: research_work/tables/blocks.csv` · 36661 Б · table,result_candidate · `53544b54316668e2d05b89449e2966c75fb297434cdc023d5a5430f2ac8476fb` D0097
- `41: research_work/tables/cayley.csv` · 715 Б · table,result_candidate · `4019d99f5515f5dd6664a978998204eb55b61da47d71f698e1094a60f98214f5` D0069
- `42: research_work/tables/missing_pairs.csv` · 439 Б · table,result_candidate · `b193df9f10a5e1a3f47de7fdfa333729bdd0db535386f27d1eea53af1c81f47d` D0215
- `43: research_work/tables/models.csv` · 836 Б · table,result_candidate · `6a31bc2ac4f98cf7c6b2be3ae971bb7132e9c202976516602dcebd0682666fe9` D0123
- `44: research_work/tables/operator_dictionary.csv` · 1073 Б · table,result_candidate · `f59a134cd20f0dbb2868e5abe26361b7633aa1e7a0654190a9bff69c338f8192` D0310
- `45: research_work/tables/partition_orbits.csv` · 2856 Б · table,result_candidate · `8aae6b51040cbc9dd46831a83b42554134df92b75f2aadb5abd8a66e305e9b4a` D0161
- `46: research_work/tables/partitions.csv` · 2498 Б · table,result_candidate · `f6d961d4b19a60d35dd4e7ebd4c1bad351ebc7620ac6054a7fd329ec010c0f46` D0312
- `47: research_work/tables/positional_bounds.csv` · 96205 Б · table,result_candidate · `271f79136855a5b4aca3306e5aca166957d7c06314b2253c99801da0ca3248e7` D0044
- `48: research_work/tables/reinin.csv` · 1001 Б · table,result_candidate · `6faa293a8687fe80ebd7d6c673880d9244287f291b6fbd62d2b30051f800881e` D0128
- `49: research_work/tables/relative_operators.csv` · 866 Б · table,result_candidate · `66729c7c03a39781976034103fa25fc2b6f09591f11f8e92622675a50531879d` D0119
- `50: research_work/tables/source_all_formulas.csv` · 395350 Б · table,result_candidate · `8086c94e3e7891e2c52e4f9b813c3c22e223734abcadc94b45ec776882f63122` D0151
- `51: research_work/tables/source_errors.csv` · 15071 Б · table,result_candidate · `63269ebcbbeae613c357728a7e3853fee1c8b4184d0e3f613ca08efbd17d3d14` D0113
- `52: research_work/tables/trait_dictionary.csv` · 590 Б · table,result_candidate · `d40dd664dcd2acb31d1ad1d8357e1013e4e2ed7e4403f0b50f0897fa4065420b` D0260
- `53: research_work/audit_sources_final_run.txt` · 5263 Б · document · `1b6225f3e5759a2a7ec6a8b355acd2a900f2da546c2ed1b7f1680ba38d367218` D0030
- `54: research_work/catalogue_final_run.txt` · 1949 Б · document · `a5646cbb43220a44e4c823e11de49ca50d66227deea398d02e8cd75b0bcd16d6` D0198
- `55: research_work/compute_final_run.txt` · 6202 Б · document · `7ece175bfecb37297a1ce4495b425f86035b25a787046e8acd47a0f08792e2d8` D0148
- `56: research_work/export_tables_final_run.txt` · 50 Б · table,document · `b02596e1c0cc911d1ec09503dacb5a08d4f60d2242296a76dd9627dadaedc889` D0210
- `57: research_work/verify_final_run.txt` · 3883 Б · document · `b57620ec4bf97873ca1c869a0668e69b56711efefbf0bfbd11db516bfd712fb5` D0222
- `58: README.md` · 7321 Б · README · `4dd1d0e4776510133d6cedf5585a4f60d10131f8af6060b4d4fde3490ecbb83d` D0088
- `59: 2026-09-07_reinin_relations_research.md` · 166654 Б · document · `0cb200186a379c68e3cb6424ae3db61f9de1d51b54d0737e25edb893c511a047` D0012
- `60: SHA256SUMS.json` · 6856 Б · result_candidate · `4254c38e790bfd5a70cc55473aa81f2c146f8c86a5d1efe6d93aafda8199de5c` D0073

## A0008

Признаки Рейнина и группа отношений модели А · research_report · found_readable

- `agent-researches/2026-09-07_reinin_relations_reproducible/2026-09-07_reinin_relations_research.md` · 166654 Б · document · `0cb200186a379c68e3cb6424ae3db61f9de1d51b54d0737e25edb893c511a047` D0012 · primary_markdown
- `agent-researches/2026-09-07_reinin_relations_research.pdf` · 347670 Б · document · `a728979a717960996dce9cee74a7af8f4f0ee4693fdf34068a11c91fb27eaa78`  · representation

## A0009

Поправка к разности кодов: 2-коцикл и группа моделей А · research_report · found_readable

- `agent-researches/2026-09-08_model-a_2-cocycle.md` · 25401 Б · document · `4d7097d8a7725f82dfa6717c7192ca398ca591b51f199af7f979f48932fa86d3` D0087 · primary_markdown

## A0010

Множество систем признаков модели А: интерпретация, инварианты и алгебраическая программа · research_report · found_readable

- M0001 · resolved_found
- `agent-researches/2026-09-08_model-a_systems_interpretation.md` · 54656 Б · document · `a36ed8c9b91fb329914c87e3f66104ae8ef631d8ef20aca7882214009560fbf5` D0194 · primary_markdown

## A0011

Вычислительный пакет: 16 систем признаков и модель А · computational_package · found_readable

- `agent-researches/2026-09-08_trait-systems_computations.zip` · 174653 Б · zip · `bcb6441e2bf459cf33603407dfe7819ba88feba3e1a0f57263475f53f71a7d4b`  · archive

### `agent-researches/2026-09-08_trait-systems_computations.zip`

Записей: 16 · CRC: passed · 

- `0: README.md` · 3610 Б · README · `cee2136707ece1d666ab88ed419cdf6c71644c7ff601097e3691d07062df9bc1` 
- `1: REPORT.md` · 45712 Б · document · `0c90195f195e2d8ad098941fd30ab34baebbd808bc43e93d0d460bafc884a9cd` D0011
- `2: SHA256SUMS.txt` · 1341 Б · document · `58e69b1ebf2726a57005cf2233353bfd35fa071da3833b3d3e83cef09cf5e404` 
- `3: code/reproduce.py` · 7233 Б · code · `9d5411dc8c2e290345e7b72e7528abee282a668bd5540aac36529cd9d836dc91` 
- `4: inputs/model_a_source.md` · 6029 Б · document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `5: inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `6: inputs/systems.json` · 41415 Б · input · `337937fa18cc816c1c740733389ee367795b34ec885344f494eb1346824407ec` D0053
- `7: results/all_type_pair_relations.csv` · 118630 Б · table,result_candidate · `40f5ad283c5ce8feb20655ca33346f43d0fbf9de80cb2ae021252b65a4c7f2c8` 
- `8: results/brace_counterexamples.json` · 839 Б · result_candidate · `80f8ca01f60860450d5afeff606f2f199824198baf864de06bae341d8a5b180b` 
- `9: results/checks.json` · 325 Б · result_candidate · `b94a6ba5e0eb1855e6ca56d4687612cde00ee97d5524be4485019b8beaa0a04c` 
- `10: results/cocycles.csv` · 9682 Б · table,result_candidate · `e21f2f24f38d21ddd1b520a177e10a4a87384fe3df462258ed2636641865500e` 
- `11: results/model_a_partition_invariants.json` · 7180987 Б · result_candidate · `c9cba37914f0965405e25c27caf19844905a47d1f3044c8b62d0ed6afc420a16` 
- `12: results/run.log` · 7142 Б · result_candidate · `58c6ae378d00696a3542072ee65cc6c416110c7b3b1bc0b47343ac8a4735321b` D0099
- `13: results/selectors.csv` · 5678 Б · table,result_candidate · `9a117cca49fbf533e8bbf8a516b03ce2b4ebb8d69feaa8636b2b386b7027ba17` 
- `14: results/systems_summary.json` · 7142 Б · result_candidate · `58c6ae378d00696a3542072ee65cc6c416110c7b3b1bc0b47343ac8a4735321b` D0099
- `15: results/type_coordinates.csv` · 773 Б · table,result_candidate · `9e3c129de897463d599423699a1eb6bb5f02f1c23d7e46c130a6cb624ab5ddd3` 

## A0012

Другие системы признаков, селекторы суперэго и модель А · research_report · found_readable

- `agent-researches/2026-09-08_trait-systems_selectors_model-a.md` · 45712 Б · document · `0c90195f195e2d8ad098941fd30ab34baebbd808bc43e93d0d460bafc884a9cd` D0011 · primary_markdown

## A0013

Признаки, модели А и отношения: подробное объяснение 2-коцикла, суперэго и брейса · explanatory_note · found_readable

- `agent-researches/2026-09-08_traits-relations_cocycles-braces_explained.md` · 74350 Б · document · `347b41e766247dcd59b4ed33268e5e78346accf4f47cfc27174f24bc717e2f94` D0054 · primary_markdown

## A0014

Вычислительный пакет произведений 16 систем признаков · computational_package · found_readable

- `agent-researches/2026-09-08_waffle-systems_computations.zip` · 2263836 Б · zip · `699f77190f86faa361a2e0f40c26a9a5c68a1b5e4aeb27efccd40364bb9540da`  · archive

### `agent-researches/2026-09-08_waffle-systems_computations.zip`

Записей: 28 · CRC: passed · 

- `0: ALL_WAFFLE_PARTITIONS.md` · 20674 Б · document · `2597c1c34bb2fd4aadd48039d82d8c30a5b3390e9952cea3fcd9be8d1e2c3103` 
- `1: README.md` · 3889 Б · README · `0a3f5069844d9c0fe3ea908921a684a7ba1a6c99d0a46fad3aaf3df3dfc800a8` 
- `2: REPORT.md` · 44896 Б · document · `a87c0e321b1517dbf0ce8af9210416a0b028531acab48d48500c39fd479aa5d4` D0202
- `3: code/build_report.py` · 2819 Б · code · `b2e9232aa7d861c962ada1844d200ee997acb5b0b6868b645f833c200825122b` 
- `4: code/report_template.md` · 39325 Б · document · `90b615d18833bb5b88524867bfc95d1e905ff92807caead36bf7905209a9764c` 
- `5: code/reproduce.py` · 10617 Б · code · `2a97c80949ffdeb86f56a31fe0e4e8553e6c987490db282f3e663b79533e9c94` 
- `6: inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `7: inputs/systems.json` · 41415 Б · input · `337937fa18cc816c1c740733389ee367795b34ec885344f494eb1346824407ec` D0053
- `8: inputs/user_waffle_diagram.png` · 1430775 Б · graphic,input · `82b00212b2d6f9381a578cfd3b6c713cde738a56c0f868fcfb76c5d72068ea82` 
- `9: results/all_120_system_pairs.csv` · 2232 Б · table,result_candidate · `5adad4766e4fca1d3d05eeb65714b3c1ad4cc52815759d3d073c93bb86a8137a` 
- `10: results/all_120_waffle_traits.json` · 61958 Б · result_candidate · `8fb26bd8cae0a3d4eaa9bdee5df67586f3e013cfc6619f334d03deb7073eb4ac` 
- `11: results/checks.json` · 471 Б · result_candidate · `c98f827b9ce2c6ec034b31176be764b483b9ac31c2992ed6bfcd8939f9e5659d` D0244
- `12: results/cubic_fano_geometry.json` · 8381 Б · result_candidate · `ec07613ea50db3efce0fffb6a6d05e13fe3294b908d24a3603b86bbaa5f23f99` 
- `13: results/direction_triples.json` · 1060 Б · result_candidate · `7caf3325f5296f5a822adf7ad1fb3751b99d0bd6c6a9a4f897ba83698083eb32` 
- `14: results/global256_functions.csv` · 32034 Б · table,result_candidate · `45e53436368399b1b7e09e8e3f95c71ce32ec7e82e3d885d8e222eb651bca538` 
- `15: results/group32_cayley.csv` · 2845472 Б · table,result_candidate · `451124c457f77d95b8fcb8a783f9675377038d08db0322f89277432b09ecf0bf` 
- `16: results/group32_elements.csv` · 253865 Б · table,result_candidate · `392fbdc311e3bef8cce17eaee9611e05d569693a704e96dbf99468a28f28001c` 
- `17: results/group32_intersections.csv` · 93163 Б · table,result_candidate · `47021a8de32bbf75f06b7a1137f843366103c4423cde53f2853af672ade48c2e` 
- `18: results/model_a_coordinates.csv` · 782 Б · table,result_candidate · `ce36cafdaadbcd9e7268b68c2b238febc3a62ec5976f2fea4ba7bf4c97955687` 
- `19: results/pairing_matrix.csv` · 710 Б · table,result_candidate · `64ae9862e5d60cdecfa4a55479b81996360908287d686dac8175d18e76129b4e` 
- `20: results/quadratic_tetrads.json` · 4501 Б · result_candidate · `3ef4354357a6b695267ebad65d9dfdb763fd53b981e05aa5c7892638ccd446bf` 
- `21: results/run.log` · 471 Б · result_candidate · `c98f827b9ce2c6ec034b31176be764b483b9ac31c2992ed6bfcd8939f9e5659d` D0244
- `22: results/system_index.json` · 1640 Б · result_candidate · `5aa5cc6ae8668d0cddd61d4c9435332bf92259558c455a2bcf61a0cd9c290c48` D0102
- `23: results/system_pair_products.csv` · 706944 Б · table,result_candidate · `4fd3a7736fb23fa081d27ac34f8bf374d0bcd8a828ab7ff2a60245aa5fbb5e72` 
- `24: results/waffle_products.csv` · 367661 Б · table,result_candidate · `8cc7993274c9dfa9f5dfa3db4ea172205ef35a5242e35bc59a76099a2708585b` 
- `25: results/waffle_summary.json` · 6751 Б · result_candidate · `f4b7b6041c7e43d5a3e7e361fefb8d6d7b6ef7e78ab7b8b3c8f4bdf47cadacfd` 
- `26: results/wall_basis_correlations.csv` · 189800 Б · table,result_candidate · `f0ad8e7d3deda5f3772c7917a78a5883b1911e703ec3f94ed91f14292be7e8db` 
- `27: SHA256SUMS.txt` · 2490 Б · document · `d8b68268a43511374faf58d2a1f53271e55ce4b2d5ff4bbfac6d5d5112aaee3d` 

## A0015

Произведения 16 систем признаков: вафельные восьмёрки и парность · research_report · found_readable

- `agent-researches/2026-09-08_waffle-systems_pairings.md` · 44896 Б · document · `a87c0e321b1517dbf0ce8af9210416a0b028531acab48d48500c39fd479aa5d4` D0202 · primary_markdown

## A0016

Перебор генераторов фрактального наследования · research_report · found_readable

- `agent-researches/2026-09-09_fractal-generator-enumeration/README.md` · 26733 Б · README · `5add430cdb43111aec138851049614cf4ae9f3e7fae6f63ae0ca89e9c56fe29c`  · primary_report_and_package_readme

## A0017

Вычислительный пакет перебора генераторов фрактального наследования · computational_package · found_readable

- `agent-researches/2026-09-09_fractal-generator-enumeration/README.md` · 26733 Б · README · `5add430cdb43111aec138851049614cf4ae9f3e7fae6f63ae0ca89e9c56fe29c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/REPORT_TEMPLATE.md` · 24739 Б · document · `98590f9d09eabe56be56c6f954ecd8857c75cea582dd3b004395140f4164f8e4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/SHA256SUMS.json` · 26741 Б · result_candidate · `862d70ace2f352e54547f3fcacd57c8270c97dd9748a3303c98146e8d59606ca`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/WITNESSES.md` · 8620 Б · document · `e901fb171574814b3b5079e5910b7f9bcbe621ffef43bf6e9aba810fe3a1d523`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/archive.mjs` · 1372 Б · code · `c892fbd2bec9d28fbce8b99ea95bec220edfd83b621851d73b505a58cbbc6652`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/build_report.mjs` · 2460 Б · code · `840c978ab525ec4ad61af9546ef330a1dff82018a06b54fdd19d90f9a0d9e989`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/coupled.mjs` · 2845 Б · code · `92b82e88512fbae508de3f0eb31fe297da55f5d67984ae04b034237315bb4815`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/global.mjs` · 3915 Б · code · `632bd3288ee955499b4fcb17994348a20af2e265257d80f5cefc32967ac5ff83`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/formuly-dihotomij-arp.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/markdown таблицы.md` · 6029 Б · document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/spisok-formul-arp.md` · 8904 Б · document,input · `26e005a9fa33e238554581b054cd32c34ce8f718b07aea1c3e98d06f75876efd` D0043 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/Полная Формализация соционики.md` · 1961536 Б · document,input · `b1891d6caf6803ccaa40f3e856c00694ffb85aa33987622e7c8a27bef8d7a998` D0214 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/inspect.mjs` · 3381 Б · code · `5ff03976be71c58c6985bb27bfea7765ee83127a53b8e6c80a5806fd6da06c66`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/research.mjs` · 14331 Б · code · `0ace8d0555869f7ac43c78292b0e31e6a8df0ac5ea15c23e9979f877c6cbb9ea`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/all_full_identity_original_parent_cases.json` · 5801 Б · result_candidate · `90b96ed5a0898344422b60d97c3d875f6e0d5180fe2a9ea0b31caa82e7d89c5a`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/aspect_bases.json` · 248165 Б · result_candidate · `b074cb3564c699a3553ebbaac3d7f520e647f9b4573d0fdb336d9bdf548e9a92`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/cases/0_0_0.json` · 13743 Б · result_candidate · `76728d2fb8ad26de08191b1eb5b5fe5fc0d93763faf6d7e6751a7d15acbeba52`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/cases/0_0_1.json` · 13744 Б · result_candidate · `614a5e8533329de316368b4e715b719eebfb8f9c975c9fa21d0e024e915c688d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/cases/68_0_0.json` · 13746 Б · result_candidate · `29d308238fed3a09d6d9e4d43abd4ab021ffedfb830f96ce5873b76c1d637628`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/cases/68_0_2.json` · 13746 Б · result_candidate · `9095e2ce519ae657c7c6681a3da6daa2e8ba06f9e8e88de30b41120de7364c0d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/coupled_summary.json` · 41552 Б · result_candidate · `c5fd0087ae93b45b9b08ce79b76edffd9f4fcec1b24a457e6ae65e74e258b021`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/formula_verification.json` · 1968 Б · result_candidate · `2d5d96910e1573f8e4b16d3be8e84f5172a724999c2a92edb99c7fa4e7395be2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/global_formula_compatibility.json` · 19176 Б · result_candidate · `3c302215f52b07a31b819d864ec9db2f0af40c8bdd3d80bcaf1dce91cb07314a`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_0.json` · 25597 Б · result_candidate · `c7e0409a76ffafe057c6d81b5b7f428bf962c71ca25b7a89e2c6ae390aa342c8` D0241 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_1.json` · 25597 Б · result_candidate · `e4e20d00086be5fffc376dc5a1ab8e50d43ab6ff1aba2862da26db43f9b9799a`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_2.json` · 25597 Б · result_candidate · `483ec181f72616c9391f8ecd94def2e4fa88c53ca95da6cb62ec626efc43bcbc`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_3.json` · 25597 Б · result_candidate · `aaa6e6dfe08caf81ffc9e58d98ccb69855786832d1cd1d613ec7af945051db17`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_4.json` · 25597 Б · result_candidate · `c98a7fda0fb5a1d730971391f52497a554607ffcec22c93d131c4484bd75bbfb`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_5.json` · 25596 Б · result_candidate · `f23932a86a473588824421ece2179343f306caf5b06ea3fd7da5d08905487723`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_6.json` · 25597 Б · result_candidate · `b0725f47999a15b433b77a3df2315e5bbd0ee606ca0384795737f4de0869dfa5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_7.json` · 25597 Б · result_candidate · `7bb30179a809128eda18bbd6df2c33e703a213cdefa6b84718bcaca53da9d360`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_0.json` · 25596 Б · result_candidate · `d0d953f24200b0c5f94898d56fd4d66b144f71b3beb6255a4b108b7a2dea0768`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_1.json` · 25597 Б · result_candidate · `4c06cf759575141bb1de57a37d9f1bb9261db0c726e75d0625dd42cdf2762ec0`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_2.json` · 25597 Б · result_candidate · `ea7c5a2c952e063eac9ad775c50a2b2deeff71e8851a8311366cda6f53350595`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_3.json` · 25597 Б · result_candidate · `4b30d3ce0366f168c53a13659aea757da2af432ccfba06669f29422e372fb9a2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_4.json` · 25597 Б · result_candidate · `5c4658a20fbfa21b5f6f74d62fa045b46b38a202edc3e78fafc46a2f6eac88c6`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_5.json` · 25597 Б · result_candidate · `f0cc45ac514f7fd6b44c7a00b769530ae55c7239efc04b7aa64e2797b0abe543`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_6.json` · 25597 Б · result_candidate · `289b85ad91f67773ad54e2644695d0d637f61f7a0848f657504439afeedf737f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛЭ_7.json` · 25597 Б · result_candidate · `1531ebaf386da500989b63b5278b49794a49ae5e7add369161f87a709d70e8a2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_0.json` · 25597 Б · result_candidate · `c7e0409a76ffafe057c6d81b5b7f428bf962c71ca25b7a89e2c6ae390aa342c8` D0241 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_1.json` · 25597 Б · result_candidate · `726ed70d8d5f8bd876e62106d47ec0c16682075bff635861c8c3e620ebd1aff5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_2.json` · 25597 Б · result_candidate · `9d678c628788543899783447ab2e8493f999420644e5834450047ff157aac0b8`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_3.json` · 25597 Б · result_candidate · `1eabc8534a3a997a1eb6b08bb1d45169a037b1c7c1404cfdb6d77dc3f18029db`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_4.json` · 25597 Б · result_candidate · `830062787da01b57f36f228ac5c12ca7a7346b7f96a89d7dcc05065f99484c98`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_5.json` · 25596 Б · result_candidate · `a09bbce2f6d11300350b424db7a4596df2c79d7b18fa4596cfe7d1c17650606b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_6.json` · 25597 Б · result_candidate · `9dea061a502713ff62907d174409bdc854eccdd3be4a9015791b98169cd064d0`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_7.json` · 25597 Б · result_candidate · `9abb9bcda05eeea1750c5cc4da37d6f91bc7c1889a6fe15beddecdbfaf474824`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_0.json` · 25596 Б · result_candidate · `7752f9aa9800a4cdf59c4852eb6e8612f9c7e8fb90681faa9648546d3b748f46`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_1.json` · 25597 Б · result_candidate · `10cb77103c8731e29209b7d81e652ac270431b8bb36e2d6a14340d8389cf38e2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_2.json` · 25597 Б · result_candidate · `22e1ba3e9574b58f3f62d43b988f7680b293f27fc248cafa46f6097727262df6`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_3.json` · 25597 Б · result_candidate · `6122483f0c6ca76473643fe0c1b55a17dd7ed59a3fdb4a35dc24c0398c0dcd6d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_4.json` · 25597 Б · result_candidate · `30433a5d79b0cbae1cfb7f23d11c8f8256c7518aa65a840991cc3ed401d91acd`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_5.json` · 25597 Б · result_candidate · `673751e5a562d7db600de26f7b6401332fd6c89d0d9064727563f89b5aa15c3c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_6.json` · 25597 Б · result_candidate · `6b82a262b6ee633735bca80b02c1faeff20dd5dc69e275ee3cf3d32a137e8b23`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭЭ_7.json` · 25597 Б · result_candidate · `6cbd904405de644730b33779ff06c7a13a3434124256a66529fa365a3897451d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_0.json` · 25597 Б · result_candidate · `480fd99f85aa8c8fe058ffdee6e39ffc60d7fc7d0faa74f5e05aa1f478b6f201` D0082 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_1.json` · 25597 Б · result_candidate · `635083cb88bf43619d7341c8ab07b02fd62cbb18e8ce7cda5abd217fa23f2c0c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_2.json` · 25597 Б · result_candidate · `f005e8b760c9942848282bafe81b934fda81ba9921d32d2e8e1a33823f8dc25f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_3.json` · 25596 Б · result_candidate · `5998ec0026a6c07d29f19ec390b3e114040530f80325386a1dd8c837d456776e`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_4.json` · 25597 Б · result_candidate · `35322dc8d90daf7f029bd141eb9864bbbfafd661e1cb169c3caa747f3aeaab4b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_5.json` · 25597 Б · result_candidate · `b5de7d60d923b207b912335d98da4a27b2c12fa666b13257e35ff5afceed0da4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_6.json` · 25597 Б · result_candidate · `bb20e8d1a72bb8a6dfbacdf635e69fb0c653470e4ec5079b3cfd841e52de3238`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_7.json` · 25597 Б · result_candidate · `54a68c5396d6cfd220eb0cd3d9f09fe7d48c86bda069a61109e5229595b6f3e5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_0.json` · 25597 Б · result_candidate · `a1263e1d447716d1c24ff96b65843561c85e020fef97400147d64723c771772c` D0187 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_1.json` · 25597 Б · result_candidate · `856a6858e9d7f282059d371c583684fd391a3918558629332cee20d01e667a01`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_2.json` · 25597 Б · result_candidate · `4423d7e6f7336018bb02f5d5de950a9a08c9a61d09e2bf6d6784ff08430bc432`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_3.json` · 25597 Б · result_candidate · `ac73b10567f2a5f2690be6afa9a9c7379cc9e5919d2c1c126a3cd4a2d0fd00a5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_4.json` · 25597 Б · result_candidate · `888c5defa6a68546eac3ecbf639b1d42aa8c4304f1d18578fea0dc8cd7a772f3`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_5.json` · 25597 Б · result_candidate · `4be10364963137b4869ac6492ca43bada2282bb51323478987f31ce5822d9053`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_6.json` · 25596 Б · result_candidate · `ec17c8f34df9e9d9a4fe84183be3abbd4611de8665ec8cafd2723973a7c38be4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_7.json` · 25597 Б · result_candidate · `39bc8a1b451fbdd310c766658d11cb26fee8fac9abe4d87404c1e40b2a268fb2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_0.json` · 25597 Б · result_candidate · `dbe9783152cf976f873ce0346038f4217a6d2f959bc6574a57819e31590801a8` D0274 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_1.json` · 25597 Б · result_candidate · `93b17548cfa08385b48a93f4a631ea76738f4179302642b8ca5c50bdd6064e41`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_2.json` · 25597 Б · result_candidate · `3cf08246ef28e57ccdc1b8b67f80a2494c0a930826c8da625808d91a16eae931`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_3.json` · 25597 Б · result_candidate · `4536e8ef2b1fcc860369438e2a812bcb7172c41caf87ba16818b1b13cf8170e0`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_4.json` · 25597 Б · result_candidate · `293088f8949e1a9eaee7f5c8de3afe47825abb2fcd8408c3d58a77eab01d3a48`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_5.json` · 25597 Б · result_candidate · `7307c16e1c7bf3abb64d24de2578fe35283f422ca7c9d3220228c4614929f2ac`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_6.json` · 25597 Б · result_candidate · `4c09fbe115a8b0835fd50e81630c72c44e075bfd1cedf6c494a676628893e248`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_7.json` · 25596 Б · result_candidate · `aab070f46f753406ecda2e4468d9971beb57dba18148bdffd1b59ad1b40e40bb`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_0.json` · 25597 Б · result_candidate · `e029d2581b82cf990d030c1c48ca95841b6a32ce69e3507ac2fb5860ae89e01a` D0279 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_1.json` · 25597 Б · result_candidate · `2e97c204045dfbaffd0d69d9b2d492f89b282082d99e92d0016bfd810d90c347`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_2.json` · 25596 Б · result_candidate · `f391857e92dae237d9a1fb5fad747a62fad0e4fc342a97e1321a6631d8d4d7aa`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_3.json` · 25597 Б · result_candidate · `f23636b1627c8ef4984fd15f025d069b6e72bffd454d0cc8c269348c9d868ec9`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_4.json` · 25597 Б · result_candidate · `6439741b46f2b2b9da043ac3dc21b151ba7a3a1bf93d7d71f5ac99f58a1c0493`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_5.json` · 25597 Б · result_candidate · `6aa7bb75a7c7265a0f32ce5d00479ba835007cc4a5b2383da9f10276ab7d7614`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_6.json` · 25597 Б · result_candidate · `16878a07a979117422041fd202a9301f33efc0d7f05cb5f659286b84ccbd6b2b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_7.json` · 25597 Б · result_candidate · `b4d1c6449fa1c1b522b8ef3a9f322ed403c512b7b75fd35d58c6567c5c39690f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_0.json` · 25597 Б · result_candidate · `6bc839aa1259b49ed332651ac8fab03c09466042ea38af4a3340da9a86b7d86a` D0125 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_1.json` · 25596 Б · result_candidate · `b5f715ed555759cb2c3fc5f6d5b517e56dd646aadd1a59bffd5671b5cf51f8c0`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_2.json` · 25597 Б · result_candidate · `09d8d21e1beff57227c9604bf33f2556b7662721bce5731321beb84d4bdad4c9`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_3.json` · 25597 Б · result_candidate · `32df5bae3d9a23dd8116d5d3d0fa2fd32b350a128ad6995d3d02c103c4d5fac5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_4.json` · 25597 Б · result_candidate · `4bd2dfddf9ece930297950a53175ff3a85a28ab98206ac2742d2da739c4d66f3`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_5.json` · 25597 Б · result_candidate · `032021ecacb9f93b02a2170953b8737586cca8ec2a8141d6d0bcb2123476f3f8`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_6.json` · 25597 Б · result_candidate · `7481fcd0a0c5b4764171c5370f042847c52325be916f482ad0a852dd81165459`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_7.json` · 25597 Б · result_candidate · `52d6513957347f136eb728a0d4560d32802ef6c431f49e67e18cc3f6faad2cae`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_0.json` · 25597 Б · result_candidate · `b04056b30bb516f262f38567f2addadd74e9ff84bd43c8f9e2c982bcc2f88067` D0211 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_1.json` · 25597 Б · result_candidate · `a7e1ccd884bd3ec69456193dbd20a459fcd9d8cec91373d9a3734a88713159de`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_2.json` · 25597 Б · result_candidate · `a6f0cdda8ed53f5b03be9eed214df89c85c6b1230de0f389f8dacdecd15ada1b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_3.json` · 25597 Б · result_candidate · `3834042527596cc1b89c95f5c4d9e80bf3a216b9815a836503b0aafb7df425b4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_4.json` · 25596 Б · result_candidate · `afc910b238bdc768e142a1af83bd39d07a2598b6239f22d3b6e16a614036282d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_5.json` · 25597 Б · result_candidate · `25fb90b53268af9d872f713129f2985a89f376baecf52dae3d1ed1b9587d2912`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_6.json` · 25597 Б · result_candidate · `6b778fb29979d4c51dd32014c28f02c914a70098ff2a36347a56581ac51db900`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_7.json` · 25597 Б · result_candidate · `35750f545637371ff153066d58ea4c845a4081d3886a76ce797ec513564d4b4e`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_0.json` · 25597 Б · result_candidate · `6bc839aa1259b49ed332651ac8fab03c09466042ea38af4a3340da9a86b7d86a` D0125 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_1.json` · 25596 Б · result_candidate · `5d02325744d5cba22f3de9eeece67d694a4f659540ec4a52d9e77035d17a6663`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_2.json` · 25597 Б · result_candidate · `6b2c8410413a4ff02e69168beb71bfdf6e5b6a35b177a1c2f8416434ab8e6a9c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_3.json` · 25597 Б · result_candidate · `f11c7f8784cefd83e473fe05b902928d7343b76e2aff4df2c5c4ce4771c12a49`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_4.json` · 25597 Б · result_candidate · `c40ac5556993c5edd1d9de598a2baf7acaf540d28bc51f6cbc4125f22894814b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_5.json` · 25597 Б · result_candidate · `0e9743de320183b815d7f6a96db5d6d83d01444290a136d5a2da528443a5ccc4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_6.json` · 25597 Б · result_candidate · `3349428bf53124bea8b820fda397a5b1b34e8ec92939f7b816ce2e2429a6e3c4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_7.json` · 25597 Б · result_candidate · `d8b7577ca46a9be69f97fdab0f64ca7f324c6d4448c12dec097e79987fefc4d6`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_0.json` · 25597 Б · result_candidate · `b04056b30bb516f262f38567f2addadd74e9ff84bd43c8f9e2c982bcc2f88067` D0211 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_1.json` · 25597 Б · result_candidate · `f48dccd28e11c70fa1c8a2c896fee28ba702cb61a723b6e5cbaafeebdd590f4d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_2.json` · 25597 Б · result_candidate · `e0a34e31f55ba7c4252e4213fc11158d26d49dd9721de77d4e404dbec367bea1`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_3.json` · 25597 Б · result_candidate · `81a269fcbcb8aa56dd19a3d91dd85fb378e1cf9d4c2c40558f6d8d1fe780a8f7`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_4.json` · 25596 Б · result_candidate · `50afdc8d3a91bb1cc7349331f0ee5ebf416c19a78db09f7c42a0b1db83734efb`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_5.json` · 25597 Б · result_candidate · `78e5a42bffb5794d638b0450d2d90735657f3cbb0274c9510c9293a93d88bfa3`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_6.json` · 25597 Б · result_candidate · `46106546939dffe4b324a4ffb06fef37a0dacdb7e1fac984916385dc1cce8708`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_7.json` · 25597 Б · result_candidate · `e18890fbe949b6b86f5f9924466e7d2ff2cad8d475d3edb2973f1bca448e678a`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_0.json` · 25597 Б · result_candidate · `480fd99f85aa8c8fe058ffdee6e39ffc60d7fc7d0faa74f5e05aa1f478b6f201` D0082 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_1.json` · 25597 Б · result_candidate · `0226b9bab3addb5bf050d0a1fd1e66fcf2c92dad243098495dc06725668eb1a8`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_2.json` · 25597 Б · result_candidate · `078fef0a90353c5b0ec9b4e0526fca3d24f5a7db32ddd1e450bbcb4d0b875aa2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_3.json` · 25596 Б · result_candidate · `ff2af72f59e8d870e9691757ce115d7c8de84e9767d06b44a4bbb0dfc14636c3`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_4.json` · 25597 Б · result_candidate · `09b7be696f49e7078f24733b190816a995babd6562af82c841fc764d39a9c683`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_5.json` · 25597 Б · result_candidate · `63734bdf1984988e03b43e5bd681f903f4daa55f1621ce5834d2c0a7a885b02a`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_6.json` · 25597 Б · result_candidate · `d034604d2871407014d7a1e6f58f1d31db920f783bbf9cdefeed753527b42f52`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_7.json` · 25597 Б · result_candidate · `7565e6c5670e1c15d6f102cd8a38eb48b990052197505b644a947786ae1ca3de`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_0.json` · 25597 Б · result_candidate · `a1263e1d447716d1c24ff96b65843561c85e020fef97400147d64723c771772c` D0187 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_1.json` · 25597 Б · result_candidate · `a99005db8e002d680cb4a2fa985af5d11703191c1e401566204d71fec38c4a26`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_2.json` · 25597 Б · result_candidate · `f5bce163ae31cdbb46a8fba5354b086770b287fe186fbbde41e71b6561783534`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_3.json` · 25597 Б · result_candidate · `ba694e3ca37f85db024b88e8b35deab09a62d209fe5be316c6e662506cc0b0b9`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_4.json` · 25597 Б · result_candidate · `0e8e1fb5a442c7a998e2a4338ba280f73b6771c927c68cb05069fc1a1bb9fd65`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_5.json` · 25597 Б · result_candidate · `84c7c856468b8c257cdb6c98bdf18290b5f4fa8063cf97343ca062eb9e300f9f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_6.json` · 25596 Б · result_candidate · `a0e4247017831ef739aa75080a46f234f62032cb5ecd8bfed8ca0485c0b275c8`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_7.json` · 25597 Б · result_candidate · `7d2a641d56e0379443be308138e17ea26324cad199a53d59e6841a19dcb480ca`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_0.json` · 25597 Б · result_candidate · `dbe9783152cf976f873ce0346038f4217a6d2f959bc6574a57819e31590801a8` D0274 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_1.json` · 25597 Б · result_candidate · `a54e03619c732fcd4043399642d58a66b24e697b92fae41b502ca33a9eb4bf1c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_2.json` · 25597 Б · result_candidate · `299597b3244fc2e5003b72bac1e807f33ec08db0f2be514281a7a69ab2214c8c`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_3.json` · 25597 Б · result_candidate · `5e0556a4ce2b6c2a46411381624e8f91a08897671cb49ab291c7c9ba38075737`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_4.json` · 25597 Б · result_candidate · `ce8f1c528b7d2b4d761210ae67acc3e2f065a3edbd61e8ee648bf6b944dbacfe`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_5.json` · 25597 Б · result_candidate · `248baa33bd759a733fbfce619d7317eac527744e97f147e981814d87c281788e`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_6.json` · 25597 Б · result_candidate · `f545cffff81f3c2886003ac530cb59bdaff28074344a5dce58f5415d38d685dc`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_7.json` · 25596 Б · result_candidate · `1a38c1cf2db1d452e351080a980481c758c778069be896b2db797eb70b57aeb7`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_0.json` · 25597 Б · result_candidate · `e029d2581b82cf990d030c1c48ca95841b6a32ce69e3507ac2fb5860ae89e01a` D0279 · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_1.json` · 25597 Б · result_candidate · `fb2f7b2788fe212796a79b4f5794580995117df6592a182074f0fd3def2a8a2f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_2.json` · 25596 Б · result_candidate · `c478316cba406d46ef404b7458834328b9e84567351944dd8fd0e936643faa2f`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_3.json` · 25597 Б · result_candidate · `9e18755729b24d54ef1af4d2a21df3c43a06ad0abcfd9b1462d44230ff835b44`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_4.json` · 25597 Б · result_candidate · `fd827904779fa0f7aa89332ce437ad198a1a0c7652948e77f72a08c9b738f7f4`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_5.json` · 25597 Б · result_candidate · `c6da4efff28986fcf3ac21aa713627507b019df20cfc96b3013124bb3ccaf73e`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_6.json` · 25597 Б · result_candidate · `fd72c977173b5090956b6503c9c609535cf3b3f14a8b984f60741c5cca9f1f29`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_7.json` · 25597 Б · result_candidate · `48f19a0bc1219adfd28c72f2eefba9e9e34b1c9cebec6d55138902a364c84cbc`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/normalized_data.json` · 41642 Б · result_candidate · `3cca22cae33374b8a8378cff55a8150f93bdfd503d966fe7e1c9fa154042415b`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/outcomes.csv` · 33933027 Б · table,result_candidate · `2d0c262c8ab6497a627292cf0ab6baadce865607e16a79ca19ed7c81e3d729dc`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/parent_compatibility.json` · 4665693 Б · result_candidate · `14e52fccb468ed509f11442290b361d6d2d801baf556f8819cc0eec6998bbe8e`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/source_audit.json` · 442 Б · result_candidate · `db4a638f6568338dcf42814fcac2f195990e34b733dc4331acefb0ef19f43626`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/source_manifest.json` · 816 Б · manifest,result_candidate · `c110518dd523536298e2938b85f169fa34fdf7b3f4f7eced076dd8ef13ed86f2`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/source_original_comparison.json` · 456 Б · result_candidate · `55cd43f0fa2322403be125b9f031ac7e9aaeba88cbee77e4ed0509299a023694`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/summary.json` · 34310 Б · result_candidate · `960b54bbb1b16a4febafb7f1d0f814f7d3bfa992a18cb79516988b22d2e9f9f6`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/type_bases.jsonl` · 8657434 Б · result_candidate · `b5af1f6268e77102b8e2cf31c5c4afce2a5a5f6bd8e9a33e65e338d9d2088ef5`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/results/verification.json` · 2837 Б · result_candidate · `8759eb4132443d7dcdc51d03ee0eef72a386dd2b262106a7495a518403fb9bf9`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/run_all.ps1` · 570 Б · code · `76bd1d294fdee5ba2d17b5b22c33d0355dc68d466f66212e4a2f0d369837f54d`  · unpacked_computation_package
- `agent-researches/2026-09-09_fractal-generator-enumeration/verify.mjs` · 4621 Б · code · `ba6a8b37b0a10ea252f6d6fffff7f98f6ddd972fbd81fa3b1bba1814f55572ab`  · unpacked_computation_package

## A0018

Автоморфизмы модели А и орбиты 24 систем признаков · research_report · found_readable

- `agent-researches/2026-09-09_model-a_automorphisms_orbits (1).md` · 39180 Б · document · `4dd80ee19d2361eddec686fa2a8c5d3dbfcbcba8052407d09344fc78ddb9a968` D0089 · byte_identical_copy
- `agent-researches/2026-09-09_model-a_automorphisms_orbits.md` · 39180 Б · document · `4dd80ee19d2361eddec686fa2a8c5d3dbfcbcba8052407d09344fc78ddb9a968` D0089 · primary_markdown

## A0019

Вычислительный пакет автоморфизмов модели А и орбит систем · computational_package · found_readable

- `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip` · 143546 Б · zip · `344551bfbbdbf36c087247ec212a830102df6cd96ea0fa01f2031a3c523f9570`  · archive

### `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip`

Записей: 37 · CRC: passed · 

- `0: ORBIT_TABLES_AND_WITNESSES.md` · 20856 Б · table,document · `b962ea85917f838296cdf4ef80b6a7f6c51542aa309bb8bf0917bde5601e64d1` 
- `1: README.md` · 6134 Б · README · `82eb65952f3093a7d31133f94667911545370e7e65cb46e9bd383abc0fc37552` 
- `2: REPORT.md` · 39180 Б · document · `4dd80ee19d2361eddec686fa2a8c5d3dbfcbcba8052407d09344fc78ddb9a968` D0089
- `3: code/build_report.py` · 7273 Б · code · `f6376b4c22b7c814a76e90ee453034ec41994ea3ed67f8d72bb7379139eb03c2` 
- `4: code/probe.py` · 1033 Б · code · `c38cee39ff822b101adc60dedd3258219d48a2161b193a716aad14accc6251e7` 
- `5: code/probe_orbits.py` · 1867 Б · code · `4e9b21f45c584c53a5eb951254080bce811917cf6ac7e54eed7c8548df8d05e1` 
- `6: code/report_template.md` · 35723 Б · document · `3cc249a8471b698932350f8eb826b4adc32b4a87556d215dea9297ed30d63211` 
- `7: code/reproduce.py` · 17272 Б · code · `8509de1b9e9bb212f39f584d3231aa2d84e20d6f539f7e1febe9a74fb1967ada` 
- `8: inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `9: inputs/new_systems_seed.json` · 10190 Б · input · `e23f67e7a4d9818e11b97920e6e18973eda8bcd80c2e4107ab788890ec6f9a6d` D0283
- `10: inputs/project_tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `11: inputs/systems.json` · 41415 Б · input · `337937fa18cc816c1c740733389ee367795b34ec885344f494eb1346824407ec` D0053
- `12: results/abstract_automorphisms64.json` · 16523 Б · result_candidate · `c6aaaa5d0c4870e55a565dcf88a4e1c82278bba1a6cbcdc450eb94d3677b1856` 
- `13: results/centralizer4.json` · 1138 Б · result_candidate · `3033e2d4114c9c9de6245ff168cd35bb22f138fdc438dd50e4948e48f2b80f96` 
- `14: results/checks.json` · 631 Б · result_candidate · `88183e4522156f5f2994a15c0a3cd108d6410e9fd5e90bd0f4b3c498346b9ff5` 
- `15: results/compatible_structures_orbits.json` · 3512 Б · result_candidate · `ee669ff7ba6d6b420d62327ae087e727e6d16ef4bf458d63d47d00fd353e3434` D0296
- `16: results/duality_comparison.json` · 1111 Б · result_candidate · `db8f0969b27a185c445fa846bad41bf61ed336cf5e2b3c4307c0b9e1d1507987` 
- `17: results/effective_actions256.json` · 55591 Б · result_candidate · `3a3133359f96282777f8a62e08027fe77fb4f0940fe0678a8720cab0ab6872f8` 
- `18: results/equivalence_levels.json` · 40811 Б · result_candidate · `8fe631da9e5e6084c28e28c3367664e04cef094072788bf51c3dcbac560c9aec` 
- `19: results/equivalence_witnesses.json` · 3809 Б · result_candidate · `13aea69b9081a2b99fdbf55f822bc5ecd4cc3d5faa4a1f390c51042dae1bbba7` 
- `20: results/group_generators.json` · 1357 Б · result_candidate · `d27afbb1aec31bf0d2ba3b5b4cf3021a217c4a833b5d1d9b1cecdf777c2c1367` 
- `21: results/model_coordinates.csv` · 473 Б · table,result_candidate · `9837c56bbbd4c1ddad2af8cb189debb744972cd55b2696b4be82c098bedfe237` 
- `22: results/nonrealizable_abstract_example.json` · 263 Б · result_candidate · `a8fac0396d357e481995e8eff78620d1c9e0bbaa94265d15beca8a40dcb40a32` 
- `23: results/normalizer64.json` · 18169 Б · result_candidate · `c9c3ae34bbef12544ba522e52bdeb153911eccf4bd8c1ed35edc26a487e966a3` 
- `24: results/pole_orbits.json` · 154743 Б · result_candidate · `1cab16b435b63b151455f0ddb09f1950f85779b141893ffe66d0d0d0d71b2d30` 
- `25: results/probe.json` · 372769 Б · result_candidate · `7f3a010951bee93695c5019b7a3c20f6ef1681da6b540713f059fea2df7c19ed` 
- `26: results/probe.log` · 48 Б · result_candidate · `1b6fcc36c6264bdbf1cf12544e86c99c6f4c1c355e6519c7ee6423fe5da12b87` 
- `27: results/probe_orbits.log` · 683 Б · result_candidate · `d2f9202afbd05f68407b6c7400da75456a59ffae5fb7eaba99e273a5d80d4022` 
- `28: results/profile_representatives.json` · 231754 Б · result_candidate · `161145c71b576611ddfae11e2ab0978fabe71e0326e65fc5c03c0870858d1f86` 
- `29: results/run.log` · 2877 Б · result_candidate · `97b14b203a8df26b7137fb398b018e31214b98404ca91fdebc2d4bc63519073e` 
- `30: results/structure_actions.csv` · 2421 Б · table,result_candidate · `1938e4e250b0887154e16aca6b87a11f48cbf49ebd7b40f2c0ce8cd92a7fb0e4` 
- `31: results/system_actions.csv` · 83406 Б · table,result_candidate · `fcc0b17f95ca97d5ca810277e2c8e97cf4284b7f5c649b2f4d0e0d3f838c986f` 
- `32: results/system_stabilizers.json` · 126375 Б · result_candidate · `9422c4b3174e8163e797a7abccd9152488cdad83bd77aaf6fed33d98df464306` 
- `33: results/systems24.json` · 9994 Б · result_candidate · `a359c7ff4225b89d322c00a081db8d0782ea2e1f89ef1cfba8b1b270a0efc7a9` D0193
- `34: results/table_automorphisms1024.json` · 450261 Б · table,result_candidate · `80906610c362034afb7a1778f9329e9dd6b2403700b77f468518c6206c1faf57` D0152
- `35: results/wall_transitivity.json` · 38749 Б · result_candidate · `282a784459be33823fa27301c247c3a48dc4a758856d405ace53019f7744071f` 
- `36: SHA256SUMS.txt` · 3325 Б · document · `3a11d4236a3d978ef918915fe7aa813fe2f4b75ffbe3f1662339eb07e3a8d374` 

## A0020

Полнота инвариантов новых систем модели А · research_report · found_readable

- `agent-researches/2026-09-09_new-systems_invariant-completeness.md` · 34852 Б · document · `c03b7f0154c4c8598ab90631aa05f29dbd122e1894c0a09b158a5f7a273477a5` D0230 · primary_markdown

## A0021

Вычислительный пакет анализа полноты инвариантов новых систем · computational_package · found_readable

- `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip` · 814105 Б · zip · `e36f78db5b2759f722f4b8645acb037bf01bc0eedd81807a66ee9dd16965c00a`  · archive

### `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip`

Записей: 26 · CRC: passed · 

- `0: invariant-completeness/README.md` · 738 Б · README · `a171533f010e671f4eb8db5aae42b1c60247f6c92f7aa1037ec992dfa9449ca9` 
- `1: invariant-completeness/SHA256SUMS.txt` · 2238 Б · document · `4989f6d4eb54dfa8c96e21ea0a5714d7600486abdf1543ddaa809a9fe1c473b7` 
- `2: invariant-completeness/code/build_report.py` · 36388 Б · code · `6758e8f04ce3a93010fafc2eb1c0e56c22856b831aa0637bd70959d8d7c88606` 
- `3: invariant-completeness/code/reproduce.py` · 10160 Б · code · `816e2295e6d31478e316d8c01acf00ab9138ac81d563ac198cf2b888e0795a56` 
- `4: invariant-completeness/code/verify_archive.py` · 694 Б · code · `afe1bad58fc28cbe864033fce5ba355e29d202b2b041dc99680f040c450e07ec` 
- `5: invariant-completeness/inputs/best_formulas.json` · 14074962 Б · input · `17ec437cb275a868997b1270c72c8443e94d1dbbc16fdb3aec4d1ac49650d17c` D0024
- `6: invariant-completeness/inputs/block_orbits.json` · 120193 Б · input · `28b173e13fdf2fd3b4c970b0b81ea33ff2046f93c5fba01d6fa82eb8e655561c` D0046
- `7: invariant-completeness/inputs/exact_invariant_orbits.json` · 402523 Б · input · `04d2d70bd52d58299b912fb5d0e74430e18f5557bb4de3c89665e0a07fe880d1` D0005
- `8: invariant-completeness/inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `9: invariant-completeness/inputs/partitions.json` · 153773 Б · input · `fa1683a9f12894d13c2fb1c9cfaa560e240a6e35c0bc191a365cef112b0051df` D0316
- `10: invariant-completeness/inputs/profiles.json` · 3920188 Б · input · `d72f13152f661ad15daa7e01d4652913bf227fced21671ddf5cbdddb9bf59a91` D0264
- `11: invariant-completeness/inputs/project_tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `12: invariant-completeness/inputs/systems24.json` · 9994 Б · input · `a359c7ff4225b89d322c00a081db8d0782ea2e1f89ef1cfba8b1b270a0efc7a9` D0193
- `13: invariant-completeness/inputs/table_automorphisms1024.json` · 450261 Б · table,input · `80906610c362034afb7a1778f9329e9dd6b2403700b77f468518c6206c1faf57` D0152
- `14: invariant-completeness/report.md` · 34852 Б · document · `c03b7f0154c4c8598ab90631aa05f29dbd122e1894c0a09b158a5f7a273477a5` D0230
- `15: invariant-completeness/results/blocks.json` · 2208897 Б · result_candidate · `f534202b87c2fcf27ce7a594d6f69ed0cce539c58cb240356b0a0ddb225a58b7` 
- `16: invariant-completeness/results/catalog.md` · 58267 Б · document,result_candidate · `61888a30350fe92e20b59aa5cf4f523b5bc5cbe9175d81786ddd90c78e3c5853` 
- `17: invariant-completeness/results/checks.json` · 437 Б · result_candidate · `449cd729fb21ae0b4f184754b55c6f6a570ce1cf8ba48ee5f966569ca19a3b4b` 
- `18: invariant-completeness/results/classification.json` · 391083 Б · result_candidate · `f83f64f9ffb4ce9e0a3605fd0cc95d982144588d9a132c6c6f78727f28377cfd` 
- `19: invariant-completeness/results/collisions.json` · 43740 Б · result_candidate · `187459d322721dcd7cbdf59ee62c65f5c40355312c69b38f834b55de716d9f20` 
- `20: invariant-completeness/results/encoding.json` · 823 Б · result_candidate · `cdeda36ae288b3d2ab02f8ef9e26788ce62d2863aa479a8df57c7469e58e1ae9` 
- `21: invariant-completeness/results/marked_relation_collisions.json` · 1799 Б · result_candidate · `9e873fe15a8fff508c4a1d0845b412d25bd1fdbe1bc202af0cc7eb0c78e89c02` 
- `22: invariant-completeness/results/orbits.json` · 317678 Б · result_candidate · `cc4cbbd03767befb270a493d412bee3540010a577f605b71d24441b641d191de` 
- `23: invariant-completeness/results/run.log` · 1232 Б · result_candidate · `7fa2f4ebe168fb3d86138edad0a0d4a8422b899fd45c2dc89a7dbb0bce9434f8` 
- `24: invariant-completeness/results/system_orbits.json` · 682 Б · result_candidate · `4bfcb5e3ab6c50fed3a779e0a86a9a0f6ec8c232a4d42ebc97eb0a76542c94cb` 
- `25: invariant-completeness/results/unary_collision_witnesses.json` · 8406 Б · result_candidate · `2dba3ee3631ab0e00b9b3c59f9f1513dde260d3133b6b36a6b27ef93a62cbfa8` 

## A0022

Минимальные инварианты восьми новых систем признаков модели А · research_report · found_readable

- `agent-researches/2026-09-09_new-systems_invariants.md` · 41404 Б · document · `4631e4c42fa99e6280538e16353cec9bf8a8c88df01eb45c20244f88f2265516` D0078 · primary_markdown

## A0023

Вычислительный пакет минимальных инвариантов новых систем · computational_package · found_readable

- `agent-researches/2026-09-09_new-systems_invariants_computations.zip` · 1445128 Б · zip · `289280a4ec7c2d16bddfe7663fffc9abc2aab46096c235a9be061aa524f2aada`  · archive

### `agent-researches/2026-09-09_new-systems_invariants_computations.zip`

Записей: 27 · CRC: passed · 

- `0: new-system-invariants/README.md` · 891 Б · README · `aac6d1270e33aedd57b12cb721aede71986dbc6a7fcb10f8a1e07c34e1d2a6cb` 
- `1: new-system-invariants/SHA256SUMS.txt` · 2318 Б · document · `e88b99b646790b3e59953ec815a243f614de8f6401c580b8dfdfdb0b6862bd6a` 
- `2: new-system-invariants/code/analyze.py` · 4137 Б · code · `aa01b8d46b18f6788a4042e84b45340fed65eaf59f0da3e8a390ea5797094993` 
- `3: new-system-invariants/code/build_report.py` · 41968 Б · code · `5d705242539c5aa6e19fe9a5fd4499997aad23ea96a8f66b4902017f2df0ca14` 
- `4: new-system-invariants/code/reproduce.py` · 7984 Б · code · `d91a2f50a9944ba6049602e284a583cabedacc0365b9741e8a438d1d4c603d33` 
- `5: new-system-invariants/inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `6: new-system-invariants/inputs/new_systems_seed.json` · 10190 Б · input · `e23f67e7a4d9818e11b97920e6e18973eda8bcd80c2e4107ab788890ec6f9a6d` D0283
- `7: new-system-invariants/inputs/project_tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `8: new-system-invariants/inputs/systems24.json` · 9994 Б · input · `a359c7ff4225b89d322c00a081db8d0782ea2e1f89ef1cfba8b1b270a0efc7a9` D0193
- `9: new-system-invariants/inputs/table_automorphisms1024.json` · 450261 Б · table,input · `80906610c362034afb7a1778f9329e9dd6b2403700b77f468518c6206c1faf57` D0152
- `10: new-system-invariants/report.md` · 41404 Б · document · `4631e4c42fa99e6280538e16353cec9bf8a8c88df01eb45c20244f88f2265516` D0078
- `11: new-system-invariants/results/additional_summary.json` · 872 Б · result_candidate · `085f9a5f6dff0150eb8cc1c0fbc14af64ee03754e3f547287b969b9ffafa2acb` 
- `12: new-system-invariants/results/all_joint_extents.csv` · 2336677 Б · table,result_candidate · `114d028186ff96afad8cfaf4e0654745d9f1665710a28b5566aa0946610e30ac` 
- `13: new-system-invariants/results/all_unions.csv` · 3018626 Б · table,result_candidate · `1f1863f6cd34f1ddc10564fbd40d43989e33b22a0576a21e3fbea6e1e470faf7` 
- `14: new-system-invariants/results/analysis.log` · 2423 Б · result_candidate · `aa8098da478c62d5fed2071ff204fd4f42a272af5ac63d0449a64ff0c6056bc9` 
- `15: new-system-invariants/results/block_orbits.json` · 120193 Б · result_candidate · `28b173e13fdf2fd3b4c970b0b81ea33ff2046f93c5fba01d6fa82eb8e655561c` D0046
- `16: new-system-invariants/results/catalog.md` · 5000336 Б · document,result_candidate · `49c4b45e8de65f5a9110a8de7a4c8eeb97bfadb5fac51f74df6aa504027759fe` 
- `17: new-system-invariants/results/checks.json` · 231 Б · result_candidate · `bc154cc945f5dd1894f1c6952724b575ee5311e3a84337c8ae279d8025467b09` 
- `18: new-system-invariants/results/encoding.json` · 2415 Б · result_candidate · `fe58bc46b2a32239716047709a06a10a3dd5fef8b7f2ed589de7e419ae5b1597` 
- `19: new-system-invariants/results/exact_invariant_orbits.json` · 402523 Б · result_candidate · `04d2d70bd52d58299b912fb5d0e74430e18f5557bb4de3c89665e0a07fe880d1` D0005
- `20: new-system-invariants/results/joint_invariants.json` · 264958 Б · result_candidate · `c8ff9ea392c5ff84158341c5b6897ada1939dec0e3c47de125b7abf4e4e223f3` 
- `21: new-system-invariants/results/partition_orbits.json` · 32503 Б · result_candidate · `f83ebf0929b3f78abd941b7a00284f9071f5bb6c8aee5909db133ca2c545c490` 
- `22: new-system-invariants/results/partitions.json` · 153773 Б · result_candidate · `fa1683a9f12894d13c2fb1c9cfaa560e240a6e35c0bc191a365cef112b0051df` D0316
- `23: new-system-invariants/results/profiles.json` · 3920188 Б · result_candidate · `d72f13152f661ad15daa7e01d4652913bf227fced21671ddf5cbdddb9bf59a91` D0264
- `24: new-system-invariants/results/refinements.json` · 1728881 Б · result_candidate · `9579b7d4185f5f5fdae0875737a1f73f3ba86f3cc1b09d6aba9b7a181989439e` 
- `25: new-system-invariants/results/run.log` · 3081 Б · result_candidate · `a8023947a26a890e55a70012c933b86ea7a8b41ea29a581e2ce498933e88d830` 
- `26: new-system-invariants/results/summary.json` · 31391 Б · result_candidate · `16f482eea31aaeca1e913eee524176b6d3e2bf9dce0e5b02b96bcd3d0358cfed` 

## A0024

Теория сплетения в соционике: меморандум для независимой перепроверки · review_memo · found_readable

- `agent-researches/2026-09-14-memorandum-dlya-pereproverki-teorii-spleteniya.md` · 48865 Б · document · `cecd55196994e7fc046265e93bbd6aee13fbe9b8ae8fa02936b37c66ef3f2d55` D0252 · primary_memo

## A0025

Теория сплетения в соционике: результат и границы исследования · research_report · found_readable

- `agent-researches/2026-09-14-teoriya-spleteniya.md` · 45414 Б · document · `379ef320b63f35024d8d53e23ff6e4688d4b13dfd6afab9e7fd087901ae1dea2` D0055 · primary_markdown
- `agent-researches/2026-09-14-teoriya-spleteniya.pdf` · 147687 Б · document · `aed7c913566942ccb4d201e10ed394c0deeaf5dd36a67e74c0d18b10f8739559`  · representation

## A0026

Теория сплетения в соционике: отредактированный транскрипт доклада · transcript · found_readable

- `agent-researches/2026-09-14-transkript-doklada-teoriya-spleteniya.md` · 23308 Б · document · `6f04df667a8103b8c5214acd6a483c3f7dceb32e174bf473d70ceadbe6bd3f59`  · edited_transcript

## A0027

Двойственность тетрахотомий социона: аннуляторы и орбиты · research_report · found_readable

- `agent-researches/2026-09-15-dual-tetrachotomies.md` · 41330 Б · document · `5f95ffa211731de289fad29bc3501714295ff33999b9c553d92548ce60cdc59b` D0108 · primary_markdown
- `agent-researches/2026-09-15-dual-tetrachotomies.pdf` · 150117 Б · document · `eb61e8423cb90258ae26f4609003b79fb63c1007e7cd2ae83689a17a7091b42a`  · representation

## A0028

Теория сплетения: ментал сверху и координаты тора · research_report · found_readable

- `agent-researches/2026-09-15-spletenie-mental-i-tor.md` · 24951 Б · document · `8500df53be413124252ee3db7162c2b4b6645e6f49cd30bf8e5fbb44281cb45a` D0155 · primary_markdown

## A0029

Вычислительный пакет дополнения о сплетении и координатах тора · computational_package · found_readable

- `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip` · 19181 Б · zip · `0f76eb11454f3f1e3de6f728d26c8911c175a8dc08921aca8b06d6dce92bea09`  · archive

### `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip`

Записей: 9 · CRC: passed · 

- `0: spletenie-2026-09-15/2026-09-15-spletenie-mental-i-tor.md` · 24951 Б · document · `8500df53be413124252ee3db7162c2b4b6645e6f49cd30bf8e5fbb44281cb45a` D0155
- `1: spletenie-2026-09-15/README.md` · 3113 Б · README · `17bcaacc540ec1b3eebb74d1faf425e53627e67f92ad4533b9897d717af31d77` 
- `2: spletenie-2026-09-15/SHA256SUMS.txt` · 670 Б · document · `8245f0b7aed0654626852bac1ca81b06aa2591ec480c00db22d195516e009d07` 
- `3: spletenie-2026-09-15/results-new.json` · 8949 Б · result_candidate · `a68e286080fbd3abe84acbfd5b4f9004963ed0cff58848e8954dd527a48b744d` 
- `4: spletenie-2026-09-15/results.json` · 28448 Б · result_candidate · `b776a5d63113c348439d76ed1b62f06ee2844e5e31180f28436984e445a672e7` D0225
- `5: spletenie-2026-09-15/source-tables.md` · 6029 Б · table,document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `6: spletenie-2026-09-15/stimulus-source.md` · 5098 Б · document · `36beb5da73395ee07267257a396f0dd86d438a42614b5fbf7b388e21e8da143c` 
- `7: spletenie-2026-09-15/verify_base.py` · 6495 Б · code · `986257c82bee4173b443477d07e9cbb2577bb608752ed44e95477a60c54a790c` D0174
- `8: spletenie-2026-09-15/verify_new.py` · 2095 Б · code · `ea6c3b21b99c70d88799ab50cd495297002cbe8d14922d0e0c28ed168a609a1a` 

## A0030

Действия подгрупп социона на восьми функциях · research_report · found_readable

- M0004 · candidate_not_verified
- `agent-researches/2026-09-24-subgroup-actions.md` · 29211 Б · document · `5bcf0904f63be284dd834fc7da4cf3ee77409abfdfe748c20f21988bd65cd0fc` D0104 · primary_markdown
- `agent-researches/2026-09-24-subgroup-actions.pdf` · 119430 Б · document · `f080dcda14959fd8448efd217cf304b1375b5e97450925081350bdfae5d870b1`  · representation

## A0031

Инварианты АРП в модели А: исследовательские и дидактические задачи · research_plan · found_readable

- `agent-researches/2026-09-24-zadachi-invarianty-arp.md` · 28458 Б · document · `191adccf468bcd1b402d78086c8c7a6ddecee5e3af58b3c67cebce2d1424b08c` D0026 · task_list

## A0032

ИИ как инструмент работы с семантикой и структурой соционики: план доклада · presentation_plan · found_readable

- `agent-researches/2026-09-25-doklad-ii-v-teoreticheskoy-sotsionike-plan.md` · 29992 Б · document · `27881052cd4a7a82234ef16b86612e5d279efcf4e1ee94f2d20fd5a78fd001fe`  · draft_talk_plan

## A0033

Ядро действия на орбите и распределение тетрахотомий · research_report · found_readable

- `agent-researches/2026-09-25-orbit-kernels.md` · 33381 Б · document · `c1ab63ff3e41bc8e78c5a0a0955ac9a5b96e87512a12977facc2d7e999574150` D0234 · primary_markdown

## A0034

Вычислительный пакет ядер орбитальных действий · computational_package · found_readable

- M0004 · candidate_not_verified
- `agent-researches/2026-09-25-orbit-kernels.zip` · 155036 Б · zip · `174b8d16400edaa925005ea6c2d8029dc1db5d86b321942fdde78b0c6526d76e`  · archive

### `agent-researches/2026-09-25-orbit-kernels.zip`

Записей: 33 · CRC: passed · 

- `0: 2026-09-25-orbit-kernels.md` · 33381 Б · document · `c1ab63ff3e41bc8e78c5a0a0955ac9a5b96e87512a12977facc2d7e999574150` D0234
- `1: 2026-09-25-orbit-kernels.pdf` · 83309 Б · document · `98fce99d2c0b7d9a1f2fbe304d99b84c2b0e8366521c9fb82c594000739b3188` 
- `2: CHECKSUMS.json` · 3236 Б · manifest · `54a2edb245bffde0ba237339e0ac9c5fd438ebb9e39c3c9670968cb3dd3636fb` 
- `3: README.md` · 5171 Б · README · `e6787a3b94cbdf03926dcd89273b8c686db26a8e1a82e58bdae1720b8d00686b` 
- `4: baseline-results/dichotomies.json` · 1430 Б · result_candidate · `aaaab5a01e3c3dad739e12883d1bae8478a4a2414c79de06a4bfa2891ea91186` D0205
- `5: baseline-results/inclusions.json` · 4227 Б · result_candidate · `f54681e3be0fe3e1c2e3ecf2b970edec9c8890d2c24453f12413a8e3fdcaf698` D0309
- `6: baseline-results/manifest.json` · 386 Б · manifest,result_candidate · `e53b8ae595268e875489feaa765c60922f01775c28301f7a03f52d4f81caa730` D0286
- `7: baseline-results/multiplication.json` · 3278 Б · result_candidate · `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef` D0135
- `8: baseline-results/permutations.json` · 3255 Б · result_candidate · `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18` D0110
- `9: baseline-results/run.log` · 4788 Б · result_candidate · `0455e8fc34ac8dcddba8b16da303d3e5e5b2f97a73617cbfcd6e80f5fc29c99f` D0004
- `10: baseline-results/subgroups.csv` · 6599 Б · table,result_candidate · `4792e52bfe2b443a0ca37891c4a0be3bddc8f5ea13f46b6c64320c46d9790b4d` D0079
- `11: baseline-results/subgroups.json` · 99926 Б · result_candidate · `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4` D0163
- `12: baseline-results/summary.json` · 4382 Б · result_candidate · `02f5ef8ccd88482cd22d861212d849c0d357b20fdda717498af9b0bbc76b9930` D0003
- `13: baseline-results/tetrachotomies.csv` · 1989 Б · table,result_candidate · `cf557e9c5351b98e12496333fa091453318dd0e0f28cf1094889d207fbf14efb` D0253
- `14: baseline-results/tetrachotomies.json` · 99884 Б · result_candidate · `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e` D0212
- `15: baseline-results/type_to_relation.json` · 1093 Б · result_candidate · `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701` D0037
- `16: data/catalog.json` · 1112 Б · result_candidate · `c2c0734f8f881ce0b94e6d493cb56d8c100a6e01182a7f7561fdc6d49419f270` D0236
- `17: data/classification.md` · 4871 Б · document · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130
- `18: data/tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `19: data/tetrachotomies-source-text.md` · 137983 Б · document · `ff443aea50617f80f703cf96abd525d40ef905356d9fade44a19b063554e3da5` D0317
- `20: results/all_140_tetrads.csv` · 40731 Б · table,result_candidate · `cd53707962ded183277f8632ed769294fed41097e8e78ea4443ab4f466971087` D0248
- `21: results/all_orbit_profiles.json` · 98951 Б · result_candidate · `7d89c9ccb3967963bfb8a3885ccaee4a33e7d24818962a4fba2e4a182d7a3421` D0146
- `22: results/checks.json` · 475 Б · result_candidate · `ab931af39bdc0cead8bc6a3207186c63ebb4d2972bccf69cdc7bd3d3a3cd5934` D0207
- `23: results/diagonal_D8.json` · 3961 Б · result_candidate · `1610e6c5b94f18bbda96eb971c1801f9729bb98e4ebc9da1b913d4e7e5c120e0` D0022
- `24: results/formula_groups.json` · 431 Б · result_candidate · `0c72e06a9a3e2c4747e2c530de3ee42677e855efaeda60d211e146fb0b1ec702` D0010
- `25: results/input_sha256.json` · 1662 Б · result_candidate · `6261fe25b81eb70bfe5b2dc21d670b332fb02fe830314b510d56fc052b594760` D0112
- `26: results/nality_fiber_product.json` · 3137 Б · result_candidate · `ecebc02f8f55203b9475ad358bcf3e2646dfbd325f2e071188963d83e55468cb` D0292
- `27: results/point_stabilizer_rule.json` · 223 Б · result_candidate · `ee706554efa304a32854d58d4143e7120de270af4f630227696c327ceaddec8f` D0298
- `28: results/run.log` · 508 Б · result_candidate · `a97a95a31f8d71e65461bf56e4429a75a879b3af7e4c957b0963ff4548865e2f` D0203
- `29: results/subgroup_incidence.json` · 17677 Б · result_candidate · `0ecb2168feb83cf813b8dae45663acb455b2ce32fb5d3fb5242febc9921a2721` D0017
- `30: src/analyze_kernels.py` · 7167 Б · code · `d09d1df4ebf78013a245790de47cfdd5b2bc6e41cbdd29923ee645e44912e7c1` D0257
- `31: src/recompute_baseline.py` · 12807 Б · code · `923b1436a70e0127f050573a19b7e4ff8bec92abd3e90e8ab4d3978ebe163f88` D0168
- `32: src/report.py` · 29869 Б · code · `3deff7338e8de523f21bb7500ab0d508e9cbca6a33fd35f553f588c1a03518a0` D0064

## A0035

Дихотомические инварианты и подгруппы 8T9 · research_report · found_readable

- `agent-researches/2026-09-29-dichotomy-formalization.md` · 44661 Б · document · `82bd59a3177427f5e364d992e4cc76211b1286d3becc8a8ea8a022b132f7faab` D0153 · primary_markdown

## A0036

Вычислительный пакет дихотомических инвариантов и подгрупп 8T9 · computational_package · found_readable

- M0005 · inputs_absent_from_scope
- `agent-researches/2026-09-29-dichotomy-formalization.zip` · 1497740 Б · zip · `48188889b0e35db26bc91aaf753f425f4106dc13760025076ecabc6e44f23403`  · archive

### `agent-researches/2026-09-29-dichotomy-formalization.zip`

Записей: 34 · CRC: passed · 

- `0: 2026-09-29-dichotomy-formalization/2026-09-29-dichotomy-formalization.md` · 44661 Б · document · `82bd59a3177427f5e364d992e4cc76211b1286d3becc8a8ea8a022b132f7faab` D0153
- `1: 2026-09-29-dichotomy-formalization/2026-09-29-dichotomy-formalization.pdf` · 116335 Б · document · `8b55825f134efe70fc55e698e31c4549bc76ed43c4c9437fa2bdf7e64e69cdb5` 
- `2: 2026-09-29-dichotomy-formalization/CHECKSUMS.json` · 3299 Б · manifest · `33d34e01c9ceb4d3ee0d7775dc1d8dc2ffe4a750298d891863b5668f1e57b3ba` 
- `3: 2026-09-29-dichotomy-formalization/README.md` · 2973 Б · README · `b30071a905feddcb893a1e9f856b6d0c0217ba396b993d8044a6298ffb144724` 
- `4: 2026-09-29-dichotomy-formalization/data/author-formulae.md` · 69611 Б · document · `6fe186314479aa49beee9078f93adb0babdb0dc478b049554530e0369c7dc4d7` D0129
- `5: 2026-09-29-dichotomy-formalization/data/multiplication.json` · 3278 Б · result_candidate · `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef` D0135
- `6: 2026-09-29-dichotomy-formalization/data/permutations.json` · 3255 Б · result_candidate · `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18` D0110
- `7: 2026-09-29-dichotomy-formalization/data/subgroups.json` · 99926 Б · result_candidate · `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4` D0163
- `8: 2026-09-29-dichotomy-formalization/data/tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `9: 2026-09-29-dichotomy-formalization/data/terminology-draft.md` · 51450 Б · document · `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf` D0315
- `10: 2026-09-29-dichotomy-formalization/data/tetrachotomies.json` · 99884 Б · result_candidate · `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e` D0212
- `11: 2026-09-29-dichotomy-formalization/data/type_to_relation.json` · 1093 Б · result_candidate · `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701` D0037
- `12: 2026-09-29-dichotomy-formalization/originals/author-formulae.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006
- `13: 2026-09-29-dichotomy-formalization/originals/tables.md` · 7250 Б · table,document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `14: 2026-09-29-dichotomy-formalization/originals/terminology-draft.md` · 51450 Б · document,input · `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf` D0315
- `15: 2026-09-29-dichotomy-formalization/results/affine_coordinate_anf.json` · 2878 Б · result_candidate · `45049a3652294dad44e51bc3cea6f3bd5cad4ee2ff104f7ba9dd69c23662eca2` 
- `16: 2026-09-29-dichotomy-formalization/results/affine_realization.json` · 3122 Б · result_candidate · `d25bb436a4fb36a50ff64ae96decf153978ce29da5192f6f6d1334a5d3547dda` 
- `17: 2026-09-29-dichotomy-formalization/results/central_extension.json` · 1206 Б · result_candidate · `65221367bf54672999bd126ad25786ab1794805a25c9146b8a2db4898adcfa69` 
- `18: 2026-09-29-dichotomy-formalization/results/character_basis.json` · 1059 Б · result_candidate · `83a3d11ebb57f85ff0df357281be7d0f8566aabcd9ace020877f8f5a71ed416b` 
- `19: 2026-09-29-dichotomy-formalization/results/checks.json` · 566 Б · result_candidate · `575574f84565ccb351bad82d07ce6c5668473b1e2aedf5c3399473ee98b1cd6a` 
- `20: 2026-09-29-dichotomy-formalization/results/coset_tetrad_links.json` · 16076 Б · result_candidate · `4cd692661560654f571592c87a4d9cf17b7f4e190248807820ef5fbbb3760651` 
- `21: 2026-09-29-dichotomy-formalization/results/formula_profiles.json` · 21284 Б · result_candidate · `10690c334df42926745fafdf01df79edda7ec95a8fa857cbe87230a40b0e5cf9` 
- `22: 2026-09-29-dichotomy-formalization/results/incidence_quotient_actions.json` · 10524 Б · result_candidate · `78bcb4df82a37753ee4fb6156c8c0344abab1e889565f7eafc8a722b7265ecf7` 
- `23: 2026-09-29-dichotomy-formalization/results/left_actions.json` · 50863 Б · result_candidate · `e543a6f01caf8ac915c73a33f24e02d7a4e3ea45ec338a41b48c2f2cd736ce8c` 
- `24: 2026-09-29-dichotomy-formalization/results/orbital_profiles.json` · 22323 Б · result_candidate · `9911e4fbcf18090a217a4875310a76f09d4ecdb62c850667bfeb48f205361dc8` 
- `25: 2026-09-29-dichotomy-formalization/results/representation_profiles.json` · 3660 Б · result_candidate · `55f780366c91b256c8df1d92376c093033ec9e5a664e763df887285604458268` 
- `26: 2026-09-29-dichotomy-formalization/results/run.log` · 6039 Б · result_candidate · `99dd5dbd6504901dc5f33072e767df31e78db8a56d594113e69f397f7569f249` 
- `27: 2026-09-29-dichotomy-formalization/results/source_extraction.json` · 2721 Б · result_candidate · `311ed8a7a9bb1462e40d0baf24e847646ab0126ad09608fcea35dc2911bfb954` 
- `28: 2026-09-29-dichotomy-formalization/results/summary.json` · 679 Б · result_candidate · `3b9a4c76618acb1ae85ed1087aab183509e4591da23e263f914259abe055049e` 
- `29: 2026-09-29-dichotomy-formalization/results/trait_product_table.json` · 14354 Б · table,result_candidate · `a0aaad6f6f8e7324cf81533f07925bc4fd6d14c3933af9d434e5d7d20aa91f95` 
- `30: 2026-09-29-dichotomy-formalization/results/two_dimensional_representations.json` · 8696 Б · result_candidate · `2f7dabfcb8854f61727c850978022ae34d9f6ca4c742b10db6ba1c208d1ea746` 
- `31: 2026-09-29-dichotomy-formalization/src/analyze.py` · 17357 Б · code · `0b664fab8995d184fdd4bc999b79ed40a6c533a76eb05ba6f4ea35cf98401391` 
- `32: 2026-09-29-dichotomy-formalization/src/pdf-header.tex` · 408 Б · document · `4900ac27d100a92a6b3791c08874d467ed7bc59fba648b062895c08d03f0c9fa` 
- `33: 2026-09-29-dichotomy-formalization/src/report.py` · 41300 Б · code · `ccaaa6d54b616a841a426b4e0ac8045c4752fe72984d4840b069393ab25eccba` 

## A0037

От матрицы Адамара к группе перестановок модели А · research_report · found_readable

- `agent-researches/2026-09-29-fraktal-H16-i-gruppa-8T9.md` · 19781 Б · document · `113a2e92b4752b365eef89dacaf4ff0a40a5f742c2773c5808f6d9b0b0de99e3` D0021 · primary_markdown

## A0038

Проверяемый пакет H16 и 8T9 · computational_package · found_readable

- `agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip` · 94037 Б · zip · `643509fa97da13a5e835c767938d520e115af563cc62996bd3f7d6871be272fe`  · archive

### `agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip`

Записей: 6 · CRC: passed · 

- `0: README.md` · 1093 Б · README · `12fad3bf68df8b8652041f0020e7325865e77d64660387076b07f4fbb9d422a0` 
- `1: 2026-09-29-fraktal-H16-i-gruppa-8T9.md` · 19781 Б · document · `113a2e92b4752b365eef89dacaf4ff0a40a5f742c2773c5808f6d9b0b0de99e3` D0021
- `2: 2026-09-29-fraktal-H16-i-gruppa-8T9.pdf` · 81215 Б · document · `56408c862d39c0b1df72bd91302cee30d8e375a9fe29516cae44c6ed3a49249d` 
- `3: 2026-09-29-fractal-8T9-check.py` · 9352 Б · code,result_candidate · `b4d2d79b20cd81609584f1a96e038ab964c42196588c48ddccc3069906f992a6` D0218
- `4: 2026-09-29-fractal-8T9-results.txt` · 2871 Б · document,result_candidate · `cc0c8af1ad11ac4ef7549396934447604461eaf0042f5f39300b297da7adde7c` 
- `5: project_sources/09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0039

Чётность функций, действие 8T9 и связь группы отношений с признаками Рейнина · research_report · found_readable

- `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md` · 26918 Б · document · `3ca8d59bcbfe3a6d5a3ed7a4e26849ad37633917cd5594a061a51f250621e878` D0063 · primary_markdown

## A0040

Вычислительный пакет чётности функций и моста E16–8T9 · computational_package · found_readable

- `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip` · 90298 Б · zip · `8e4bb402b7ef7b2e5970a44a8c842e772f6de0b9ebc90208934743f4f024f961`  · archive

### `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip`

Записей: 8 · CRC: passed · 

- `0: research_8t9_2026-09-29/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md` · 26918 Б · document · `3ca8d59bcbfe3a6d5a3ed7a4e26849ad37633917cd5594a061a51f250621e878` D0063
- `1: research_8t9_2026-09-29/2026-09-29_8T9-chetnost-funkciy-i-most-E16.pdf` · 71021 Б · document · `659361c735bb9abe9c4b6dd99292f5541ba9900e0e265638400995a88caa94e8` 
- `2: research_8t9_2026-09-29/README.md` · 2002 Б · README · `8522dea8fa552d613c5b6b5c7bf9a5203e8ff120c8e209bb7eb48fd8235564a0` 
- `3: research_8t9_2026-09-29/analyze.py` · 15428 Б · code · `1481945d4b4b3c246d8bf98102eea8d4f967645b721c6167525a40de3c448580` 
- `4: research_8t9_2026-09-29/manifest.json` · 1106 Б · manifest · `5566875f40497290183c2261cc68c8c9f76198e6bcb1502c84454767872bd3a3` 
- `5: research_8t9_2026-09-29/results/results.json` · 9174 Б · result_candidate · `a7b5fb70fccedc8e5ead63ad0f9cff6c6194416aa3ce47ec9c7442be1b42a9b3` 
- `6: research_8t9_2026-09-29/results/traits.csv` · 742 Б · table,result_candidate · `fc3d1235f618edb2b0fe6596fc240cf7d51d4fd654c45f4380e824ab21aa28c7` 
- `7: research_8t9_2026-09-29/source/markdown_tables.md` · 7250 Б · table,document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0041

Первый формальный слой: эквивариантная алгебра признаков на 8T9 · formalization_report · found_readable

- `agent-researches/FORMALIZATION research` · 9953 Б · other · `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c` D0313 · byte_identical_copy_name_variant
- `agent-researches/FORMALIZATION.md` · 9953 Б · document · `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c` D0313 · primary_report
- `formalization/equivariant-8T9/FORMALIZATION.md` · 9953 Б · document · `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c` D0313 · byte_identical_copy

## A0042

Код и тесты эквивариантной алгебры признаков 8T9 · computational_package · found_readable

- `formalization/equivariant-8T9/2026-09-29-fractal-8T9-check.py` · 9352 Б · code,result_candidate · `b4d2d79b20cd81609584f1a96e038ab964c42196588c48ddccc3069906f992a6` D0218 · computational_package
- `formalization/equivariant-8T9/FORMALIZATION.md` · 9953 Б · document · `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c` D0313 · computational_package
- `formalization/equivariant-8T9/equivariant.py` · 2992 Б · code · `38b36f06fc2a63564138c4c17f45f6b85422c16d173acf5edc617e3c0ad22ddb`  · computational_package
- `formalization/equivariant-8T9/project_sources/09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169 · computational_package
- `formalization/equivariant-8T9/test_equivariant.py` · 4395 Б · code · `db5cc3f7aa8a11886e4f29496c4881dc87fe79ab6d77cffd0cb719628501977f`  · computational_package

## A0043

Аудит соответствия авторских определений и формул дихотомий · audit_bundle · found_readable

- M0005 · inputs_absent_from_scope
- `audits/aspect-pattern-checks.json` · 454 Б · result_candidate · `eb2525cecf71092bb4db364a512e19033a506218e59ead192f3937e9c49ea905`  · machine_readable_frozen_checks
- `audits/dichotomy-definitions-and-corrections.md` · 9156 Б · document · `8569d903331ed1b3dac4cbad3bcd2e1bee9649067fca7676fea5b212e0a48a24`  · audit_report
- `audits/dichotomy-source-audit.json` · 73279 Б · result_candidate · `4822097f336759bdab88582dff84bbbf01abc8f646e4b00ba6352c4477f05943`  · machine_readable_baseline_results

## A0044

Каталог 170 дихотомических и тетрахотомических инвариантов · readable_results_catalogue · found_readable

- M0002 · partial_candidate
- `agent-researches/catalogue.md` · 44707 Б · document · `062e77004a8c3858a5fe5e4b98995879baeeaacd38700c869e77714c625969bb`  · readable_results_export

## A0045

Логическая формализация инвариантов АРП — черновик · draft_formalization · found_readable

- `agent-researches/chernovik-logicheskaya-formalizatsiya-arp.md` · 43037 Б · document · `e7a29e5d803e926c453d869557029da8d81ff5394126083ad9abb7eabd6a9a14` D0288 · draft

## A0046

Система дихотомий Гуленко—Ньюмана: формальная реконструкция · source_based_reconstruction · found_readable

- `agent-researches/formalizaciya-sistemy-gulenko-nyumana.md` · 19885 Б · document · `6741da69bae596efd60ae98f72693315d63728ad62a7c2b902c9232b40543c87` D0121 · reconstruction_report

## A0047

Инварианты дихотомий и тетрахотомий: формальное описание и полнота · finite_classification_report · found_readable

- M0002 · partial_candidate
- `agent-researches/invariants-dichotomies-tetrachotomies.md` · 42036 Б · document · `0ba2210154d70ea1eb7668aea5fa84e741d500a2819db25e643410b4c48e6227` D0009 · primary_report

## A0048

Соответствие 35 тетрахотомий Рейнина и Тенсера—Минаева · correspondence_report · found_readable

- `agent-researches/sootvetstvie-35-tetrahotoimij-reinina-tencera-minaeva.md` · 13574 Б · document · `4339315bd64bb2fc9d49529ff75ca39c9038fe25369b056602748b54b1713515`  · primary_report

## A0049

Инварианты восьми тетрахотомий с +/− и ?/! · finite_formula_catalogue · found_readable

- `agent-researches/tetrad-invariants-positivism-questimity.md` · 17395 Б · document · `66b2d28dab9d65914014c9b59dfc7ba80c43b7ac277e04b6f83cfde5d1f486cc` D0120 · primary_formula_catalogue

## A0050

Октохотомии социона: классификация и инварианты моделей А · finite_classification_report · found_readable

- M0003 · resolved_found
- `agent-researches/2026-09-06-octochotomies.md` · 106763 Б · document · `b117ba1a1432ac78c6e676a7e8645baf1ee65303db762e5dd0574b46a353b3de` D0213 · primary_report

## A0051

Зеркальные инварианты 2→4 в пространствах Рейнина и Тенсера—Минаева · research_report · found_readable

- `agent-researches/2026-09-06_tetrahomii_plus-minus_questimity_TM.pdf` · 146878 Б · document · `a88f89036bf9259f40aadc9df0e4a4499ae4e6f2b1008129d60b26d8bbe7e073`  · representation
- `agent-researches/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4.md` · 15099 Б · document · `08238e0812d13f814f930e4ba3f213022c941b0b53224fd9178f2984ee689c87` D0007 · primary_report

## A0052

Формулы 16 тетрахотомий Рейнина и Тенсера—Минаева · finite_formula_catalogue · found_readable

- `agent-researches/2026-09-06_formuly-16-tetrahotoimij-reinin-tm.md` · 28551 Б · document · `ebe68fc81171b8346bd6eff2dc09da5e864318813c3b9fc86566bd8e339b6f8c`  · primary_formula_report

## A0053

Финальный инструментарий и методология формализации инвариантов модели А · research_report · found_readable

- `agent-researches/2026-09-29_finalnyj_instrumentarij_formalizacii_invariantov.md` · 50541 Б · document · `83bfef588f2182f2b97b5e757ca5482746b6c8f8692a3de2c58c2856fdae121d`  · research_text

## A0054

Дополнительный циклический инвариант процесса/результата · research_report · found_readable

- `agent-researches/2026-09-30-pc-rz-additional-tacts.md` · 4941 Б · document · `6012739ce225be2c423c9e2f68ad1992d18586cdbdbcce590168d1f032b1c505` D0109 · research_text

## A0055

Аудит формализации связи признаков Рейнина с моделью А · research_report · found_readable

- `agent-researches/2026-09-30_audit_formalizacii_reinin_model_A.md` · 63216 Б · document · `bd3080023fd28ca562833e77e40f9f45571083593c973887acfe80c28c302bb9` D0226 · research_text

## A0056

Архив: 2026-09-30_reinin_model_A_audit_python · research_package · found_readable

- `agent-researches/2026-09-30_reinin_model_A_audit_python.zip` · 166159 Б · zip · `b176b43d807e2586b6fe7d06542e8be6152ee18d8d46531504dfeeb7c597294c`  · archive

### `agent-researches/2026-09-30_reinin_model_A_audit_python.zip`

Записей: 33 · CRC: passed · 

- `0: audit_reinin_package/2026-09-30_audit_formalizacii_reinin_model_A.md` · 63216 Б · document · `bd3080023fd28ca562833e77e40f9f45571083593c973887acfe80c28c302bb9` D0226
- `1: audit_reinin_package/README.md` · 4423 Б · README · `9eb3df1c1bcd44ce588013df86a75f62c8df2c917d34b6efd56819399f4a57bd` 
- `2: audit_reinin_package/data/aspecton.csv` · 295 Б · table,result_candidate · `563f2542e78d256890649cec517df53757e7d526c757a622fb4cf67d125124b6` 
- `3: audit_reinin_package/data/functionon.csv` · 270 Б · table,result_candidate · `fc49d3f5bc443214aab9886b376eb9fb4863770445b4b64d7221833bdd75fd6a` 
- `4: audit_reinin_package/data/input_manifest.json` · 1687 Б · manifest · `643499ed836d440afb63269775d24f77bce41f337bd6283a08192f29020f5277` 
- `5: audit_reinin_package/data/model_a.csv` · 790 Б · table,result_candidate · `27c73f1efc4059ca65d2e939a229c5951d6002c710ab8ac98fdc5c91e22f88ed` D0045
- `6: audit_reinin_package/data/reinin.csv` · 998 Б · table,result_candidate · `f33f431de0e5116c49f73042515d0dac2c100eec65656e47d72e37cd943b6eeb` D0303
- `7: audit_reinin_package/data/relations.csv` · 646 Б · table,result_candidate · `a88ceed673b0e6ce17f0a2c73088a69acb804e04f3f67853ec5c9238c122d337` 
- `8: audit_reinin_package/data/source_formulae.json` · 1754189 Б · result_candidate · `0f17d6c48f9f4fbde3301db6de8d1ad8cbcc8357a19e4322a3c534329aa9be92` 
- `9: audit_reinin_package/results/8T9_identification.json` · 664 Б · result_candidate · `1a398c6a10537a63dcd6ca88af9c8d6277b042150a67105dba023a9d9b7cae0f` 
- `10: audit_reinin_package/results/all_15_octochotomies.json` · 8497 Б · result_candidate · `fa9e5c855d24d66b8b33df8195bdfb484a797dcac5b300db71cfa2560690440a` 
- `11: audit_reinin_package/results/all_35_tetrachotomies.json` · 191547 Б · result_candidate · `b39a7cca0103f5ad8d0cf45caa5bdd8c2f1ec39999a74ef688c52557b98e76d6` 
- `12: audit_reinin_package/results/atomic_search.json` · 22424 Б · result_candidate · `81530ee5c92e54a88e093facb1b21d9c1bccdbaad29cbae963d219de90229adb` 
- `13: audit_reinin_package/results/canonical_incidence.json` · 6453 Б · result_candidate · `63ccd0465e47e810d204dc52e4bca84a067226d5bf38d4af13aefb8eb3c8acf8` 
- `14: audit_reinin_package/results/central_cocycle.json` · 1327 Б · result_candidate · `a7056e9ed80beb724b2d3536772f9669481422c45e5c4d39c72af7cb6ffcaa81` 
- `15: audit_reinin_package/results/generation4_cycle.json` · 3016 Б · result_candidate · `2460fdad142f4e89ced7f82ec2a6d548ef155ce8e6c93dc697d7971752d8feb5` 
- `16: audit_reinin_package/results/generation4_partitions.json` · 13888 Б · result_candidate · `9b48739cc97c922981d89abf8f23f34ed9a980420e9bdbdb154ea84e3c762cbb` 
- `17: audit_reinin_package/results/group_and_traits.json` · 58754 Б · result_candidate · `842c3196aa2df9f1c8b6e44cf1da478fd61963e5aed337e73592ff2907591fbe` 
- `18: audit_reinin_package/results/hadamard_matrices.json` · 14058 Б · result_candidate · `d6b6888e241494c9d010296ec0d09f2929bebd8e6de4a4e00409cea3d8cbd44a` 
- `19: audit_reinin_package/results/identities.json` · 475 Б · result_candidate · `62f21d1498ddd670380fc72cc841c82892a3002959d652915322c016ee9c7e0e` 
- `20: audit_reinin_package/results/label_discrepancies.json` · 20854 Б · result_candidate · `2d5ff5c7882562443ec93d76a99b330457ae616e6a97ae907b839c70d89d5783` 
- `21: audit_reinin_package/results/mirror_system.json` · 5323 Б · result_candidate · `a157b74134ae35c525ef0b089af6beb25b49cb8a9d0ce8730275a134da02b57e` 
- `22: audit_reinin_package/results/presentation.json` · 333 Б · result_candidate · `c34eb6264043ba872f60cb3eae44cf1d9fdec5f24da99a00e2353999e4ca196b` 
- `23: audit_reinin_package/results/search_summary.json` · 2170 Б · result_candidate · `de591904a9bee8eba4d09802786900c57c9feb352d394577d27556741cc12a52` 
- `24: audit_reinin_package/results/source_blocks.json` · 99027 Б · result_candidate · `3ec7d317e567cdb37aa7b0ec64bf158a30a0d92615cdf2fc41bd1efd27829ee5` 
- `25: audit_reinin_package/results/source_discrepancies.csv` · 18662 Б · table,result_candidate · `043fb5c0e013466e4e2ab2023da56760b1785ecc5db69c28dbc0cd0cff989f7b` 
- `26: audit_reinin_package/results/source_formula_audit.json` · 1758038 Б · result_candidate · `e008f7831517a67289357a3beb6e555ecf58fbb1bd7cbbd5ab7502514026e653` 
- `27: audit_reinin_package/results/source_summary.json` · 558 Б · result_candidate · `7f7a215b5d1b88702a159c413a9863ab2ec07db6e3ee1e9956b974cc72bd4640` 
- `28: audit_reinin_package/results/subgroups.json` · 25592 Б · result_candidate · `6355076ae0ac864d056d281758dfe9115604c9e2e93855360bbb713503af87b2` 
- `29: audit_reinin_package/results/summary.json` · 335 Б · result_candidate · `06f03e05c11b56c222811e6eca8d286426f6a3ac5a18f2927722dbc70109bbf1` 
- `30: audit_reinin_package/src/audit.py` · 20577 Б · code · `0b174a3b1d9ebc9e3b88e573d517705499d60ad70ebcaba4b16f8f7dab155f70` 
- `31: audit_reinin_package/src/audit_labels.py` · 2964 Б · code · `b89adc5f995368ff5e0d1c9fc1a5d62099e0915be5c621fae5eeafbe0ecf093e` 
- `32: audit_reinin_package/src/audit_sources.py` · 3537 Б · code · `ab7e8e332a26e3ec8942fe03d889e89259dd006b8ae1613246869ab5dda37516` 

## A0057

Четыре core-free стабилизатора и четыре маркированных действия 8T9 степени 8 · research_report · found_readable

- `agent-researches/2026-10-01_8T9-four-corefree-actions.md` · 39809 Б · document · `eba050c0bf399d5c0989317c3b594f0b1446b8d6f52bafdf9707c4ed554b474a` D0291 · research_text

## A0058

Архив: 2026-10-01_8T9-four-corefree-actions · research_package · found_readable

- `agent-researches/2026-10-01_8T9-four-corefree-actions.zip` · 32016 Б · zip · `6037efd44f2d0ea41577d65ef5c14b6c2c8476dd8dc67bb5255dc3b04753e5c8`  · archive

### `agent-researches/2026-10-01_8T9-four-corefree-actions.zip`

Записей: 21 · CRC: passed · 

- `0: 2026-10-01_8T9-four-corefree-actions/` · 0 Б · directory · `—` 
- `1: 2026-10-01_8T9-four-corefree-actions/src/` · 0 Б · directory · `—` 
- `2: 2026-10-01_8T9-four-corefree-actions/src/analyze_four_actions.py` · 17527 Б · code · `fd2af3a0c9e254244b6033848976bb64ee600e352e96915d5d2b021664f2f4c5` 
- `3: 2026-10-01_8T9-four-corefree-actions/input/` · 0 Б · directory · `—` 
- `4: 2026-10-01_8T9-four-corefree-actions/input/intertype_permutations.csv` · 782 Б · table,input · `f421f39e97f2fa2c9715ba83b2a3195dde4c92f0fffe66d4fa5a5d1654306306` D0306
- `5: 2026-10-01_8T9-four-corefree-actions/checksums.sha256` · 1586 Б · manifest · `cac83902af7f2e9e7816b8775a300b8ab179bc67c9e0be867890324af24baee0` 
- `6: 2026-10-01_8T9-four-corefree-actions/results/` · 0 Б · directory · `—` 
- `7: 2026-10-01_8T9-four-corefree-actions/results/action_generators.csv` · 1299 Б · table,result_candidate · `a5f24a6ab68bab41315131acf7f0a92ef4f2553db27b034e8f558c482952acd4` 
- `8: 2026-10-01_8T9-four-corefree-actions/results/stdout.txt` · 702 Б · document,result_candidate · `b2356c1970c7a4886d70cd242e9987d02791ac1e9f60869a7300947954988215` 
- `9: 2026-10-01_8T9-four-corefree-actions/results/nonfaithful_central_stabilizers.csv` · 235 Б · table,result_candidate · `f53a69e8b8f4f2c42f5b1a317101b933f74f9aea27e591545b08c065f3590052` 
- `10: 2026-10-01_8T9-four-corefree-actions/results/other_model_audit.csv` · 1999 Б · table,result_candidate · `ce838781baa34fbdccfddcb217f0367bb8c557777e6232595c98671eff4bb482` 
- `11: 2026-10-01_8T9-four-corefree-actions/results/character_descent.csv` · 2082 Б · table,result_candidate · `37a1a6ecf3a55cf125bab8709aa516a857c669875c757a6433ad6b9f64d04d8f` 
- `12: 2026-10-01_8T9-four-corefree-actions/results/corefree_character_K4.svg` · 4874 Б · graphic,result_candidate · `8aef23a331184603f731864b5c2132e142ee9392a349b98cb62247febde9a415` 
- `13: 2026-10-01_8T9-four-corefree-actions/results/corefree_character_K4.dot` · 851 Б · graphic,result_candidate · `6dd8c556721c48d79c9c2f3a83b54229b384084246e4b5fd04afac2b8d7d14b9` 
- `14: 2026-10-01_8T9-four-corefree-actions/results/permutation_characters.csv` · 3753 Б · table,result_candidate · `0b964fadaa3c793db23385e512836e86fa15498bde7fc4e701ba015d3af010d5` 
- `15: 2026-10-01_8T9-four-corefree-actions/results/results.json` · 8193 Б · result_candidate · `4a14fcc3ca0d8fa1ed618376bb1e325cbdd465c97a6e0fe72c353bba67b28fdc` 
- `16: 2026-10-01_8T9-four-corefree-actions/results/character_action_incidence.csv` · 364 Б · table,result_candidate · `af6c41cd6b00a2d7dfac89ea4526c0433959e2e76d3a90c53fb095b70d75e6cb` 
- `17: 2026-10-01_8T9-four-corefree-actions/results/induced_automorphism_generators.csv` · 1141 Б · table,result_candidate · `69c358ae549058b5b804b3efc44ff1b450ed96f3aa9176c8c3c81480543ffd63` 
- `18: 2026-10-01_8T9-four-corefree-actions/results/action_summary.csv` · 1298 Б · table,result_candidate · `8f81f13ffc6cf613fcf54c4fbc2026c3cff615c6f1da1db1a707333e90d617a0` 
- `19: 2026-10-01_8T9-four-corefree-actions/2026-10-01_8T9-four-corefree-actions.md` · 39809 Б · document · `eba050c0bf399d5c0989317c3b594f0b1446b8d6f52bafdf9707c4ed554b474a` D0291
- `20: 2026-10-01_8T9-four-corefree-actions/README.md` · 1151 Б · README · `d4dc4f2966e1e0658e484fa9c0e764abadf343b576b77a5938005edfed863822` 

## A0059

8T9 как перестановочная группа функций модели А: воспроизводимый паспорт · research_report · found_readable

- `agent-researches/2026-10-01_8T9-permutation-passport.md` · 41348 Б · document · `bc7b7629f9d491a5b44136e6936655d6802190ef6c2424b2de0068e87d3c805f`  · research_text

## A0060

PDF: 2026-10-01_8T9-permutation-passport · research_document · not_assessed

- `agent-researches/2026-10-01_8T9-permutation-passport.pdf` · 652381 Б · document · `471c74ed58cb016c02b5adb5b5fbb6bbce28f139aa10ed610863abcf63e82085`  · pdf_document

## A0061

Архив: 2026-10-01_8T9-permutation-passport · research_package · found_readable

- `agent-researches/2026-10-01_8T9-permutation-passport.zip` · 1150878 Б · zip · `d11d91f89f74a072aafde8709e0904e9d730cc6d61fa0378ace9f587a1d05aa1`  · archive

### `agent-researches/2026-10-01_8T9-permutation-passport.zip`

Записей: 43 · CRC: passed · 

- `0: 2026-10-01_8T9-permutation-passport/` · 0 Б · directory · `—` 
- `1: 2026-10-01_8T9-permutation-passport/checksums.sha256` · 3204 Б · manifest · `fcfc3ac2032abe32ecbb950c0ea587c765771ea0b3b9612c58441a342d8a9afa` 
- `2: 2026-10-01_8T9-permutation-passport/notes/` · 0 Б · directory · `—` 
- `3: 2026-10-01_8T9-permutation-passport/notes/previous_report_2026-09-29.md` · 26918 Б · document · `3ca8d59bcbfe3a6d5a3ed7a4e26849ad37633917cd5594a061a51f250621e878` D0063
- `4: 2026-10-01_8T9-permutation-passport/notes/arp4_audit_2026-09-30.md` · 8227 Б · document · `9005c5c94207952b55c1287ff50e4e5c6dc993326fc10e1beafd8ce4ec06b260` D0165
- `5: 2026-10-01_8T9-permutation-passport/2026-10-01_8T9-permutation-passport.pdf` · 602934 Б · document · `4f6b7cbaf8841c43266915d841a6283f18ad0d53e0481b8636bc066948116d3a` 
- `6: 2026-10-01_8T9-permutation-passport/README.md` · 2518 Б · README · `9a181633cc1665aeedd58290cc2799452e1725728d6e621dae265f72d279cada` 
- `7: 2026-10-01_8T9-permutation-passport/src/` · 0 Б · directory · `—` 
- `8: 2026-10-01_8T9-permutation-passport/src/analyze_8t9.py` · 24615 Б · code · `1e7132a0448aa2697830bdcad64c05b80bbfadacf1c24d647f7a46004f1ed8d9` 
- `9: 2026-10-01_8T9-permutation-passport/src/__pycache__/` · 0 Б · directory · `—` 
- `10: 2026-10-01_8T9-permutation-passport/src/__pycache__/analyze_8t9.cpython-313.pyc` · 61574 Б · other · `ecf8a05054be55eed04ecf07f32e57fb653c04495d7c4bb1349ec4e15056ca2d` 
- `11: 2026-10-01_8T9-permutation-passport/src/__pycache__/make_extra_outputs.cpython-313.pyc` · 6124 Б · result_candidate · `37b8ee58c2daf095f1c61513f502c752fcae4e92af52f5106f24d1ea67892315` 
- `12: 2026-10-01_8T9-permutation-passport/src/make_extra_outputs.py` · 3006 Б · code,result_candidate · `be1c750c0dc10faf1abb9aa8d4aa3fc7ed80372aba39d12c89f8785e6c7c2ca1` 
- `13: 2026-10-01_8T9-permutation-passport/results/` · 0 Б · directory · `—` 
- `14: 2026-10-01_8T9-permutation-passport/results/orbitals.csv` · 417 Б · table,result_candidate · `d94fe7e8f70259e1ca3f01464e081bb9f75e67af06c43b98a4337bb6462683ff` 
- `15: 2026-10-01_8T9-permutation-passport/results/arp4_verification_2026-09-30.json` · 4926 Б · result_candidate · `1b66d31d52d18e6d085d5dffa378d8ee6bb4c0588de581eb6070d3a784ee49bf` D0031
- `16: 2026-10-01_8T9-permutation-passport/results/reproduce_analyze_stdout.txt` · 335 Б · document,result_candidate · `a4003cff23767b990926aa348d56e51306e0302c512952a4ae463f3630fa96c5` 
- `17: 2026-10-01_8T9-permutation-passport/results/conjugacy_classes.csv` · 858 Б · table,result_candidate · `6518bb83e4c369b65ce200ebcf85ea18aeef01ffc40a0e0e57d8901df3bcdaf1` 
- `18: 2026-10-01_8T9-permutation-passport/results/subgroup_lattice.dot` · 2569 Б · graphic,result_candidate · `fdc4d045beb03a463b75c28fd61f6a722caef7036b3ae8e99f1c3de8a6ca2b86` 
- `19: 2026-10-01_8T9-permutation-passport/results/permutation_character.csv` · 423 Б · table,result_candidate · `64d8fb83a5125241c20ecccac9011ff25d8c43a6b52852c86fdb93ebef80e948` 
- `20: 2026-10-01_8T9-permutation-passport/results/reproduce_extra_stdout.txt` · 25 Б · document,result_candidate · `95f70d6ca103716bdcfdea5c3e2bd312f763a167ab63a6353432faa1c213bf2c` 
- `21: 2026-10-01_8T9-permutation-passport/results/alternative_degree8_actions.csv` · 364 Б · table,result_candidate · `10fe195f1fa18a2445fb43359242c4c13354748afcb29ca2fd754e079dfb1529` 
- `22: 2026-10-01_8T9-permutation-passport/results/schreier_positions_E_I_D.dot` · 441 Б · graphic,result_candidate · `3f3d3bc651b89aba02065ffd4ef227ec1eda3e66b6f208b755b7f473977315a8` 
- `23: 2026-10-01_8T9-permutation-passport/results/subgroups.csv` · 4169 Б · table,result_candidate · `3294f353ce51260f652187ad2fb91d09459aba92e263dc27e64d04defcbfbb82` 
- `24: 2026-10-01_8T9-permutation-passport/results/block_systems.csv` · 606 Б · table,result_candidate · `8e082450c443f260930a7d7e88811e4167640d201c2ddc9e463196db28cecd87` 
- `25: 2026-10-01_8T9-permutation-passport/results/cayley_E_I_D.dot` · 2091 Б · graphic,result_candidate · `7da81643bd8853ad4cb271ee86e3915e328a579600e4db44d2f2ea764d923f8b` 
- `26: 2026-10-01_8T9-permutation-passport/results/elements.csv` · 1074 Б · table,result_candidate · `4645942bd778a1ab8ca2387e15f56bff950cf5950fb34e7c1afc5184a5492e68` 
- `27: 2026-10-01_8T9-permutation-passport/results/block_systems_detailed.csv` · 1732 Б · table,result_candidate · `b28d2d41d37e1bdfa28b5b314fe5e57ce930f4002bd1e25e50ad9175d3206f7b` 
- `28: 2026-10-01_8T9-permutation-passport/results/results.json` · 22392 Б · result_candidate · `d4d756f3e5b0c97f72cfb3c9fbee08a715c642fbf0942db80ebacebd7c816b93` 
- `29: 2026-10-01_8T9-permutation-passport/graphs/` · 0 Б · directory · `—` 
- `30: 2026-10-01_8T9-permutation-passport/graphs/schreier_positions_E_I_D.png` · 42016 Б · graphic · `6ea9c1af08e8c792b4770b5f8f86c2f395df9dc51a2188a19a7407762c7d257b` 
- `31: 2026-10-01_8T9-permutation-passport/graphs/cayley_E_I_D.png` · 261340 Б · graphic · `dd034b507632a40e601755365dbaa912455dd5c57edf2c53a3cc9c91ca912cf2` 
- `32: 2026-10-01_8T9-permutation-passport/graphs/subgroup_lattice.png` · 236622 Б · graphic · `1c26d6b8e6dfae2448750f47e2a8ef3b64b8bc026d98f89161f9a08e6410c556` 
- `33: 2026-10-01_8T9-permutation-passport/graphs/subgroup_lattice.svg` · 45760 Б · graphic · `aa20ff6444c6a5a9edd59d731fcfda1885a9696c8fbf904568a79dab48990e99` 
- `34: 2026-10-01_8T9-permutation-passport/graphs/cayley_E_I_D.svg` · 14536 Б · graphic · `89f1f3c82d1e250b87304052a1c052f2bd7388f8ae5e20a56936450982defdf6` 
- `35: 2026-10-01_8T9-permutation-passport/graphs/schreier_positions_E_I_D.svg` · 6688 Б · graphic · `ffa05e97dbcc8a750bd93367ae34bf5a34a692f2aa9b8da592f77393cd338d4c` 
- `36: 2026-10-01_8T9-permutation-passport/input/` · 0 Б · directory · `—` 
- `37: 2026-10-01_8T9-permutation-passport/input/markdown_tables.md` · 7250 Б · table,document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `38: 2026-10-01_8T9-permutation-passport/input/reinin_traits.csv` · 998 Б · table,input · `f33f431de0e5116c49f73042515d0dac2c100eec65656e47d72e37cd943b6eeb` D0303
- `39: 2026-10-01_8T9-permutation-passport/input/intertype_permutations.csv` · 782 Б · table,input · `f421f39e97f2fa2c9715ba83b2a3195dde4c92f0fffe66d4fa5a5d1654306306` D0306
- `40: 2026-10-01_8T9-permutation-passport/input/model_A.csv` · 790 Б · table,input · `27c73f1efc4059ca65d2e939a229c5951d6002c710ab8ac98fdc5c91e22f88ed` D0045
- `41: 2026-10-01_8T9-permutation-passport/input/normalized_input.json` · 10590 Б · input · `f6e40170f2710bf981ea8917349169d2f3ae39bb099ea3cdbbcf18ed76db554d` 
- `42: 2026-10-01_8T9-permutation-passport/2026-10-01_8T9-permutation-passport.md` · 41694 Б · document · `c8fd076aca2cf58b59d266c92045caf58286f993cb3175d7c3e29803c125e11e` 

## A0062

Архив: 2026-10-02_hadamard-layouts-computations · research_package · found_readable

- `agent-researches/2026-10-02_hadamard-layouts-computations.zip` · 19784 Б · zip · `dd77c0914eda298b61cbe0cdd4378d90e89dcaee9f3fc98cad6ce93c42fd85d4`  · archive

### `agent-researches/2026-10-02_hadamard-layouts-computations.zip`

Записей: 11 · CRC: passed · 

- `0: hadamard-layouts/README.md` · 2339 Б · README · `d66c4430851a9a2500ae984f2563423e915ed4154196e50de4f02bce49517806` 
- `1: hadamard-layouts/SHA256SUMS.txt` · 875 Б · document · `186a3eb2938f97b2338ebf92ea33b1a6304a6746821e91e1084489d9bc4f229a` 
- `2: hadamard-layouts/count.py` · 6232 Б · code · `32bda64f8f82d19cab65da4e9697f471f0df7f5cca1bcc778979231b004e4a56` 
- `3: hadamard-layouts/data/tables_raw.json` · 7086 Б · table,result_candidate · `99dde374ac7b92f649fb818fc866506fff99a0cf7254983f9a17bcb16f8ce107` D0178
- `4: hadamard-layouts/extract_inputs.py` · 1249 Б · code · `718ccf7380a192bf59c6399a1bcbb01108310780b15e59347baa4d27881b05e8` D0131
- `5: hadamard-layouts/report.md` · 26407 Б · document · `65b286816199586298cf795459fb108c03d3dd7695fd84904ef510dd72dddb83` D0118
- `6: hadamard-layouts/results/compatible_symmetric_forms.json` · 11919 Б · result_candidate · `3b9d55bdd332e0e05fb68bc4f8196408437b9e4c764b79bdc8ac4ebcdc7cd85b` 
- `7: hadamard-layouts/results/minaev_reordering.json` · 1403 Б · result_candidate · `eb6c646abe24264093f7c2a6ca61b811b3e001152846c2b98a385750ca316ccd` 
- `8: hadamard-layouts/results/sixteen_systems.json` · 58931 Б · result_candidate · `0e6dbea1762c51f33ebcb8080fbe83592f72ec9d7ed78935a70389eb198467ce` 
- `9: hadamard-layouts/results/summary.json` · 2146 Б · result_candidate · `eb4ec1b658895bd490739338de88001b43411f1c2ab8765658d32d89735eec18` 
- `10: hadamard-layouts/sources/09-markdown-1-.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0063

Расположения типов и признаков в матрице Адамара: суперэго и процесс/результат · research_report · found_readable

- `agent-researches/2026-10-02_hadamard-superego-process-layouts.md` · 26407 Б · document · `65b286816199586298cf795459fb108c03d3dd7695fd84904ef510dd72dddb83` D0118 · research_text

## A0064

Архив: 2026-10-02_superego-cocycle-computations · research_package · found_readable

- `agent-researches/2026-10-02_superego-cocycle-computations.zip` · 2949131 Б · zip · `8a2ff4a3e0a963e8794b52a61fb12d7e00ce0478abf5c19dbc3ac7b5e577e6df`  · archive

### `agent-researches/2026-10-02_superego-cocycle-computations.zip`

Записей: 33 · CRC: passed · 

- `0: superego-cocycle/README.md` · 4009 Б · README · `877650ac9b3ec71312184ed277ea092d2923017a834cb95f954cc84a696ed8af` 
- `1: superego-cocycle/SHA256SUMS.txt` · 2953 Б · document · `89873b32ac8ed46cd67760de0fe21e76d61dc2d898406040e416e87dbb2c5fa0` 
- `2: superego-cocycle/data/tables_raw.json` · 7086 Б · table,result_candidate · `99dde374ac7b92f649fb818fc866506fff99a0cf7254983f9a17bcb16f8ce107` D0178
- `3: superego-cocycle/extract_inputs.py` · 1249 Б · code · `718ccf7380a192bf59c6399a1bcbb01108310780b15e59347baa4d27881b05e8` D0131
- `4: superego-cocycle/report.md` · 55505 Б · document · `d1e8fd01c60b33a235a07100f751ade5fbc0a04a689d33204b849cf0bb2247f0` D0259
- `5: superego-cocycle/results/cayley_table.csv` · 6290 Б · table,result_candidate · `fb6b5cdeaa49fbb7afcf6e6ab53ae855bda0262c0949753eaa74aaaa50fbf78e` 
- `6: superego-cocycle/results/cocycle.csv` · 853 Б · table,result_candidate · `e7b90dbc92dec21bf45512c351a63bf57a4574b056a2f573c29699fabf960314` 
- `7: superego-cocycle/results/coordinates.csv` · 1021 Б · table,result_candidate · `243698c303e5656c2537ad88432f35653a937cd218d10b1469c6c1c9c2175669` 
- `8: superego-cocycle/results/cycle_action.csv` · 683 Б · table,result_candidate · `253d780d5cd685677361f47cae497b3f666ad1bc27944f046fc4ae213309a808` 
- `9: superego-cocycle/results/orbital_characters.json` · 3419 Б · result_candidate · `71a48d0fd2cf254ce9981e0f5b9b42d4c4713ea02082419b9efb47a6f964689c` 
- `10: superego-cocycle/results/partitions_R_2.json` · 7715 Б · result_candidate · `46b31446f524de02fbc45e2c6338c5e036c86b76eb9e242cd1f051f26564f429` 
- `11: superego-cocycle/results/partitions_R_4.json` · 19487 Б · result_candidate · `7b715c7710803eec632904bd0832ea9388c355036bb03ff5e3b179287c547765` 
- `12: superego-cocycle/results/partitions_R_8.json` · 9449 Б · result_candidate · `b5dab4992d9e40fd77d8ce35345583ad39b15dff0e9888ed86740b8fd47922b5` 
- `13: superego-cocycle/results/partitions_TM_2.json` · 7715 Б · result_candidate · `85d2f84f7995dbc11e6f9c9684f98708b780c21d0e91809ed2e6933a9541f9c0` 
- `14: superego-cocycle/results/partitions_TM_4.json` · 19487 Б · result_candidate · `0dd92b8d8fa7e708ff283549df641d9c7371e0768d8482455fc2e30078ba1b92` 
- `15: superego-cocycle/results/partitions_TM_8.json` · 9449 Б · result_candidate · `d1aae059d7abb3d9e08306222450f28f60b445a6bff76841a3d95da4fe5455b4` 
- `16: superego-cocycle/results/reinin_tm_values.csv` · 2283 Б · table,result_candidate · `c59515f22c0719604a0c75beeaa51c66c85b99679da06b828da2a49e75796b4f` 
- `17: superego-cocycle/results/sixteen_systems.json` · 7299 Б · result_candidate · `877377e51f7f24034cbae4729b471795b7fdb5f9dcbb986e14cfaf936d93b7fa` 
- `18: superego-cocycle/results/subgroups.json` · 52144 Б · result_candidate · `2733b98fb48c5ae15e18970a6527263e154f51b8f8e933fb714cbf2a03828dc8` 
- `19: superego-cocycle/results/summary.json` · 3356 Б · result_candidate · `b175aa9fa00ceb8ac4264171dae5cb7c071fc6b93e29e04c39fc51d3ede57dc8` 
- `20: superego-cocycle/results/tm_formula_audit.json` · 2882 Б · result_candidate · `3e4740e385d066c6343f21a33d6b7581c757ad2eccee9d9f0edfb79c2d4c9481` 
- `21: superego-cocycle/sources/01-generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `22: superego-cocycle/sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `23: superego-cocycle/sources/03-4-svezhak.md` · 180169 Б · document,input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `24: superego-cocycle/sources/04-oktohotomii.md` · 484914 Б · document,input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `25: superego-cocycle/sources/05-md` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `26: superego-cocycle/sources/06-md` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `27: superego-cocycle/sources/07-formuly-dihotomij-arp.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006
- `28: superego-cocycle/sources/08-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document,input · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `29: superego-cocycle/sources/09-markdown-1-.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `30: superego-cocycle/sources/10-01b-gulenko-newman.md` · 7011 Б · document,input · `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33` D0200
- `31: superego-cocycle/sources/manifest.json` · 1124 Б · manifest,input · `4a964eb9d3e6649f685e729185814c8333b1f54c9481d2ae8484c54e37628367` 
- `32: superego-cocycle/verify.py` · 15619 Б · code · `c75c1ac581314fc4737428c72e7926f01a3f9c8ded3f885fc81be2e7f60a741d` 

## A0065

Суперэго, 2-коцикл, процесс/результат и двойственность систем Рейнина–Минаева · research_report · found_readable

- `agent-researches/2026-10-02_superego-cocycle-process-result (1).md` · 55505 Б · document · `d1e8fd01c60b33a235a07100f751ade5fbc0a04a689d33204b849cf0bb2247f0` D0259 · research_text

## A0066

Суперэго, 2-коцикл, процесс/результат и двойственность систем Рейнина–Минаева · research_report · found_readable

- `agent-researches/2026-10-02_superego-cocycle-process-result.md` · 55505 Б · document,result_candidate · `d1e8fd01c60b33a235a07100f751ade5fbc0a04a689d33204b849cf0bb2247f0` D0259 · research_text

## A0067

PDF: 2026-10-27_harmonic_analysis_socionics · research_document · not_assessed

- `agent-researches/2026-10-27_harmonic_analysis_socionics.pdf` · 114253 Б · document · `0651873ab564aab8e7a0e23f6aff54a01ee145b11daa691f9e9cd0c6051e803a`  · pdf_document

## A0068

Архив: 2026-10-27_harmonic_analysis_socionics · research_package · found_readable

- `agent-researches/2026-10-27_harmonic_analysis_socionics.zip` · 89541 Б · zip · `74b43cff7c357f1c803b47a081dd36eb359a21fad9161d6861c4d8856a5f8dcb`  · archive

### `agent-researches/2026-10-27_harmonic_analysis_socionics.zip`

Записей: 5 · CRC: passed · 

- `0: 2026-10-27_harmonic_analysis_socionics.md` · 22022 Б · document · `f235105b5829abdce6677c37251f680845855a87021b02902063c978865dea1e` 
- `1: 2026-10-27_harmonic_analysis_socionics.pdf` · 76155 Б · document · `489d59f478505961557b361f20896ca36b3aef87d66eb741866abb167f49d43b` 
- `2: compute.py` · 7130 Б · code · `c5d3348a57f823826313825f618d2b278b7fe8558a2e1ef626337cc0724fd3cb` 
- `3: results.json` · 60474 Б · result_candidate · `4ea5fce72a1f89d3213f04f9d8fb5873eed3c2b053a979c53b128e187cfcb3dd` 
- `4: source_tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0069

Орбиталы и ассоциативная схема действия 8T9 на функциях модели А · research_report · found_readable

- `agent-researches/8T9_orbitals_association_scheme.md` · 11653 Б · document · `98df73c0e406929de07d0a99b9533d1cc162daad557bc8fb102331e4d129fbf7` D0175 · research_text

## A0070

Архив: 8T9_orbitals_association_scheme_computations · research_package · found_readable

- `agent-researches/8T9_orbitals_association_scheme_computations.zip` · 8252 Б · zip · `e1f47ab4d40306839a07803a22cd1d14caebd271f088bc1a3ca872ad73a1aae6`  · archive

### `agent-researches/8T9_orbitals_association_scheme_computations.zip`

Записей: 12 · CRC: passed · 

- `0: 8T9_orbitals_association_scheme.md` · 11653 Б · document · `98df73c0e406929de07d0a99b9533d1cc162daad557bc8fb102331e4d129fbf7` D0175
- `1: adjacency_R0.csv` · 128 Б · table,result_candidate · `ef81b2ce2b7bbe5065f97559d1ba06d943f2f4e7bf9c4f342c2335acf49c6d60` 
- `2: adjacency_R1.csv` · 128 Б · table,result_candidate · `ba9d8c5f7685b36c8622832aba29499347cfb1bc4dbe0663688b9fbca72f4853` 
- `3: adjacency_R2.csv` · 128 Б · table,result_candidate · `2f1890015caf0cb800021c713b68e46a4a5699ebe78ac86df8f687f942560bb0` 
- `4: adjacency_R3.csv` · 128 Б · table,result_candidate · `8b004a7792e91876b61aebbf648e1b88eb86fb24520d3c38b064339343888d1e` 
- `5: adjacency_R4.csv` · 128 Б · table,result_candidate · `78cb170a8a98aea74b244fe5b128125cb8afe5551f078131dd8f1003f8e2c71e` 
- `6: adjacency_R5.csv` · 128 Б · table,result_candidate · `7c31768473a64dba06641ca8533de6c388ee6ea3024edd813bfaf11597011872` 
- `7: block_systems.csv` · 302 Б · table,result_candidate · `96f3666ac7514088bb8fd26dc4982aa1174cdc48d0c79939d5b0aeafd18545b3` 
- `8: compute_8T9_orbitals.py` · 3802 Б · code · `ce34647d65e84ecd8daf276cf0ff6257fbf78ec2c40fbd2039eaffed7bbfb014` 
- `9: fusion_schemes.csv` · 536 Б · table,result_candidate · `8c60b5bff78afc4a5d726203538aa548b7a464d02dc3ef14866e757c2648af46` 
- `10: intersection_numbers.json` · 1134 Б · result_candidate · `70bb3f9ccafabb47fb4aedb91371f9c302b6ead027bb7d883fe61d52d0cc13d4` 
- `11: orbitals.csv` · 833 Б · table,result_candidate · `7256f923ac1f714eac9397ce7595a7a65f052cc145c47f44b75c75efb98cee17` 

## A0071

Два вложения E8 в группу операторов ИТО: призма и действия на модели А · research_document · not_assessed

- `agent-researches/94B5B98182B2B88F_E8_BE82B2B582_9CB8BDB0B5B283.pdf` · 472954 Б · document · `67f8e4e41c5a81be30318ff6be1ed297d051a86581f6996108e6da61ecf5ed1b` D0122 · pdf_document

## A0072

PDF: A Rigorous Algebraic Model of ARP Formula Multiplication and the Emergence of the Пц_Рз Cycle · research_document · not_assessed

- `agent-researches/A Rigorous Algebraic Model of ARP Formula Multiplication and the Emergence of the Пц_Рз Cycle.pdf` · 533933 Б · document · `345f63398fada12e632d1fb748d0302069e2a49612faabff4efcd26e40287a5b`  · pdf_document

## A0073

Архив: arp4-proverka-i-ispravleniya · research_package · found_readable

- `agent-researches/arp4-proverka-i-ispravleniya.zip` · 31522 Б · zip · `3279fbac7113696efc15822f144035d876674c8473582e3301681ea56fb4a1fc`  · archive

### `agent-researches/arp4-proverka-i-ispravleniya.zip`

Записей: 7 · CRC: passed · 

- `0: README.md` · 1729 Б · README · `c21067755576eb8c7f0663380935c367b0f52066aba02a86a25ee94599226877` 
- `1: verify_arp4.py` · 3959 Б · code · `277453ef2e7d7308c6dcb7fb2133db148ce997cee8393f870fc5ebce172df061` 
- `2: source-tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `3: verification.json` · 4926 Б · result_candidate · `1b66d31d52d18e6d085d5dffa378d8ee6bb4c0588de581eb6070d3a784ee49bf` D0031
- `4: proverka-formul-4-pokoleniya.md` · 8227 Б · document · `9005c5c94207952b55c1287ff50e4e5c6dc993326fc10e1beafd8ce4ec06b260` D0165
- `5: chernovik-logicheskaya-formalizatsiya-arp-ispravleno.md` · 48185 Б · document · `9090ef8d9143de4eac10f0879840f4ab3f20ba6e0c12dc2f65ec930731372ed3` D0166
- `6: original-draft.md` · 43037 Б · document · `e7a29e5d803e926c453d869557029da8d81ff5394126083ad9abb7eabd6a9a14` D0288

## A0074

Архив: arp_tables_with_captions · research_package · found_readable

- `agent-researches/arp_tables_with_captions.zip` · 1571726 Б · table,zip · `04610812e1ee3b4fab07d3056b34fc9aa0132be90b79be6bedba87ee79edb9e7`  · archive

### `agent-researches/arp_tables_with_captions.zip`

Записей: 84 · CRC: passed · 

- `0: arp_tables_with_captions/` · 0 Б · directory · `—` 
- `1: arp_tables_with_captions/table_004.png` · 12159 Б · table,graphic · `119b7b56196684ef9f843b2050f9203b2a5b7a94d716afda895b66e2cf8bc70d` 
- `2: arp_tables_with_captions/table_077.png` · 19447 Б · table,graphic · `e57137268b9657e4891f10c31782e0704fd9c266cf329e1764da8bc1c6317b28` 
- `3: arp_tables_with_captions/table_082.png` · 13120 Б · table,graphic · `81135b1a498eda5fe1c2548f8851949c28a81cb21a6de3fcc8bc8f681afd0f1f` 
- `4: arp_tables_with_captions/table_075.png` · 13335 Б · table,graphic · `68d31d77291a4fa4d0569ff66ab3ceac9d18a42d94788d05482487f34891d2bc` 
- `5: arp_tables_with_captions/table_065.png` · 16939 Б · table,graphic · `576b9517e99c9dd37f22721846785936c995a5a27b9694588e5e65eae63747c1` 
- `6: arp_tables_with_captions/table_043.png` · 27153 Б · table,graphic · `087e616b442dc916652da57998b2f256bf7b71545f98526fd244fe206b5734bc` 
- `7: arp_tables_with_captions/table_019.png` · 22049 Б · table,graphic · `c1d712bbf3b1de5eb0b1e9580cf2ebe78ebfba880a43739773e1b29525b33d6e` 
- `8: arp_tables_with_captions/table_016.png` · 23386 Б · table,graphic · `ec1b7a4cb9737dfad2a55ffdd7ced23051a5f57ddf9b570b817cc5ebbe20d8d8` 
- `9: arp_tables_with_captions/table_056.png` · 32230 Б · table,graphic · `344be50336cae3196c75251a03ae1cb64a498056c2d3af2d9c9f556ef431f1dd` 
- `10: arp_tables_with_captions/table_031.png` · 15076 Б · table,graphic · `83a72743b58450e51b41d0d112f0ef712356c61a35f403aa0fea19d50fc3e547` 
- `11: arp_tables_with_captions/table_015.png` · 20697 Б · table,graphic · `5c47effed7b3f54634947f410d86b2b989119cafe189d5bfd75b4378d5c7b270` 
- `12: arp_tables_with_captions/table_026.png` · 21041 Б · table,graphic · `73f2d6dc4d0bbccb294e4632bc15d79db3c81083c5c69242b39c637cca750742` 
- `13: arp_tables_with_captions/table_081.png` · 20632 Б · table,graphic · `be2accfa510ea3ce62b54b44dd1ef7ee5a101a87d5ab18d7e35e51871ea27db2` 
- `14: arp_tables_with_captions/table_032.png` · 13876 Б · table,graphic · `56c22d2b725c36f8ee8f881a1c5ac2494ca81dd65236b18716c25dd18e0f56ba` 
- `15: arp_tables_with_captions/table_013.png` · 21722 Б · table,graphic · `fcba3a43414b1acd2ba85035f47b218cb5c6424407326ea248c7786e25a1c4c0` 
- `16: arp_tables_with_captions/table_033.png` · 24505 Б · table,graphic · `a27606b35f98c97d91d486848c827d0b446f0ad588bfac509ec6e81d9f955770` 
- `17: arp_tables_with_captions/table_021.png` · 23887 Б · table,graphic · `30eba40c5336325185ccb4a298cac93df4a22fc8e3698976a3ab60c6897c78b5` 
- `18: arp_tables_with_captions/table_051.png` · 31794 Б · table,graphic · `c332f1c460776a89282295978e89d6bcaef4009665787cdc7e23aefef3c3f263` 
- `19: arp_tables_with_captions/table_068.png` · 13632 Б · table,graphic · `55b3e05d706ed0b6eaa098b94edf1cf786846ea4feaf614f2790aea4f16afda7` 
- `20: arp_tables_with_captions/table_028.png` · 27648 Б · table,graphic · `f05b9b692c3c690b2186c5d0f644576eac9d368b9630f4b2ed97d01b1e15b3ad` 
- `21: arp_tables_with_captions/manifest.csv` · 26487 Б · table,manifest · `ee35fc0c193f47b10711fde7518e610c3452977935b50bf1c136d2341fc01555` D0295
- `22: arp_tables_with_captions/table_079.png` · 17815 Б · table,graphic · `9dc11a2d5f0fadeb8e494a5e376126da191999b58e7c1c09c25ea7ca494a20c9` 
- `23: arp_tables_with_captions/table_073.png` · 15144 Б · table,graphic · `8f9185b88e4f84e8ece9eb09045f0caa3dc13d521b0a5d2d83d60269cff44452` 
- `24: arp_tables_with_captions/table_027.png` · 25586 Б · table,graphic · `37c57119aab2b1b5bf1ec84ccc1e80e25755649f0c9cd567be252eda15e4f041` 
- `25: arp_tables_with_captions/table_060.png` · 30756 Б · table,graphic · `c74269b8cdfa71dbf84e52cdb05e0a7923ea8c0db5c1fc226eef2e9c297f52f1` 
- `26: arp_tables_with_captions/table_069.png` · 9105 Б · table,graphic · `8d847c9228059f36f5a072436b73ee7d864373a5c2ccd24380a6cae5a92e18a7` 
- `27: arp_tables_with_captions/table_024.png` · 11406 Б · table,graphic · `7a10fd3f16f94cb285bf318a8e9b47e542c0c030c2acd6aadf25cf59bc1cc65e` 
- `28: arp_tables_with_captions/table_059.png` · 39474 Б · table,graphic · `10a7e31e27c2d14b665b5a72296d3920a64082334fe3961a42501e504795dc94` 
- `29: arp_tables_with_captions/table_039.png` · 36856 Б · table,graphic · `8237c3c9fe21c57513fa88423e508a5de561bb90364b08da06a74f19d9176329` 
- `30: arp_tables_with_captions/table_018.png` · 17222 Б · table,graphic · `64a120fe37acc525867359103f5902af6576cab7c9406478521f3cdf5001765f` 
- `31: arp_tables_with_captions/table_006.png` · 15761 Б · table,graphic · `e8e694a5e6c166529e37a3ce470d33bda34ef68965f7d6139ca01541c578d083` 
- `32: arp_tables_with_captions/table_067.png` · 21244 Б · table,graphic · `0108ca16512c7d46d103828c7beec2b9e2bb89ecd9cfd2c2c6589f16259c16e9` 
- `33: arp_tables_with_captions/table_009.png` · 34824 Б · table,graphic · `0db4d2aa4c3413598a774befd562a7475b0db7dab16d21eac9a93a9c31d1d16e` 
- `34: arp_tables_with_captions/table_037.png` · 12686 Б · table,graphic · `23f084b80154ed06484e1747feaeace1a4d43face43d5a0a17b10f88db5ee94f` 
- `35: arp_tables_with_captions/table_053.png` · 40352 Б · table,graphic · `6719e41c16ef84699b4ffb19c03039ae2841906e01be68c061be4bfcde8f57b1` 
- `36: arp_tables_with_captions/table_008.png` · 17344 Б · table,graphic · `7d05ddbe39d4792af9ac657f6012077865d3f2f1e0512d36973a677cfe8f7c88` 
- `37: arp_tables_with_captions/table_064.png` · 25442 Б · table,graphic · `b28b50feefe8a592b705189f33669542d8f9352a7fccf4e62611edf206694ef2` 
- `38: arp_tables_with_captions/table_042.png` · 21618 Б · table,graphic · `250d6d529d8c21236281c7b1640f7e361ccf79eca906c729c698f98ca8de5c2c` 
- `39: arp_tables_with_captions/table_029.png` · 30124 Б · table,graphic · `c4c87a646a57f5236479ce96502fe4f7cebca6fb55be4c5969960b38bb7316f1` 
- `40: arp_tables_with_captions/table_049.png` · 11572 Б · table,graphic · `18d14b5dd274f7ce7cc9fe5454e7a1b79ec7610afdf43ee43879ad1988d672b6` 
- `41: arp_tables_with_captions/table_063.png` · 16813 Б · table,graphic · `0a9fe1565763cbc41efdf0fda3cbfb929997e5fb87ab807808aa0a521e274005` 
- `42: arp_tables_with_captions/table_020.png` · 17590 Б · table,graphic · `f02377bf34c7467bcaa31e6ea217a193fb0cd50c9b1a4a77f9212d8720c38b45` 
- `43: arp_tables_with_captions/table_023.png` · 20095 Б · table,graphic · `97080d319768a3a126f6d5e46bc302af00893e4e1916ff0b161dca135ad4d6e0` 
- `44: arp_tables_with_captions/table_041.png` · 20177 Б · table,graphic · `e3dd10dc20cd855f85340d5c31a7b8d621a9e4601aff3c65f82a85ef076914e9` 
- `45: arp_tables_with_captions/table_052.png` · 23039 Б · table,graphic · `c31d84511c7028c38cf269575feb42be1bfa7a03b4a3294582b88e5d11a6c6b3` 
- `46: arp_tables_with_captions/table_003.png` · 21819 Б · table,graphic · `49521be8e4dbd77d848e186d5666aada6a1b48afcbf2760bcc1f084e25fd77db` 
- `47: arp_tables_with_captions/table_010.png` · 25144 Б · table,graphic · `bcf767e99e316b98d9d88e2c7ea7df08c4637e92ec1336d2ccd4f287a26488eb` 
- `48: arp_tables_with_captions/table_074.png` · 16252 Б · table,graphic · `27c99e5f6a613da97212a06518fc8775d504cb94f8fc278e10e98a6ece7051ac` 
- `49: arp_tables_with_captions/table_057.png` · 19061 Б · table,graphic · `eaf217662eb12ebbe8ed68ef6672012033ebab41e8a9cdcbbc3f9dfb7ce00306` 
- `50: arp_tables_with_captions/table_011.png` · 19108 Б · table,graphic · `6f74c016ce0730720e922494f542e835e6ba1453ed56d383c70791fa88311403` 
- `51: arp_tables_with_captions/table_080.png` · 35576 Б · table,graphic · `eff39653f17bea60b4487b683b3bcb2175c1291ecf54f6d20f34d6ab93720323` 
- `52: arp_tables_with_captions/table_025.png` · 18782 Б · table,graphic · `78beef66adb28ee2c77c68d539b13092e3749583ba1873c21d1b6b61f431b3a5` 
- `53: arp_tables_with_captions/table_005.png` · 22203 Б · table,graphic · `b454229e1f308ce6c8807dc1f59c11209445bb06b4bbac8cebbdd6dd2ebfca59` 
- `54: arp_tables_with_captions/table_007.png` · 16488 Б · table,graphic · `9ab190c30c8c90f7d29a34fe89de3adff09116cf3822eb82931fea7431e9c3b7` 
- `55: arp_tables_with_captions/table_034.png` · 14726 Б · table,graphic · `479ea62e7d45d91d1a47bce9d9e79db488f0365fb98131495ce9130416fb06eb` 
- `56: arp_tables_with_captions/table_012.png` · 10770 Б · table,graphic · `ddc26e28a1001bcd0ac7b144d6be8898799fddb4f28288896cb59e53a1ee73c6` 
- `57: arp_tables_with_captions/table_038.png` · 18848 Б · table,graphic · `f5257e4479cb247bdd68012af6067ab6262947b19a6aae2519a9615d45348f59` 
- `58: arp_tables_with_captions/table_045.png` · 19330 Б · table,graphic · `8c7acb98cd638cf9a5cf5a1baa50d50ea3d574a561e3f6f3fba7f92ace22ddfb` 
- `59: arp_tables_with_captions/table_062.png` · 15128 Б · table,graphic · `a5d5121241fd41fe134bc5cd4896d71ff928f0967c3f219046b9ab3d76ed72dc` 
- `60: arp_tables_with_captions/table_072.png` · 11837 Б · table,graphic · `7acc03352ed5b47d6d18bc5f48da3277fcca5a4b7209732421ebbedddfde0433` 
- `61: arp_tables_with_captions/table_040.png` · 29931 Б · table,graphic · `dfdc42f7caa2b450e0fb25374296417b28d9bcd281b3c0175d8adb8ad5134936` 
- `62: arp_tables_with_captions/table_078.png` · 25818 Б · table,graphic · `4d0f144b10c7642c7bcac424fe69dd9d20f96addd7dea11c4a19a1bce1450e0a` 
- `63: arp_tables_with_captions/table_070.png` · 25246 Б · table,graphic · `c694620d5a7fdcff010d4b192094f1a06e9c08e653482da135204cb1983a051b` 
- `64: arp_tables_with_captions/table_030.png` · 34884 Б · table,graphic · `503a155888a6402f312d23b66f33b4ed62417054905a7287542d6ba5f9304040` 
- `65: arp_tables_with_captions/table_001.png` · 27417 Б · table,graphic · `9b256260705475dedc84ddbea14d261e64b3713da4cdc82acd1993610945b400` 
- `66: arp_tables_with_captions/table_017.png` · 22006 Б · table,graphic · `bae2a395e99f988a8212bc4ffae5c397a734ee1f97fc23632a33171da8baf537` 
- `67: arp_tables_with_captions/table_047.png` · 18881 Б · table,graphic · `25d0dde2db42478c2dde650a4084654df142baddb9402b3d39e5c4bcc2a7feda` 
- `68: arp_tables_with_captions/table_050.png` · 10995 Б · table,graphic · `0ccae257664f82bdbe7059d60dce95ed45acd4c562a74f1b2c514bea9d2bdcb6` 
- `69: arp_tables_with_captions/table_055.png` · 39352 Б · table,graphic · `bb54853832a6656861d6be3d6b79f0ee9a53a8aed51781e83702e191cd0044a0` 
- `70: arp_tables_with_captions/table_048.png` · 19962 Б · table,graphic · `096b19583977178cfa544093dd35771d247208c7ba1882f12ee1e788336114db` 
- `71: arp_tables_with_captions/table_035.png` · 16839 Б · table,graphic · `81fc5a376948c416bf076fb058efd4e4cbf933b367fc8a99eb36e99edf0a3f8c` 
- `72: arp_tables_with_captions/table_054.png` · 30895 Б · table,graphic · `296d802d81aad91b27d26900bb7afb9ce154519b13df353b66bec9aba2665123` 
- `73: arp_tables_with_captions/table_036.png` · 22914 Б · table,graphic · `4f44ff1be3de0ddd62e5add04f3168c10ec60a3c04d04bcb9f652898a0a541a9` 
- `74: arp_tables_with_captions/table_022.png` · 9625 Б · table,graphic · `4676bfed740df0ef63a66fe1e2996d06c835a180ad0bbf68f5f434d02d7f666c` 
- `75: arp_tables_with_captions/table_076.png` · 29018 Б · table,graphic · `d0b07ca9cab502e66087684675617ea5b1de1188bb6c6f6fed05c8125a4e6ff6` 
- `76: arp_tables_with_captions/table_071.png` · 22958 Б · table,graphic · `aa69431f73ca36a062e5f8bb5fe2c6f006eed7345e4e1822341a1c03d3fb1030` 
- `77: arp_tables_with_captions/table_044.png` · 28459 Б · table,graphic · `2655a71d0f26b074846c234a463941dc7b752971b7e302f95e1732f176d07bc3` 
- `78: arp_tables_with_captions/table_066.png` · 22650 Б · table,graphic · `e8e77b4f09b7d4d60a5c536554bd9ef4095e46e649ed45353647797064332e31` 
- `79: arp_tables_with_captions/table_046.png` · 20710 Б · table,graphic · `5458070690f6c6c679291efe1e8d0bd0912bb003b5b24b6e21ef3a3dc8ea6f70` 
- `80: arp_tables_with_captions/table_058.png` · 31870 Б · table,graphic · `7f00dd32d4efdb3cd912cd9d1f26c979263cc1b99fa1d843cc4a397738ef69b7` 
- `81: arp_tables_with_captions/table_061.png` · 31877 Б · table,graphic · `4e14a3e523c8c229e52c4c32bb4802a35660b6d1060fa9b083974cd72b5a287e` 
- `82: arp_tables_with_captions/table_014.png` · 9383 Б · table,graphic · `4ce51e06ac926ed639c28f494f456edd9aec38cef3f36ac427017609afb2ae5b` 
- `83: arp_tables_with_captions/table_002.png` · 31613 Б · table,graphic · `b44c1fa897828173edd9f7b3ea471e8ddcd45a713220ece62c067c732eda22f3` 

## A0075

PDF: audit_reinin_2026-11-03 · research_document · not_assessed

- `agent-researches/audit_reinin_2026-11-03.pdf` · 383998 Б · document · `df46b06648b2f01a2bf20e05e40543c9a9506efcd41aa9379ee0b7f540d5cada`  · pdf_document

## A0076

Логическая формализация инвариантов АРП — черновик · research_report · found_readable

- `agent-researches/chernovik-logicheskaya-formalizatsiya-arp-ispravleno.md` · 48185 Б · document · `9090ef8d9143de4eac10f0879840f4ab3f20ba6e0c12dc2f65ec930731372ed3` D0166 · research_text

## A0077

Cullinane’s Finite-Geometry Program and Its Relevance to Algebraic Socionics · research_report · found_readable

- `agent-researches/cullinane site research.md` · 32500 Б · document · `7fcd51942951b1fddc60bf78aa315d1a668f2bf4b14c738d323d597dd9d7ef30`  · research_text

## A0078

PDF: Cullinane’s Finite-Geometry Program and Its Relevance to Algebraic Socionics · research_document · not_assessed

- `agent-researches/Cullinane’s Finite-Geometry Program and Its Relevance to Algebraic Socionics.pdf` · 421323 Б · document · `cbc6158795a9738d8d8a5380e0e5c7adda936c6a7b711e2471d7b80413d9ba5a`  · pdf_document

## A0079

Формальная алгебра АРП: замыкание (E_{16}), семь разложений Пц/Рз и циклический инвариант (Дм/Арtimes Наль) · research_report · found_readable

- `agent-researches/equivariant process result 26-10-04.md` · 66634 Б · document · `b6c9d9007dee26cbb5d116049f49aba2717caa6b0f4c8a03e8b6a332bcaea080`  · research_text

## A0080

Архив: function-signs-formal-analysis · research_package · found_readable

- `agent-researches/function-signs-formal-analysis.zip` · 6396 Б · zip · `1f6b873ed058100e19fcbbe0ec09ef62a23af638c9e0b39a46d9d0bfb9548fa9`  · archive

### `agent-researches/function-signs-formal-analysis.zip`

Записей: 2 · CRC: passed · 

- `0: function-signs-formal-analysis.md` · 12742 Б · document · `8be404852a69f6e6dd51dd8c86b1fa16c93e9f7b73e415e16e646c393a821878` 
- `1: verify_function_signs.py` · 4607 Б · code · `2da6b0421104566a00ecf44635a9675e0ba6d1ec53ff20b5cedaa0e36a1fb9ec` 

## A0081

HTML: instrument_matrix · research_document · not_assessed

- `agent-researches/instrument_matrix.html` · 133168 Б · document · `a19705818cbcb6742c05cc10c7dc210fc486fccf687de26aeb8719c6678052d8` D0189 · interactive_or_html_document

## A0082

Таблица: manifest · research_document · not_assessed

- `agent-researches/manifest.csv` · 26487 Б · table,manifest · `ee35fc0c193f47b10711fde7518e610c3452977935b50bf1c136d2341fc01555` D0295 · supporting_file

## A0084

Архив: pc-rz-additional-tacts · research_package · found_readable

- `agent-researches/pc-rz-additional-tacts.zip` · 4860 Б · zip · `37511cd0ec9da1c2f3d10d908cc18d35d2352f9a5b5c0e54eb2b37e96f277822`  · archive

### `agent-researches/pc-rz-additional-tacts.zip`

Записей: 4 · CRC: passed · 

- `0: 2026-09-30-pc-rz-additional-tacts.md` · 4941 Б · document · `6012739ce225be2c423c9e2f68ad1992d18586cdbdbcce590168d1f032b1c505` D0109
- `1: results.json` · 2331 Б · result_candidate · `90643e1e85322792a8a6b38bef605a5dd104b87ce4cdcb1a30732b555d473b9f` 
- `2: source-tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `3: verify.py` · 1701 Б · code · `5c8a6c91473d138d24966741fce40ff6c9b5d1c89a46de5316bf30caa2de7f33` 

## A0085

Проверка формул АРП четвёртого поколения · research_report · found_readable

- `agent-researches/proverka-formul-4-pokoleniya.md` · 8227 Б · document · `9005c5c94207952b55c1287ff50e4e5c6dc993326fc10e1beafd8ce4ec06b260` D0165 · research_text

## A0086

Архив: reinin_audit_reproducible · research_package · found_readable

- `agent-researches/reinin_audit_reproducible.zip` · 12896266 Б · zip · `1f3759cc80e2d834121674cd44365f2057711dd6d2c275582147604f0a720f31`  · archive

### `agent-researches/reinin_audit_reproducible.zip`

Записей: 278 · CRC: passed · 

- `0: reinin_audit/AGENTS.md` · 4850 Б · document · `e48fbc15916d65d1fe408f125adde1b94b5d9766598edc2a1c2d19f5384ce0b3` 
- `1: reinin_audit/CHANGELOG.md` · 2127 Б · document · `d962002e497707ac84f0c7087a3eda80b846fd299f0209c0376a975ff714bf67` 
- `2: reinin_audit/COVERAGE.md` · 8383 Б · document · `3e63618fb1253aa04223361437de78b5542c77039e1c9257559f63775ba5751b` 
- `3: reinin_audit/FROZEN_SOURCES.json` · 2669 Б · result_candidate · `02c2dcf0a68f6c4d3060f21673a00690fba4ee8f161e706840198f8ee8522841` 
- `4: reinin_audit/HANDOFF.md` · 6592 Б · document · `4400a021d9cb5792ac8463adc120b50d97f1ed07032073f92bf49537837bd2e1` 
- `5: reinin_audit/MANIFEST.json` · 52583 Б · manifest · `cf78e1c1e302870f0f633a2c87f828ee287ebfb81ac7d54c7c885d28acb400e1` 
- `6: reinin_audit/PACKAGING_CHECK.json` · 4732 Б · result_candidate · `3c007929ecea56b1f2e1f097feabc3da306e5c4c4940433cf42483183a48ed27` 
- `7: reinin_audit/README.md` · 10017 Б · README · `ea7585b77b8cff97f6d99fe7539c5e478c41f5d9639f45a1efa37ff76a0c0140` 
- `8: reinin_audit/README_2026-11-03.md` · 19141 Б · README · `91d2bb4b2852211b6ee04149ecb329f86858b64e9f19fb64fcc65107d5813c11` 
- `9: reinin_audit/RELEASE.json` · 1072 Б · result_candidate · `c7e95af13c435061eee95e29e206f304890f0acaa1d35a938bee2f00558c4e01` 
- `10: reinin_audit/REPRODUCIBILITY_PROTOCOL.md` · 5836 Б · document · `0a1ea6a0b2fe642de9807a96ac867644abb430f5dc575ede5d56d6eea64f98a0` 
- `11: reinin_audit/RESULT_CONTRACTS.json` · 10514 Б · result_candidate · `5b89ff8bcfc8dd51c8b2582268259bd8495cf4d68cde5c2fd9e184233278e021` 
- `12: reinin_audit/SHA256SUMS.txt` · 33417 Б · document · `182d905cdecfc73925415be5d9207fac6a0c8c3ff201b726f0dfa000ca0f4142` 
- `13: reinin_audit/assembly_review/archive_inventory.json` · 87390 Б · result_candidate · `0df2997f1479f042952e5d7952d5de2ad2dd63dc7ebb8dd0784cf774dee0a475` 
- `14: reinin_audit/assembly_review/archive_inventory.md` · 27419 Б · document · `b4076741488f3f7987b84072ec7a418e2d1d1bdfce2e8be28ee9b0b57a8ae8b8` 
- `15: reinin_audit/assembly_review/computation_jobs.json` · 68852 Б · result_candidate · `9c65669db8f501cbdbfc1438928af75fb1a6318e6b681ce3f9d079f81e9b9dec` 
- `16: reinin_audit/assembly_review/runner_review.json` · 5967 Б · result_candidate · `40e08986c8a6a6c3823eff490a2ed1a34ddbb11d6cc60c27f2058f8785707788` 
- `17: reinin_audit/audit/canonical_algebra.py` · 5253 Б · code · `b7457784d077cac3db09a4474b4a8f94b05d85487a8779d1ace4fbb73a76c1a3` 
- `18: reinin_audit/audit/canonical_results/canonical_algebra_results.json` · 47990 Б · result_candidate · `d654a95e68d397cea225d4fa2caf20330452e1589eb54863bc4d27bd1014ae23` D0262
- `19: reinin_audit/audit/core_results/all_bijections.jsonl.gz` · 206245 Б · result_candidate · `796516f8b05b23a750a32c9e2507ea52a4a4664c1f3d159a5c5ca7d8ae1c259f` D0136
- `20: reinin_audit/audit/core_results/model_audit_results.json` · 26380 Б · result_candidate · `38755389e6d70f54ba2b2229f714d235d040142f40287d19fbd348b272a2c5ea` D0058
- `21: reinin_audit/audit/core_results/primary_tables.json` · 5757 Б · table,result_candidate · `3fd8ccb2f41dbb20f2900143dc713c8ae3149a7734318e0e0d7d7a200fcf8f79` D0068
- `22: reinin_audit/audit/formula_architecture/REPORT.md` · 83396 Б · document · `6112b0aaddd38156b00f54679b8fc3dd32f4d0a2b313557066cd178b2bb4fab3` 
- `23: reinin_audit/audit/formula_architecture/build_instrument_matrix.py` · 72084 Б · code · `fb7b2a28736bddeb9893ed8ea03102b35da71ed833c5004f80b7e409dce31c00` 
- `24: reinin_audit/audit/formula_architecture/exceptional_bridge_results.json` · 11263 Б · result_candidate · `f4f3ba5945d866ed6a965560fed75f2522c1d42e217676f41628ebf077531458` D0307
- `25: reinin_audit/audit/formula_architecture/literal_equivariance_results.json` · 3148 Б · result_candidate · `86160a164a0604d2e32412fadf7733956b2ac59c474b9d82a9a0fb6b6a8696e8` D0157
- `26: reinin_audit/audit/formula_architecture/structural_mechanism_results.json` · 8860 Б · result_candidate · `c195460752921cabe7939388c8a53d55eeae486de1574875b7f09a12e4d1c550` D0233
- `27: reinin_audit/audit/formula_architecture/structural_mechanism_stdout.json` · 4798 Б · result_candidate · `dd61276be58ec7a70b92f8b8d77a2186921d065804a45e85e93c42a79a71fd2a` D0276
- `28: reinin_audit/audit/formula_architecture/verify_exceptional_bridge.py` · 5128 Б · code · `fbbbf975e0e8110fe0e1a738625ce39441101c96d17d1999c9b4c954377bfdc4` 
- `29: reinin_audit/audit/formula_architecture/verify_literal_equivariance.py` · 4562 Б · code · `8a249030b8a260757890738ce1eb9b10f015f53c43acd44f0bf50abeb2030f8b` 
- `30: reinin_audit/audit/formula_architecture/verify_structural_mechanism.py` · 9892 Б · code · `829da5c7a3c408c7e65c7606e027929840be30bf5929898ec803aa68df50b571` 
- `31: reinin_audit/audit/groups_cocycles/GROUPS-COCYCLES-AUDIT.md` · 36982 Б · document · `c453dc4cd26b42b0318c86860a9d54364b657a6cca10ff451bc013495dff3065` 
- `32: reinin_audit/audit/groups_cocycles/MANIFEST.json` · 932 Б · manifest · `0087a09c0e6c41750fa8fc3d21dbb0ab27c3a118db41011a7614e95a8d4f2bde` 
- `33: reinin_audit/audit/groups_cocycles/audit_groups.py` · 15429 Б · code · `943d2e025718072546f59b628c83c627432eae799d1ad4d97961bb7921349943` 
- `34: reinin_audit/audit/groups_cocycles/inputs/primary_tables.md` · 7250 Б · table,document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `35: reinin_audit/audit/groups_cocycles/inputs/prompt.md` · 73214 Б · document,input · `ab27db5738ceb104692118dba880328bf8e0d5a597a2bcc4c8137d1592c87d68` D0206
- `36: reinin_audit/audit/groups_cocycles/results.json` · 31025 Б · result_candidate · `4afb4e3a90a10f3377c70125dc426cb4e2220429be4b5cec0084c4ce64119472` 
- `37: reinin_audit/audit/groups_cocycles/review.md` · 4595 Б · document · `b4b22e2c865663219e3c9ce0c59d6f996c23b921402722dee715cd178424bb4d` 
- `38: reinin_audit/audit/groups_cocycles/run.log` · 1969 Б · other · `d9d8dd87e49704f80df1d8badea9505cc89052c87e3c6c6c994c303aaba78ef9` D0271
- `39: reinin_audit/audit/independent_archive/ARCHIVE_AUDIT.md` · 25447 Б · document · `b6f79cd92a533ef8ab7757f972da48e129fb1fe723b0a934d43d8a02a8b03f8e` 
- `40: reinin_audit/audit/independent_archive/archive_repo_comparison.json` · 2774 Б · result_candidate · `f710193411e0e23e7857c0de5481e1471a26d18e30214b388b9bd9d93e5fd023` 
- `41: reinin_audit/audit/independent_archive/build_source_map.py` · 38879 Б · code · `50e72572e6d22abd021b54a0bc23da163b24d994d5ccf920015a6fc6b218e27d` 
- `42: reinin_audit/audit/independent_archive/extracted_sources/audits/octochotomy-source/remediation-v2/corrected.md` · 509425 Б · document · `503532cbbae55280a435a64ba32a47a5469945baed7d2f2192efe231c783373d` D0093
- `43: reinin_audit/audit/independent_archive/extracted_sources/audits/tetrachotomy-source/2026-10-12-reader-r2/corrected.md` · 179753 Б · document · `0e869a7501d9c4e16e3c6369009cff5a4a6524cbcd762c27cbfc3f530e575473` D0016
- `44: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01-hadamard-and-correspondence.md` · 22255 Б · document · `e08994f1e29219551af90d27dbf7ad1c6a599f702a5b4ed1fae8c16f3eade9da` D0281
- `45: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01a-hadamard-technical.md` · 15396 Б · document · `dfa4d194c863b2a22b0ae113e648a336d53245644bc011f3de429119a66d011a` D0278
- `46: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01b-gulenko-newman.md` · 8183 Б · document · `451375904630afdf94f2ed4174597dd6710d3434fe11d5f5089d7d049b16cb68` D0076
- `47: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/02-generations-and-invariant-formulas.md` · 25900 Б · document · `5c6c368cfa8c6ec1d47c8fc0030d14a6f6a38f93c3c14018e9ef7fed399cd865` D0106
- `48: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/02a-fourth-generation-algebra.md` · 14661 Б · document · `c35eedd622b3017556e5c340c0e1f6c8d11242d7973f52939b63d372ef4b4aa5` D0237
- `49: reinin_audit/audit/independent_archive/extracted_sources/formalization/base/03-xnor-components.md` · 11378 Б · document · `97c08f04957e14f4d16829027f5398304c2a4e2f4e4a5748ad85971bcbed44eb` D0173
- `50: reinin_audit/audit/independent_archive/extracted_sources/sources/primary/klassifikaciya-tetrahotomij-po-formulam.md` · 7384 Б · document,input · `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e` D0111
- `51: reinin_audit/audit/independent_archive/extracted_sources/sources/primary/markdown таблицы.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `52: reinin_audit/audit/independent_archive/integrity.json` · 8586 Б · result_candidate · `524ead75e2ad466a633a0a1541edf78844eab772608947908e7452f7db64eccd` D0095
- `53: reinin_audit/audit/independent_archive/last_sources_review.md` · 17782 Б · document · `5fa09bb626b37790ac110bc7f03dfdc1b527787fa1eb60e6fcc904d8b0cbd836` 
- `54: reinin_audit/audit/independent_archive/package_protocol/execution.json` · 1527 Б · result_candidate · `1d067916362ddbf79e5a894883cc305888b33f840bd320961505dfbb19ac87ad` 
- `55: reinin_audit/audit/independent_archive/package_protocol/integrity.json` · 8586 Б · result_candidate · `524ead75e2ad466a633a0a1541edf78844eab772608947908e7452f7db64eccd` D0095
- `56: reinin_audit/audit/independent_archive/package_protocol/replay/CATALOGUE.md` · 58900 Б · document · `f4faaab05fae0399455be51e012b7197f0c2e3ef0929bc08a16247da42a077c9` D0308
- `57: reinin_audit/audit/independent_archive/package_protocol/replay/audit_base_tables.py` · 57378 Б · table,code · `99d972758bf1a6f2e4da82ba736bb36acef572aa3857c81b28e8397d91151087` D0177
- `58: reinin_audit/audit/independent_archive/package_protocol/replay/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `59: reinin_audit/audit/independent_archive/package_protocol/replay/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `60: reinin_audit/audit/independent_archive/package_protocol/replay/build_partition_classification.py` · 29017 Б · code · `a196d6a8d693b55f395200413bed7c42a08e5e24ffc709c38e3b2baeb51e3789` D0188
- `61: reinin_audit/audit/independent_archive/package_protocol/replay/catalogue.json` · 505402 Б · result_candidate · `415cac764e5ceddc26313307e39f03983bb751aff5b1b2548850191c17c64dc2` D0072
- `62: reinin_audit/audit/independent_archive/package_protocol/replay/inclusion-language.json` · 574 Б · result_candidate · `ee118504ca20f977d11333ce40d7ba968b092ead20f0c3e3b0504b8665320de2` D0294
- `63: reinin_audit/audit/independent_archive/package_protocol/replay/inclusions.jsonl.gz` · 265813 Б · result_candidate · `2d61eda9207352e7d3c8101798f8d85dfbc6887297d46f0871b1f077b07eae73` D0050
- `64: reinin_audit/audit/independent_archive/package_protocol/replay/inputs.json` · 1114966 Б · result_candidate · `ffd95b7282c190bf40f159c93e90e5f42b90374fe7330cbdb5c8efc373de6ee9` D0319
- `65: reinin_audit/audit/independent_archive/package_protocol/replay/manifest.json` · 1914 Б · manifest · `0e181ac5af9128dcf9bbd7660b37acd85a991442ad372a9e8edea0b0ec0fcbe6` D0014
- `66: reinin_audit/audit/independent_archive/package_protocol/replay/octochotomy-source-check.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `67: reinin_audit/audit/independent_archive/package_protocol/replay/summary.json` · 797 Б · result_candidate · `b56dd914893e1953e21a89947a9f28b644162d250635590d7180818316087b5b` D0221
- `68: reinin_audit/audit/independent_archive/package_protocol/replay/tetrachotomy-source-check.json` · 3441210 Б · result_candidate · `d06b5e76cedfdbe9b97257b8a8992ef04c25d4c9dfed7b5e05af48dc213da112` D0255
- `69: reinin_audit/audit/independent_archive/package_protocol/replay_comparison.json` · 4925 Б · result_candidate · `db5781aff6e444e2f2cc51c99df1bd3d47e95ba4c638896d69009d9bf9a674f7` D0273
- `70: reinin_audit/audit/independent_archive/package_protocol/source_comparison.json` · 3009 Б · result_candidate · `3d54bc54da85b9f6cf5c39c7f956c492418e8ab86695ba18857d84f6ffecd248` 
- `71: reinin_audit/audit/independent_archive/replay/CATALOGUE.md` · 58900 Б · document · `f4faaab05fae0399455be51e012b7197f0c2e3ef0929bc08a16247da42a077c9` D0308
- `72: reinin_audit/audit/independent_archive/replay/audit_base_tables.py` · 57378 Б · table,code · `99d972758bf1a6f2e4da82ba736bb36acef572aa3857c81b28e8397d91151087` D0177
- `73: reinin_audit/audit/independent_archive/replay/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `74: reinin_audit/audit/independent_archive/replay/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `75: reinin_audit/audit/independent_archive/replay/build_partition_classification.py` · 29017 Б · code · `a196d6a8d693b55f395200413bed7c42a08e5e24ffc709c38e3b2baeb51e3789` D0188
- `76: reinin_audit/audit/independent_archive/replay/catalogue.json` · 505402 Б · result_candidate · `415cac764e5ceddc26313307e39f03983bb751aff5b1b2548850191c17c64dc2` D0072
- `77: reinin_audit/audit/independent_archive/replay/inclusion-language.json` · 574 Б · result_candidate · `ee118504ca20f977d11333ce40d7ba968b092ead20f0c3e3b0504b8665320de2` D0294
- `78: reinin_audit/audit/independent_archive/replay/inclusions.jsonl.gz` · 265813 Б · result_candidate · `2d61eda9207352e7d3c8101798f8d85dfbc6887297d46f0871b1f077b07eae73` D0050
- `79: reinin_audit/audit/independent_archive/replay/inputs.json` · 1114966 Б · result_candidate · `ffd95b7282c190bf40f159c93e90e5f42b90374fe7330cbdb5c8efc373de6ee9` D0319
- `80: reinin_audit/audit/independent_archive/replay/manifest.json` · 1914 Б · manifest · `0e181ac5af9128dcf9bbd7660b37acd85a991442ad372a9e8edea0b0ec0fcbe6` D0014
- `81: reinin_audit/audit/independent_archive/replay/octochotomy-source-check.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `82: reinin_audit/audit/independent_archive/replay/summary.json` · 797 Б · result_candidate · `b56dd914893e1953e21a89947a9f28b644162d250635590d7180818316087b5b` D0221
- `83: reinin_audit/audit/independent_archive/replay/tetrachotomy-source-check.json` · 3441210 Б · result_candidate · `d06b5e76cedfdbe9b97257b8a8992ef04c25d4c9dfed7b5e05af48dc213da112` D0255
- `84: reinin_audit/audit/independent_archive/replay_comparison.json` · 1979 Б · result_candidate · `3dd309f53051158d0b43bef6c143a13f80e5409b255faa8003cec4ae49c1d8b9` 
- `85: reinin_audit/audit/independent_archive/results/independent_atoms.jsonl.gz` · 225105 Б · result_candidate · `fcb111fe338938a49102f12f6048c28a42c0073afeb0a6452869189fb6635af5` 
- `86: reinin_audit/audit/independent_archive/results/independent_results.json` · 512230 Б · result_candidate · `4e645778ef7b40b45f5da83d42b322ad0c648331e19a4c04b052b466a68a98db` D0090
- `87: reinin_audit/audit/independent_archive/results/independent_summary.json` · 1426 Б · result_candidate · `cec2a603995230b9a8d768d203a207e9719ba9df5e2c7845ec995d894475e7a3` D0251
- `88: reinin_audit/audit/independent_archive/results/parsed_primary.json` · 6832 Б · result_candidate · `b68e20d2cd7bb1798496e786dc53224cc9ca80ece7ef820d6e3c6531a538492f` D0224
- `89: reinin_audit/audit/independent_archive/reviewer_checks.json` · 324 Б · result_candidate · `a35790b01c7682417d9e1f2e7d6ea4d1d26a958cb498949276d353436414e6fb` D0192
- `90: reinin_audit/audit/independent_archive/reviewer_checks.py` · 4202 Б · code,result_candidate · `198175d986c65df8b902b3c1def31923ae74115970582717e0546137784ef7fe` 
- `91: reinin_audit/audit/independent_archive/reviewer_equivariance_addendum.md` · 10986 Б · document · `993bfcef290480bb7dbc29b406fd4e7b81e26a1d32b0aa1ec3e16d9664955ddb` 
- `92: reinin_audit/audit/independent_archive/reviewer_equivariance_checks.json` · 516 Б · result_candidate · `e02bed03ac98eef1b19e25a68940bf7c9ecee23e91ff6715c5a475856fc9376d` D0280
- `93: reinin_audit/audit/independent_archive/reviewer_equivariance_checks.py` · 3222 Б · code,result_candidate · `8c5abb51ce2aae75a909a421ff74dfe59e85dd25b39351980ebb715591f0dfde` 
- `94: reinin_audit/audit/independent_archive/reviewer_notes.md` · 18813 Б · document · `2e13b04b7317dc4cb64f1ad2826b34e351c434ce056d9d337dc6d84eb824d408` 
- `95: reinin_audit/audit/independent_archive/reviewer_notes_latest.md` · 4939 Б · document · `be1f9a6015c2548c50dd529dc3a0eedbd0112c69bfebfeea1b041a369528f758` 
- `96: reinin_audit/audit/independent_archive/source_manifest.json` · 1761 Б · manifest · `0d9cf16b05a261730279c4fe1786d3bdcd1c91e57b8ca7d13b32465f4e469bde` 
- `97: reinin_audit/audit/independent_archive/verify_inclusions.py` · 11984 Б · code · `627bf4a2010aadd325f77144eb053981fdb6a3ff44f508219d7581e184e0e540` 
- `98: reinin_audit/audit/independent_archive/verify_package.py` · 4548 Б · code · `ae82882df3092d88026cebeaa395f70ddd3b8c2bfb3fc9ced215f6141448bbe1` 
- `99: reinin_audit/audit/model_audit.py` · 10029 Б · code · `671c6fbd289d76a082f87c76de5899a8a2b5a3c89c7966dc5b401b07fe848006` 
- `100: reinin_audit/audit/report/build_report.py` · 4900 Б · code · `8c4b2e9b4556ac571ff43952b0dae95a710382b208727e2d8cbc548dafd66df3` 
- `101: reinin_audit/audit/report/header.tex` · 1184 Б · document · `c401b0f7d15095946842251a5c71ffbbc89b9cfcfc019eaea38b3639f36f22ad` 
- `102: reinin_audit/audit/report/hyphenation.tex` · 65525 Б · document · `4792db5981af2110075685d6c6e9ab9277cc48e0bd7b1a23eb103b7141b8f306` 
- `103: reinin_audit/audit/report/instrument_matrix.html` · 133168 Б · document · `a19705818cbcb6742c05cc10c7dc210fc486fccf687de26aeb8719c6678052d8` D0189
- `104: reinin_audit/audit/report/instrument_matrix.json` · 64829 Б · result_candidate · `be9704b5c2b28c9020531ccd5065f251af26facc73ce669792b85066e59e77cb` 
- `105: reinin_audit/audit/report/main.md` · 117007 Б · document · `3b1bc2f1b4dad61f78c6a5c7d221b65097544336f3d19e8def6d830bfe47b0cf` 
- `106: reinin_audit/audit/report/pdf_build_summary.json` · 130 Б · result_candidate · `ceb237940bce5b3c5ba45381143ab09cd25c68b01ea68cf6f03bb3574f18a78f` 
- `107: reinin_audit/audit/report/pdf_qa_summary.json` · 434 Б · result_candidate · `115ec486337510e5caab12fbdcdb343f0ffd34aecd70acbe3b92d6caae7e6d44` 
- `108: reinin_audit/audit/report/source_map.json` · 91860 Б · result_candidate · `a6e5599c8b4964ec209943707aab5dcc03a15ff16f1ab643d61bc86544b5f010` 
- `109: reinin_audit/audit/report/source_map.md` · 36089 Б · document · `c71a03a95dc6fc81c790a732e177e8b0b87fb0c64da28f01e7b3bb49bba952cd` 
- `110: reinin_audit/audit/repository/formalization/base/01-hadamard-and-correspondence.md` · 22255 Б · document · `e08994f1e29219551af90d27dbf7ad1c6a599f702a5b4ed1fae8c16f3eade9da` D0281
- `111: reinin_audit/audit/repository/formalization/base/01a-hadamard-technical.md` · 15396 Б · document · `dfa4d194c863b2a22b0ae113e648a336d53245644bc011f3de429119a66d011a` D0278
- `112: reinin_audit/audit/repository/formalization/base/01b-gulenko-newman.md` · 8183 Б · document · `451375904630afdf94f2ed4174597dd6710d3434fe11d5f5089d7d049b16cb68` D0076
- `113: reinin_audit/audit/repository/formalization/base/02-generations-and-invariant-formulas.md` · 25900 Б · document · `5c6c368cfa8c6ec1d47c8fc0030d14a6f6a38f93c3c14018e9ef7fed399cd865` D0106
- `114: reinin_audit/audit/repository/formalization/base/02a-fourth-generation-algebra.md` · 14661 Б · document · `c35eedd622b3017556e5c340c0e1f6c8d11242d7973f52939b63d372ef4b4aa5` D0237
- `115: reinin_audit/audit/repository/formalization/base/03-xnor-components.md` · 11378 Б · document · `97c08f04957e14f4d16829027f5398304c2a4e2f4e4a5748ad85971bcbed44eb` D0173
- `116: reinin_audit/audit/repository/sources/primary/markdown таблицы.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `117: reinin_audit/audit/source_inventory.json` · 4430 Б · result_candidate · `7b15b2c038139ca9a67f86cc74efa84b114e22f8f42d9d4835acc91531481eab` 
- `118: reinin_audit/audit/test_replay/check_1.stderr.txt` · 5185 Б · document,result_candidate · `878030c3921ac524e32736b86f18addd93d8fbadaba4ea0908d424126f725ef6` 
- `119: reinin_audit/audit/test_replay/check_1.stdout.txt` · 0 Б · document,result_candidate · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `120: reinin_audit/audit/test_replay/check_2.stderr.txt` · 0 Б · document,result_candidate · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `121: reinin_audit/audit/test_replay/check_2.stdout.txt` · 372 Б · document,result_candidate · `e8323a65613fda353b70c42f6a9e5ce1baa6453dfd0d8b4137d2f016902f6ab4` 
- `122: reinin_audit/audit/test_replay/check_3.stderr.txt` · 948 Б · document,result_candidate · `82ed5caed04bcc97400da30e60668fafbb91dc48519d704c49ca48f5a1c0cbf7` 
- `123: reinin_audit/audit/test_replay/check_3.stdout.txt` · 0 Б · document,result_candidate · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `124: reinin_audit/audit/test_replay/summary.json` · 783 Б · result_candidate · `891410fee2067a04f6eb75ee78cd8dc6a2e45cb2c584cf34ca2a956036033545` 
- `125: reinin_audit/audit_reinin_2026-11-03.pdf` · 273327 Б · document · `28988412417e2e45988493080afaadc121c385078bfb00bfad71f4a83e8e9531` 
- `126: reinin_audit/compare_results.py` · 7394 Б · code,result_candidate · `b8db1b78ab1f299d7c8ccd402db615858d01e15bb50b98cfdb6eedfb00cb094b` 
- `127: reinin_audit/new_checks/README.md` · 21303 Б · README,result_candidate · `682b43cb5012699ca1c7760633901d5324e3fd2adad355056efbf8c910d3f846` 
- `128: reinin_audit/new_checks/expected_invariant_tools.json` · 33699 Б · result_candidate · `c8a100e14bb19131c2c110770cb9ab6f0ab0e96e47d08c572fc36ee46fa4ab33` D0242
- `129: reinin_audit/new_checks/verify_invariant_tools.py` · 34978 Б · code,result_candidate · `611ccb1f0febb825bdf3693334b9712d8b030aab7cc440b4e6e507850bc3ca5a` 
- `130: reinin_audit/packaging_checks/groups.stderr.txt` · 0 Б · document,result_candidate · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `131: reinin_audit/packaging_checks/groups.stdout.txt` · 1969 Б · document,result_candidate · `d9d8dd87e49704f80df1d8badea9505cc89052c87e3c6c6c994c303aaba78ef9` D0271
- `132: reinin_audit/packaging_checks/groups_execution.json` · 1014 Б · result_candidate · `9899a38de10a90a0e7dc6f5819cd2a9e358e22d45a58432b0de916f919ef1122` 
- `133: reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip` · 2145011 Б · zip · `53777b6d527097e1a375ba3bbaa5793220747ccd4c1ae368cfa94f5913d7d70e` 
- `134: reinin_audit/requirements.txt` · 201 Б · document · `0800302005107fb5ecdc48c4be9301039754592e46c2d5dcd94bebc0c6d609c3` 
- `135: reinin_audit/research_sources/PROVENANCE.json` · 33648 Б · result_candidate · `0afaccefc7b43253525461c6d625c29c0caaffe9528eb5cfbb6f101a08a910f5` 
- `136: reinin_audit/research_sources/repository/AGENTS.md` · 2241 Б · document · `ac54fecfde00b29946f3bc879735e89e41048c778026df2baffec189fca8b620` 
- `137: reinin_audit/research_sources/repository/HANDOFF.md` · 19885 Б · document · `35101d301b8a0c59aa0aa70cfccced96a83f26eebc4d4add65253be8d6ede1d3` 
- `138: reinin_audit/research_sources/repository/README.md` · 5071 Б · README · `eb61dbf89e8224d1322790cf118e92b257de5281bb892bec06c12b84d730d7b7` 
- `139: reinin_audit/research_sources/repository/agent-researches/2026-09-08_model-a_2-cocycle.md` · 25401 Б · document · `4d7097d8a7725f82dfa6717c7192ca398ca591b51f199af7f979f48932fa86d3` D0087
- `140: reinin_audit/research_sources/repository/agent-researches/2026-09-08_model-a_systems_interpretation.md` · 54656 Б · document · `a36ed8c9b91fb329914c87e3f66104ae8ef631d8ef20aca7882214009560fbf5` D0194
- `141: reinin_audit/research_sources/repository/agent-researches/2026-09-08_trait-systems_selectors_model-a.md` · 45712 Б · document · `0c90195f195e2d8ad098941fd30ab34baebbd808bc43e93d0d460bafc884a9cd` D0011
- `142: reinin_audit/research_sources/repository/agent-researches/2026-09-08_traits-relations_cocycles-braces_explained.md` · 74350 Б · document · `347b41e766247dcd59b4ed33268e5e78346accf4f47cfc27174f24bc717e2f94` D0054
- `143: reinin_audit/research_sources/repository/agent-researches/2026-09-14-memorandum-dlya-pereproverki-teorii-spleteniya.md` · 48865 Б · document · `cecd55196994e7fc046265e93bbd6aee13fbe9b8ae8fa02936b37c66ef3f2d55` D0252
- `144: reinin_audit/research_sources/repository/agent-researches/2026-09-14-teoriya-spleteniya.md` · 45414 Б · document · `379ef320b63f35024d8d53e23ff6e4688d4b13dfd6afab9e7fd087901ae1dea2` D0055
- `145: reinin_audit/research_sources/repository/agent-researches/2026-09-15-spletenie-mental-i-tor.md` · 24951 Б · document · `8500df53be413124252ee3db7162c2b4b6645e6f49cd30bf8e5fbb44281cb45a` D0155
- `146: reinin_audit/research_sources/repository/agent-researches/2026-09-24-d8xc2-actions-plan.md` · 15843 Б · document · `0e4d76433996cd88e00001480e2d782008ce284d6e311644e5bf7f00e6b24f3e` D0015
- `147: reinin_audit/research_sources/repository/agent-researches/2026-09-24-subgroup-actions.md` · 29211 Б · document · `5bcf0904f63be284dd834fc7da4cf3ee77409abfdfe748c20f21988bd65cd0fc` D0104
- `148: reinin_audit/research_sources/repository/agent-researches/2026-09-24-zadachi-invarianty-arp.md` · 28458 Б · document · `191adccf468bcd1b402d78086c8c7a6ddecee5e3af58b3c67cebce2d1424b08c` D0026
- `149: reinin_audit/research_sources/repository/agent-researches/2026-09-25-orbit-kernels.md` · 33381 Б · document · `c1ab63ff3e41bc8e78c5a0a0955ac9a5b96e87512a12977facc2d7e999574150` D0234
- `150: reinin_audit/research_sources/repository/agent-researches/2026-09-28-tetrad-classification.md` · 53882 Б · document · `2a9cc20037270521e904317c063c0c81a968dafaa6953e1038a98b30e7d2bd18` D0048
- `151: reinin_audit/research_sources/repository/agent-researches/2026-09-29-dichotomy-formalization.md` · 44661 Б · document · `82bd59a3177427f5e364d992e4cc76211b1286d3becc8a8ea8a022b132f7faab` D0153
- `152: reinin_audit/research_sources/repository/agent-researches/2026-09-29-fraktal-H16-i-gruppa-8T9.md` · 19781 Б · document · `113a2e92b4752b365eef89dacaf4ff0a40a5f742c2773c5808f6d9b0b0de99e3` D0021
- `153: reinin_audit/research_sources/repository/agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md` · 26918 Б · document · `3ca8d59bcbfe3a6d5a3ed7a4e26849ad37633917cd5594a061a51f250621e878` D0063
- `154: reinin_audit/research_sources/repository/agent-researches/formalizaciya-sistemy-gulenko-nyumana.md` · 19885 Б · document · `6741da69bae596efd60ae98f72693315d63728ad62a7c2b902c9232b40543c87` D0121
- `155: reinin_audit/research_sources/repository/agent-researches/tetrad-invariants-positivism-questimity.md` · 17395 Б · document · `66b2d28dab9d65914014c9b59dfc7ba80c43b7ac277e04b6f83cfde5d1f486cc` D0120
- `156: reinin_audit/research_sources/repository/formalization/base/00-index.md` · 9072 Б · document · `54b328c2c91b94f63ab2b659f85a2c3ba161753df78d7dc61835ce6d70afa568` 
- `157: reinin_audit/research_sources/repository/formalization/base/01-hadamard-and-correspondence.md` · 22255 Б · document · `e08994f1e29219551af90d27dbf7ad1c6a599f702a5b4ed1fae8c16f3eade9da` D0281
- `158: reinin_audit/research_sources/repository/formalization/base/01a-hadamard-technical.md` · 15396 Б · document · `dfa4d194c863b2a22b0ae113e648a336d53245644bc011f3de429119a66d011a` D0278
- `159: reinin_audit/research_sources/repository/formalization/base/01b-gulenko-newman.md` · 8183 Б · document · `451375904630afdf94f2ed4174597dd6710d3434fe11d5f5089d7d049b16cb68` D0076
- `160: reinin_audit/research_sources/repository/formalization/base/02-generations-and-invariant-formulas.md` · 25900 Б · document · `5c6c368cfa8c6ec1d47c8fc0030d14a6f6a38f93c3c14018e9ef7fed399cd865` D0106
- `161: reinin_audit/research_sources/repository/formalization/base/02a-fourth-generation-algebra.md` · 14661 Б · document · `c35eedd622b3017556e5c340c0e1f6c8d11242d7973f52939b63d372ef4b4aa5` D0237
- `162: reinin_audit/research_sources/repository/formalization/base/03-xnor-components.md` · 11378 Б · document · `97c08f04957e14f4d16829027f5398304c2a4e2f4e4a5748ad85971bcbed44eb` D0173
- `163: reinin_audit/research_sources/repository/formalization/base/04-jung-basis-construction.md` · 10624 Б · document · `8e4a1e2b32bd60da29ee02316fcf17e91cad957b65458d3cd2efc18b9186b7aa` 
- `164: reinin_audit/research_sources/repository/formalization/base/90-status-and-provenance.md` · 22800 Б · document · `595ba178d3c39a4b2a0a5a6a5a3f3949e06efe3c2f08681ead373cff384ff261` 
- `165: reinin_audit/research_sources/repository/formalization/equivariant-8T9/FORMALIZATION.md` · 9953 Б · document · `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c` D0313
- `166: reinin_audit/research_sources/repository/sources/context/gpt-output.md` · 51450 Б · document,input,result_candidate · `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf` D0315
- `167: reinin_audit/research_sources/repository/sources/primary/formuly-dihotomij-arp.md` · 1742947 Б · document,input · `2fed6fecc5d04abb087bb74925a3ed4993fda6c2517c2050fb9536040d3a0b10` D0052
- `168: reinin_audit/research_sources/repository/sources/primary/klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `169: reinin_audit/research_sources/repository/sources/primary/klassifikaciya-tetrahotomij-po-formulam.md` · 7384 Б · document,input · `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e` D0111
- `170: reinin_audit/research_sources/repository/sources/primary/logicheskoe-postroenie-formul-arp.md` · 35316 Б · document,input · `3e8c45823a22b5c13466bd86ea6dc2797f46d5741bba2e700d7b059b20a02fe0` D0067
- `171: reinin_audit/research_sources/repository/sources/primary/markdown таблицы.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `172: reinin_audit/research_sources/repository/sources/primary/metapriznaki.md` · 863739 Б · document,input · `1b551a1c85a07e4d083a73d38430b5f36c103bb5aae9499e86acd02635bf3954` D0029
- `173: reinin_audit/research_sources/repository/sources/primary/sootvetstvie-formul-arp-tmp.md` · 8767 Б · document,input · `7ba1178010d926c0f342327c006a6408bae1e227884e625b5c02bcf367616fd7` D0142
- `174: reinin_audit/research_sources/repository/sources/primary/spisok-formul-arp.md` · 8904 Б · document,input · `26e005a9fa33e238554581b054cd32c34ce8f718b07aea1c3e98d06f75876efd` D0043
- `175: reinin_audit/research_sources/repository/sources/primary/Обзор связи АРП и мА.md` · 1136724 Б · document,input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `176: reinin_audit/research_sources/repository/sources/primary/Полная Формализация соционики.md` · 1961536 Б · document,input · `b1891d6caf6803ccaa40f3e856c00694ffb85aa33987622e7c8a27bef8d7a998` D0214
- `177: reinin_audit/research_sources/repository/sources/primary/Системы Импримитивности в Соционике.md` · 659186 Б · document,input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `178: reinin_audit/run_audit.py` · 19189 Б · code · `dcf5515ad2881c0c07e6bef9bc0012e3e5f73d991ce56c628906fe870e6c34d2` 
- `179: reinin_audit/upload/gpt output.md` · 51450 Б · document · `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf` D0315
- `180: reinin_audit/upload/reinin-formal-tools-deep-research-prompt.md` · 73214 Б · document · `ab27db5738ceb104692118dba880328bf8e0d5a597a2bcc4c8137d1592c87d68` D0206
- `181: reinin_audit/validation/README.md` · 1835 Б · README · `1fa39456bcf2a9e903d2f769911fb3d2389510998a72429b8730d9ae00c7e118` 
- `182: reinin_audit/validation/SUMMARY.json` · 873 Б · result_candidate · `9f7bf437f02179f2c3282a87ff13728c689c4367c595b7a24e38d2a47a235f50` 
- `183: reinin_audit/validation/audit/canonical_results/canonical_algebra_results.json` · 47990 Б · result_candidate · `d654a95e68d397cea225d4fa2caf20330452e1589eb54863bc4d27bd1014ae23` D0262
- `184: reinin_audit/validation/audit/core_results/all_bijections.jsonl.gz` · 206245 Б · result_candidate · `796516f8b05b23a750a32c9e2507ea52a4a4664c1f3d159a5c5ca7d8ae1c259f` D0136
- `185: reinin_audit/validation/audit/core_results/model_audit_results.json` · 26380 Б · result_candidate · `38755389e6d70f54ba2b2229f714d235d040142f40287d19fbd348b272a2c5ea` D0058
- `186: reinin_audit/validation/audit/core_results/primary_tables.json` · 5757 Б · table,result_candidate · `3fd8ccb2f41dbb20f2900143dc713c8ae3149a7734318e0e0d7d7a200fcf8f79` D0068
- `187: reinin_audit/validation/audit/formula_architecture/exceptional_bridge_results.json` · 11263 Б · result_candidate · `f4f3ba5945d866ed6a965560fed75f2522c1d42e217676f41628ebf077531458` D0307
- `188: reinin_audit/validation/audit/formula_architecture/literal_equivariance_results.json` · 3148 Б · result_candidate · `86160a164a0604d2e32412fadf7733956b2ac59c474b9d82a9a0fb6b6a8696e8` D0157
- `189: reinin_audit/validation/audit/formula_architecture/structural_mechanism_results.json` · 8860 Б · result_candidate · `c195460752921cabe7939388c8a53d55eeae486de1574875b7f09a12e4d1c550` D0233
- `190: reinin_audit/validation/audit/groups_cocycles/results.json` · 31133 Б · result_candidate · `e877633714315d13e967b30cfee26a226d97b1d3cc13a909d965385aea06cfe7` 
- `191: reinin_audit/validation/audit/independent_archive/new_package_protocol/execution.json` · 1554 Б · result_candidate · `68f07c210f2cf46d04aab93ceb876995666396f92019504183c415e34e06cddc` 
- `192: reinin_audit/validation/audit/independent_archive/new_package_protocol/integrity.json` · 8586 Б · result_candidate · `524ead75e2ad466a633a0a1541edf78844eab772608947908e7452f7db64eccd` D0095
- `193: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/CATALOGUE.md` · 58900 Б · document · `f4faaab05fae0399455be51e012b7197f0c2e3ef0929bc08a16247da42a077c9` D0308
- `194: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_base_tables.py` · 57378 Б · table,code · `99d972758bf1a6f2e4da82ba736bb36acef572aa3857c81b28e8397d91151087` D0177
- `195: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `196: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `197: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/build_partition_classification.py` · 29017 Б · code · `a196d6a8d693b55f395200413bed7c42a08e5e24ffc709c38e3b2baeb51e3789` D0188
- `198: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/catalogue.json` · 505402 Б · result_candidate · `415cac764e5ceddc26313307e39f03983bb751aff5b1b2548850191c17c64dc2` D0072
- `199: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inclusion-language.json` · 574 Б · result_candidate · `ee118504ca20f977d11333ce40d7ba968b092ead20f0c3e3b0504b8665320de2` D0294
- `200: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inclusions.jsonl.gz` · 265813 Б · result_candidate · `2d61eda9207352e7d3c8101798f8d85dfbc6887297d46f0871b1f077b07eae73` D0050
- `201: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inputs.json` · 1114966 Б · result_candidate · `ffd95b7282c190bf40f159c93e90e5f42b90374fe7330cbdb5c8efc373de6ee9` D0319
- `202: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/manifest.json` · 1914 Б · manifest · `0e181ac5af9128dcf9bbd7660b37acd85a991442ad372a9e8edea0b0ec0fcbe6` D0014
- `203: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/octochotomy-source-check.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `204: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/summary.json` · 797 Б · result_candidate · `b56dd914893e1953e21a89947a9f28b644162d250635590d7180818316087b5b` D0221
- `205: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/tetrachotomy-source-check.json` · 3441210 Б · result_candidate · `d06b5e76cedfdbe9b97257b8a8992ef04c25d4c9dfed7b5e05af48dc213da112` D0255
- `206: reinin_audit/validation/audit/independent_archive/new_package_protocol/replay_comparison.json` · 4925 Б · result_candidate · `db5781aff6e444e2f2cc51c99df1bd3d47e95ba4c638896d69009d9bf9a674f7` D0273
- `207: reinin_audit/validation/audit/independent_archive/new_package_protocol/source_comparison.json` · 2893 Б · result_candidate · `df902cefdd0b4f2dd2ec45a01d73816cf3accec8e0c57c56a0f66a9134071b59` 
- `208: reinin_audit/validation/audit/independent_archive/results/independent_atoms.jsonl.gz` · 225105 Б · result_candidate · `4ea26295f63a64c45a4e238ba055c641d699d7b5b4039651b58983ec86fc45e3` 
- `209: reinin_audit/validation/audit/independent_archive/results/independent_results.json` · 512230 Б · result_candidate · `4e645778ef7b40b45f5da83d42b322ad0c648331e19a4c04b052b466a68a98db` D0090
- `210: reinin_audit/validation/audit/independent_archive/results/independent_summary.json` · 1426 Б · result_candidate · `cec2a603995230b9a8d768d203a207e9719ba9df5e2c7845ec995d894475e7a3` D0251
- `211: reinin_audit/validation/audit/independent_archive/results/parsed_primary.json` · 6832 Б · result_candidate · `b68e20d2cd7bb1798496e786dc53224cc9ca80ece7ef820d6e3c6531a538492f` D0224
- `212: reinin_audit/validation/audit/independent_archive/reviewer_checks.json` · 324 Б · result_candidate · `a35790b01c7682417d9e1f2e7d6ea4d1d26a958cb498949276d353436414e6fb` D0192
- `213: reinin_audit/validation/audit/independent_archive/reviewer_equivariance_checks.json` · 516 Б · result_candidate · `e02bed03ac98eef1b19e25a68940bf7c9ecee23e91ff6715c5a475856fc9376d` D0280
- `214: reinin_audit/validation/comparisons/archive_pairs.json` · 4077 Б · result_candidate · `8c2dfdea8964f7408b4f118985599d8b4c3438a37455b10b6094ff4afabfbcbe` 
- `215: reinin_audit/validation/comparisons/archive_replay.json` · 6900 Б · result_candidate · `4cc97be54a0ad50aeb95e4853d165a898aeee8358362737aa104d7b2ecaedf0c` 
- `216: reinin_audit/validation/comparisons/archive_tetrads.json` · 5723 Б · result_candidate · `1ff4b396c881248cbdc49119e3b181c4626095948b510da0ff229f0764dba66e` 
- `217: reinin_audit/validation/comparisons/bridge.json` · 569 Б · result_candidate · `be1c3d53e3dc680a9762c2f2f6d6f73ae09929f7d52d001ca05b5cb350839adf` 
- `218: reinin_audit/validation/comparisons/canonical.json` · 564 Б · result_candidate · `f42367bff61329bb100291001bed942ed1d7376ced51a320457323da147896bd` 
- `219: reinin_audit/validation/comparisons/core.json` · 1624 Б · result_candidate · `3581f0a0df68aeacc2f7c6085280826d0d4f18d073202dcb2be4bcc9c29737e2` 
- `220: reinin_audit/validation/comparisons/groups.json` · 583 Б · result_candidate · `935d3c0456c0ad9ccdc7f8b95325100f28dd13846fa4fa0f908358a8ca2ecc78` 
- `221: reinin_audit/validation/comparisons/inclusions.json` · 2162 Б · result_candidate · `a42c61c7a9a530c0214aced94f1f41ed7b942293902826e2a0d6a48435a35be5` 
- `222: reinin_audit/validation/comparisons/invariant_tools.json` · 541 Б · result_candidate · `192b5357dee9c9bc787838dee97b3263611b704b7c7784cd9fdf1fed9e106d6c` 
- `223: reinin_audit/validation/comparisons/literal.json` · 574 Б · result_candidate · `27427f7b88d28d38273a1a6017313dd0fe22d5dad700a30dff44e4674afd9b6a` 
- `224: reinin_audit/validation/comparisons/review.json` · 545 Б · result_candidate · `5904de3bb472fec8c75855b162b74dda066a5ed903c3c27115c986a09d9b667d` 
- `225: reinin_audit/validation/comparisons/review_equivariance.json` · 584 Б · result_candidate · `8d7d2fc12fb4d9b6b3f7d188c727b034ac409516b3c35d9ce609b5275748c829` 
- `226: reinin_audit/validation/comparisons/structural.json` · 577 Б · result_candidate · `c904d5c795ca81ad3a49fb64fe4b6088ad9f66e90f3260eeebb7d02f36458760` 
- `227: reinin_audit/validation/execution.json` · 8842 Б · result_candidate · `75e54f018561890e91ab6d648b597c72a641284998a582d4a6872badbd68028f` 
- `228: reinin_audit/validation/logs/archive_pairs.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `229: reinin_audit/validation/logs/archive_pairs.stdout.txt` · 1657 Б · document · `95bca440e3295ba3e31b7bd31af9ef7ff32c5b3987706267cb7671d57ef913c9` 
- `230: reinin_audit/validation/logs/archive_replay.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `231: reinin_audit/validation/logs/archive_replay.stdout.txt` · 328 Б · document · `0d0cb45c379803df2a0db553d197ca515ea9732d1ea79542019b839a9344dc5b` 
- `232: reinin_audit/validation/logs/archive_tetrads.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `233: reinin_audit/validation/logs/archive_tetrads.stdout.txt` · 698 Б · document · `0fb925bfc84c6e7b53a01b4cea0b0d3a1f8be4b982d4b0b7f47d6d718f197cf6` D0019
- `234: reinin_audit/validation/logs/bridge.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `235: reinin_audit/validation/logs/bridge.stdout.txt` · 1051 Б · document · `17e11636b87cb6a84f53e26028ff7546dfbb2961f7a447ea04f42d1c6c46c8d6` 
- `236: reinin_audit/validation/logs/canonical.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `237: reinin_audit/validation/logs/canonical.stdout.txt` · 535 Б · document · `93b96a56307809cc08b0dd312531e2fb18f0f2809a32f57bbeffb626f42402a2` 
- `238: reinin_audit/validation/logs/core.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `239: reinin_audit/validation/logs/core.stdout.txt` · 16459 Б · document · `f7384404e20f815c2f90f45b8b29f5797a42908c8b1a5df31d36155b1e29a479` 
- `240: reinin_audit/validation/logs/groups.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `241: reinin_audit/validation/logs/groups.stdout.txt` · 1969 Б · document · `d9d8dd87e49704f80df1d8badea9505cc89052c87e3c6c6c994c303aaba78ef9` D0271
- `242: reinin_audit/validation/logs/inclusions.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `243: reinin_audit/validation/logs/inclusions.stdout.txt` · 1426 Б · document · `cec2a603995230b9a8d768d203a207e9719ba9df5e2c7845ec995d894475e7a3` D0251
- `244: reinin_audit/validation/logs/invariant_tools.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `245: reinin_audit/validation/logs/invariant_tools.stdout.txt` · 33699 Б · document · `c8a100e14bb19131c2c110770cb9ab6f0ab0e96e47d08c572fc36ee46fa4ab33` D0242
- `246: reinin_audit/validation/logs/literal.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `247: reinin_audit/validation/logs/literal.stdout.txt` · 568 Б · document · `2b79efde14754efb92308fd1e750b11574dc417fe8d2b3801150dc6ed6c2da46` 
- `248: reinin_audit/validation/logs/review.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `249: reinin_audit/validation/logs/review.stdout.txt` · 324 Б · document · `a35790b01c7682417d9e1f2e7d6ea4d1d26a958cb498949276d353436414e6fb` D0192
- `250: reinin_audit/validation/logs/review_equivariance.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `251: reinin_audit/validation/logs/review_equivariance.stdout.txt` · 516 Б · document · `e02bed03ac98eef1b19e25a68940bf7c9ecee23e91ff6715c5a475856fc9376d` D0280
- `252: reinin_audit/validation/logs/structural.stderr.txt` · 0 Б · document · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `253: reinin_audit/validation/logs/structural.stdout.txt` · 4798 Б · document · `dd61276be58ec7a70b92f8b8d77a2186921d065804a45e85e93c42a79a71fd2a` D0276
- `254: reinin_audit/validation/new_checks/invariant_tools_results.json` · 33699 Б · result_candidate · `c8a100e14bb19131c2c110770cb9ab6f0ab0e96e47d08c572fc36ee46fa4ab33` D0242
- `255: reinin_audit/validation/reproduced/octochotomy-source/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `256: reinin_audit/validation/reproduced/octochotomy-source/change-ledger.json` · 126699 Б · result_candidate · `a5aaca7c0919bb587a6bc2a580e107a6b83ffe4d88a4a00a76bfa0c9f5696c31` D0199
- `257: reinin_audit/validation/reproduced/octochotomy-source/corrected.md` · 509425 Б · document · `503532cbbae55280a435a64ba32a47a5469945baed7d2f2192efe231c783373d` D0093
- `258: reinin_audit/validation/reproduced/octochotomy-source/inputs.json` · 798946 Б · result_candidate · `ffa0e304809fe984592a30c1e5cd6ddbf4b383acaca76b1a56fbedfd42a9dfdb` D0318
- `259: reinin_audit/validation/reproduced/octochotomy-source/manifest.json` · 1241 Б · manifest · `a1ae958343772f5a411ce4cf070f1465fc7143322e01dd96a326440fddcd957a` D0190
- `260: reinin_audit/validation/reproduced/octochotomy-source/original.md` · 484914 Б · document · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `261: reinin_audit/validation/reproduced/octochotomy-source/prepare_octochotomy_remediation.py` · 18243 Б · code · `79bcc1427a6c5bde9925d50ed3a5b8e45ef4274950b5a37ce179cde74123e349` D0139
- `262: reinin_audit/validation/reproduced/octochotomy-source/results.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `263: reinin_audit/validation/reproduced/octochotomy-source/summary.json` · 639 Б · result_candidate · `cd9ede3fd3355bb5b0428c1c2db0743859a411902795c9d59409bf5e0bf19944` D0249
- `264: reinin_audit/validation/reproduced/tetrad-source/ACCEPTANCE.md` · 94985 Б · document · `20f1362c86fc0699bf838016746c93cab20b25bfb3c2c12e526b233fb6c3089f` D0038
- `265: reinin_audit/validation/reproduced/tetrad-source/archive-generations.md` · 508 Б · document · `e53398bef9324d2e689b751bdb179cc9bf4693e58a7341129012673033a39aec` D0285
- `266: reinin_audit/validation/reproduced/tetrad-source/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `267: reinin_audit/validation/reproduced/tetrad-source/baseline-corrected.md` · 180119 Б · document · `6498273927245c6ce37d26cbe711185828e7b15f441af11fa81de8ebba309a49` D0115
- `268: reinin_audit/validation/reproduced/tetrad-source/baseline-ledger.json` · 24078 Б · result_candidate · `b279b7f45a71b13c6d468443946b8cc1be4edc0d7329ccbe67686ab15d758e67` D0216
- `269: reinin_audit/validation/reproduced/tetrad-source/corrected.md` · 179753 Б · document · `0e869a7501d9c4e16e3c6369009cff5a4a6524cbcd762c27cbfc3f530e575473` D0016
- `270: reinin_audit/validation/reproduced/tetrad-source/ledger.json` · 29557 Б · result_candidate · `d783c4c8cebc9861ea4e7a24ecc15394a6c085c7b783a11b5e67a0000c812596` D0265
- `271: reinin_audit/validation/reproduced/tetrad-source/manifest.json` · 1862 Б · manifest · `c29df58383fa271564d799d6f896b215d39223fdb83be4a8314f6a94d078effa` D0235
- `272: reinin_audit/validation/reproduced/tetrad-source/original.md` · 180199 Б · document · `64ac625e8d4d4003a022a21e0d78b1f2feb70d2352fcff71c6d0f44a8f628517` D0116
- `273: reinin_audit/validation/reproduced/tetrad-source/prepare_tetrachotomy_release.py` · 20957 Б · code · `9fb333d86303ee1920723788cc290047460e28ba0998c351ac896731b837c2c2` D0186
- `274: reinin_audit/validation/reproduced/tetrad-source/primary-models.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `275: reinin_audit/validation/reproduced/tetrad-source/results.json` · 4793271 Б · result_candidate · `d99a750ed7cb83c171f9138ed2b46f07c591fd4da495c9e1689db9453aeea14c` D0270
- `276: reinin_audit/validation/reproduced/tetrad-source/summary.json` · 698 Б · result_candidate · `0fb925bfc84c6e7b53a01b4cea0b0d3a1f8be4b982d4b0b7f47d6d718f197cf6` D0019
- `277: reinin_audit/validation/tested_package_files.json` · 34684 Б · result_candidate · `c23e1aebe33641d2cf23edc50fda27108d017eb40b7eaa21f8d9cae0e8707273` 

### `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip`

Записей: 48 · CRC: passed · 

- `0: FULL-CLASSIFICATION.md` · 84043 Б · document · `4104f09168e95504d616617a5d242021133997b0b5e50856db08193cb4a227ca` 
- `1: PACKAGE-SHA256.json` · 8021 Б · result_candidate · `8bee45f278dcbfb5677b040971f388684bc4c8a042073da14347786af89e7e44` 
- `2: README.md` · 7563 Б · README · `f82f6e964b271f3fd8eba6f60489af33a2c08bdb82171cc7ce24e34549779144` 
- `3: calculation/CATALOGUE.md` · 58900 Б · document · `f4faaab05fae0399455be51e012b7197f0c2e3ef0929bc08a16247da42a077c9` D0308
- `4: calculation/audit_base_tables.py` · 57378 Б · table,code · `99d972758bf1a6f2e4da82ba736bb36acef572aa3857c81b28e8397d91151087` D0177
- `5: calculation/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `6: calculation/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `7: calculation/build_partition_classification.py` · 29017 Б · code · `a196d6a8d693b55f395200413bed7c42a08e5e24ffc709c38e3b2baeb51e3789` D0188
- `8: calculation/catalogue.json` · 505402 Б · result_candidate · `415cac764e5ceddc26313307e39f03983bb751aff5b1b2548850191c17c64dc2` D0072
- `9: calculation/inclusion-language.json` · 574 Б · result_candidate · `ee118504ca20f977d11333ce40d7ba968b092ead20f0c3e3b0504b8665320de2` D0294
- `10: calculation/inclusions.jsonl.gz` · 266974 Б · result_candidate · `f53bc393d5de95886ad953271c18edab56cb052c34dbd30fd291f99268f01b81` 
- `11: calculation/inputs.json` · 1114966 Б · result_candidate · `ffd95b7282c190bf40f159c93e90e5f42b90374fe7330cbdb5c8efc373de6ee9` D0319
- `12: calculation/manifest.json` · 1914 Б · manifest · `35b39cffcaf98753a465eb7579e033e9e8c87e38e4b9c01df4b3f183c69153ba` 
- `13: calculation/octochotomy-source-check.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `14: calculation/summary.json` · 797 Б · result_candidate · `b56dd914893e1953e21a89947a9f28b644162d250635590d7180818316087b5b` D0221
- `15: calculation/tetrachotomy-source-check.json` · 3441210 Б · result_candidate · `d06b5e76cedfdbe9b97257b8a8992ef04c25d4c9dfed7b5e05af48dc213da112` D0255
- `16: octochotomy-source/audit_octochotomy_source.py` · 14207 Б · code · `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60` D0209
- `17: octochotomy-source/change-ledger.json` · 126699 Б · result_candidate · `a5aaca7c0919bb587a6bc2a580e107a6b83ffe4d88a4a00a76bfa0c9f5696c31` D0199
- `18: octochotomy-source/corrected.md` · 509425 Б · document · `503532cbbae55280a435a64ba32a47a5469945baed7d2f2192efe231c783373d` D0093
- `19: octochotomy-source/inputs.json` · 798946 Б · result_candidate · `ffa0e304809fe984592a30c1e5cd6ddbf4b383acaca76b1a56fbedfd42a9dfdb` D0318
- `20: octochotomy-source/manifest.json` · 1241 Б · manifest · `a1ae958343772f5a411ce4cf070f1465fc7143322e01dd96a326440fddcd957a` D0190
- `21: octochotomy-source/original.md` · 484914 Б · document · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `22: octochotomy-source/prepare_octochotomy_remediation.py` · 18243 Б · code · `79bcc1427a6c5bde9925d50ed3a5b8e45ef4274950b5a37ce179cde74123e349` D0139
- `23: octochotomy-source/results.json` · 1257028 Б · result_candidate · `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007` D0314
- `24: octochotomy-source/summary.json` · 639 Б · result_candidate · `cd9ede3fd3355bb5b0428c1c2db0743859a411902795c9d59409bf5e0bf19944` D0249
- `25: reports/historical-tetrad-replay.md` · 14032 Б · document · `4e756ceab735896beeccbe682798279efd59b48375d446de177da193fd4f5c8c` 
- `26: reports/octochotomy-changes.md` · 239395 Б · document · `1749cb4f6d8625768b23fb8e36050dd4d857b43aa96ff055ce21ca5c43c95be0` 
- `27: reports/tetrachotomy-changes.md` · 94985 Б · document · `20f1362c86fc0699bf838016746c93cab20b25bfb3c2c12e526b233fb6c3089f` D0038
- `28: tetrad-source/ACCEPTANCE.md` · 94985 Б · document · `20f1362c86fc0699bf838016746c93cab20b25bfb3c2c12e526b233fb6c3089f` D0038
- `29: tetrad-source/archive-generations.md` · 508 Б · document · `e53398bef9324d2e689b751bdb179cc9bf4693e58a7341129012673033a39aec` D0285
- `30: tetrad-source/audit_tetrachotomy_source.py` · 37500 Б · code · `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4` D0040
- `31: tetrad-source/baseline-corrected.md` · 180119 Б · document · `6498273927245c6ce37d26cbe711185828e7b15f441af11fa81de8ebba309a49` D0115
- `32: tetrad-source/baseline-ledger.json` · 24078 Б · result_candidate · `b279b7f45a71b13c6d468443946b8cc1be4edc0d7329ccbe67686ab15d758e67` D0216
- `33: tetrad-source/corrected.md` · 179753 Б · document · `0e869a7501d9c4e16e3c6369009cff5a4a6524cbcd762c27cbfc3f530e575473` D0016
- `34: tetrad-source/ledger.json` · 29557 Б · result_candidate · `d783c4c8cebc9861ea4e7a24ecc15394a6c085c7b783a11b5e67a0000c812596` D0265
- `35: tetrad-source/manifest.json` · 1862 Б · manifest · `c29df58383fa271564d799d6f896b215d39223fdb83be4a8314f6a94d078effa` D0235
- `36: tetrad-source/original.md` · 180199 Б · document · `64ac625e8d4d4003a022a21e0d78b1f2feb70d2352fcff71c6d0f44a8f628517` D0116
- `37: tetrad-source/prepare_tetrachotomy_release.py` · 20957 Б · code · `9fb333d86303ee1920723788cc290047460e28ba0998c351ac896731b837c2c2` D0186
- `38: tetrad-source/primary-models.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `39: tetrad-source/results.json` · 4793271 Б · result_candidate · `d99a750ed7cb83c171f9138ed2b46f07c591fd4da495c9e1689db9453aeea14c` D0270
- `40: tetrad-source/summary.json` · 698 Б · result_candidate · `0fb925bfc84c6e7b53a01b4cea0b0d3a1f8be4b982d4b0b7f47d6d718f197cf6` D0019
- `41: verification/final-preservation-check.json` · 42897 Б · result_candidate · `86bc31830b2b77032967905e2312c58a403b75a63a122f5db2e0463988a659c5` 
- `42: verification/final-regression.json` · 19188 Б · result_candidate · `ba3eee6de62966809c192973cc9b7b7884444529d38727a74b42b07a4ae34ff5` 
- `43: verification/final-replay-verification.json` · 7649 Б · result_candidate · `42f28172298e67fb8cb4a8b72d11085ceabe665226c63b2eb669ed2e66b961ac` 
- `44: verification/final-report-and-navigation-check.json` · 2048 Б · result_candidate · `d0f419e17f7c1e2035b9c1ec408784868609ab39204a486002a763e75bf93b95` 
- `45: verification/independent-inclusion-check.json` · 261 Б · result_candidate · `a85f4efb5616ebeddd911bd6ab3027f33cfa7e2d9b6430161352bed3789f95d8` 
- `46: verification/tetrad-application-verification.json` · 366 Б · result_candidate · `a0b16e58529a3d5af00edb7f75deeff684e9ac77b494df90d2bf6c8c60a37b2c` 
- `47: verification/tetrad-source-checkpoint.json` · 503 Б · result_candidate · `350e7583ba6cc553b05c4adc1d49c13d4e9ae7682122fcaaad667a935e7f806d` 

## A0087

Архив: socio_class_invariants_verification · research_package · found_readable

- `agent-researches/socio_class_invariants_verification.zip` · 3185 Б · zip,result_candidate · `3804e4140885e37e22fca747bc4995c285c6470c1b815edc53553dc2806a629a`  · archive

### `agent-researches/socio_class_invariants_verification.zip`

Записей: 2 · CRC: passed · 

- `0: verify_socio_class_invariants.py` · 3516 Б · code · `5963a436d73e1231fc70adebd85a59889f7e81051456c7d5911c6008b2143afe` 
- `1: markdown таблицы(1).md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0088

Архив: socion-affine-checks · research_package · found_readable

- `agent-researches/socion-affine-checks.zip` · 12929 Б · zip,result_candidate · `a19fe5235bad24da04c5a8344e11f30a3b5d4f4d017adc4a3941acc42260ee02`  · archive

### `agent-researches/socion-affine-checks.zip`

Записей: 9 · CRC: passed · 

- `0: models.csv` · 4071 Б · table,result_candidate · `f277c52edc707b5b411db5da890d2b7fbff9927eb85247c3c4aeb208929532eb` D0300
- `1: Reinin.json` · 17817 Б · result_candidate · `9b74f7c864ba46d2d776120e0200c45f3c5d956ca22034c463a557fc473bdcc6` D0181
- `2: laws.csv` · 844 Б · table,result_candidate · `c06fca259871aec390320bf2b7453af1c13b6aa2ffa8cd43807ca0e82724b912` D0231
- `3: group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `4: check.py` · 1838 Б · code,result_candidate · `c13f51315c6ec40edcfefa13ba8376914acf18f3620edd91c5abd48d2b9eebdf` D0232
- `5: marked.json` · 16544 Б · result_candidate · `5226d1244a37cee893aafbf804e6b2ccc9bef32642838fe766cae4ca261e9dbd` D0094
- `6: 09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `7: README.md` · 2542 Б · README · `d086e781ab3a8322526e7f288cdb6c5ef6a2407f6cde312b266c5fcd0333251c` D0256
- `8: TM.json` · 17821 Б · result_candidate · `9c719c489bb656dc4dad742ec8e34e0cf0b92314823cff4deec115219be1795d` D0182

## A0089

Аффинная реконструкция модели А и происхождение 2-коцикла суперэго · research_report · found_readable

- `agent-researches/socion-affine.md` · 12927 Б · document · `9af1e23adb13a10438cdc1c4231aa30e1ac7a32182ff956f99b9c7b10fea6f30` D0179 · research_text

## A0090

Признаки Рейнина и перестановки модели А · research_report · found_readable

- `agent-researches/socion-braces.md` · 48133 Б · document · `7b6282f855e23ebe9d27b5ba3b8e7d0030f61cf216510fac665b8b896a06ca9a` D0141 · research_text

## A0091

Архив: socion-braces · research_package · found_readable

- `agent-researches/socion-braces.zip` · 6525966 Б · zip · `d4529c6d38c3c233fb08fe979b96f794fd21bc9aa5a3eafb898e34a4aefc729c`  · archive

### `agent-researches/socion-braces.zip`

Записей: 30 · CRC: passed · 

- `0: 08-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `1: 09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `2: 10-01b-gulenko-newman.md` · 7011 Б · document · `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33` D0200
- `3: GL.bin` · 322560 Б · other · `cc98cede6c7fbe562b05b15f9d6f970d1feb9577a9d552dacaa5351a23359b08` D0246
- `4: GN.json` · 2616 Б · result_candidate · `d99a13488b5611fa6b7f2d04397204883dab36b61adc82fdbdac8dd3ffc09da8` D0269
- `5: GN_pairs.json` · 16723 Б · result_candidate · `3a31c3fb0912524a346a721cd4727ca55100b1e285062d73a3c41e8bbaae8874` D0060
- `6: H2.json` · 54550 Б · result_candidate · `7dffba3c748d96fbc5f0c64260d6c47b3b25ebaa6a1ceba9e5f3d7eea8c1145a` D0147
- `7: RT_isos.json` · 2946 Б · result_candidate · `cddeeaf7ba55b687ff233ae882b2ea3075aa34b2e5fa00efb25813e643dc80c4` D0250
- `8: Reinin.json` · 17817 Б · result_candidate · `9b74f7c864ba46d2d776120e0200c45f3c5d956ca22034c463a557fc473bdcc6` D0181
- `9: SHA256.txt` · 2298 Б · document · `5336bf11cdb2887639a8683fae3747b909d68b3dc0f0abd63989839fef6c5031` D0096
- `10: TM.json` · 17821 Б · result_candidate · `9c719c489bb656dc4dad742ec8e34e0cf0b92314823cff4deec115219be1795d` D0182
- `11: actions.json` · 9404 Б · result_candidate · `7cb0166646ebb3a2c12fac1f32a4bea41bcb6ce0fda9137472fcf2a637bb30f9` D0145
- `12: all_four.json` · 41007 Б · result_candidate · `8adcb1138be37e0cd1724020bef57e653583631ad5cb30168ea511d2cc6e2d7e` D0162
- `13: both.json` · 2718 Б · result_candidate · `dafa7fdf0170381ead106766dca5439ce6bfe8e7754d43eaf499ac22889af75d` D0272
- `14: central.json` · 15023 Б · result_candidate · `bd4afafb26969a45821e1e55e2cdd2b9b031c3a508435e04fe6ef68896e46fa5` D0227
- `15: classes.json` · 81790 Б · result_candidate · `47ab3f5d67d776551ef39bbe7f7724f087e42e77e53b5154535ca67de6df04ac` D0080
- `16: fixed.json` · 444058 Б · result_candidate · `f079bd4799db1d01d7ae381085859b786e9c26789fa7abda35ebfc7c61ae113e` D0299
- `17: group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `18: hyperplanes.json` · 9343 Б · result_candidate · `9c902727b59b553a74cf77e40272ac0c4d672754bf7c679bc52a73c273619137` D0183
- `19: log` · 9631 Б · other · `43633e141becc2278e2e307cdda2a33145ed0c19ff7a83fefa865620e2017e1e` D0074
- `20: marked.json` · 16544 Б · result_candidate · `5226d1244a37cee893aafbf804e6b2ccc9bef32642838fe766cae4ca261e9dbd` D0094
- `21: mixed.json` · 698 Б · result_candidate · `24cea9ffbab5d85f5cb74971148ca09951504140a27a9f2d36bc7b36e49f42b9` D0041
- `22: mixed_full.json` · 55146 Б · result_candidate · `74a1750c9a02b4610e4b885cefdcbbb262cf8d632202dc2400fa81950aecc7c5` D0133
- `23: pairs.csv` · 18521 Б · table,result_candidate · `bdad1896dbbe01a96b25c2cc18d9206e70898ba29366ab217333ae4db1a166ac` D0228
- `24: pi.bin` · 13547520 Б · other · `754f9f5a4cd2d3103a792da49f15e599aa633f301a6910fb70248b7e577eb91a` D0134
- `25: read.py` · 801 Б · code · `df011b62058c29ab3dc2d9d5d63e36834a82b04f2ec92dc8b96e2ecd075bfc0f` D0277
- `26: run.py` · 16512 Б · code · `5c6db5cd8673f9cc35d533024a5c8f4cfe56d829adad9334619fbef5cffa0ffb` D0107
- `27: socion-braces.md` · 48133 Б · document · `7b6282f855e23ebe9d27b5ba3b8e7d0030f61cf216510fac665b8b896a06ca9a` D0141
- `28: subgroups.json` · 1039 Б · result_candidate · `1bda78a11008bbabf7930ca4e98cacaa1a2203452f5913fff51d3fd6f08961c8` D0032
- `29: verify.py` · 1022 Б · code · `edf2d8ef33f3a6899cd6bd27de1daefec9b817976e6d06ec79da39c987018f7e` D0293

## A0092

Архив: socion-research · research_package · found_readable

- `agent-researches/socion-research.zip` · 6560948 Б · zip · `7c545909b642f3ea468426454e396ea7781205ec9c36a86e887171c2343c9f75`  · archive

### `agent-researches/socion-research.zip`

Записей: 49 · CRC: passed · 

- `0: NEXT.md` · 6855 Б · document · `9e5e733d6242801f8fb3f342d11deee22ac6db785f16bf4e27c1b1f0de93f83c` 
- `1: README.md` · 2923 Б · README · `b2d44fcd818e6838e2f0bfb0245d2af917890dee3f97b5fe501cbbc3d45a08b0` 
- `2: socion-affine-checks/09-markdown-1-.md` · 7250 Б · document,result_candidate · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `3: socion-affine-checks/README.md` · 2542 Б · README,result_candidate · `d086e781ab3a8322526e7f288cdb6c5ef6a2407f6cde312b266c5fcd0333251c` D0256
- `4: socion-affine-checks/Reinin.json` · 17817 Б · result_candidate · `9b74f7c864ba46d2d776120e0200c45f3c5d956ca22034c463a557fc473bdcc6` D0181
- `5: socion-affine-checks/TM.json` · 17821 Б · result_candidate · `9c719c489bb656dc4dad742ec8e34e0cf0b92314823cff4deec115219be1795d` D0182
- `6: socion-affine-checks/check.py` · 1838 Б · code,result_candidate · `c13f51315c6ec40edcfefa13ba8376914acf18f3620edd91c5abd48d2b9eebdf` D0232
- `7: socion-affine-checks/group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `8: socion-affine-checks/laws.csv` · 844 Б · table,result_candidate · `c06fca259871aec390320bf2b7453af1c13b6aa2ffa8cd43807ca0e82724b912` D0231
- `9: socion-affine-checks/marked.json` · 16544 Б · result_candidate · `5226d1244a37cee893aafbf804e6b2ccc9bef32642838fe766cae4ca261e9dbd` D0094
- `10: socion-affine-checks/models.csv` · 4071 Б · table,result_candidate · `f277c52edc707b5b411db5da890d2b7fbff9927eb85247c3c4aeb208929532eb` D0300
- `11: socion-affine-checks/socion-affine.md` · 12927 Б · document,result_candidate · `9af1e23adb13a10438cdc1c4231aa30e1ac7a32182ff956f99b9c7b10fea6f30` D0179
- `12: socion-braces/08-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117
- `13: socion-braces/09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `14: socion-braces/10-01b-gulenko-newman.md` · 7011 Б · document · `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33` D0200
- `15: socion-braces/GL.bin` · 322560 Б · other · `cc98cede6c7fbe562b05b15f9d6f970d1feb9577a9d552dacaa5351a23359b08` D0246
- `16: socion-braces/GN.json` · 2616 Б · result_candidate · `d99a13488b5611fa6b7f2d04397204883dab36b61adc82fdbdac8dd3ffc09da8` D0269
- `17: socion-braces/GN_pairs.json` · 16723 Б · result_candidate · `3a31c3fb0912524a346a721cd4727ca55100b1e285062d73a3c41e8bbaae8874` D0060
- `18: socion-braces/H2.json` · 54550 Б · result_candidate · `7dffba3c748d96fbc5f0c64260d6c47b3b25ebaa6a1ceba9e5f3d7eea8c1145a` D0147
- `19: socion-braces/RT_isos.json` · 2946 Б · result_candidate · `cddeeaf7ba55b687ff233ae882b2ea3075aa34b2e5fa00efb25813e643dc80c4` D0250
- `20: socion-braces/Reinin.json` · 17817 Б · result_candidate · `9b74f7c864ba46d2d776120e0200c45f3c5d956ca22034c463a557fc473bdcc6` D0181
- `21: socion-braces/SHA256.txt` · 2298 Б · document · `5336bf11cdb2887639a8683fae3747b909d68b3dc0f0abd63989839fef6c5031` D0096
- `22: socion-braces/TM.json` · 17821 Б · result_candidate · `9c719c489bb656dc4dad742ec8e34e0cf0b92314823cff4deec115219be1795d` D0182
- `23: socion-braces/actions.json` · 9404 Б · result_candidate · `7cb0166646ebb3a2c12fac1f32a4bea41bcb6ce0fda9137472fcf2a637bb30f9` D0145
- `24: socion-braces/all_four.json` · 41007 Б · result_candidate · `8adcb1138be37e0cd1724020bef57e653583631ad5cb30168ea511d2cc6e2d7e` D0162
- `25: socion-braces/both.json` · 2718 Б · result_candidate · `dafa7fdf0170381ead106766dca5439ce6bfe8e7754d43eaf499ac22889af75d` D0272
- `26: socion-braces/central.json` · 15023 Б · result_candidate · `bd4afafb26969a45821e1e55e2cdd2b9b031c3a508435e04fe6ef68896e46fa5` D0227
- `27: socion-braces/classes.json` · 81790 Б · result_candidate · `47ab3f5d67d776551ef39bbe7f7724f087e42e77e53b5154535ca67de6df04ac` D0080
- `28: socion-braces/fixed.json` · 444058 Б · result_candidate · `f079bd4799db1d01d7ae381085859b786e9c26789fa7abda35ebfc7c61ae113e` D0299
- `29: socion-braces/group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `30: socion-braces/hyperplanes.json` · 9343 Б · result_candidate · `9c902727b59b553a74cf77e40272ac0c4d672754bf7c679bc52a73c273619137` D0183
- `31: socion-braces/log` · 9631 Б · other · `43633e141becc2278e2e307cdda2a33145ed0c19ff7a83fefa865620e2017e1e` D0074
- `32: socion-braces/marked.json` · 16544 Б · result_candidate · `5226d1244a37cee893aafbf804e6b2ccc9bef32642838fe766cae4ca261e9dbd` D0094
- `33: socion-braces/mixed.json` · 698 Б · result_candidate · `24cea9ffbab5d85f5cb74971148ca09951504140a27a9f2d36bc7b36e49f42b9` D0041
- `34: socion-braces/mixed_full.json` · 55146 Б · result_candidate · `74a1750c9a02b4610e4b885cefdcbbb262cf8d632202dc2400fa81950aecc7c5` D0133
- `35: socion-braces/pairs.csv` · 18521 Б · table,result_candidate · `bdad1896dbbe01a96b25c2cc18d9206e70898ba29366ab217333ae4db1a166ac` D0228
- `36: socion-braces/pi.bin` · 13547520 Б · other · `754f9f5a4cd2d3103a792da49f15e599aa633f301a6910fb70248b7e577eb91a` D0134
- `37: socion-braces/read.py` · 801 Б · code · `df011b62058c29ab3dc2d9d5d63e36834a82b04f2ec92dc8b96e2ecd075bfc0f` D0277
- `38: socion-braces/run.py` · 16512 Б · code · `5c6db5cd8673f9cc35d533024a5c8f4cfe56d829adad9334619fbef5cffa0ffb` D0107
- `39: socion-braces/socion-braces.md` · 48133 Б · document · `7b6282f855e23ebe9d27b5ba3b8e7d0030f61cf216510fac665b8b896a06ca9a` D0141
- `40: socion-braces/subgroups.json` · 1039 Б · result_candidate · `1bda78a11008bbabf7930ca4e98cacaa1a2203452f5913fff51d3fd6f08961c8` D0032
- `41: socion-braces/verify.py` · 1022 Б · code · `edf2d8ef33f3a6899cd6bd27de1daefec9b817976e6d06ec79da39c987018f7e` D0293
- `42: translations/README.md` · 1013 Б · README · `1ad5a6c993b2622520d1d2774619037620f0dfa339e2a976b720d22e1f609e46` D0028
- `43: translations/check.py` · 1761 Б · code,result_candidate · `559da7687d313e8b232a174166a74b8b07f76febc26a137573bd4c1ee08b4dfd` D0098
- `44: translations/group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `45: translations/structures.csv` · 7196 Б · table,result_candidate · `86f195452c86651d1e5c22f3a08fcb8ac74d253ee328fc2e2f1a3a37c9fefb9b` D0158
- `46: translations/subgroups.csv` · 3807 Б · table,result_candidate · `ee6a67d5233633d266dd2ea65cde0d58e0b88d8f259b59f3db5fc0d8054d81ef` D0297
- `47: translations/translations.md` · 14125 Б · document · `1db16cacd65e5c111019ff46de04f429c94d49e2bb053cca632947f0f541d4df` D0035
- `48: MANIFEST.sha256` · 4481 Б · manifest · `1cda94fcca7b9fb41762aef72662b443de1dd78d6f1f0c9c0c15bb17a2973393` 

## A0093

Торическое пространство функций: реконструкция диаграмм Andrew Joynton/Lao, связь Reinin/Minaiev и 8T9 · research_report · found_readable

- `agent-researches/torus_minaiev_reinin_analysis.md` · 52431 Б · document · `a4d7e41172cc22355357e403ba01eb641b549799c8e8ec8b68424504e9185724` D0196 · research_text

## A0094

Торическое пространство функций: реконструкция диаграмм Andrew Joynton/Lao, связь Reinin/Minaiev и 8T9 · research_report · found_readable

- `agent-researches/torus_minaiev_reinin_extended_analysis.md` · 98961 Б · document · `85a3917a3d0fdc5b25df169d319e3732edf3f99fd03921245474b337d0caf8c5` D0156 · research_text

## A0095

Архив: torus_minaiev_reinin_extended_reproducibility · research_package · found_readable

- `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip` · 3769415 Б · zip · `45c93cf4ec1ec6c9b9e510add28b3be1b16dfc246575f3d212068cd796d48b42`  · archive

### `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip`

Записей: 53 · CRC: passed · 

- `0: torus_minaiev_reinin_extended/README.md` · 2373 Б · README · `48902f629f5a27402b17f3f5be2fdb332cfb88bbf06e315215e2da0191741e9a` 
- `1: torus_minaiev_reinin_extended/new_diagrams/data/aspect_torus_coordinates.csv` · 163 Б · table,result_candidate · `007caaf97853e99995eac8a6ef7459c315f8fd43b0fadf066ae02d374f9d8a4c` 
- `2: torus_minaiev_reinin_extended/new_diagrams/data/club_quadra_edge_atlas.csv` · 1046 Б · table,result_candidate · `511ad85d89b858a351159855f9a48feaf872c14f9d258c0ee39a10d983621443` 
- `3: torus_minaiev_reinin_extended/new_diagrams/data/fourier_cross_gram.csv` · 380 Б · table,result_candidate · `78661400a537ce0cb3a6ef06ad5aa49f0622eaf3b1d6ab2e1c100b6312dcb273` 
- `4: torus_minaiev_reinin_extended/new_diagrams/data/function_fano_pairings.csv` · 2173 Б · table,result_candidate · `c49ad6bbb73f70a26bb27154e74360f8b7acba32e5b9e4644eda7af06915cbbd` 
- `5: torus_minaiev_reinin_extended/new_diagrams/data/function_trait_characters_f2.csv` · 177 Б · table,result_candidate · `59c3612ba71f110c5f1e5f02574743604f09c3b7b83563f2fb8ae7935cf41947` 
- `6: torus_minaiev_reinin_extended/new_diagrams/data/model_a_dimensionality_priority_demand.csv` · 105 Б · table,result_candidate · `69b99e63f10d01a32049a42717a77a6e7cb075c0ea3e747a2f0a7449a52b7834` 
- `7: torus_minaiev_reinin_extended/new_diagrams/data/model_a_model_b_checkerboard.csv` · 346 Б · table,result_candidate · `a3e4ac9537b8e1184fa693a3ced9eba0b04988946e1cd40a3dbcf6dedba43e09` 
- `8: torus_minaiev_reinin_extended/new_diagrams/data/model_l_monadic_aspect_club_incidence.csv` · 398 Б · table,result_candidate · `47681b42fc2bfb99694466dc04fffb1f4889cfa339e4e2be05bc726389b00287` 
- `9: torus_minaiev_reinin_extended/new_diagrams/inputs/image_4.png` · 292278 Б · graphic,input · `3dd56e30b39fd0b30b1e8eb01df9d0ea7937ba5366e65dd39e63a96c5a39492f` 
- `10: torus_minaiev_reinin_extended/new_diagrams/inputs/image_5.png` · 253693 Б · graphic,input · `43f69d9fb7bc494930eeefcc226b3e3b507c12604ba4873abe7c2235aff71bf9` 
- `11: torus_minaiev_reinin_extended/new_diagrams/inputs/image_6.png` · 395073 Б · graphic,input · `e6e03f92223cd4382d86f48a368f7130099c8803143d43506db5fbc496d2ccf1` 
- `12: torus_minaiev_reinin_extended/new_diagrams/inputs/image_7.png` · 502936 Б · graphic,input · `c134dece3740414136aa4fcfe016cc9fa2ba958398dab0453c8686cff67eb514` 
- `13: torus_minaiev_reinin_extended/new_diagrams/inputs/image_8.png` · 225821 Б · graphic,input · `8a12a075fc7223f440a1ae171c28cbd40ca1bd75820c528c80861d691a02f750` 
- `14: torus_minaiev_reinin_extended/new_diagrams/outputs/05_function_fano_log.txt` · 1232 Б · document,result_candidate · `7a00938a181898bc42ad292eaa663387e120fcf82c078535e9c689a1894fb351` 
- `15: torus_minaiev_reinin_extended/new_diagrams/outputs/06_aspect_torus_k44_log.txt` · 772 Б · document,result_candidate · `635d6958710aa620f97a566656c2f949dc954486d5e0db0de4a94ce038bffe51` 
- `16: torus_minaiev_reinin_extended/new_diagrams/outputs/07_model_l_incidence_log.txt` · 1527 Б · document,result_candidate · `31c69c69bf220d77449f4d2a9e2cf78973e11a64d996bb6a2d02e233c44c9568` 
- `17: torus_minaiev_reinin_extended/new_diagrams/outputs/08_fourier_duality_log.txt` · 567 Б · document,result_candidate · `56a054becb14e195a1825a039905bee0622a197e405479d0a9008823a55f8bb1` 
- `18: torus_minaiev_reinin_extended/new_diagrams/outputs/09_checkerboard_log.txt` · 168 Б · document,result_candidate · `568570140f835177bb8bc0942ca1ab419cf129b244f2fe5a731745d365a4b019` 
- `19: torus_minaiev_reinin_extended/new_diagrams/outputs/run_all_extended_log.txt` · 4540 Б · document,result_candidate · `b076aece186a1b039c0e813b7ba7751af4427911c7a9c7c149293064bc116c15` 
- `20: torus_minaiev_reinin_extended/new_diagrams/scripts/05_verify_function_fano_factorization.py` · 3722 Б · code · `0c6feec667ce3aeb1cfb4d52e2638c4b75775a80bbcf271ffa5ecf626ceb7653` 
- `21: torus_minaiev_reinin_extended/new_diagrams/scripts/06_verify_aspect_torus_k44.py` · 2397 Б · code · `d4c9a52ec942f7499a06000f1e20defc2ef8d9fc7d0d809a527977e22997784a` 
- `22: torus_minaiev_reinin_extended/new_diagrams/scripts/07_verify_model_l_incidence.py` · 3991 Б · code · `cfb24869cf90a17c43b27cad432f51da2a35c38b0a43f26f16d861cdb8635b65` 
- `23: torus_minaiev_reinin_extended/new_diagrams/scripts/08_verify_pontryagin_fourier_duality.py` · 3123 Б · code · `c4cf71b4218d8f875c017365f05ca8386edced7742626492f661f0e2f989e703` 
- `24: torus_minaiev_reinin_extended/new_diagrams/scripts/09_verify_function_checkerboard.py` · 1421 Б · code · `008a76178e728259f89756b7ec0ca32179ca3451d86a849ac086db0c920c48f4` 
- `25: torus_minaiev_reinin_extended/new_diagrams/scripts/run_all_extended.py` · 485 Б · code · `0c356aa49fb3245c8eaeff9750cafb45c4cf05df35fe12d59ee3e5ae3f6ae905` 
- `26: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/README.md` · 1658 Б · README · `0d48a39c738924f13d5fc8daf1faf1b03c19aa8a5ab4cea89aaf9b3f769325d6` D0013
- `27: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/conditional_function_pairs.csv` · 281 Б · table,result_candidate · `4e8f9d2048caa9febad587c43e4256062f8986b469da8370c62c0f9548391ad9` D0091
- `28: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/ito_affine_torus_representation.csv` · 516 Б · table,result_candidate · `2d0a88812de78e88375e6e3090f37f63bc016dad41146deebbd34ec9fc39b854` D0049
- `29: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/ito_permutations.json` · 1872 Б · result_candidate · `6b9311d0d849e9f1e791cdff922e5740bd7af88008a38e9587d4f89a4841d109` D0124
- `30: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/model_a_torus_coordinates_and_traits.csv` · 273 Б · table,result_candidate · `d82f0d4c1d065c9b4b4f1312f21052a0b765accdbb1ee5798d36695ab90d4123` D0268
- `31: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/01_torus_function_spectrums.png` · 537621 Б · graphic,input · `b2f8206b53bbeeb3f507553f3ee6ee96bf90c77e61f225abd523fd4619f530b6` D0217
- `32: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/02_mental_bold_accepting_product.png` · 195157 Б · graphic,input · `d8052c386e6ecd95dd2046f763b50e4d95643a9be8a71832a0e0bc4796cea524` D0267
- `33: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/03_minaiev_reinin_orange.png` · 302646 Б · graphic,input · `a54c0b4d383d128ec86e1cf3908597ea61396316d2d676c550228f498398c924` D0197
- `34: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/04_reinin_minaiev_blue.png` · 292879 Б · graphic,input · `5be5cc33b0a59056ecc301b189e464f3a4edcf9184b21124a662bb17657f290a` D0105
- `35: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/bold_cautious.png` · 100514 Б · graphic,result_candidate · `d6e4c69f2626b5122adac5fe5e1b173036ff19ed54d6dd7fb0a61f6fce0d2082` D0263
- `36: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/cardinal_accepting_producing.png` · 213473 Б · graphic,result_candidate · `2fc6fe155c1260e329948e2eaca891722eb47964d74576a4b1dc567fb1cd158b` D0051
- `37: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/charge_control.png` · 126212 Б · graphic,result_candidate · `be5471c412f29a9d7021b87792e85943dba2f2aad7dad9077a4b6e31ad0d5aff` D0229
- `38: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/evaluatory_situational.png` · 31971 Б · graphic,result_candidate · `a668be8813c7d36a9beb6174997f9eb860933bdfdae023967fe53701fdab794d` D0201
- `39: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/inert_contact.png` · 28891 Б · graphic,result_candidate · `00bd4e445dc78e5a7a9e0da5618a17b6d6714f331e17f83c5134c26fa0f664ef` D0001
- `40: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/mental_vital.png` · 127098 Б · graphic,result_candidate · `7c660e4f18def555df2879782f706ce8b94b80d6ed825778c04acdf7962b7566` D0144
- `41: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/speak_listen.png` · 97485 Б · graphic,result_candidate · `1a33e365969601cdf77b950c44c60073b2cf1da2f96a968b94a73744c550fb9d` D0027
- `42: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/strong_weak.png` · 29525 Б · graphic,result_candidate · `39b1a8b879cab421d5d6f923ab9281122e6f4054893c771258d9d26fe32f20b4` D0059
- `43: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/valued_subdued.png` · 30592 Б · graphic,result_candidate · `b551ed475abe18b485d3bfaccdaa6c3b0c641c49225b7c1fb787cdd78b151b31` D0220
- `44: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/verification_log.txt` · 1332 Б · document,result_candidate · `4d332e6afe676a52e99a6aa0ee366649e350a86e8b8e341ae81602261d9c61fa` D0086
- `45: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/requirements.txt` · 17 Б · document · `6d4cdf924e8b6fe2cf827f647ca740148e2e8b4c44ea31578dbea46cbd403417` D0127
- `46: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/01_verify_discrete_algebra.py` · 1037 Б · code · `408559b35b3e37e0cf8656d3acac7fbf056f5b90c9f7ff887dfa0cd2b331b886` D0070
- `47: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/02_reconstruct_torus_spectra.py` · 1195 Б · code · `0f7634a582e660bbb0e63797f232c56b0da0c4298787825d68433c7ffe7485ae` D0018
- `48: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/03_verify_affine_8T9.py` · 1496 Б · code · `d7afde0f0b775a9f6f9e08fe4caad02a5f75d8a9d949f3c0c0284ae4dd53246d` D0266
- `49: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/04_plot_reconstructed_fields.py` · 1344 Б · code · `912c92c4334023367982ee675ca448a5da9bdd19201b7324cd1dbad3a009d779` D0167
- `50: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/run_all.py` · 431 Б · code · `9b43499bab38eaa01f2ac59934326f5348774b9dbd32775fb408932ba6031320` D0180
- `51: torus_minaiev_reinin_extended/previous/torus_socionics_analysis/torus_minaiev_reinin_analysis.md` · 52431 Б · document · `a4d7e41172cc22355357e403ba01eb641b549799c8e8ec8b68424504e9185724` D0196
- `52: torus_minaiev_reinin_extended/torus_minaiev_reinin_extended_analysis.md` · 98961 Б · document · `85a3917a3d0fdc5b25df169d319e3732edf3f99fd03921245474b337d0caf8c5` D0156

## A0096

Архив: torus_minaiev_reinin_reproducibility · research_package · found_readable

- `agent-researches/torus_minaiev_reinin_reproducibility.zip` · 2056188 Б · zip · `5055cc6823dcb78383f10cf71c464c3aab1b495c409e2fb60e8bd352ea0c3fd3`  · archive

### `agent-researches/torus_minaiev_reinin_reproducibility.zip`

Записей: 26 · CRC: passed · 

- `0: torus_socionics_analysis/README.md` · 1658 Б · README · `0d48a39c738924f13d5fc8daf1faf1b03c19aa8a5ab4cea89aaf9b3f769325d6` D0013
- `1: torus_socionics_analysis/data/conditional_function_pairs.csv` · 281 Б · table,result_candidate · `4e8f9d2048caa9febad587c43e4256062f8986b469da8370c62c0f9548391ad9` D0091
- `2: torus_socionics_analysis/data/ito_affine_torus_representation.csv` · 516 Б · table,result_candidate · `2d0a88812de78e88375e6e3090f37f63bc016dad41146deebbd34ec9fc39b854` D0049
- `3: torus_socionics_analysis/data/ito_permutations.json` · 1872 Б · result_candidate · `6b9311d0d849e9f1e791cdff922e5740bd7af88008a38e9587d4f89a4841d109` D0124
- `4: torus_socionics_analysis/data/model_a_torus_coordinates_and_traits.csv` · 273 Б · table,result_candidate · `d82f0d4c1d065c9b4b4f1312f21052a0b765accdbb1ee5798d36695ab90d4123` D0268
- `5: torus_socionics_analysis/inputs/01_torus_function_spectrums.png` · 537621 Б · graphic,input · `b2f8206b53bbeeb3f507553f3ee6ee96bf90c77e61f225abd523fd4619f530b6` D0217
- `6: torus_socionics_analysis/inputs/02_mental_bold_accepting_product.png` · 195157 Б · graphic,input · `d8052c386e6ecd95dd2046f763b50e4d95643a9be8a71832a0e0bc4796cea524` D0267
- `7: torus_socionics_analysis/inputs/03_minaiev_reinin_orange.png` · 302646 Б · graphic,input · `a54c0b4d383d128ec86e1cf3908597ea61396316d2d676c550228f498398c924` D0197
- `8: torus_socionics_analysis/inputs/04_reinin_minaiev_blue.png` · 292879 Б · graphic,input · `5be5cc33b0a59056ecc301b189e464f3a4edcf9184b21124a662bb17657f290a` D0105
- `9: torus_socionics_analysis/outputs/bold_cautious.png` · 100514 Б · graphic,result_candidate · `d6e4c69f2626b5122adac5fe5e1b173036ff19ed54d6dd7fb0a61f6fce0d2082` D0263
- `10: torus_socionics_analysis/outputs/cardinal_accepting_producing.png` · 213473 Б · graphic,result_candidate · `2fc6fe155c1260e329948e2eaca891722eb47964d74576a4b1dc567fb1cd158b` D0051
- `11: torus_socionics_analysis/outputs/charge_control.png` · 126212 Б · graphic,result_candidate · `be5471c412f29a9d7021b87792e85943dba2f2aad7dad9077a4b6e31ad0d5aff` D0229
- `12: torus_socionics_analysis/outputs/evaluatory_situational.png` · 31971 Б · graphic,result_candidate · `a668be8813c7d36a9beb6174997f9eb860933bdfdae023967fe53701fdab794d` D0201
- `13: torus_socionics_analysis/outputs/inert_contact.png` · 28891 Б · graphic,result_candidate · `00bd4e445dc78e5a7a9e0da5618a17b6d6714f331e17f83c5134c26fa0f664ef` D0001
- `14: torus_socionics_analysis/outputs/mental_vital.png` · 127098 Б · graphic,result_candidate · `7c660e4f18def555df2879782f706ce8b94b80d6ed825778c04acdf7962b7566` D0144
- `15: torus_socionics_analysis/outputs/speak_listen.png` · 97485 Б · graphic,result_candidate · `1a33e365969601cdf77b950c44c60073b2cf1da2f96a968b94a73744c550fb9d` D0027
- `16: torus_socionics_analysis/outputs/strong_weak.png` · 29525 Б · graphic,result_candidate · `39b1a8b879cab421d5d6f923ab9281122e6f4054893c771258d9d26fe32f20b4` D0059
- `17: torus_socionics_analysis/outputs/valued_subdued.png` · 30592 Б · graphic,result_candidate · `b551ed475abe18b485d3bfaccdaa6c3b0c641c49225b7c1fb787cdd78b151b31` D0220
- `18: torus_socionics_analysis/outputs/verification_log.txt` · 1332 Б · document,result_candidate · `4d332e6afe676a52e99a6aa0ee366649e350a86e8b8e341ae81602261d9c61fa` D0086
- `19: torus_socionics_analysis/requirements.txt` · 17 Б · document · `6d4cdf924e8b6fe2cf827f647ca740148e2e8b4c44ea31578dbea46cbd403417` D0127
- `20: torus_socionics_analysis/scripts/01_verify_discrete_algebra.py` · 1037 Б · code · `408559b35b3e37e0cf8656d3acac7fbf056f5b90c9f7ff887dfa0cd2b331b886` D0070
- `21: torus_socionics_analysis/scripts/02_reconstruct_torus_spectra.py` · 1195 Б · code · `0f7634a582e660bbb0e63797f232c56b0da0c4298787825d68433c7ffe7485ae` D0018
- `22: torus_socionics_analysis/scripts/03_verify_affine_8T9.py` · 1496 Б · code · `d7afde0f0b775a9f6f9e08fe4caad02a5f75d8a9d949f3c0c0284ae4dd53246d` D0266
- `23: torus_socionics_analysis/scripts/04_plot_reconstructed_fields.py` · 1344 Б · code · `912c92c4334023367982ee675ca448a5da9bdd19201b7324cd1dbad3a009d779` D0167
- `24: torus_socionics_analysis/scripts/run_all.py` · 431 Б · code · `9b43499bab38eaa01f2ac59934326f5348774b9dbd32775fb408932ba6031320` D0180
- `25: torus_socionics_analysis/torus_minaiev_reinin_analysis.md` · 52431 Б · document · `a4d7e41172cc22355357e403ba01eb641b549799c8e8ec8b68424504e9185724` D0196

## A0097

Кратия, нальность и группа трансляций модели А · research_report · found_readable

- `agent-researches/translations.md` · 14125 Б · document · `1db16cacd65e5c111019ff46de04f429c94d49e2bb053cca632947f0f541d4df` D0035 · research_text

## A0098

Архив: translations · research_package · found_readable

- `agent-researches/translations.zip` · 5132 Б · zip · `411d1095f25eeebc9b60adeca56c5a6ac23035d2b038803b48dae1b6564cb903`  · archive

### `agent-researches/translations.zip`

Записей: 5 · CRC: passed · 

- `0: README.md` · 1013 Б · README · `1ad5a6c993b2622520d1d2774619037620f0dfa339e2a976b720d22e1f609e46` D0028
- `1: check.py` · 1761 Б · code,result_candidate · `559da7687d313e8b232a174166a74b8b07f76febc26a137573bd4c1ee08b4dfd` D0098
- `2: group.json` · 11145 Б · result_candidate · `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c` D0042
- `3: structures.csv` · 7196 Б · table,result_candidate · `86f195452c86651d1e5c22f3a08fcb8ac74d253ee328fc2e2f1a3a37c9fefb9b` D0158
- `4: subgroups.csv` · 3807 Б · table,result_candidate · `ee6a67d5233633d266dd2ea65cde0d58e0b88d8f259b59f3db5fc0d8054d81ef` D0297

## A0099

PDF: transporter_categories_model_A · research_document · not_assessed

- `agent-researches/transporter_categories_model_A.pdf` · 145654 Б · document · `9acdfacf4e4dcb78e8170a39edf6a840d037043fb1b0dc876e553aa2991e3143`  · pdf_document

## A0100

Архив: 2026-09-06-octochotomies-audit · research_package · found_readable

- M0003 · resolved_found
- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip` · 4750222 Б · zip · `119a914dbacf58d5df4155e586f85108ab37c633725bf9b8ed03fffee97a8490`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip`

Записей: 19 · CRC: passed · 

- `0: octochotomies-audit/2026-09-06-octochotomies.md` · 106763 Б · document · `b117ba1a1432ac78c6e676a7e8645baf1ee65303db762e5dd0574b46a353b3de` D0213
- `1: octochotomies-audit/2026-09-06-octochotomies.pdf` · 149631 Б · document · `88a51246c6b937b364d01ad611a9768d11f737fd7d9d066e9e7385b69644068c` 
- `2: octochotomies-audit/README.md` · 14007 Б · README · `6f4472812b153ab54a87e1e75c3cdb9663c79facb0a7535883ae909edfe30002` 
- `3: octochotomies-audit/inputs.json` · 503572 Б · result_candidate · `18ffdb4602cdfaea6cc19e75d1c7988068d02afa4763b5077671ecee9991744f` 
- `4: octochotomies-audit/catalogue.json` · 6766791 Б · result_candidate · `fa43925a0855fca6f867060ec6e18a58145bae24f02d512192457fe4ae0cd790` 
- `5: octochotomies-audit/statistics.json` · 746 Б · result_candidate · `0d3cd12aac3c7b2ac62aab71d9d35045e88b14a2adc26e8494f8a689504dad92` 
- `6: octochotomies-audit/audit.py` · 20745 Б · code · `9a79f71cd8422938fb7454fedc82fac439f6e870b340751e406521d8ddb0f99c` 
- `7: octochotomies-audit/build_report.py` · 66283 Б · code · `bae318dc35acc1ec1260c839630929b01b47a5c6e453fd3f4c54ca0b2670c753` 
- `8: octochotomies-audit/build_pdf.py` · 1022 Б · code · `26286cc23145aedf1094dd56f24bf928966589e84a33f247393505fb1970f568` 
- `9: octochotomies-audit/pdf-header.tex` · 664 Б · document · `4d16fc1532d04d4a9678f9a86ca408be5124972d4ff80cd8816114a09e3af061` 
- `10: octochotomies-audit/pdf-layout.lua` · 2677 Б · code · `6dc252d12754a14825f4c657c47c23ee870e8017ea7384de5031fd09710d2862` 
- `11: octochotomies-audit/source-conflict-semantics.png` · 233773 Б · graphic · `bdb8f28bac4ac8003e50e810f09a7027e4c87540b3723903f89e4df213cc44b1` 
- `12: octochotomies-audit/sources/01-generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `13: octochotomies-audit/sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `14: octochotomies-audit/sources/03-markdown-.md` · 6029 Б · document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `15: octochotomies-audit/sources/05-oktohotomii.md` · 484914 Б · document,input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `16: octochotomies-audit/sources/06-md` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `17: octochotomies-audit/sources/07-md` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `18: octochotomies-audit/sources/08-formuly-dihotomij-arp.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006

## A0101

PDF: 2026-09-06-octochotomies · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies.pdf` · 220706 Б · document · `b7427cd9bcc7e8cc55255f400f3a3e14b9296f5df7dab8d05f1701836e5bf9c5`  · pdf_document

## A0102

Полный перебор 35 тетрахотомий: происхождение новых 2→4-инвариантов · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06_35-tetrahotoimij_GN_TM_proverka.md` · 31195 Б · document · `053288fa9abdf406d702d438cd2f5f38af8303c2109760a275b2a41a27bd3088`  · research_text

## A0103

PDF: 2026-09-06_35-tetrahotoimij_GN_TM_proverka · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06_35-tetrahotoimij_GN_TM_proverka.pdf` · 79067 Б · document · `25eeba50ca50c4c51109cc5e7c179ac66b65f3b3957479388d0b63e6b2617523`  · pdf_document

## A0104

PDF: 2026-09-06_korrekciya-nalnost_minimalnye-invarianty · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06_korrekciya-nalnost_minimalnye-invarianty.pdf` · 55471 Б · document · `9645779613b47ea62c1f3e1edc7645875cdb44df78dd8af160052e9ef476507b`  · pdf_document

## A0105

PDF: 2026-09-06_nalnost_polnyj-perechen-novyh-formul · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06_nalnost_polnyj-perechen-novyh-formul.pdf` · 68269 Б · document · `6131635471cde05a612af3c41da4911b822a9125f8e3e6132a40bee027fce07e`  · pdf_document

## A0106

Формализация инвариантов признаков Рейнина и Тенсера–Минаева в модели А · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-07_formalizaciya_invariantov_Reinin_Tencer-Minaev_Model_A.md` · 73650 Б · document · `a1b1df2ea45b5d66ea498130af60276bfb681b1c9f819c0a645cb90f4e86f9b8`  · research_text

## A0107

PDF: 2026-09-08_model-a_2-cocycle · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_2-cocycle.pdf` · 206862 Б · document · `4e5ffb0333560822505197f62644dba50c82950f937125b370037b7cc49cff6c`  · pdf_document

## A0108

Архив: 2026-09-08_model-a_systems_interpretation_computations · research_package · found_readable

- M0001 · resolved_found
- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip` · 182397 Б · zip · `383909300e44089690a516612ed5b07cf83b15a35e2b45d1a40f7d67189afe73`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip`

Записей: 24 · CRC: passed · 

- `0: AFFINE_TRAITS_AND_NEW_SYSTEMS.md` · 24520 Б · document · `1b35fe6858ffaaa277745c23fd6b5f879c36ea17d768ca1c8d2bcaf529d2e73d` 
- `1: README.md` · 5071 Б · README · `2e5f662b5388ab2fc19da2e114ba8944a318ff597b4f04951131e2df168d73ba` 
- `2: REPORT.md` · 54656 Б · document · `a36ed8c9b91fb329914c87e3f66104ae8ef631d8ef20aca7882214009560fbf5` D0194
- `3: code/build_report.py` · 3483 Б · code · `cec3bdadeedd02a9a73b6d0f07967c14bc799015cef01c00e7282211a16cc71d` 
- `4: code/probe_affine.py` · 904 Б · code · `397be13a1f5bf7334e23a1aa8ed839b9ce011d4ed67400f2a1eb6667067f42e7` 
- `5: code/report_template.md` · 52483 Б · document · `e16e5efa3bd9817e841955755534adb6e100a4d26a3391cefbd47bb29b7109d5` 
- `6: code/reproduce.py` · 11939 Б · code · `658ddebca4e64be8b7072df30b4b3e58c383d611a0f4a2af8ad588708db89732` 
- `7: inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `8: inputs/project_tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `9: inputs/systems.json` · 41415 Б · input · `337937fa18cc816c1c740733389ee367795b34ec885344f494eb1346824407ec` D0053
- `10: results/affine_coefficients.csv` · 1242 Б · table,result_candidate · `12f7e6970db14837b2dbd1e4dc89ebdeba69394431fc3c912df0ef965c488461` 
- `11: results/affine_probe.json` · 9145 Б · result_candidate · `66039cde92aecbe5342a29bffea4fe3e5c569428017907f800ae7fb83b3a3aaa` 
- `12: results/all_30_affine_structures.json` · 13927 Б · result_candidate · `18bcc432468019dc85b6315f1f4932da64af10a87430ad8f0653968539de65eb` 
- `13: results/balanced_coefficient_subspaces.json` · 12844 Б · result_candidate · `abe11ba6feb88e9d38ef7dc7db5c240b2c2224a244c79cc4e97209b10ad3c7be` 
- `14: results/checks.json` · 630 Б · result_candidate · `37a5d24673bbda014d4cfbe72f4b405f8c67bd93a9b06f244dbfeed353bce4a2` 
- `15: results/coefficient_groups.csv` · 6380 Б · table,result_candidate · `3ad803b999562b746c378818e9f9593e528b91740ed0047deddb6a83c0177a43` 
- `16: results/compatible_4_structures.json` · 6070 Б · result_candidate · `b907a3a562d897d94a02ec81ef8dd8d76897d0c04d0a095a1f675c65330bdd71` 
- `17: results/coordinate_labels.csv` · 307 Б · table,result_candidate · `8e2e9615b805806371e421e920aa7837822b7f55cfb3917a34d06c399ef6ecb0` 
- `18: results/minimal_model_a_invariants.json` · 7111523 Б · result_candidate · `edeac22b947c8c16cf91f917eae33c46579905fde5767c67093b86f73aeb9b5b` 
- `19: results/partition_stabilizers.json` · 26345 Б · result_candidate · `90c793bf24e08d788f59f69645d5a86b90ea760fb28b95f04146e0b6ef5f0536` 
- `20: results/run.log` · 3979 Б · result_candidate · `d4a2fe1945560a6dc8c7db7f2cb5ade2da6cf5225409ca6ca12b57291bf06e14` 
- `21: results/source_systems.json` · 1640 Б · result_candidate · `5aa5cc6ae8668d0cddd61d4c9435332bf92259558c455a2bcf61a0cd9c290c48` D0102
- `22: results/system_invariant_profiles.json` · 2874 Б · result_candidate · `61ff5824d1f36994940bcf6aa42d23c7b6f224279375af65702261053f6ee2af` 
- `23: SHA256SUMS.txt` · 2134 Б · document · `7ddafd483f71443e21134f25e770bf8befc2f64ea8868a0b424c76cf8a1fbbdb` 

## A0109

Совместные инварианты модели А: минимальные формулы и квадратичное расширение кодов · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas.md` · 48568 Б · document · `97483e20a323fd39d56c5f3f856c1ee077f7e3586c0de668f3b72fbe9c6ab56d` D0172 · research_text

## A0110

Архив: 2026-09-09_joint-invariants_minimal-formulas_computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip` · 2835651 Б · zip · `2f287aaf9f2827c15c06cba5624c8ba5c66e261d99e1b5e2ca712b2dd9f3e3b3`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip`

Записей: 326 · CRC: passed · 

- `0: joint-formulas/README.md` · 960 Б · README · `fea5998e7212e1bd9780f30ca562aad42277a0d10284566ae2a4b1abf77905cf` 
- `1: joint-formulas/SHA256SUMS.txt` · 34766 Б · document · `c7d4154b9eb46ab556bded26dbc13e717167b3b7a71d14baf6a48e570c54874f` 
- `2: joint-formulas/code/build_report.py` · 50933 Б · code · `96de01a7980ca448f97fe7c18669c2fce3ed8e5270e27557de6268b6920882b0` 
- `3: joint-formulas/code/explain.py` · 7281 Б · code · `f0edc1713c7fd70fb94aa7669e90cf12179cf8098fb021bb89fc643028bc5d95` 
- `4: joint-formulas/code/probe.py` · 1189 Б · code · `5b76ce61a9258b2162f5b8e89ba1d69c4b29e2588628ead1674e28476f48699c` 
- `5: joint-formulas/code/reproduce.py` · 10146 Б · code · `d763cad66d976eb0bf96d6faa7f15ef91f84d0c3618e613c5cd87046117093c9` 
- `6: joint-formulas/code/verify_archive.py` · 902 Б · code · `de1a371818f8420fb5cf67d8e0daf6853261bf6aa882c30f8298d161da4c84ed` 
- `7: joint-formulas/inputs/compatible_structures_orbits.json` · 3512 Б · input · `ee669ff7ba6d6b420d62327ae087e727e6d16ef4bf458d63d47d00fd353e3434` D0296
- `8: joint-formulas/inputs/models.txt` · 832 Б · document,input · `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43` D0184
- `9: joint-formulas/inputs/new_systems_seed.json` · 10190 Б · input · `e23f67e7a4d9818e11b97920e6e18973eda8bcd80c2e4107ab788890ec6f9a6d` D0283
- `10: joint-formulas/inputs/partitions.json` · 153773 Б · input · `fa1683a9f12894d13c2fb1c9cfaa560e240a6e35c0bc191a365cef112b0051df` D0316
- `11: joint-formulas/inputs/profiles.json` · 3920188 Б · input · `d72f13152f661ad15daa7e01d4652913bf227fced21671ddf5cbdddb9bf59a91` D0264
- `12: joint-formulas/inputs/project_tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `13: joint-formulas/inputs/systems24.json` · 9994 Б · input · `a359c7ff4225b89d322c00a081db8d0782ea2e1f89ef1cfba8b1b270a0efc7a9` D0193
- `14: joint-formulas/report.md` · 48568 Б · document · `97483e20a323fd39d56c5f3f856c1ee077f7e3586c0de668f3b72fbe9c6ab56d` D0172
- `15: joint-formulas/results/best_formulas.json` · 14074962 Б · result_candidate · `17ec437cb275a868997b1270c72c8443e94d1dbbc16fdb3aec4d1ac49650d17c` D0024
- `16: joint-formulas/results/catalog.md` · 528710 Б · document,result_candidate · `5f70ec7842befdf88e2b8c1691cd80384a0ba74c3c3272883ac58b069bb9f11b` 
- `17: joint-formulas/results/certificates/xor_distances_000.bin` · 32768 Б · result_candidate · `4f89b08ad1b077afc217632b3a6dac68536aa2f0fba30a274a240771608db0c9` 
- `18: joint-formulas/results/certificates/xor_distances_001.bin` · 32768 Б · result_candidate · `67a7544c5b33ce12eac0df9fdec4bd075fe3e1e2cd4592388f4c5879610145d1` 
- `19: joint-formulas/results/certificates/xor_distances_002.bin` · 32768 Б · result_candidate · `58f12c37ff6d9f45e79aff08b55a51a904475fad2de2c73e868d90d5d2c4e746` 
- `20: joint-formulas/results/certificates/xor_distances_003.bin` · 32768 Б · result_candidate · `34feb3bcb554aa4c67726334c55e5c9f329412bcbde9e2947742cffb712f668f` 
- `21: joint-formulas/results/certificates/xor_distances_004.bin` · 32768 Б · result_candidate · `769996044e1666329f349a4cd4a6d267589ef7b8139dadc2617c8a9fa590055b` 
- `22: joint-formulas/results/certificates/xor_distances_005.bin` · 32768 Б · result_candidate · `27d7001b427d32110376c921b8e9b2a4939304714408cc0e6fa770f7f0dac85b` 
- `23: joint-formulas/results/certificates/xor_distances_006.bin` · 32768 Б · result_candidate · `4b751930fa24bbce5edc4c956c6b289e5d5547d2a94443fbad4a21d93516e7f4` 
- `24: joint-formulas/results/certificates/xor_distances_007.bin` · 32768 Б · result_candidate · `1b87d2d1bd154a7e519112fabe2189a809e22cc429accfee420c2228d023c624` 
- `25: joint-formulas/results/certificates/xor_distances_008.bin` · 32768 Б · result_candidate · `0ba2cfd849a1c1d1b918904d5be0d5154554a6a328675a8e232c38e25a58a7ef` 
- `26: joint-formulas/results/certificates/xor_distances_009.bin` · 32768 Б · result_candidate · `78091e55130cee92f3b9583658a73eb1bc899b4a674dc444245267361054efd7` 
- `27: joint-formulas/results/certificates/xor_distances_010.bin` · 32768 Б · result_candidate · `b8de39c0966c55cd1c9d6cdd3496151fe0082638d2507e6371fa344acaafe2d2` 
- `28: joint-formulas/results/certificates/xor_distances_011.bin` · 32768 Б · result_candidate · `ef2aa7668e1214293f57d04ed16dfde0c7a5b193148d62b00234a5b2f24133b5` 
- `29: joint-formulas/results/certificates/xor_distances_012.bin` · 32768 Б · result_candidate · `ee2f81d8c29919ba6e84d8c8aa73b584635cf127c55d84820665fb5e608411db` 
- `30: joint-formulas/results/certificates/xor_distances_013.bin` · 32768 Б · result_candidate · `23b3aea127d8eff797df3d2d82c8425328c609c17f59ccc1b1ce68d38348600d` 
- `31: joint-formulas/results/certificates/xor_distances_014.bin` · 32768 Б · result_candidate · `2120cd7b87a0d097f1b15c0055987e85caa516152df43730d5c6e79933bd9245` 
- `32: joint-formulas/results/certificates/xor_distances_015.bin` · 32768 Б · result_candidate · `6137ddd172b20bebc2d957815c8440442d8a5059240c33ca8dfc244de43bcf93` 
- `33: joint-formulas/results/certificates/xor_distances_016.bin` · 32768 Б · result_candidate · `41cb1c21cd07a95a8a73dd57a23f6c46e542fc9b0b93157669c31059da29ab5f` 
- `34: joint-formulas/results/certificates/xor_distances_017.bin` · 32768 Б · result_candidate · `45a7ea68bcda5be5cb5aa6415e361a18533665ad0f67450e2f13d2ac8464a6ec` 
- `35: joint-formulas/results/certificates/xor_distances_018.bin` · 32768 Б · result_candidate · `32c8d2beaefdc04671fa965f8324f9f11f926e198cad0d0222a7767050c40952` 
- `36: joint-formulas/results/certificates/xor_distances_019.bin` · 32768 Б · result_candidate · `cc6a63d27613ada6ae6d83f2d51f8e5a37aca446881fc889000a19078d06d16a` 
- `37: joint-formulas/results/certificates/xor_distances_020.bin` · 32768 Б · result_candidate · `79b079ee12ea9fb19cb59f59f814fd235566ec0e06b840cc2b4973cbf81d0b71` 
- `38: joint-formulas/results/certificates/xor_distances_021.bin` · 32768 Б · result_candidate · `c7fae9311e2f89c0570af0261579dab3f4647d00cf63577f5ba4c99e6be8581c` 
- `39: joint-formulas/results/certificates/xor_distances_022.bin` · 32768 Б · result_candidate · `f2562808aec9c1961de34cf91d83ebc6642395ba2a191d99bb1e197ded40938a` 
- `40: joint-formulas/results/certificates/xor_distances_023.bin` · 32768 Б · result_candidate · `dd3aa97e531f6307b2d986f92d756857e0e742b38027b5815923a2b71112dda2` 
- `41: joint-formulas/results/certificates/xor_distances_024.bin` · 32768 Б · result_candidate · `9adabebdb3471e32d4bd3032c6eee6a9de38b2862704ac328fcd5935b39f901a` 
- `42: joint-formulas/results/certificates/xor_distances_025.bin` · 32768 Б · result_candidate · `266f78e787d426df1eb882edfb5bbc675369db0793be1a82e246b05b626ba8af` 
- `43: joint-formulas/results/certificates/xor_distances_026.bin` · 32768 Б · result_candidate · `dfd96de8e661c6075e86addce861a4c6c82be23006c6ac293470d44deab4a652` 
- `44: joint-formulas/results/certificates/xor_distances_027.bin` · 32768 Б · result_candidate · `aaa4e8c6ab875f36668bc51ef72199ae35dd5b638591657000641260a1532c3a` 
- `45: joint-formulas/results/certificates/xor_distances_028.bin` · 32768 Б · result_candidate · `c090d3753cf9b18ca3b7f951494c4e765696f60c822f05257f5572c0014c2f28` 
- `46: joint-formulas/results/certificates/xor_distances_029.bin` · 32768 Б · result_candidate · `1e349c01b0f575c6e0e10692569d681d7efb182484f1176cd73ad77f53267275` 
- `47: joint-formulas/results/certificates/xor_distances_030.bin` · 32768 Б · result_candidate · `e339d9637aade133cd388fb020f06affaa229c70ba1b6540298690a072141959` 
- `48: joint-formulas/results/certificates/xor_distances_031.bin` · 32768 Б · result_candidate · `4ed89b6a327b9f74d4b057a7f1bae86d6931194021f99d5f7eeee096132ea784` 
- `49: joint-formulas/results/certificates/xor_distances_032.bin` · 32768 Б · result_candidate · `4ddcafc780db9acf1a7ff74ac3444b4ec5e39132d11a00dc7412dd3bed6abed1` 
- `50: joint-formulas/results/certificates/xor_distances_033.bin` · 32768 Б · result_candidate · `c027c3a9af741725e26f96313a5399557e3f247a4e1f12833a80b30383f4b20c` 
- `51: joint-formulas/results/certificates/xor_distances_034.bin` · 32768 Б · result_candidate · `0b0cbe6180a23944edae276ad91c022b263ab6b4fbf1ea3102f09ce9e7a4dc8e` 
- `52: joint-formulas/results/certificates/xor_distances_035.bin` · 32768 Б · result_candidate · `ce609d5f88064f767452c67732e635b75682bd0cf63a9a59a5f158fbba963d96` 
- `53: joint-formulas/results/certificates/xor_distances_036.bin` · 32768 Б · result_candidate · `23af28165c9af9aca956450391a26b7af88e76947be0f01d42383926f8a83865` 
- `54: joint-formulas/results/certificates/xor_distances_037.bin` · 32768 Б · result_candidate · `cded4128f985f66ee219382cd4208fe65b889794b98ef0704e773fb06f8e4cf3` 
- `55: joint-formulas/results/certificates/xor_distances_038.bin` · 32768 Б · result_candidate · `d3c1d9943b94575422bd1c00cc8a00701ad37399c179b93eb4c8aca0eb72c033` 
- `56: joint-formulas/results/certificates/xor_distances_039.bin` · 32768 Б · result_candidate · `d2cea833284304318903fb7367335d7c8632da09eeccaed4136ded861cabacf6` 
- `57: joint-formulas/results/certificates/xor_distances_040.bin` · 32768 Б · result_candidate · `4d5aa49f6baa7ff6cd1621db96db4b654e4abc5cd7814a25fede2fefdaf9c30a` 
- `58: joint-formulas/results/certificates/xor_distances_041.bin` · 32768 Б · result_candidate · `60b77d9fbdf16f3d0f52f4c7a9f028c36bf744415cbfbd5fbf82646d97697277` 
- `59: joint-formulas/results/certificates/xor_distances_042.bin` · 32768 Б · result_candidate · `6004dd0e4e8d00743dd78710143019858f58e10d2051c431f6b2b0181e9bd826` 
- `60: joint-formulas/results/certificates/xor_distances_043.bin` · 32768 Б · result_candidate · `f6ed02b24408f09aa18ae8272c01d7ea415cc4b6049ad3c7b4c59f63d8ab4155` 
- `61: joint-formulas/results/certificates/xor_distances_044.bin` · 32768 Б · result_candidate · `5700e3dc3e6783da666184462071c661d6c9bdefe4a426de535ad4dc196770e4` 
- `62: joint-formulas/results/certificates/xor_distances_045.bin` · 32768 Б · result_candidate · `63f1110b3087ba73d19a1eff5ec2ec98393912b1e2f3967f01bcd7275e3cbb20` 
- `63: joint-formulas/results/certificates/xor_distances_046.bin` · 32768 Б · result_candidate · `4da68caf780f6272b5203a451439fbcd101bd42386a8efb01daa9f843aed0f78` 
- `64: joint-formulas/results/certificates/xor_distances_047.bin` · 32768 Б · result_candidate · `5cf006d2c96167ef5a75bc36fa75543d7bafe4714d383d97f0bdf3640d77679e` 
- `65: joint-formulas/results/certificates/xor_distances_048.bin` · 32768 Б · result_candidate · `eb8f1a56c469475e69bcb3748c418c50c5a83a917cf00345df4888e3224231ac` 
- `66: joint-formulas/results/certificates/xor_distances_049.bin` · 32768 Б · result_candidate · `88f71933a06d3f1f2033ccbcf9f9baf581f102b105fe69f4c2951765032d3f56` 
- `67: joint-formulas/results/certificates/xor_distances_050.bin` · 32768 Б · result_candidate · `6d91fac9c4cd513a7e8a9ef3ac79b8d60b31c95b13f58871b9d4cfc2702353fb` 
- `68: joint-formulas/results/certificates/xor_distances_051.bin` · 32768 Б · result_candidate · `8b31843271e40da8745ecbfc3b2a4d74f41813a4a8e40225407ea238f55a5b9d` 
- `69: joint-formulas/results/certificates/xor_distances_052.bin` · 32768 Б · result_candidate · `237cc137e2e1548576221bf3c82a4141e31b3e6fb8219b6a7869b569b97ff330` 
- `70: joint-formulas/results/certificates/xor_distances_053.bin` · 32768 Б · result_candidate · `08e2cf00e56c522fe1ceeea42f21c02f3d2b0e6a17ad46a89d2a2afbe75cd44a` 
- `71: joint-formulas/results/certificates/xor_distances_054.bin` · 32768 Б · result_candidate · `9d29c4dc295fc56c1adffaf6d81277d6ee581508056c504fae9f5df4f5120da5` 
- `72: joint-formulas/results/certificates/xor_distances_055.bin` · 32768 Б · result_candidate · `9394ffa0b8a61f947b4c396fc5aed61ecb35153a910bb2290451a6394e8ce758` 
- `73: joint-formulas/results/certificates/xor_distances_056.bin` · 32768 Б · result_candidate · `7d3a15422da2aa2278d90a761d68ac2777e5b9eb6482c4965ddbdafa8a0173ff` 
- `74: joint-formulas/results/certificates/xor_distances_057.bin` · 32768 Б · result_candidate · `e10772de7b169b41ecfbf809ed87539813e811cce2eac23d6c8bf08577da2354` 
- `75: joint-formulas/results/certificates/xor_distances_058.bin` · 32768 Б · result_candidate · `8216558ea0f624f0235501964a0ae4b2c524262dde265f51d25755ddf370e0aa` 
- `76: joint-formulas/results/certificates/xor_distances_059.bin` · 32768 Б · result_candidate · `34a1efbc513b90eac5ecb639d9e0f21a1ebaf906aaab4038bc3a97a8b0d16d88` 
- `77: joint-formulas/results/certificates/xor_distances_060.bin` · 32768 Б · result_candidate · `f384d22fad652de47ab8a00ab7e2974667dd8de86776fe0316970f95d07c54f9` 
- `78: joint-formulas/results/certificates/xor_distances_061.bin` · 32768 Б · result_candidate · `3615a798b5c31a384448f3ae3384b9787c9dad3b306cf8583b2f1dee867eb792` 
- `79: joint-formulas/results/certificates/xor_distances_062.bin` · 32768 Б · result_candidate · `288acb8349e7ef613e10b4c1cecc7d92b59f4c849ed51a400b2b605855e932e2` 
- `80: joint-formulas/results/certificates/xor_distances_063.bin` · 32768 Б · result_candidate · `444e0ab0132952443f067b630cf7929e48916ee316d11b7d0b68a9470ca30959` 
- `81: joint-formulas/results/certificates/xor_distances_064.bin` · 32768 Б · result_candidate · `97b053553f8f7cebc196309093447cdf90843c46739b99bf2d927ce0a73b6017` 
- `82: joint-formulas/results/certificates/xor_distances_065.bin` · 32768 Б · result_candidate · `bb0fde490fca93344db69025e94d1eb927e7ebebdaa54b94d1d12169b1fdad4d` 
- `83: joint-formulas/results/certificates/xor_distances_066.bin` · 32768 Б · result_candidate · `b50e03731cffc0986b891b27b29b292be384669d130d8f925922304ae5bf7dc9` 
- `84: joint-formulas/results/certificates/xor_distances_067.bin` · 32768 Б · result_candidate · `abea6e25cd676b2690f6fd9ee9afc91fda404c76daa64769ca50a86dc48b8fb5` 
- `85: joint-formulas/results/certificates/xor_distances_068.bin` · 32768 Б · result_candidate · `8a1c9d8674eee8bbc80ada142e7cb6333eef759610b4c8fe4c1641adbec4efc7` 
- `86: joint-formulas/results/certificates/xor_distances_069.bin` · 32768 Б · result_candidate · `e8819d2fb7e0b1a83b7e07bfa09f56b22bd1954313e95af4f6bc229632a917ec` 
- `87: joint-formulas/results/certificates/xor_distances_070.bin` · 32768 Б · result_candidate · `34655821139ac563eda18306f4ef7cbed469538caba016e17e383eff18b211ce` 
- `88: joint-formulas/results/certificates/xor_distances_071.bin` · 32768 Б · result_candidate · `8e679c3361d2b3bfb6588d02355b52c57533e421776be3a219e692b86ab1c2f2` 
- `89: joint-formulas/results/certificates/xor_distances_072.bin` · 32768 Б · result_candidate · `648d58a326159ee7daaaca57f46eb9cac94d4872dd5bca0c34c880b3ea49cfe1` 
- `90: joint-formulas/results/certificates/xor_distances_073.bin` · 32768 Б · result_candidate · `67f8dea1a62fd9e758eeb0f975b70d926f26d52ff17b7e0fc5a2879630efde39` 
- `91: joint-formulas/results/certificates/xor_distances_074.bin` · 32768 Б · result_candidate · `7f3d815f634940df9d7fc19228833a9c394dd04e8001cfb261353c0aec58ac0b` 
- `92: joint-formulas/results/certificates/xor_distances_075.bin` · 32768 Б · result_candidate · `fd202c349076ea11d118a690761fddd7ec56f554a9a8e9d9303e7991c196adb9` 
- `93: joint-formulas/results/certificates/xor_distances_076.bin` · 32768 Б · result_candidate · `9c41c149e1ca712dbe285b7ad04729ea39014e7bd900292af46550ba13c90648` 
- `94: joint-formulas/results/certificates/xor_distances_077.bin` · 32768 Б · result_candidate · `6df4d61e6e7a167accf66e4f1c2f1e37dab5f5026af0eb9e746a59a95e2bb6ec` 
- `95: joint-formulas/results/certificates/xor_distances_078.bin` · 32768 Б · result_candidate · `3520786e87f191fb4da9aa7892b42ec2da660b21af97a290a3c0698e1750a1ca` 
- `96: joint-formulas/results/certificates/xor_distances_079.bin` · 32768 Б · result_candidate · `bd2565ee8d50ddeacfd2c0b290992f113f7bd780925c29001ef97932007218e1` 
- `97: joint-formulas/results/certificates/xor_distances_080.bin` · 32768 Б · result_candidate · `508dcdc65ee54832db1d434296c2ccf278e745798f3b346343928915ced66e3a` 
- `98: joint-formulas/results/certificates/xor_distances_081.bin` · 32768 Б · result_candidate · `a42fd7c88c2f1ea376df7d339a593ce1b85d9702ebc3349b8e4c254d9a778ac5` 
- `99: joint-formulas/results/certificates/xor_distances_082.bin` · 32768 Б · result_candidate · `017efb817ae7bb3a24a049777881390ecc93e04b3947ec73d4f1dd8263d535d5` 
- `100: joint-formulas/results/certificates/xor_distances_083.bin` · 32768 Б · result_candidate · `3d21e7be77b687fded21c827f2dfc1110f0a73ff1dfc59ad6e976d6554c40c19` 
- `101: joint-formulas/results/certificates/xor_distances_084.bin` · 32768 Б · result_candidate · `1e6c63b7209555779acd0bb3782bc9428f7d61c625e6023ebcf547de4bd8d994` 
- `102: joint-formulas/results/certificates/xor_distances_085.bin` · 32768 Б · result_candidate · `e6b49005cfc71cc948948220e0a4e7ee518122927e5ae6e189107207ec1ad95c` 
- `103: joint-formulas/results/certificates/xor_distances_086.bin` · 32768 Б · result_candidate · `f7445e8b53a12f4aac7a3d0ead5066496d22d3bdbaf25ccb490d554612cd55eb` 
- `104: joint-formulas/results/certificates/xor_distances_087.bin` · 32768 Б · result_candidate · `a8777f3c58d2522b07f8eea5d186a64b2ced89dae66dbaf44861343d11801b60` 
- `105: joint-formulas/results/certificates/xor_distances_088.bin` · 32768 Б · result_candidate · `e35c5a59a97d9512935f7d91e30521f88c3ba80a1e21ad446f08d0a697429661` 
- `106: joint-formulas/results/certificates/xor_distances_089.bin` · 32768 Б · result_candidate · `7d8e4dc1f7d69f3c9fba67c05c9e7861b0ea7b91603d7b912cf7c5f86143a040` 
- `107: joint-formulas/results/certificates/xor_distances_090.bin` · 32768 Б · result_candidate · `271a8f7d2369c9b7357a3d24aaafb10da8118657d6d834c1d042a1dcd7a4f49c` 
- `108: joint-formulas/results/certificates/xor_distances_091.bin` · 32768 Б · result_candidate · `52e942afdfe5274219398e0f88bf9a8f4aab2fc7690686c932e1ac065c94ae7d` 
- `109: joint-formulas/results/certificates/xor_distances_092.bin` · 32768 Б · result_candidate · `b92b58eef71db9da35e42c9cf1bd2aea66fd22f88259ec19ddbd5884df0528fd` 
- `110: joint-formulas/results/certificates/xor_distances_093.bin` · 32768 Б · result_candidate · `132dcac5d2be74db391077d4bac4530e24922af37de33e0c4ace7abb23bef1ef` 
- `111: joint-formulas/results/certificates/xor_distances_094.bin` · 32768 Б · result_candidate · `fd181bd04ea37044c68c70958c857a70e896dad9fabf33a778c998ad5048c9d6` 
- `112: joint-formulas/results/certificates/xor_distances_095.bin` · 32768 Б · result_candidate · `f31dfb0d6e33071b3c6acb33451f59cdabdb8e8754c6ed968c546173ed860962` 
- `113: joint-formulas/results/certificates/xor_distances_096.bin` · 32768 Б · result_candidate · `f7f59cb65f3c370e2cde10314648b5b8cec02dbe8b4826d74d9ca82e73177d69` 
- `114: joint-formulas/results/certificates/xor_distances_097.bin` · 32768 Б · result_candidate · `922f241e7171f20e7b97ec78f29ccfe3d2fb74f7555cb3eda9a33f4cca183bf0` 
- `115: joint-formulas/results/certificates/xor_distances_098.bin` · 32768 Б · result_candidate · `14ccc23fa9c53fafa28644aa95316d998d21be25a11d9f34d76be61ad53c78c3` 
- `116: joint-formulas/results/certificates/xor_distances_099.bin` · 32768 Б · result_candidate · `d8cc8f2914bf636ee8de07eb01d17154311f2265383486dc77849185fbb1640d` 
- `117: joint-formulas/results/certificates/xor_distances_100.bin` · 32768 Б · result_candidate · `7fdb6e9b069814a5ea72584e574b8f1c045e5d407564eb9096b194c9c946d927` 
- `118: joint-formulas/results/certificates/xor_distances_101.bin` · 32768 Б · result_candidate · `c79e13e86ad03dd40f372340a662be5077d4e03c34e6fb9df51d8fbc9bbf3014` 
- `119: joint-formulas/results/certificates/xor_distances_102.bin` · 32768 Б · result_candidate · `792535e35ed10ecf7d346a95b7dd8c1767ada2ac780089e02090c7021472c679` 
- `120: joint-formulas/results/certificates/xor_distances_103.bin` · 32768 Б · result_candidate · `2af35ab2848a94e34b0f694f49cd4d57f190a60a3b6ada0ebb8b96c3c772aab1` 
- `121: joint-formulas/results/certificates/xor_distances_104.bin` · 32768 Б · result_candidate · `b1b5363e7715f867ad854c95debd3469b7d2af696593bea226ac6ecad63f37b0` 
- `122: joint-formulas/results/certificates/xor_distances_105.bin` · 32768 Б · result_candidate · `942aba8dd9eea8a7a67a96cdfa2a175e19c754efc80a7c6a7c1348e520fc70de` 
- `123: joint-formulas/results/certificates/xor_distances_106.bin` · 32768 Б · result_candidate · `d369a6981ad9238ebd26aa81f497515e44077ad848376313b51eda98b7f72d5a` 
- `124: joint-formulas/results/certificates/xor_distances_107.bin` · 32768 Б · result_candidate · `c8514e775517f67335050200d7b0e928e8f81de4e046075401e565eb1d6fea1a` 
- `125: joint-formulas/results/certificates/xor_distances_108.bin` · 32768 Б · result_candidate · `565b6138a1c89c5321c427d79ba51e629ac39dc0e1b91410e8e3b04b435ad3b0` 
- `126: joint-formulas/results/certificates/xor_distances_109.bin` · 32768 Б · result_candidate · `eafec029f642b22976b894563d7b50694cd70f1a31adf002d4105a3089b7f80b` 
- `127: joint-formulas/results/certificates/xor_distances_110.bin` · 32768 Б · result_candidate · `d03caeecb8118b1021401d5769b180c9e8541c318867dd996b3579aa94abc721` 
- `128: joint-formulas/results/certificates/xor_distances_111.bin` · 32768 Б · result_candidate · `134763a0687e1d0f064872263d9167bd37038abe514cf123a3a0432e567d87fc` 
- `129: joint-formulas/results/certificates/xor_distances_112.bin` · 32768 Б · result_candidate · `3699fe48136fcd0f484b4680956ea32a894181ec9fe961cdc35c889020a00837` 
- `130: joint-formulas/results/certificates/xor_distances_113.bin` · 32768 Б · result_candidate · `3516123b4f652977f2e6915ad79512ca6788f06429ca4736bc897fc843ff5466` 
- `131: joint-formulas/results/certificates/xor_distances_114.bin` · 32768 Б · result_candidate · `3ce91255fab7731c897cb9796cc8330b9721d0bb68e8e532cf5a517a99758b6b` 
- `132: joint-formulas/results/certificates/xor_distances_115.bin` · 32768 Б · result_candidate · `283d2658b6edeb7e7e73ade421f7487b37069b094dcfcc61a1c2873f2e3bd4e9` 
- `133: joint-formulas/results/certificates/xor_distances_116.bin` · 32768 Б · result_candidate · `09ead341a12f3c9ec75e9681edb85c763fe0605cbb64f720bff5c610d305042c` 
- `134: joint-formulas/results/certificates/xor_distances_117.bin` · 32768 Б · result_candidate · `bbe000f7f86a0dda18119af7aba238071858c9c4e03f3ed18b6a65506d993bc6` 
- `135: joint-formulas/results/certificates/xor_distances_118.bin` · 32768 Б · result_candidate · `2ea6a6c75da3e1ab59ba6939979977472ebc6cd7912031abf6d72b376bd0f04f` 
- `136: joint-formulas/results/certificates/xor_distances_119.bin` · 32768 Б · result_candidate · `6d6c8c942ce97548dbf830c2e68c5218495f524bb7758906747b3c8c5c844561` 
- `137: joint-formulas/results/certificates/xor_distances_120.bin` · 32768 Б · result_candidate · `025a1b9eb07bcb58c51e3b360ae3b9649ade711fc5ad92a688322070cbeabb1c` 
- `138: joint-formulas/results/certificates/xor_distances_121.bin` · 32768 Б · result_candidate · `290f1b37dd86bae0194b56e2ca363eb32fcbe4826ff0d9072fd08d48636ec464` 
- `139: joint-formulas/results/certificates/xor_distances_122.bin` · 32768 Б · result_candidate · `59997df7f136fe8f33a222d95fb10983f17e2a08b49236323666298b5a60a25e` 
- `140: joint-formulas/results/certificates/xor_distances_123.bin` · 32768 Б · result_candidate · `43af0981e4a65941f4940f4997ee748f1e64144031698650462af013998417af` 
- `141: joint-formulas/results/certificates/xor_distances_124.bin` · 32768 Б · result_candidate · `6b82aa0f309a36444a5aefc42a1f2eea6999bd2bf48e1c4ec392144335ae18e3` 
- `142: joint-formulas/results/certificates/xor_distances_125.bin` · 32768 Б · result_candidate · `3a924f5877a66c98147420c2ddd4f88afc6050c6d69223e658d6636e529aad10` 
- `143: joint-formulas/results/certificates/xor_distances_126.bin` · 32768 Б · result_candidate · `a11efcf55bccd51b20677c7ac820c21e7ee542aeb8d9da504c7da04e8b52639b` 
- `144: joint-formulas/results/certificates/xor_distances_127.bin` · 32768 Б · result_candidate · `780751dae2a285f54fb61048e843ec53cae1cc1aa4d1e6bc4ac1250a763da672` 
- `145: joint-formulas/results/certificates/xor_distances_128.bin` · 32768 Б · result_candidate · `3fd3812b9be3a1b7e3f7e922eff5bdd8be40ab29bc230738e6e57720a69a05f2` 
- `146: joint-formulas/results/certificates/xor_distances_129.bin` · 32768 Б · result_candidate · `236ffdf81dd73e2ae6ecc2120143be10eea5d916142d634ce548f59c2de06867` 
- `147: joint-formulas/results/certificates/xor_distances_130.bin` · 32768 Б · result_candidate · `3c78a0783aee65291309101916da5f47fffcd41e6040c94702ce8d93770cdc28` 
- `148: joint-formulas/results/certificates/xor_distances_131.bin` · 32768 Б · result_candidate · `2d08c7c2692b4c61f68c153c16e5e680dbfe95b825a6e91b5fc7191298348d1c` 
- `149: joint-formulas/results/certificates/xor_distances_132.bin` · 32768 Б · result_candidate · `76b59643dfe7475666c1b7dfbd7141b36ed43c8f29a954bc97fe00464f7146a4` 
- `150: joint-formulas/results/certificates/xor_distances_133.bin` · 32768 Б · result_candidate · `b0a7c05c4f2fb768b0e7c0dde7bf391f459a1d80963013ee2207cfebab02fdd1` 
- `151: joint-formulas/results/certificates/xor_distances_134.bin` · 32768 Б · result_candidate · `17419086a7eda1375cbe2f177508c4120dec5d3b6f77900cac71e2ef800ec200` 
- `152: joint-formulas/results/certificates/xor_distances_135.bin` · 32768 Б · result_candidate · `d2e94b471376d667835b4732ed7eecc88b4da61c2607b60f9e97b6fda970d8b3` 
- `153: joint-formulas/results/certificates/xor_distances_136.bin` · 32768 Б · result_candidate · `596a410aa0fd5413015ae9ec705ec8cedf9e21686e31ae1943b278847f07d085` 
- `154: joint-formulas/results/certificates/xor_distances_137.bin` · 32768 Б · result_candidate · `8ed52386533afbb30667224b522c6c6ad275b14a00a2b9659855475f0a8386bb` 
- `155: joint-formulas/results/certificates/xor_distances_138.bin` · 32768 Б · result_candidate · `b8bed8f13edec5f94da525292bfebcaf8de8b6690d7c6ea89540da141c278a0a` 
- `156: joint-formulas/results/certificates/xor_distances_139.bin` · 32768 Б · result_candidate · `86f98fe5755284e01006a02a972fc2df5fbcf037c9e0e846685aa610f6b72187` 
- `157: joint-formulas/results/certificates/xor_distances_140.bin` · 32768 Б · result_candidate · `3c0c8123a60baeb8e9c163ef101626babd4b0109412467fd8255e57699018dc7` 
- `158: joint-formulas/results/certificates/xor_distances_141.bin` · 32768 Б · result_candidate · `a990689366fc11c6054bbd7d1deb42802a6cbee27349bed723c299a175f57227` 
- `159: joint-formulas/results/certificates/xor_distances_142.bin` · 32768 Б · result_candidate · `5d78c1c082b018557cc91b8ce47f37b8e305a90e3c6802bbfb5cc78eda2f4314` 
- `160: joint-formulas/results/certificates/xor_distances_143.bin` · 32768 Б · result_candidate · `ec2785d0ae53b45da3a0bffdcf78654c132e0768cbb997e1a8b136525ed59517` 
- `161: joint-formulas/results/certificates/xor_distances_144.bin` · 32768 Б · result_candidate · `d732e94e3d27e8dcc5ade347ebadde1e51fb81b4031bb1a11d796b3b860f7468` 
- `162: joint-formulas/results/certificates/xor_distances_145.bin` · 32768 Б · result_candidate · `38d82ec24145ad5421fe51a68f278e7734845b7c4e448da4b4e9099d359ecd43` 
- `163: joint-formulas/results/certificates/xor_distances_146.bin` · 32768 Б · result_candidate · `ea7a5dc4942e43791264c89ee52010b60802d1e7c2852d81f2e515fede5d1fee` 
- `164: joint-formulas/results/certificates/xor_distances_147.bin` · 32768 Б · result_candidate · `ed02a1e6076a17f7cf44325081bae9ea18bf07020a0482cca839abb045e711eb` 
- `165: joint-formulas/results/certificates/xor_distances_148.bin` · 32768 Б · result_candidate · `23255f4d9eb0aaea0295389d76d87ee0aa8e0fb6b55e860782c065e372e90f80` 
- `166: joint-formulas/results/certificates/xor_distances_149.bin` · 32768 Б · result_candidate · `7849e156b1eda910c53efb6c268ed7f92d7f0399a705a1ae26be71d27c5c4b08` 
- `167: joint-formulas/results/certificates/xor_distances_150.bin` · 32768 Б · result_candidate · `6451cc46abbd17bc015b8d2ecb75b6e85dbf1c727bf3fab7a532f8196c8a645e` 
- `168: joint-formulas/results/certificates/xor_distances_151.bin` · 32768 Б · result_candidate · `29368cdffec28db4063b147ede6f6b13c47dac306cd60c891bb72af917f0e778` 
- `169: joint-formulas/results/certificates/xor_distances_152.bin` · 32768 Б · result_candidate · `7530e0451550928f64259ddaa1d503bc45dea0ab8a9ce020347a6967d153a67b` 
- `170: joint-formulas/results/certificates/xor_distances_153.bin` · 32768 Б · result_candidate · `a1579709150e79d1e0090d59517722f4cf889b78ffd1501e0b513f926c3715bf` 
- `171: joint-formulas/results/certificates/xor_distances_154.bin` · 32768 Б · result_candidate · `f050a2c92a1fb96e41fd4f86ef8246a089acefc953463749d7a3aa04d33f3252` 
- `172: joint-formulas/results/certificates/xor_distances_155.bin` · 32768 Б · result_candidate · `cdcda325af0ef2d558e0471981d783632a5fff83c529a2d133190432ea7161cf` 
- `173: joint-formulas/results/certificates/xor_distances_156.bin` · 32768 Б · result_candidate · `62ae1a4ab87be825aed3232cbca2ee96ac59bc9c50a10537c8724d27560d8ec7` 
- `174: joint-formulas/results/certificates/xor_distances_157.bin` · 32768 Б · result_candidate · `71d3279bc59c9633ad620a2848c6d1736040e1892ee324e8824d5a994060dec9` 
- `175: joint-formulas/results/certificates/xor_distances_158.bin` · 32768 Б · result_candidate · `28e3d9bfe8a0a7a45530dfcbd613a66f90cc46f98306dadfda69f2649633ce51` 
- `176: joint-formulas/results/certificates/xor_distances_159.bin` · 32768 Б · result_candidate · `544af9f3ab41f5ed72e027a07a2457f207f42c94c7bf3e313f0a384720fafcd3` 
- `177: joint-formulas/results/certificates/xor_distances_160.bin` · 32768 Б · result_candidate · `383f22b642deb38fa75aeddad35c01003f65d2b8be9d7da9fd72fd0aca0c951a` 
- `178: joint-formulas/results/certificates/xor_distances_161.bin` · 32768 Б · result_candidate · `4920f15ca1817cafe615e6c23565076b7470188b90897651d46ef156ab7021b7` 
- `179: joint-formulas/results/certificates/xor_distances_162.bin` · 32768 Б · result_candidate · `7d4df9f8310a5240f11d2a6a8c442c4150d160b97b7ac6183fce3a0abbef6000` 
- `180: joint-formulas/results/certificates/xor_distances_163.bin` · 32768 Б · result_candidate · `9079ec9d43beb9b5eb8f80f563ba44d2666af1049f217ede46bd6043bfc3356a` 
- `181: joint-formulas/results/certificates/xor_distances_164.bin` · 32768 Б · result_candidate · `e30153488503bf2556c9a00c84d56e416200ae29fdf8a6ba56305979242f1aa0` 
- `182: joint-formulas/results/certificates/xor_distances_165.bin` · 32768 Б · result_candidate · `eb590264052f295a384619ccfcb2a3a82c829f33c20c2d6146875a1a5fc3a677` 
- `183: joint-formulas/results/certificates/xor_distances_166.bin` · 32768 Б · result_candidate · `376a54a5e5e8c6a77f25c8267c609e1075d2b2df7d3997af1e56c57fa77f57a0` 
- `184: joint-formulas/results/certificates/xor_distances_167.bin` · 32768 Б · result_candidate · `0bc0b8f70855e0886daa00fa677e769968bb9605bc0cbb1805048488ee669ffc` 
- `185: joint-formulas/results/certificates/xor_distances_168.bin` · 32768 Б · result_candidate · `220a808beabfdd09c6ec1e644569be98862bf2189e4f7918a005198c895de739` 
- `186: joint-formulas/results/certificates/xor_distances_169.bin` · 32768 Б · result_candidate · `16c2f7865d2fd010520269da1e7d434ffb11d8fa1c1d7e234b4e33b7feef6f4b` 
- `187: joint-formulas/results/certificates/xor_distances_170.bin` · 32768 Б · result_candidate · `0cd023017aa453b3f2663d7179f91c66cf97754e3415c67dd051904d8db8984c` 
- `188: joint-formulas/results/certificates/xor_distances_171.bin` · 32768 Б · result_candidate · `250d97a4c79ac8bb54afbdc4cc9bf7d2e4109b76ff1c04a4129caa59c78c86d2` 
- `189: joint-formulas/results/certificates/xor_distances_172.bin` · 32768 Б · result_candidate · `b0bd24f9e3b14135d6abc64d7fb786361852d70707445a1c57f2e8c92de12907` 
- `190: joint-formulas/results/certificates/xor_distances_173.bin` · 32768 Б · result_candidate · `46489443660f0e445a5ec90ec9b066f82983faab1cb249295d3fbdd3aa71c31d` 
- `191: joint-formulas/results/certificates/xor_distances_174.bin` · 32768 Б · result_candidate · `1792b823ed04149d5fe6cdb4ecdacdd8dec61beefac43361a933e08729991fe6` 
- `192: joint-formulas/results/certificates/xor_distances_175.bin` · 32768 Б · result_candidate · `e897189fd49476dda6c3ff139b6b02ca3d7e21f6a707da6bbd237a22bd1c72b1` 
- `193: joint-formulas/results/certificates/xor_distances_176.bin` · 32768 Б · result_candidate · `2d048a3becec6b2455e2b67df2414ce0ba17152cfbc7ff03a5ede9f3924f4929` 
- `194: joint-formulas/results/certificates/xor_distances_177.bin` · 32768 Б · result_candidate · `17723cbaf2630808a6752f4409c1621c65734f969ba0134e973e6ce92e6963d6` 
- `195: joint-formulas/results/certificates/xor_distances_178.bin` · 32768 Б · result_candidate · `63c9212f6bb414b03b767493254136ff7c089cff088c979bf227e818d7f526ca` 
- `196: joint-formulas/results/certificates/xor_distances_179.bin` · 32768 Б · result_candidate · `82e62083b9e3b0280fe56ea5d8b40e5f8945a021ab44e40e85f681c844453594` 
- `197: joint-formulas/results/certificates/xor_distances_180.bin` · 32768 Б · result_candidate · `63e2385b53994209048660c217df0277d8c92ce7923f6f956a3e6b83f375a404` 
- `198: joint-formulas/results/certificates/xor_distances_181.bin` · 32768 Б · result_candidate · `66f455896400ea85670005f5f380b681f9e4759c91e2b65a4d2b10d4c0ab37e5` 
- `199: joint-formulas/results/certificates/xor_distances_182.bin` · 32768 Б · result_candidate · `fdb204f46235ba178500e2a73cc3174ce065de6cb727da02f5b08d02424219b9` 
- `200: joint-formulas/results/certificates/xor_distances_183.bin` · 32768 Б · result_candidate · `92775805abe583fe069375d579523fc609076d7934526400c2ed5877fc71502a` 
- `201: joint-formulas/results/certificates/xor_distances_184.bin` · 32768 Б · result_candidate · `211dae0dd18757c9f5fb5881064ab83bd03ca27711e6dfc8413224471cd35a9d` 
- `202: joint-formulas/results/certificates/xor_distances_185.bin` · 32768 Б · result_candidate · `c5c89a4e9c8b95c90509f1249bc7c6d278c5d0b71b7d6d3457f6ed98e715ee8a` 
- `203: joint-formulas/results/certificates/xor_distances_186.bin` · 32768 Б · result_candidate · `bacedbdcd515676636534e4dde96e209207c05b0bd7162ebaa4e7490d310941a` 
- `204: joint-formulas/results/certificates/xor_distances_187.bin` · 32768 Б · result_candidate · `6985b317ce5cdc7f51ec6dcddf3611d32095590c5a2d4370ab420d0daf937d9c` 
- `205: joint-formulas/results/certificates/xor_distances_188.bin` · 32768 Б · result_candidate · `c44a16357df3ec15f1dce694dc9d62219c106e34a207d33ab7d9c196c98943c6` 
- `206: joint-formulas/results/certificates/xor_distances_189.bin` · 32768 Б · result_candidate · `0324023675587ec71e53728a65a6dac653a707b3687617e1715371e896a45ae7` 
- `207: joint-formulas/results/certificates/xor_distances_190.bin` · 32768 Б · result_candidate · `6f1ec6d7be8f209d5f4ed5eeb15cc15637efaff706139f3e0cdb1c6b1c7a143f` 
- `208: joint-formulas/results/certificates/xor_distances_191.bin` · 32768 Б · result_candidate · `60232a4aec2834a55e2b7a88bf99701946a89e77de3b46946ee52f10389443d0` 
- `209: joint-formulas/results/certificates/xor_distances_192.bin` · 32768 Б · result_candidate · `fd99c224515eb8c99e02df8ac0250458d832025d9212010d97415235464ae680` 
- `210: joint-formulas/results/certificates/xor_distances_193.bin` · 32768 Б · result_candidate · `ee15b230577e02f6829a52953e963fedd5f3f3e8c6f7fabfd36ad8d2ba383446` 
- `211: joint-formulas/results/certificates/xor_distances_194.bin` · 32768 Б · result_candidate · `b08fa510ff93d0982ee79134926f675b59f6bed6f0f1a003c40cb98d8e5ec438` 
- `212: joint-formulas/results/certificates/xor_distances_195.bin` · 32768 Б · result_candidate · `cd0c526a797f8276dbd72eb3a030d4175f75ef40a52dd9bf7272e24b4c2caa43` 
- `213: joint-formulas/results/certificates/xor_distances_196.bin` · 32768 Б · result_candidate · `0a1cc357b2ac8f3ec06c026845ca0e3f2ecf7376df15dfc93061981bf70890e0` 
- `214: joint-formulas/results/certificates/xor_distances_197.bin` · 32768 Б · result_candidate · `bc85155c7981efceb28dd33ce955b6f348ef163624b514f1a444ccd97453fd68` 
- `215: joint-formulas/results/certificates/xor_distances_198.bin` · 32768 Б · result_candidate · `368be831ff820ffd481e64e31de0093cf0484765925072784acc8cde27a5cf06` 
- `216: joint-formulas/results/certificates/xor_distances_199.bin` · 32768 Б · result_candidate · `63fd46b43662a1add0fa45e41fb916bd98e1a8f8a26d56095c6028ff9be271ce` 
- `217: joint-formulas/results/certificates/xor_distances_200.bin` · 32768 Б · result_candidate · `923c18087ec9e878ad5d6d1d9f96ba62560b0228f79cc783a43abc64d8c9313a` 
- `218: joint-formulas/results/certificates/xor_distances_201.bin` · 32768 Б · result_candidate · `b17e74ed3abc9bd571b7fb95ac916d362610861cf5c90ac7e6e3c0c7ff16dca1` 
- `219: joint-formulas/results/certificates/xor_distances_202.bin` · 32768 Б · result_candidate · `47b67e64712535a0f487aec61590c4b3f810fb3d5682ea0e8123ce266dee3006` 
- `220: joint-formulas/results/certificates/xor_distances_203.bin` · 32768 Б · result_candidate · `6a8ff47a25d2457ca35bbf95a659cb4082a2286bae5c7b1a404a55b9db465523` 
- `221: joint-formulas/results/certificates/xor_distances_204.bin` · 32768 Б · result_candidate · `2b69acd9005c1db5b230db64ad51f05e04c1c5107cdcccf369aeb14ff1f3197f` 
- `222: joint-formulas/results/certificates/xor_distances_205.bin` · 32768 Б · result_candidate · `6971f7b861daf6bcc5b4683aa5da4dc8b23c084df229a531337a06d5b30a7d3e` 
- `223: joint-formulas/results/certificates/xor_distances_206.bin` · 32768 Б · result_candidate · `a6278a585800172e01d8ca433fbbf80cccfb9eb78b26f83e0d1d592cc0cbbd8c` 
- `224: joint-formulas/results/certificates/xor_distances_207.bin` · 32768 Б · result_candidate · `1d02b17fb882b562196a12cb88ee4764e61fc6279d897b6c41b387413a69d636` 
- `225: joint-formulas/results/certificates/xor_distances_208.bin` · 32768 Б · result_candidate · `077f574ccd426b3165cae307769bd4b3bda193fd8ee4f96d4ac014842417259d` 
- `226: joint-formulas/results/certificates/xor_distances_209.bin` · 32768 Б · result_candidate · `60bf7a2c7f16f2cb0105a2eedd49ad9a6da9468d0f0364254334d33646694685` 
- `227: joint-formulas/results/certificates/xor_distances_210.bin` · 32768 Б · result_candidate · `20aa5cfe1f41d074f5c0c18bc9b6b4c4fc7a5781f74d7725c2f6b6ca7ede953f` 
- `228: joint-formulas/results/certificates/xor_distances_211.bin` · 32768 Б · result_candidate · `5c01a2641eaa3dc5fadd56087d7737c40b9f7ba135a7b8df80221e99fe04360a` 
- `229: joint-formulas/results/certificates/xor_distances_212.bin` · 32768 Б · result_candidate · `d958d8031b5da6e23f194f3440c02a71bbdaaf30bbcf49846d58201d9293853c` 
- `230: joint-formulas/results/certificates/xor_distances_213.bin` · 32768 Б · result_candidate · `76ac6770f187481e7c45c250a804f205c82b33f0f919888a446838f0b1561bf3` 
- `231: joint-formulas/results/certificates/xor_distances_214.bin` · 32768 Б · result_candidate · `6e01e6affb53daeb6d00262ab89cbefb7dc8c9d913ce9e3d69d5693ac23bff8c` 
- `232: joint-formulas/results/certificates/xor_distances_215.bin` · 32768 Б · result_candidate · `fd291098cfb1007188374e46e5d7d245b53e4508d8db514359de14227ef8e54a` 
- `233: joint-formulas/results/certificates/xor_distances_216.bin` · 32768 Б · result_candidate · `54e59786148dc1c348956741d9c68a8259b89b9a8c34ea1be4922bfa567942dd` 
- `234: joint-formulas/results/certificates/xor_distances_217.bin` · 32768 Б · result_candidate · `ade98d56e7a5b47bfa2eae52cf59861f0b5f1df8044ac4d7abb5dcd1d57ef5b0` 
- `235: joint-formulas/results/certificates/xor_distances_218.bin` · 32768 Б · result_candidate · `3893b8abbb758bea54a38fcbd1ef60189f3f93b34c9448cc0376650b158fa894` 
- `236: joint-formulas/results/certificates/xor_distances_219.bin` · 32768 Б · result_candidate · `f97786c5c4ce0dd1bbe625cf15d71ff0135035696af725df15bbb793c1e772e6` 
- `237: joint-formulas/results/certificates/xor_distances_220.bin` · 32768 Б · result_candidate · `79a4fee9fcb461cfe995cd6ac58dbd9cdda3568542822cdaebffc2737858ebaf` 
- `238: joint-formulas/results/certificates/xor_distances_221.bin` · 32768 Б · result_candidate · `342e07828f00bb671102df5538ee64ec3ea47d685a91485480bd385a373df957` 
- `239: joint-formulas/results/certificates/xor_distances_222.bin` · 32768 Б · result_candidate · `d5cc6ba9feba1cb7c1812c9faf4139e64d49015a05b1b67948486974683fd548` 
- `240: joint-formulas/results/certificates/xor_distances_223.bin` · 32768 Б · result_candidate · `7b184c42cfa6e7ebc867015cff5aa4e556f6a1b17a232c15b74d6c7547dd39e5` 
- `241: joint-formulas/results/certificates/xor_distances_224.bin` · 32768 Б · result_candidate · `0cef182d9bc4f86f2790ae88107bb1351ec6f2a344b1591122f62a5e8b7e2643` 
- `242: joint-formulas/results/certificates/xor_distances_225.bin` · 32768 Б · result_candidate · `b4952caacec3df14cfa98958eb36ef498572ebe97ad6af77721eafea474bf9dc` 
- `243: joint-formulas/results/certificates/xor_distances_226.bin` · 32768 Б · result_candidate · `de29e4b4fddf409ca7f7ffc4e5b01102b09eb2d2a041c61f6d8948facda0b7c0` 
- `244: joint-formulas/results/certificates/xor_distances_227.bin` · 32768 Б · result_candidate · `92743844c40a1bf9cd95e370a0421ea8ed6cdd2d5aff933ead8bba72af754d46` 
- `245: joint-formulas/results/certificates/xor_distances_228.bin` · 32768 Б · result_candidate · `6dfe76107a0362c5741bd08e27aab60a2753be8ba791755ccaa47b71fdc10d3b` 
- `246: joint-formulas/results/certificates/xor_distances_229.bin` · 32768 Б · result_candidate · `2db8218005a8bc4f598359a397589e147447fb819ba15019d0ac6e26b289c87a` 
- `247: joint-formulas/results/certificates/xor_distances_230.bin` · 32768 Б · result_candidate · `defe27d723f00ecd95727b10ee96b9651b49b5e778be8f74946eeeee90f754b3` 
- `248: joint-formulas/results/certificates/xor_distances_231.bin` · 32768 Б · result_candidate · `33096b0490cbb4912901277943fae4fddf793cee0569e7d5cee63c0a67b2b693` 
- `249: joint-formulas/results/certificates/xor_distances_232.bin` · 32768 Б · result_candidate · `900121318a50b168f6f5336cb227620c4d2377909d7d55f9cd21c4da9fd7b854` 
- `250: joint-formulas/results/certificates/xor_distances_233.bin` · 32768 Б · result_candidate · `33c4b1ced95a6b8c48e513978841804bcf5ec9cf0caa26ed5f358a16c9adccf6` 
- `251: joint-formulas/results/certificates/xor_distances_234.bin` · 32768 Б · result_candidate · `a2290b746807dc8c954fd47c9a57468f6de0435e1f1366f59bee420f5b9cdda4` 
- `252: joint-formulas/results/certificates/xor_distances_235.bin` · 32768 Б · result_candidate · `936db3b0e98841548075f0ed1f0c5319e171e8448ca6b6637f21edeed1ba5b34` 
- `253: joint-formulas/results/certificates/xor_distances_236.bin` · 32768 Б · result_candidate · `334efc0884cea5f3454b1171bcc99273e92aed348a1e6881fdf9074d78351dc6` 
- `254: joint-formulas/results/certificates/xor_distances_237.bin` · 32768 Б · result_candidate · `9fc82534b14e49576a79c5815195b2b49baed1b6cb88edfdd66a27f1f066a83b` 
- `255: joint-formulas/results/certificates/xor_distances_238.bin` · 32768 Б · result_candidate · `296c90285811c7f0e315ca5bbe9a9fb798a9239484dbd4fd74bd80364ebfe422` 
- `256: joint-formulas/results/certificates/xor_distances_239.bin` · 32768 Б · result_candidate · `660f94fd3a7b5ceb8eca7373b10a7b134c1645be28d24b7880e2aa34bc7f16fc` 
- `257: joint-formulas/results/certificates/xor_distances_240.bin` · 32768 Б · result_candidate · `1c6f91deb5afa20c34215584e825bacd5b24967bdb309f30eb733d10bb5fb8a2` 
- `258: joint-formulas/results/certificates/xor_distances_241.bin` · 32768 Б · result_candidate · `f8007705f1976f57ace32544f59fc63ee03d4c4cbfd9145cc8c9b58d782d91f2` 
- `259: joint-formulas/results/certificates/xor_distances_242.bin` · 32768 Б · result_candidate · `15436ec3e9d291311c699308cbd856505a9f25328372eb1b75b0c6e144b46efe` 
- `260: joint-formulas/results/certificates/xor_distances_243.bin` · 32768 Б · result_candidate · `7afb51bf821b80c8f941253f2fe2fddd5b5c76028af61e457f5cea23115469c1` 
- `261: joint-formulas/results/certificates/xor_distances_244.bin` · 32768 Б · result_candidate · `3e7f6e68bd6794e28e8c035718108827b538cb312ae3f84acbfa410636fee774` 
- `262: joint-formulas/results/certificates/xor_distances_245.bin` · 32768 Б · result_candidate · `649bbd947fbb7bbab11adba333786f99305347c8184fc0b6eee9d30e447633f9` 
- `263: joint-formulas/results/certificates/xor_distances_246.bin` · 32768 Б · result_candidate · `3781c05503723ba21cd9829e929f758d21c0d49d353062df1ecbaa75b53b8193` 
- `264: joint-formulas/results/certificates/xor_distances_247.bin` · 32768 Б · result_candidate · `3443bd842826aed42a2ca722f26a1c144049663a28d22242c6f246bf21e013c7` 
- `265: joint-formulas/results/certificates/xor_distances_248.bin` · 32768 Б · result_candidate · `65d054eb54ebed0ae69adc4d0ed3848b1445e266c5a9efd98666c6fc8f3f5f3d` 
- `266: joint-formulas/results/certificates/xor_distances_249.bin` · 32768 Б · result_candidate · `cb2386c66e5044d90dfae81a9521cce11acc76be19ae07ca8c2e355a08e4d3e8` 
- `267: joint-formulas/results/certificates/xor_distances_250.bin` · 32768 Б · result_candidate · `cbe6bfd651ff73780b7402a6acd770162281828d6b5fb4e663884092a551ba4f` 
- `268: joint-formulas/results/certificates/xor_distances_251.bin` · 32768 Б · result_candidate · `802cf8c99e50002065f411fd7e5c1760f12db88035d9fb8ae557683640f22f9e` 
- `269: joint-formulas/results/certificates/xor_distances_252.bin` · 32768 Б · result_candidate · `e4021d4e4e4e9ad1ffdfafbe188962cf4c5929545166f72ee055542e3e4822e4` 
- `270: joint-formulas/results/certificates/xor_distances_253.bin` · 32768 Б · result_candidate · `9f40609cc725eed47eb76a96422e56d0f03b0fb3ab7a0acd076ff39e4e8f20af` 
- `271: joint-formulas/results/certificates/xor_distances_254.bin` · 32768 Б · result_candidate · `956b8e32d2499c085e8f549cfd6e375b9b5a5cbf09373155961d454940cd8001` 
- `272: joint-formulas/results/certificates/xor_distances_255.bin` · 32768 Б · result_candidate · `42851947216a5fcdf08b34449ca4b89d1dd5501c3188c675cbad7a535bd0cb64` 
- `273: joint-formulas/results/certificates/xor_distances_256.bin` · 32768 Б · result_candidate · `1b225068a3e9da3fcbea8ebc89e004779b350be809e5e8799c8938719b2b2315` 
- `274: joint-formulas/results/certificates/xor_distances_257.bin` · 32768 Б · result_candidate · `aa6d960115488f0a299c69f7272d8cea5c105f6363c08c8a4db8ad68ef6018e1` 
- `275: joint-formulas/results/certificates/xor_distances_258.bin` · 32768 Б · result_candidate · `eb526826f13102536a6ad35a2886f89b6e5da9cc084ab4eb318960e3e6ce97bd` 
- `276: joint-formulas/results/certificates/xor_distances_259.bin` · 32768 Б · result_candidate · `c690aa24b70a710086c1487c335c2cb5f77fe22ae33ad6adae152f653913420b` 
- `277: joint-formulas/results/certificates/xor_distances_260.bin` · 32768 Б · result_candidate · `7cd403bb30e70404bd62ffc87a5e25fe8bf899d9570aed0a26934e2febb15f21` 
- `278: joint-formulas/results/certificates/xor_distances_261.bin` · 32768 Б · result_candidate · `9c5c783ad598766d6f08a7a0bfdb68dc9b207057b989a783ef7f47f3e0f89f22` 
- `279: joint-formulas/results/certificates/xor_distances_262.bin` · 32768 Б · result_candidate · `170d37cb6c3853cadda2fc07a7dea9fc9a1d6802482f02296165cabc06423627` 
- `280: joint-formulas/results/certificates/xor_distances_263.bin` · 32768 Б · result_candidate · `8677abd1e55ca86b3bf99b387564f312caefced7193c9424d400180b68ddb291` 
- `281: joint-formulas/results/certificates/xor_distances_264.bin` · 32768 Б · result_candidate · `ae329f941a6682ff48499be44d8f7616133491fdd45cae20316f4602402f3472` 
- `282: joint-formulas/results/certificates/xor_distances_265.bin` · 32768 Б · result_candidate · `c4846acebc9838b73cb1cf8dbdd538ce9dc51a397886509c816f6f6b92f2e321` 
- `283: joint-formulas/results/certificates/xor_distances_266.bin` · 32768 Б · result_candidate · `1ae2d0d7338fa726d2dd0363c4e152a3f0b4af141c1a4e596ce50b4e55466720` 
- `284: joint-formulas/results/certificates/xor_distances_267.bin` · 32768 Б · result_candidate · `6852411024599385ca09ad0015be51da729f8595146dce76a00a156c86a10003` 
- `285: joint-formulas/results/certificates/xor_distances_268.bin` · 32768 Б · result_candidate · `57444a7b17b1938f918e28560175003f289f2d9d95e84a229a3aa884d355bbd9` 
- `286: joint-formulas/results/certificates/xor_distances_269.bin` · 32768 Б · result_candidate · `0ba04058beadfc143dcdaafc54f6d946749c0217ca1ff1b03fd668f63a5b253d` 
- `287: joint-formulas/results/certificates/xor_distances_270.bin` · 32768 Б · result_candidate · `1b6440a9b54133b6e52cdc588e1b0da5a0d2fd1851b174f844ac60393764d8e2` 
- `288: joint-formulas/results/certificates/xor_distances_271.bin` · 32768 Б · result_candidate · `d52b00b8d15ac9398ee604c983f925ca397e36c80e88c19cecbee7cdae7ee7c5` 
- `289: joint-formulas/results/certificates/xor_distances_272.bin` · 32768 Б · result_candidate · `160cc857291753f304dc0a6ea7678ba3e80ce06f20d3c3cdb136b34401d0fdef` 
- `290: joint-formulas/results/certificates/xor_distances_273.bin` · 32768 Б · result_candidate · `648c8a83e05545fd9904e4c6b03d321b84cee6cd290114e1eb114d4768440f86` 
- `291: joint-formulas/results/certificates/xor_distances_274.bin` · 32768 Б · result_candidate · `45c50bdf5bf40156f46da6922d2bd5a4e752930aa88c9458e5e17cf63f8033ee` 
- `292: joint-formulas/results/certificates/xor_distances_275.bin` · 32768 Б · result_candidate · `49506c88c15ad095ac525e7bd8c41ebb20cdcc01d0d16e416a30ba45c3687620` 
- `293: joint-formulas/results/certificates/xor_distances_276.bin` · 32768 Б · result_candidate · `fac4494752a7f6b8c42181701e2d17969df5918d8562418803c8b71c72730510` 
- `294: joint-formulas/results/certificates/xor_distances_277.bin` · 32768 Б · result_candidate · `6eefeb8f04e90f9ec789719f8b1033ee04e452114dded835da82610a7276ecb7` 
- `295: joint-formulas/results/certificates/xor_distances_278.bin` · 32768 Б · result_candidate · `8200ae892a002725e3ab5853a6c958a7840e5af8e8d36f5e825baa8a3d96fdc8` 
- `296: joint-formulas/results/certificates/xor_distances_279.bin` · 32768 Б · result_candidate · `1267d1bde9bab91ad252197858c50d20feda54e84c19fff6cd86b5ca1c4e8796` 
- `297: joint-formulas/results/certificates/xor_distances_280.bin` · 32768 Б · result_candidate · `acca62be2dd54985974af640d68b94481d1564277a46986a8b346ba9db27d041` 
- `298: joint-formulas/results/certificates/xor_distances_281.bin` · 32768 Б · result_candidate · `24578f48bcc945a5aa3f838ea0c036c0a5c5efff05ab702711f6d6bca9df0cd2` 
- `299: joint-formulas/results/certificates/xor_distances_282.bin` · 32768 Б · result_candidate · `4aba687a411cc70c28b249bce9e2a0fdb22a12efc6785adb4f8c57dd5ab458fd` 
- `300: joint-formulas/results/certificates/xor_distances_283.bin` · 32768 Б · result_candidate · `3eef4ba55b07770f7f41089924308fd28de749f90ffb198e9a10ea83885eba4d` 
- `301: joint-formulas/results/certificates/xor_distances_284.bin` · 32768 Б · result_candidate · `36c1a582cc923391630e305401958cafa3f06802741f01ac6d7ceae705f502e6` 
- `302: joint-formulas/results/certificates/xor_distances_285.bin` · 32768 Б · result_candidate · `9accf1caaba8477225ea4a8b34def08b1c7551d57bb49b43c81aac523a32e59a` 
- `303: joint-formulas/results/certificates/xor_distances_286.bin` · 32768 Б · result_candidate · `e8a8486b08788ba8b98c212e67e3c2e522951b212d11f2a6cc019122530ccb9e` 
- `304: joint-formulas/results/certificates/xor_distances_287.bin` · 32768 Б · result_candidate · `360130fbbb883470c2fbe3076944fdb9a4bb7410d7c6c7346d37894562c26c21` 
- `305: joint-formulas/results/certificates/xor_distances_288.bin` · 32768 Б · result_candidate · `a3daa88ee431ce75acc1245d20081d32dac5c2045e4707e7ceeb2440811af669` 
- `306: joint-formulas/results/certificates/xor_distances_289.bin` · 32768 Б · result_candidate · `2aaa2be8edcc7b5a84ec59b1fd9e13110337b0926a9a39fab010dd0e69b30cbe` 
- `307: joint-formulas/results/checks.json` · 544 Б · result_candidate · `db04223d24cbfc24806117dcbd710c5e131ba262e2631ea1448e811f1a76c177` 
- `308: joint-formulas/results/dichotomy_formulas.md` · 22839 Б · document,result_candidate · `a753fb979131da62d5b9104b52d8b855face7ed9f43e534c71e3d65b4cb67542` 
- `309: joint-formulas/results/encoding.json` · 623 Б · result_candidate · `8632026ffeca90e47e467fd1369ad392a8f0bf8b74bb92a84576b3eaefbedecf` 
- `310: joint-formulas/results/example_pair20_truth_table.json` · 2257 Б · table,result_candidate · `8f965ddf373fa42d4dd0bcb6d0464a438f11874bcf9aa68895e5a60b632d0da9` 
- `311: joint-formulas/results/explanation.log` · 4178 Б · result_candidate · `87dee24a2a233396babd29dcb899db55f1504c9c35b81ca40cbd308e43eeb99c` 
- `312: joint-formulas/results/linear_closed_sets.json` · 7035971 Б · result_candidate · `f6e8a527c8d53b4e91e66377e1ff2f6a3e36af0e3f7c60a9f6ca3640a14a5be3` 
- `313: joint-formulas/results/linear_formulas.json` · 20825366 Б · result_candidate · `a717ca44697d94ea1adf395e85d660dd83ff743aa0299947dd8d96fe00931ad4` 
- `314: joint-formulas/results/native_summary.json` · 579 Б · result_candidate · `8e57de3be87d3258d94777c90ba611a314a717d98d033495ae8a93baa52ae514` 
- `315: joint-formulas/results/observable_geometry.json` · 4450 Б · result_candidate · `2e53b8e0bcb659f03e6e8365a45faa0b10558239b3e9e0b7f8dcd69ee6cc03d7` 
- `316: joint-formulas/results/observations.json` · 189251 Б · result_candidate · `c5ced086052efad2fae88ee2f8fc1b6a0af264f695655834b16877b1a3aeb46c` 
- `317: joint-formulas/results/polynomial_formulas.json` · 7261141 Б · result_candidate · `fe16b48e0453c4aac4a8d97ec8e766b82128e168c96a8ef29c256b5fdad399d9` 
- `318: joint-formulas/results/probe.log` · 1733 Б · result_candidate · `ec4ceba8010cf257014a6a8fa1b550f5fd0194d6acf9bc29b73d8fbce141a8ad` 
- `319: joint-formulas/results/quadratic_lifts.json` · 3661 Б · result_candidate · `61b7cdaddbe5e7eeafca7f4432e857d939a94c31501c9ca45684c152d8b40fe3` 
- `320: joint-formulas/results/run.log` · 2459 Б · result_candidate · `31c85939e97a35d6262108adc00fcc51cf60530edd160b554e39a31cdf458d02` 
- `321: joint-formulas/results/source_trait_names.json` · 178 Б · result_candidate · `eb263905c7565f497c43c1cf5a80d7d3f98ee8508ba6a083e783311471ed42d5` 
- `322: joint-formulas/results/structures.json` · 3721 Б · result_candidate · `72edab9218f727b441033009084662e9ca5ffdadf7af7f9d948e358115d8ca7f` 
- `323: joint-formulas/results/summary.json` · 3675 Б · result_candidate · `058c9c3ab20f457dceb4d7643d782ae8f02fb98621a2ce3b1d69d681b450f198` 
- `324: joint-formulas/results/system_summary.json` · 18130 Б · result_candidate · `4fc37c6abbb034454cfbf9ee894c1c100b96fb21258e8c155f3e4669a2a99a97` 
- `325: joint-formulas/results/xor_graphs.json` · 82863 Б · result_candidate · `d4b636f4bded0de6e3043e6569d23d256e5b0f8257e0e5890768cd66bf214eef` 

## A0111

Архив: 2026-09-14-teoriya-spleteniya-computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip` · 118656 Б · zip · `5935713a335c25926e01c526c3a0b7e71e9c050717bef2c478eada86847a3d27`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip`

Записей: 7 · CRC: passed · 

- `0: teoriya-spleteniya/2026-09-14-teoriya-spleteniya.md` · 44807 Б · document · `4b74cb7c96c51f7699102ec453f6c8afc3afcc4221f14882c545c670c4536dad` D0084
- `1: teoriya-spleteniya/2026-09-14-teoriya-spleteniya.pdf` · 98584 Б · document · `ec2d041226316d8def96ca3f97e777b9d1b534000bef953c62b6f3044e47a9c5` 
- `2: teoriya-spleteniya/README.md` · 3129 Б · README · `c3bf93155356e116ff35440c807cafa736a56e8674eada5395629cd0a8fe4ff0` 
- `3: teoriya-spleteniya/SHA256SUMS.txt` · 513 Б · document · `f7bb0962bb42db8f7abc6577e05fb70ecd4ba0c69d5eea81a9a571ed70248069` 
- `4: teoriya-spleteniya/results.json` · 28448 Б · result_candidate · `b776a5d63113c348439d76ed1b62f06ee2844e5e31180f28436984e445a672e7` D0225
- `5: teoriya-spleteniya/source-tables.md` · 6029 Б · table,document · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `6: teoriya-spleteniya/verify.py` · 6495 Б · code · `986257c82bee4173b443477d07e9cbb2577bb608752ed44e95477a60c54a790c` D0174

## A0112

Архив: 2026-09-15-dual-tetrachotomies-computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-15-dual-tetrachotomies-computations.zip` · 266326 Б · zip · `0deb30bce1daa3bd9e5f896202286310489fce603ee25837326063a01248b9c7`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-15-dual-tetrachotomies-computations.zip`

Записей: 18 · CRC: passed · 

- `0: 2026-09-15-dual-tetrachotomies/2026-09-15-dual-tetrachotomies.md` · 41330 Б · document · `5f95ffa211731de289fad29bc3501714295ff33999b9c553d92548ce60cdc59b` D0108
- `1: 2026-09-15-dual-tetrachotomies/2026-09-15-dual-tetrachotomies.pdf` · 94754 Б · document · `6f207d6d1277a53d1dddd1e28ec1cc8a23a372e4f1591849d97be26a5464ecbb` 
- `2: 2026-09-15-dual-tetrachotomies/MANIFEST.json` · 2326 Б · manifest · `0ae23a35b076acc23a9c37fce729f392f3497d7b7ca6075f4cb3c94c857f288c` 
- `3: 2026-09-15-dual-tetrachotomies/README.md` · 4071 Б · README · `9513af8fdc6ec664c3a200765aa40f176b61ec1c085b54e02a89977b8e8d3c14` 
- `4: 2026-09-15-dual-tetrachotomies/VALIDATION.json` · 182 Б · result_candidate · `75cd8a2d1124c5211107066e2d2711712da53616cc699f77f8c1eb886683f300` 
- `5: 2026-09-15-dual-tetrachotomies/inputs/dual-tetrachotomies.docx` · 25041 Б · document,input · `a54e7ef3f6edac125ad927428c12fa20367fbe24a7fd7a2ff359eee76b72ea7b` 
- `6: 2026-09-15-dual-tetrachotomies/inputs/four-scales.xlsx` · 52510 Б · table,input · `8bd0313d28aaee5d48beb55fc7e10de8d718db3ffd1493340b83d7e79bc35e51` 
- `7: 2026-09-15-dual-tetrachotomies/inputs/tables.md` · 6029 Б · table,document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `8: 2026-09-15-dual-tetrachotomies/inputs/tetrachotomies.md` · 180169 Б · document,input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `9: 2026-09-15-dual-tetrachotomies/results/docx_extraction.json` · 8956 Б · result_candidate · `25fc7f3f82c0684ce186228d9f37321cec10d35fd47a38a1b2c9e1981501e8ad` 
- `10: 2026-09-15-dual-tetrachotomies/results/matrix.json` · 3059 Б · result_candidate · `3daa01b260e9cfe25d71e901ce632046029056fbfeb3f287bbc2152c92a2d186` 
- `11: 2026-09-15-dual-tetrachotomies/results/orthogonal_group.json` · 1803 Б · result_candidate · `1279ec5fc6164208c63c76590d14dcb05a1c548d0b4fcfafc8f388754b4e3090` 
- `12: 2026-09-15-dual-tetrachotomies/results/summary.json` · 2296 Б · result_candidate · `fdf147ea105640568701b0aa0a64f6c7669a9aa675a1b73b64993a59979c796b` 
- `13: 2026-09-15-dual-tetrachotomies/results/tetrachotomies.csv` · 3665 Б · table,result_candidate · `eb613eb000c303d7192fe81c4efc28fd386839e6c52ddec5a43f1ba782184d67` 
- `14: 2026-09-15-dual-tetrachotomies/results/tetrachotomies.json` · 37857 Б · result_candidate · `e8f8a6bc2883cf4b220c573b845f7c8ea2b3d8df2c960a83a6d27baf81ba97a3` 
- `15: 2026-09-15-dual-tetrachotomies/results/xlsx_cells.json` · 1004709 Б · result_candidate · `4935a162a99f136705331a052271692aae3579834052163427b710e013e1edaf` 
- `16: 2026-09-15-dual-tetrachotomies/scripts/compute.py` · 6462 Б · code · `824d48944106547d2625b95ac06e998528204846ed63e311de09f8a68617bb4c` 
- `17: 2026-09-15-dual-tetrachotomies/scripts/package.py` · 1831 Б · code · `373a344a020bc88b8685d72c4cfdb0a6c738750f47b1428185559e24945b4338` 

## A0113

Темпераментная факторизация таблицы интертипных отношений · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-18_temperament_blocks_report.md` · 13402 Б · document · `e72580744d425f54be4f10e265f00fbee44ffba847455029b7426d608390ada0` D0287 · research_text

## A0114

Архив: 2026-09-18_temperament_blocks_research_bundle · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-18_temperament_blocks_research_bundle.zip` · 7719 Б · zip · `7afd87a27786f9d690e18b0a595ae806f633386277d32e47089261099d18842a`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-18_temperament_blocks_research_bundle.zip`

Записей: 8 · CRC: passed · 

- `0: 2026-09-18_temperament_blocks_report.md` · 13402 Б · document · `e72580744d425f54be4f10e265f00fbee44ffba847455029b7426d608390ada0` D0287
- `1: README.md` · 733 Б · README · `e091786b5879363f7b2861284d8cdd0d129c2f17ab008c25ac65fdb835552842` 
- `2: compute_temperament_factorization.py` · 664 Б · code · `72ca2949be26fa131e4c37304582c2f021a476561377ae7a2297d50b3649ff5a` 
- `3: intertype_table_temperament_order.csv` · 5340 Б · table,result_candidate · `bb6d55156945316264f48ef92bd7704e9f6eaf904abfc5782d8b80f9ced327f5` 
- `4: modelA_temperament_constraints.csv` · 857 Б · table,result_candidate · `e5f70d8995881e0d47e1b885a86853f9d005136ad7e7df498c97010d1db0bb2a` 
- `5: temperament_quotient_blocks.csv` · 380 Б · table,result_candidate · `ae4ad0ce9b79043fe8a6c714cb0aa9d263f6d6afa0feae9783ab1857a03ff30a` 
- `6: types_by_temperament.csv` · 371 Б · table,result_candidate · `3c1941ea1bef4b311c3bfb316b14d2662818ccd21fecf790126e6b9af1cc5736` 
- `7: verification.json` · 911 Б · result_candidate · `9aa9a4bcf8fbe6051ff8937a234a949d2f30e034cd426fdea2855d466450034a` 

## A0115

Архив: 2026-09-19_visual_group_theory_socionics_bundle · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-19_visual_group_theory_socionics_bundle.zip` · 19074 Б · zip · `e877c6f1d25c02686c9b4b0698e8ffc184c03ed1f5fe46afd959d0ee37b82ba2`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-19_visual_group_theory_socionics_bundle.zip`

Записей: 20 · CRC: passed · 

- `0: 2026-09-19_visual_group_theory_socionics_report.md` · 23147 Б · document · `5a927558a87bafabb04e007df94417921c51875f5bc31f6eabbc1bdf9e26c5ef` D0101
- `1: README.md` · 810 Б · README · `ae13c3ca4b137052b42fc1d435b045ea15bd8b119467b1fb7fa1adeda23bebc6` 
- `2: SHA256SUMS.csv` · 1819 Б · table,result_candidate · `c897ec396269a199e6265e56a3b239c0c2ea2cf7104f73c3c24fc4ea5b5eaaef` 
- `3: cayley_graph_ABCs.dot` · 1617 Б · graphic · `76f6ebbb2d780334b91c03f70ae459c785819e1aedd20099ba7f166720be3cb0` 
- `4: cayley_graph_edges.csv` · 1600 Б · table,result_candidate · `5f4278f60785bf8484c4f438c31acba235d132041b04b0b661ce3386c615882a` 
- `5: central_extension_cube.csv` · 592 Б · table,result_candidate · `bfa80a45a7df282e50e14f1338077df1a583e43d980d6f4adeea35c8f13262db` 
- `6: claims_status.csv` · 1354 Б · table,result_candidate · `5284f47d71a515c4ed9ed8dd9c7b16419acad6712b6395965c95956e3c7fd6f6` 
- `7: compute_visual_group_structure.py` · 1737 Б · code · `653a21232be1b0483c3a1519c30afa4bee82b311dcc9b2bda4405b8595b29855` 
- `8: conjugacy_classes_10.csv` · 624 Б · table,result_candidate · `2674a0bb5e0be26e6bc4e1d85de352203c3e3fde7b8cfd52932ba981a0c43410` 
- `9: elements.csv` · 1043 Б · table,result_candidate · `5ef8fd0f7f0defefa558395b311d59c72d7d7b0e3ef1734f5bc6b3fd873d8dc6` 
- `10: fano_plane_lines_and_intersections.csv` · 1787 Б · table,result_candidate · `15daed1bbea8dda8e4d227b8ae4590f43e62b42e0a040d265457dd24cf7b5b62` 
- `11: maximal_subgroups_7.csv` · 1884 Б · table,result_candidate · `2c7e0a0f18ebc33e13962721c0100bb4aaf44a43a873a73af87b2d59b805584e` 
- `12: order4_cycles.csv` · 530 Б · table,result_candidate · `3eca42c31743cdd519ba00762040bfa599f3c9d5ace34f492ac0143f0cb74cf7` 
- `13: pg32_lines_35.csv` · 5604 Б · table,result_candidate · `d18c6582932705f494cd88cf86637b588ba420fbb60ec9f48952faa3c06c5e33` 
- `14: pg32_planes_15.csv` · 5544 Б · table,result_candidate · `1555f558fa02554bf1163dc65ea671f7fdac0c5b0eb5b797e954ecce952e8b00` 
- `15: subgroup_lattice.dot` · 2332 Б · graphic · `3b9241ac753e30573dc7ff719d5d70444d0643e99e9823d4c75dc8e692315b8b` 
- `16: subgroup_lattice_cover_edges.csv` · 808 Б · table,result_candidate · `f9c35d6e3f551f0ec4ce16de5e384f31cbe037eb1e22bd6018d5a3a786187643` 
- `17: subgroups_35.csv` · 4612 Б · table,result_candidate · `38428ff9e370a9ce9821c6c58f983d15ead389b3119830f1f57c93d03a684400` 
- `18: traits_character_test.csv` · 1323 Б · table,result_candidate · `5bf14f2bd11cdf05e90970a062d98fe6d9b670d15761dba408c0309f00cd5981` 
- `19: verification.json` · 929 Б · result_candidate · `47f0b3e013ef5612e7c84dfedb45cbd41c916955475847c90cb385af86580ef2` 

## A0116

Визуальная теория групп для структуры соционики · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-19_visual_group_theory_socionics_report.md` · 23147 Б · document · `5a927558a87bafabb04e007df94417921c51875f5bc31f6eabbc1bdf9e26c5ef` D0101 · research_text

## A0117

Архив: 2026-09-24-d8xc2-actions · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip` · 2910691 Б · zip · `3bbae697923d26e09aa91e17f1aacd7d8f408d2d9ad0541d973f2908a370e3fc`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip`

Записей: 12 · CRC: passed · 

- `0: 2026-09-24-d8xc2-actions-plan.md` · 15843 Б · document · `0e4d76433996cd88e00001480e2d782008ce284d6e311644e5bf7f00e6b24f3e` D0015
- `1: README.md` · 506 Б · README · `fc8f5a985cb83055815b4d68ab672b5e9ce39c9e9ecd1c55cca3ed6bf9002204` 
- `2: sources-manifest.json` · 1235 Б · manifest · `2c130583d754b042dca32e79f150446d665870836cb217b6a2f1f9cd5dd3ddd0` 
- `3: sources/01-generations-list.md` · 509 Б · document,input · `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5` D0238
- `4: sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md` · 2522 Б · document,input · `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979` D0066
- `5: sources/03-markdown-.md` · 6029 Б · document,input · `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74` D0159
- `6: sources/04-4-svezhak.md` · 180169 Б · document,input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `7: sources/05-oktohotomii.md` · 484914 Б · document,input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `8: sources/06-md` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `9: sources/07-md` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `10: sources/08-formuly-dihotomij-arp.md` · 1742947 Б · document,input · `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f` D0006
- `11: sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document,input · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117

## A0118

Архив: 2026-09-24-subgroup-actions · research_package · found_readable

- M0004 · candidate_not_verified
- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip` · 134958 Б · zip · `e87a3e923da954232c5c6d637a5f792edcb1298234bba41c282eab733b5eb877`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip`

Записей: 22 · CRC: passed · 

- `0: 2026-09-24-subgroup-actions.md` · 28713 Б · document · `cd453a8e7c8114374ff7f0856757eba0b8de5a2e85b6ae15145db7ef0e2b1613` D0247
- `1: 2026-09-24-subgroup-actions.pdf` · 80698 Б · document · `b28201895eeb20d7794140aa658f6545c743aa5441ed8152f34c300a8037c716` 
- `2: CHECKSUMS.json` · 2021 Б · manifest · `e4fb5bec37d661853c8ded47a4cc3f85fc31b2a611f2a6606ced1dcd2411152d` 
- `3: README.md` · 4756 Б · README · `148d5cc2637cdd7794c1804c8f3c08c1b290cfbdc2c5fc785f7d655108bec2a8` 
- `4: data/catalog.json` · 1112 Б · result_candidate · `c2c0734f8f881ce0b94e6d493cb56d8c100a6e01182a7f7561fdc6d49419f270` D0236
- `5: data/classification.md` · 4871 Б · document · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130
- `6: data/tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `7: data/tetrachotomies-source-text.md` · 137983 Б · document · `ff443aea50617f80f703cf96abd525d40ef905356d9fade44a19b063554e3da5` D0317
- `8: results/dichotomies.json` · 1430 Б · result_candidate · `aaaab5a01e3c3dad739e12883d1bae8478a4a2414c79de06a4bfa2891ea91186` D0205
- `9: results/inclusions.json` · 4227 Б · result_candidate · `f54681e3be0fe3e1c2e3ecf2b970edec9c8890d2c24453f12413a8e3fdcaf698` D0309
- `10: results/manifest.json` · 386 Б · manifest,result_candidate · `e53b8ae595268e875489feaa765c60922f01775c28301f7a03f52d4f81caa730` D0286
- `11: results/multiplication.json` · 3278 Б · result_candidate · `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef` D0135
- `12: results/permutations.json` · 3255 Б · result_candidate · `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18` D0110
- `13: results/run.log` · 4788 Б · result_candidate · `0455e8fc34ac8dcddba8b16da303d3e5e5b2f97a73617cbfcd6e80f5fc29c99f` D0004
- `14: results/subgroups.csv` · 6599 Б · table,result_candidate · `4792e52bfe2b443a0ca37891c4a0be3bddc8f5ea13f46b6c64320c46d9790b4d` D0079
- `15: results/subgroups.json` · 99926 Б · result_candidate · `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4` D0163
- `16: results/summary.json` · 4382 Б · result_candidate · `02f5ef8ccd88482cd22d861212d849c0d357b20fdda717498af9b0bbc76b9930` D0003
- `17: results/tetrachotomies.csv` · 1989 Б · table,result_candidate · `cf557e9c5351b98e12496333fa091453318dd0e0f28cf1094889d207fbf14efb` D0253
- `18: results/tetrachotomies.json` · 99884 Б · result_candidate · `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e` D0212
- `19: results/type_to_relation.json` · 1093 Б · result_candidate · `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701` D0037
- `20: src/analyze.py` · 12798 Б · code · `13ad500127825d48b0a86221b79d253a8be06e653ac808dbebd35fa357af55d3` 
- `21: src/report.py` · 23698 Б · code · `40271597b6b2377836402b20d17ec562a334d3d8e155c769ebe872efae5ffc68` 

## A0119

Классификация тетрахотомий и связь инвариантов с подгруппами · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.md` · 16245 Б · document · `abf30f7596fe258781259c69c8c37474873456cf94bb64e929f49e04850fc0e9` D0208 · research_text

## A0120

Архив: 2026-09-28-classification-status · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip` · 70725 Б · zip · `4757d45647bc9c5ea3ccf9a61735d1000937c297919395b473099e88ce1646de`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip`

Записей: 34 · CRC: passed · 

- `0: 2026-09-28-classification-status/2026-09-28-classification-status.md` · 16245 Б · document · `abf30f7596fe258781259c69c8c37474873456cf94bb64e929f49e04850fc0e9` D0208
- `1: 2026-09-28-classification-status/CHECKSUMS.sha256` · 3097 Б · manifest · `6f44f5ddf39f8267d75b17cf92f9bf28edc27c8f09afcee62e1a573d33a62c8c` 
- `2: 2026-09-28-classification-status/baseline-results/dichotomies.json` · 1430 Б · result_candidate · `aaaab5a01e3c3dad739e12883d1bae8478a4a2414c79de06a4bfa2891ea91186` D0205
- `3: 2026-09-28-classification-status/baseline-results/inclusions.json` · 4227 Б · result_candidate · `f54681e3be0fe3e1c2e3ecf2b970edec9c8890d2c24453f12413a8e3fdcaf698` D0309
- `4: 2026-09-28-classification-status/baseline-results/manifest.json` · 386 Б · manifest,result_candidate · `e53b8ae595268e875489feaa765c60922f01775c28301f7a03f52d4f81caa730` D0286
- `5: 2026-09-28-classification-status/baseline-results/multiplication.json` · 3278 Б · result_candidate · `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef` D0135
- `6: 2026-09-28-classification-status/baseline-results/permutations.json` · 3255 Б · result_candidate · `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18` D0110
- `7: 2026-09-28-classification-status/baseline-results/run.log` · 4788 Б · result_candidate · `0455e8fc34ac8dcddba8b16da303d3e5e5b2f97a73617cbfcd6e80f5fc29c99f` D0004
- `8: 2026-09-28-classification-status/baseline-results/subgroups.csv` · 6599 Б · table,result_candidate · `4792e52bfe2b443a0ca37891c4a0be3bddc8f5ea13f46b6c64320c46d9790b4d` D0079
- `9: 2026-09-28-classification-status/baseline-results/subgroups.json` · 99926 Б · result_candidate · `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4` D0163
- `10: 2026-09-28-classification-status/baseline-results/summary.json` · 4382 Б · result_candidate · `02f5ef8ccd88482cd22d861212d849c0d357b20fdda717498af9b0bbc76b9930` D0003
- `11: 2026-09-28-classification-status/baseline-results/tetrachotomies.csv` · 1989 Б · table,result_candidate · `cf557e9c5351b98e12496333fa091453318dd0e0f28cf1094889d207fbf14efb` D0253
- `12: 2026-09-28-classification-status/baseline-results/tetrachotomies.json` · 99884 Б · result_candidate · `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e` D0212
- `13: 2026-09-28-classification-status/baseline-results/type_to_relation.json` · 1093 Б · result_candidate · `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701` D0037
- `14: 2026-09-28-classification-status/classification-table.md` · 2644 Б · table,document · `5a4031fd657080a769217fdb9e0868b8817925b5eefdab1a8cff74db641dd091` 
- `15: 2026-09-28-classification-status/data/catalog.json` · 1112 Б · result_candidate · `c2c0734f8f881ce0b94e6d493cb56d8c100a6e01182a7f7561fdc6d49419f270` D0236
- `16: 2026-09-28-classification-status/data/classification.md` · 4871 Б · document · `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2` D0130
- `17: 2026-09-28-classification-status/data/tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `18: 2026-09-28-classification-status/data/tetrachotomies-source-text.md` · 137983 Б · document · `ff443aea50617f80f703cf96abd525d40ef905356d9fade44a19b063554e3da5` D0317
- `19: 2026-09-28-classification-status/results/all_140_tetrads.csv` · 40731 Б · table,result_candidate · `cd53707962ded183277f8632ed769294fed41097e8e78ea4443ab4f466971087` D0248
- `20: 2026-09-28-classification-status/results/all_orbit_profiles.json` · 98951 Б · result_candidate · `7d89c9ccb3967963bfb8a3885ccaee4a33e7d24818962a4fba2e4a182d7a3421` D0146
- `21: 2026-09-28-classification-status/results/checks.json` · 475 Б · result_candidate · `ab931af39bdc0cead8bc6a3207186c63ebb4d2972bccf69cdc7bd3d3a3cd5934` D0207
- `22: 2026-09-28-classification-status/results/diagonal_D8.json` · 3961 Б · result_candidate · `1610e6c5b94f18bbda96eb971c1801f9729bb98e4ebc9da1b913d4e7e5c120e0` D0022
- `23: 2026-09-28-classification-status/results/formula_groups.json` · 431 Б · result_candidate · `0c72e06a9a3e2c4747e2c530de3ee42677e855efaeda60d211e146fb0b1ec702` D0010
- `24: 2026-09-28-classification-status/results/input_sha256.json` · 1662 Б · result_candidate · `6261fe25b81eb70bfe5b2dc21d670b332fb02fe830314b510d56fc052b594760` D0112
- `25: 2026-09-28-classification-status/results/nality_fiber_product.json` · 3137 Б · result_candidate · `ecebc02f8f55203b9475ad358bcf3e2646dfbd325f2e071188963d83e55468cb` D0292
- `26: 2026-09-28-classification-status/results/point_stabilizer_rule.json` · 223 Б · result_candidate · `ee706554efa304a32854d58d4143e7120de270af4f630227696c327ceaddec8f` D0298
- `27: 2026-09-28-classification-status/results/run.log` · 508 Б · result_candidate · `a97a95a31f8d71e65461bf56e4429a75a879b3af7e4c957b0963ff4548865e2f` D0203
- `28: 2026-09-28-classification-status/results/subgroup_incidence.json` · 17677 Б · result_candidate · `0ecb2168feb83cf813b8dae45663acb455b2ce32fb5d3fb5242febc9921a2721` D0017
- `29: 2026-09-28-classification-status/src/analyze_kernels.py` · 7167 Б · code · `d09d1df4ebf78013a245790de47cfdd5b2bc6e41cbdd29923ee645e44912e7c1` D0257
- `30: 2026-09-28-classification-status/src/recompute_baseline.py` · 12807 Б · code · `923b1436a70e0127f050573a19b7e4ff8bec92abd3e90e8ab4d3978ebe163f88` D0168
- `31: 2026-09-28-classification-status/src/report.py` · 29869 Б · code · `3deff7338e8de523f21bb7500ab0d508e9cbca6a33fd35f553f588c1a03518a0` D0064
- `32: 2026-09-28-classification-status/status-checks.json` · 699 Б · result_candidate · `3db65aa9fbce6bff44ece1edd60e841d050f06798453dcf9a48250b9844333a3` 
- `33: 2026-09-28-classification-status/status.py` · 2037 Б · code · `3811f1c9b232e951d633643ffb6522ec93e9bc598dc64704c69118cceca882da` 

## A0121

Системы импримитивности группы отношений на 16 типах · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-07-block-systems-degree16.md` · 15927 Б · document · `cab5a6b405db3f95b15a28ca1ea08249af0bb2328234824814200c20ad28e063` D0245 · research_text

## A0122

Математическая соционика: начальный обзор публикаций · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-23_mathematical-socionics-review.md` · 23302 Б · document · `6fbf4f2b9ae947b36fb87c005a7124852360f8929ab15e85d500e692194a6ad8`  · research_text

## A0123

Архив: 2026-10-23_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-23_mathematical-socionics-verification.zip` · 6998 Б · zip,result_candidate · `734d733e874f6b53c668a881792bf10c9b492a9c0e6715b75e64c95598b5ebea`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-23_mathematical-socionics-verification.zip`

Записей: 4 · CRC: passed · 

- `0: verify.py` · 9816 Б · code · `03bc992a097e2bbbeefd5dc173cf841971131d9e7a3ddd0b1dad8c3502b584d6` 
- `1: source_matrix.json` · 4584 Б · result_candidate · `0fd70d123cb6657ee53a783a99f426649b171a8202a0f0c50109654fa2346612` 
- `2: verification-results.json` · 15315 Б · result_candidate · `08102b1310885c2c855aafe74715e8d8b62830a5518d1440057a26db6f986e55` 
- `3: README.md` · 2562 Б · README · `8229ccbc16d275d96ae14f3e5f7270ab50c683f31dc58b0ae57d91dcc76a3a4b` 

## A0124

Математическая соционика: обзор публикаций и проверок · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-30_mathematical-socionics-review.md` · 24452 Б · document · `c581cb8bf41eb3559d749a2309e741682a2cff79217e66e2259fcdac84551e62`  · research_text

## A0125

Архив: 2026-10-30_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-30_mathematical-socionics-verification.zip` · 20543 Б · zip,result_candidate · `27ccbb2a59e4c37400a201d5ecaa9cf2ef5fc1c8846453326cd6feadc7d9d051`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-30_mathematical-socionics-verification.zip`

Записей: 11 · CRC: passed · 

- `0: verify.py` · 11756 Б · code · `8b9504e9dca0a61b16dc8b6af13141cb8241dc7850cc27108b428629c83250f6` 
- `1: README.md` · 4962 Б · README · `37333ef716b54856bb354e7486d350ac739b47494da5410a362401b1dc1aa055` 
- `2: search-log.md` · 3883 Б · document · `e1dd8f7c21dd1aef4d4270089cbdc2eb78bc0f262cf4176208bc3acc20525207` 
- `3: verification-results.json` · 2403 Б · result_candidate · `48d4073247527cad17a937d9887503951dc38565c69bc8503198d60fd2bfd957` 
- `4: affine_catalogue_source.json` · 53695 Б · result_candidate · `2859bd96d9364004a88b5104ffc1f8f6597bad18ba57fc37f9b045eb750aa568` 
- `5: affine_heptads_30.json` · 1977 Б · result_candidate · `4295c589c2f7e8f67160f4924da416a67b460bec267cae2e2fccc111f6205577` 
- `6: matrix_bases_96.json` · 4798 Б · result_candidate · `3d4d071ff286bc488a4dba9ad95ec266435ab647dc74f0395a65a47e8d039410` 
- `7: tetrachotomies_217.json` · 101618 Б · result_candidate · `50bd3326a6c37cd3bc2fdbec496a515c66f99312a92955fe77fa44896c1c275c` 
- `8: tetrachotomies_217.csv` · 9707 Б · table,result_candidate · `6ab52701c7f6d276197ccc1d074fa9774a70d23789bc227c610ad1e91c8ff37e` 
- `9: previous_matrix.json` · 4583 Б · result_candidate · `7e11fcac2a4db45d4512bf5004534697333a8c174fdd6410fdcf8d08c307d291` 
- `10: matrix_recheck_source.json` · 4267 Б · result_candidate · `35f71d62dfcd5a8fb89b42c186ca96c9ba659cd5c445cdc86eb675e597b31687` 

## A0126

ИИ для маркетингового и образовательного контента · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_ai-content-learning.md` · 5384 Б · document · `98aa01c12c5c5084141b62646b76d52281714b9042d01d3afc591e483c1b7cca`  · research_text

## A0127

Нейросети, MBTI и соционика · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_ai-mbti-socionics.md` · 4046 Б · document · `5a0148387c224b433d11c5d1bde05748d4ab49d239fc9b35d170427cf2a50142`  · research_text

## A0128

Нейросети в психологических исследованиях · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_ai-psychology.md` · 3893 Б · document · `3bb68b18c56ef53d674de1824e82ba7ff7e0a2d99c8e46dc90e1cddcacfee5d2`  · research_text

## A0129

Фрактальная психология и нелинейная динамика · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_fractal-psychology-dynamics.md` · 5005 Б · document · `b7937d0700b144e27033aaaf55feaea860237491f88c6059aa610f276572fea3`  · research_text

## A0130

Юнгианские и постъюнгианские теории архетипов · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_jungian-archetypes.md` · 4408 Б · document · `4d796f6ef85dd2e3a2837cce6b6a2e6eb47fc17bfadf0256ce669db01a39b1d9`  · research_text

## A0131

Математическая соционика: обзор публикаций и проверок · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_mathematical-socionics-review.md` · 34928 Б · document · `13cbcd5d13618dad246d7f41131030a1a3fce1544020932fc2de51810a7b0e67`  · research_text

## A0132

Архив: 2026-11-06_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_mathematical-socionics-verification.zip` · 14841 Б · zip,result_candidate · `2199d97b41da3c9c95d29d62d630150bd189075d61ea0e88e7e429f264669cf5`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_mathematical-socionics-verification.zip`

Записей: 8 · CRC: passed · 

- `0: verify.py` · 15643 Б · code · `087b15ec06bc4c48438ec4321c543d2d2e49d19c468375dfdbfbe25dd77243cc` 
- `1: README.md` · 2839 Б · README · `42cb29a3f7eeb534589861d136e875a55980c2bbb530a098c1f293a0a3485df3` 
- `2: search-log.md` · 4576 Б · document · `754df3c50cfa0d798be9c43f8094b39cb5cb3e287fd16dd9a55ddba29460aace` 
- `3: reinin-1996.json` · 1878 Б · result_candidate · `364241e6b42cdb33785ab1507dd1bb78fc2d2d439c647ce8fb735370beab2a17` 
- `4: gut-2000.json` · 5018 Б · result_candidate · `7b1a4b2a2e7fe43a22537443c86631d71c6a0b2bcc27eb723b948c0d9158c143` 
- `5: minaev-2016-table3.json` · 7693 Б · result_candidate · `3900167f6d4fb93fa099bd496de89161c96859ddb044544edcc3f6e7e9596ec9` 
- `6: function-affine-source.json` · 44947 Б · result_candidate · `217724700fa36509b5f738094abe8ef756c66d35aac818a3e17a917252d2f2e3` 
- `7: verification-results.json` · 15470 Б · result_candidate · `e7907349da6f65e90d6e2fb9ae6a20d0b2f09c27c882d78320a386b604e19cbb` 

## A0133

Группы перестановок и инварианты · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_permutation-groups-invariants.md` · 4008 Б · document · `a4afa9779503c23c59028784652dccbc8b6313f760889e1b834336b9108239e8`  · research_text

## A0134

Философия науки, эпистемология и формальная философия · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_philosophy-science-epistemology.md` · 4235 Б · document · `37cb4e496008eac17c58cf84d1971e60b4c8218d092f90f7910714c5f22496e2`  · research_text

## A0135

Формальная семантика, семиотика и соционика · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_semantics-semiotics-socionics.md` · 5420 Б · document · `4da21ff46c33408cad78a72c1908a2c5cf426b21cc4604f5627017c2681a448c`  · research_text

## A0136

ИИ для контента и обучения — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_ai-content-learning.md` · 21589 Б · document · `4c2b1a01a60635820277173a7f6e3e4218bcde4f0f7e31b740c537158ff299c7`  · research_text

## A0137

Нейросети, MBTI и соционика — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_ai-mbti-socionics.md` · 14123 Б · document · `065fedd567a189ada1407efc2e2a9b92a4e5b6f21a1bcbdc65a35b94b4bf0a10`  · research_text

## A0138

Нейросети в психологии — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_ai-psychology.md` · 15750 Б · document · `08015efbcd048c8614361f036e6be7ccd72ce3df77f5ff158f3af5e5e3931218`  · research_text

## A0139

Фрактальная психология и динамика — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_fractal-psychology-dynamics.md` · 15928 Б · document · `8d9fecad84c8c4de604ba4865713ed666d1ad3432a59f0d7a41e7d33da0ccb16`  · research_text

## A0140

Юнгианские теории архетипов — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_jungian-archetypes.md` · 17140 Б · document · `aeeb3c533b7b82a3b3288b1e5d38c079bbe4ececc48d9aaf92647b475f363607`  · research_text

## A0141

Математическая соционика: центральные сечения и исправление подсчёта систем · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_mathematical-socionics-review.md` · 24728 Б · document · `2c1a34b5f103a0c7db56ab21724469071d42867f61dc66f1ba88b025cdaa6ee1`  · research_text

## A0142

Архив: 2026-11-20_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_mathematical-socionics-verification.zip` · 9995 Б · zip,result_candidate · `0a202027624f36c81f9f8ede31045d35ac8a93ce6a52a8de821d9b3d4b7cf12b`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_mathematical-socionics-verification.zip`

Записей: 7 · CRC: passed · 

- `0: README.md` · 3161 Б · README · `b76b7868ef04d26d380b188bfdbe603de0efeddc490fcf655485d45adb3f49e5` 
- `1: verify.py` · 7646 Б · code · `871e0b1492602538b8fb7413f263d52a076c7d5047a125279a38afefd467b6ad` 
- `2: central-sections-source.json` · 10275 Б · result_candidate · `ecb4f2806eab14061f33d852ace16f432bc058bd183d5af5c1f9bae1cf4af4c6` 
- `3: osipov-2010-arithmetic.json` · 867 Б · result_candidate · `64e5859cc984cffb2f25d4a666fa85e2feebe0a61eee933e2046ace89297d9f2` 
- `4: verified-groups-30.json` · 7095 Б · result_candidate · `b3d562efad543e0aa889556ea5aa8f406e0b5b982150e9bcc49e27e5c86cffcc` 
- `5: verification-results.json` · 2362 Б · result_candidate · `6377a36555f0a5302efa0083d0253fe21bbe253fedea5f031425d1b82f60b279` 
- `6: search-log.md` · 4932 Б · document · `84ff60cda7302c11e64e4f0b56294c1547ba315d327f0c0895a5afa0ba6b6e28` 

## A0143

Конечные транзитивные группы перестановок и инварианты — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_permutation-groups-invariants.md` · 17604 Б · document · `f29fc99464175236838d40443a8a014f098cb970be07c430d52904ab17c3d722`  · research_text

## A0144

Философия науки и эпистемология — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_philosophy-science-epistemology.md` · 17819 Б · document · `ef11a51e50ebc023eacc32853f92a19a5034563f38b63db0681054266daa5568`  · research_text

## A0145

Семантика, семиотика и соционика — 20 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_semantics-semiotics-socionics.md` · 15095 Б · document · `806fe7f519ff781d9b8c32cdb12d2c26546e5d91d00e1e6ca51358f81c39cc6b`  · research_text

## A0146

Фрактальная психология и динамика — 27 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_fractal-psychology-dynamics.md` · 22456 Б · document · `381d9961e7b8218517b91b76c215d85a47bef18991455c4c3c12e4363391cb62`  · research_text

## A0147

Юнгианские теории архетипов — 27 ноября 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_jungian-archetypes.md` · 23794 Б · document · `1d70707ad422798c8ac299e9795f937a8588043ba83804d906cd797c4c2d123f`  · research_text

## A0148

Математическая соционика: координаты, порядок типов и каноническая форма операторов · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_mathematical-socionics-review.md` · 25514 Б · document · `2ce423a1f1ff665de61d5d0dde49c92f372a6aa8d99a1c036640d1a192890224`  · research_text

## A0149

Архив: 2026-11-27_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_mathematical-socionics-verification.zip` · 8812 Б · zip,result_candidate · `3709439046c3a158995fe74d96b4a2293a7d5d9b0a5200aca96823600bc3e9a1`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_mathematical-socionics-verification.zip`

Записей: 5 · CRC: passed · 

- `0: README.md` · 1527 Б · README · `ed57a126804e16bed1c5f30099dc7b88c7a8e73f422cea2aae6669971dddde4e` 
- `1: search-log.md` · 6114 Б · document · `1d06ca676e5645c5fe24dd08682191ffcba3ff12cab23ef78181fb8b54e1d360` 
- `2: source_inputs.json` · 5524 Б · result_candidate · `28efae61669083d4d737ef2e6daa0bd878dafc1667214b06676c8b499f82de95` 
- `3: verification-results.json` · 2545 Б · result_candidate · `3b0da9463f364a8b5225a6bba7813ffd5a08a2a8d9857a34b6b874e172738a41` 
- `4: verify.py` · 7839 Б · code · `c8609356b525277e05144205b25636d25020c849d5b7b1263f351775dd3bbba3` 

## A0150

ИИ для контента и обучения — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_ai-content-learning.md` · 23276 Б · document · `fe090cc654e804ffb01e2bf39bdb6ca1b49f5560e7b675ccc5b5c5e24fb1ef2f`  · research_text

## A0151

Нейросети, MBTI и соционика — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_ai-mbti-socionics.md` · 15370 Б · document · `0ff3d137095c4d28f1f539847dd441339b7ed8ead8201b8b82defafd2162b15e`  · research_text

## A0152

Нейросети в психологии — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_ai-psychology.md` · 13041 Б · document · `198ba956b7995ae32e67cd39787caae11927ec4da67777ff48c644145c91f5c7`  · research_text

## A0153

Фрактальная психология и динамика — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_fractal-psychology-dynamics.md` · 7481 Б · document · `eef4042dd8d7ead7c9c8cb53c2c3365af377829cbb201e2f84d9a9f80cc9d139`  · research_text

## A0154

Юнгианские теории архетипов — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_jungian-archetypes.md` · 8424 Б · document · `45b7b6aa07d423c4759341aaafa7c3fe968c223b6ad356e2e829ec92d81d94b2`  · research_text

## A0155

Математическая соционика: кристаллографическая реализация и стабилизаторы подмножеств · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_mathematical-socionics-review.md` · 22801 Б · document · `5501d5fde76366096249629504bb2ad98cc8e0f28e87e66abf8626be8abccbd5`  · research_text

## A0156

Архив: 2026-12-04_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_mathematical-socionics-verification.zip` · 9388 Б · zip,result_candidate · `3dd86e0a1e13f840ecfac14230b7660a6a6c03d770cb38a356b2e08bb60d2e12`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_mathematical-socionics-verification.zip`

Записей: 5 · CRC: passed · 

- `0: README.md` · 2199 Б · README · `c0306228611f7411e257838f434c062ea65421151d5ef608076b5e3e0cc31689` 
- `1: search-log.md` · 9016 Б · document · `109b8f9e4a571f8aa5c8b79e5378936e8340299c82638da7f5ca0495f8876ca8` 
- `2: source-inputs.json` · 3697 Б · result_candidate · `5ee88898874227dfd5d59d9267d1bbd7d772a4cf05dde71131fef5b11dfe934a` 
- `3: verification-results.json` · 2175 Б · result_candidate · `9905e3c3593bc101d13fbed23aa48efbfe30ebb0e7e9c1cfff5ec049baeb6476` 
- `4: verify.py` · 6721 Б · code · `ac88789a5bf9cffe0de50899823b41bf1b5068963f4b0c6eb8411db26e6d720f` 

## A0157

Конечные транзитивные группы перестановок и инварианты — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_permutation-groups-invariants.md` · 20794 Б · document · `ebc6ebac02dd2ddc9f63bfb68881a07963132768cf62985d44aecd0b21f657df`  · research_text

## A0158

Философия науки и эпистемология — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_philosophy-science-epistemology.md` · 30639 Б · document · `e6334bda078421056a68fe5b4bf5cb6acef4009dde51d746f760d1164f2f70e9`  · research_text

## A0159

Семантика, семиотика и соционика — 4 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_semantics-semiotics-socionics.md` · 22357 Б · document · `617bed10e4bfc3410c802301e7ec45e1f2dc8ccf6054e4c863ef247b972f67c7`  · research_text

## A0160

ИИ для контента и обучения — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_ai-content-learning.md` · 12541 Б · document · `8647329782e5a4c8d571b5397782d08b3577a6e5c479068e554b3917be2e1ff6`  · research_text

## A0161

Нейросети, MBTI и соционика — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_ai-mbti-socionics.md` · 6833 Б · document · `74f78bfeb66537b190a367ec28a275e365bdf4912a907b43ac30a1e62e273ffb`  · research_text

## A0162

Нейросети в психологии — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_ai-psychology.md` · 7390 Б · document · `d665c513dc74f115420b758dae0f2442f8f2bb719019f8f116c998f0784f510b`  · research_text

## A0163

Фрактальная психология и динамика — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_fractal-psychology-dynamics.md` · 4807 Б · document · `e67532bbba74eed5635a32b96f9e4758dc4dfc11d7b593050949cf9335d114e1`  · research_text

## A0164

Юнгианские теории архетипов — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_jungian-archetypes.md` · 5553 Б · document · `555c85570ec003a12b0460dd2b1d95845e190ef2e442afbed2e1fd9405bac56a`  · research_text

## A0165

Математическая соционика: модель V, маркированные действия и блочные системы · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_mathematical-socionics-review.md` · 22360 Б · document · `8a75774e5a4b948119595cc5631b909f203bd23132215c84209ae71046fc8a86`  · research_text

## A0166

Архив: 2026-12-11_mathematical-socionics-verification · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_mathematical-socionics-verification.zip` · 9354 Б · zip,result_candidate · `6dc3a1b289ff3b2b61393914a2391d9e34b5521f447fe996b11ffa454db50a41`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_mathematical-socionics-verification.zip`

Записей: 5 · CRC: passed · 

- `0: README.md` · 2729 Б · README · `48f6b45103b95fdad8d2bd2a382c726a409e56c5e878d1b79b1c432c5e4c2f6b` 
- `1: search-log.md` · 6651 Б · document · `edc152f6a0a4f5f6920773a6637aa31270459e85869ff630103183b64bf243e0` 
- `2: source-inputs.json` · 1711 Б · result_candidate · `7fd43c0928e3cbd9d9c780d6b5311bda7efd5e4e3830ddc49683e056433e1acf` 
- `3: verification-results.json` · 19866 Б · result_candidate · `24ffada33b534b68eeed76323659d2bc4257332d2a5821200616eb8b75d1e570` 
- `4: verify.py` · 7972 Б · code · `6d3bd211ad4feb35d06b54759e04bc1e19e0c1cacde19b69b90ae18968747646` 

## A0167

Конечные транзитивные группы перестановок и инварианты — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_permutation-groups-invariants.md` · 6260 Б · document · `2348dfa534a482538fc8db5a7184c58b1c1e52e59cd5b7f5f23b69cfbb2d6938`  · research_text

## A0168

Философия науки и эпистемология — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_philosophy-science-epistemology.md` · 8617 Б · document · `3389a5d504612dd2e21132938d1dc917ba196d9de10cdc18bdccfe315808a820`  · research_text

## A0169

Семантика, семиотика и соционика — 11 декабря 2026 · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_semantics-semiotics-socionics.md` · 5680 Б · document · `fd8eb286946f739bad31f5509adb3c6c0835e614d88a22aca8c82755670f3c98`  · research_text

## A0170

4 свежак · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/4-svezhak.md` · 180169 Б · document · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056 · research_text

## A0171

Архив: arp-orders-calculations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/arp-orders-calculations.zip` · 7854 Б · zip · `7b15633848203622f8b79793f1c206b00a5bd10715d484ce35d1cf578b3477c6`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/arp-orders-calculations.zip`

Записей: 5 · CRC: passed · 

- `0: arp-orders/calculate_orders.py` · 5161 Б · code · `6e96117f6704405902ed3e49200a6d4a5193220a4dab8a277add6fe6db2df7d3` 
- `1: arp-orders/input_trait_table.csv` · 1000 Б · table,result_candidate · `872a9efde28ddc601bd164d9d2b76d32687809d282721dfd02b5ff855378d0dd` 
- `2: arp-orders/orders.csv` · 1237 Б · table,result_candidate · `9a2a4680c0d6f432fda985038df14969cf503ce433bbdfcdd9ff5fa5bf5d51f0` 
- `3: arp-orders/orders.json` · 8539 Б · result_candidate · `a372bdf541eae2393d7122a6e8dd7299dc98989dbf508452d04a3cd94b0fe51c` 
- `4: arp-orders/arp-orders-jung-basis.md` · 8653 Б · document · `4a607eeae211ad7ba26cdd8c2534a2ff25d56bbda31d9ba20601366837e362be` D0083

## A0172

Порядки АРП относительно базиса Юнга · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/arp-orders-jung-basis.md` · 8653 Б · document · `4a607eeae211ad7ba26cdd8c2534a2ff25d56bbda31d9ba20601366837e362be` D0083 · research_text

## A0173

Логическое построение формул АРП · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/clean_logicheskoe-postroenie-formul-arp.md` · 4568 Б · document · `9d2f34322ac63401a974c8ad1f0a6d4f251c1770b727f1e74be683f9b60c16ba`  · research_text

## A0174

Общая единообразная формализация соционики · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/clean_Обзор_связи_АРП_и_мА.md` · 20045 Б · document · `b29adb32f6c4354af9da5fdda1d575cec3cfb66d15d8b5410daec7b296b1103a`  · research_text

## A0175

Общая единообразная формализация соционики · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/clean_Полная_Формализация_соционики.md` · 15471 Б · document · `963515b5e270c124aa91f81a9661f2cb20c7cca875c25a0311908fe4026cffcc`  · research_text

## A0176

Множество операторов ИТО как группа подстановок · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/clean_Системы_Импримитивности_в_Соционике.md` · 19704 Б · document · `d7ff7c66e4d2dd6bb0f170d221113bcaec3c15b24c61f8124855d97fac1d87d4`  · research_text

## A0177

Архив: cullinane_diamond_socionics_computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_computations.zip` · 40393 Б · zip · `2db6c078f73e9471c24ad0577577b0b5a88cd1587a4b3e2e0fb0a115e12876f2`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_computations.zip`

Записей: 25 · CRC: passed · 

- `0: cullinane_socionics_computations/` · 0 Б · directory · `—` 
- `1: cullinane_socionics_computations/01_pg32_socionics.py` · 2395 Б · code · `e8aeba3e5953380502a0b869687bca70a4695c4bcd4c77a476de0f574369c7ec` 
- `2: cullinane_socionics_computations/outputs/` · 0 Б · directory · `—` 
- `3: cullinane_socionics_computations/outputs/verification.txt` · 9926 Б · document,result_candidate · `76809d5af6fc2dbb77ca3817e7a9e5c4a0ef66a8e6c1d942612778920256e196` 
- `4: cullinane_socionics_computations/outputs/pg32_spreads_56.csv` · 4463 Б · table,result_candidate · `6e7650738700c13c1595fa23ca4bea99566b0acfbe8a75e02b85de6af048d724` 
- `5: cullinane_socionics_computations/outputs/subgroup_tetrachotomies_15.csv` · 1373 Б · table,result_candidate · `3599c03b8604116592ea4af97048e05e09de9290c9bd4c225b9414d85df6797a` 
- `6: cullinane_socionics_computations/outputs/pg32_summary.json` · 302 Б · result_candidate · `2a005635159bd8784fc120b97c060cff8fb8a958732e251841f490ab0d72c09f` 
- `7: cullinane_socionics_computations/outputs/pg32_lines_35_tetrachotomies.csv` · 3712 Б · table,result_candidate · `33f84de935e3eb1e6d94ba7a622f83a7503d376e1a000eff3ab85d6b735adef8` 
- `8: cullinane_socionics_computations/outputs/8t9_summary.json` · 537 Б · result_candidate · `ac82d9c262e85e72a74c126e0777c252f2e78348305ba8faa740ee5000c196c5` 
- `9: cullinane_socionics_computations/outputs/8t9_classical_function_dichotomies.csv` · 387 Б · table,result_candidate · `6e8dae85a19954d2acb0a428c21474500a63aebc15703432556d20cfb3d26936` 
- `10: cullinane_socionics_computations/outputs/negative_symplectic_test.json` · 273 Б · result_candidate · `f0e373b4ae2d0ab2feac44f89663e7a18664c318ad6251950008bc23929d2e2f` 
- `11: cullinane_socionics_computations/outputs/affine_transvection_summary.json` · 1833 Б · result_candidate · `14d885fbfc102c1450d6b1612977d179b79211460025511015942782c711dde6` 
- `12: cullinane_socionics_computations/outputs/8t9_function_partitions_35.csv` · 1001 Б · table,result_candidate · `38fa5a4ed07f6bdcb37538ede94f72665908d3646ce4d41af7dc714c4648b9b8` 
- `13: cullinane_socionics_computations/outputs/pg32_points_15.csv` · 622 Б · table,result_candidate · `d36218008105066cd52874bbd1bf75f0e94fa76dd9dce2bae83816e4dcbecda0` 
- `14: cullinane_socionics_computations/outputs/pg32_planes_15_octochotomies.csv` · 4245 Б · table,result_candidate · `c69e6791a9bf84cb5bc21dfc3b138465cac0813f8e6d0f08485630c11f683e45` 
- `15: cullinane_socionics_computations/outputs/pg32_packings_240.csv` · 5888 Б · table,result_candidate · `7865dbd252425b2cfa8f221618cbd2dc59ffa678a2e6220021beaf255ebf616c` 
- `16: cullinane_socionics_computations/outputs/spreads_packings_summary.json` · 198 Б · result_candidate · `2349921aee46938fad4e9934f1a596e49bc8d2a26762fc79cb5a0839cabbc9ae` 
- `17: cullinane_socionics_computations/05_negative_symplectic_test.py` · 2034 Б · code · `14c1bd64ace1aa44e821dcf13b16c457cab3742d5ad0670bf9f30e63eb50e17b` 
- `18: cullinane_socionics_computations/run_all.py` · 400 Б · code · `2993c584ca9d60c0460af1c4b6d05cf81a46cfb75455506c8aa8dd7591e2e6b5` 
- `19: cullinane_socionics_computations/02_relation_affine_action.py` · 3376 Б · code · `036f65825d2c243cdd7c6d46ab52c51bef233a6920b71a4a8d08f75bd3dfa800` 
- `20: cullinane_socionics_computations/core.py` · 3202 Б · code · `00071ede64c7468b07628999c1e0a297afc76c99035620d02f00223c1c59ba58` 
- `21: cullinane_socionics_computations/04_spreads_packings.py` · 3118 Б · code · `86a432768cdc3c403bc714f756168ae78ca80dc4bc023ce386877956db8bfcc8` 
- `22: cullinane_socionics_computations/03_8t9_function_partitions.py` · 5245 Б · code · `8427656ee1680a6930899cc88bc4cabcb72361388f47082560b109785eca9330` 
- `23: cullinane_socionics_computations/README.md` · 1446 Б · README · `f3dce0033133390afb16ce7bbf030f18b61d3fa928ababaa2d045a3293cf3696` D0305
- `24: cullinane_diamond_socionics_report.md` · 65340 Б · document · `d124c8cf863d6c25617fa1abd29b5d0686105e79501bef1de6f65e7b7c54ffd4` D0258

## A0178

Каллинейн, Diamond Theorem и конечная геометрия соционических разбиений · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_report.md` · 65340 Б · document · `d124c8cf863d6c25617fa1abd29b5d0686105e79501bef1de6f65e7b7c54ffd4` D0258 · research_text

## A0179

Архив: degree16-block-systems-computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/degree16-block-systems-computations.zip` · 17275 Б · zip · `992870aab70b2c296363e567b32f86ce1a019acee4fea1942a7fc5446fd5f6ef`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/degree16-block-systems-computations.zip`

Записей: 4 · CRC: passed · 

- `0: output/compute.py` · 6198 Б · code,result_candidate · `c4fc3188d50bad187ebfb8c5e8a3216c2b1dce6970d540cfb4cbbcec11373d9c` 
- `1: output/classification.json` · 201330 Б · result_candidate · `4a5dceda6b3592ce8b8ab5fc4508d7a29c17b09d367f62e0ce2f010e85b2ede4` 
- `2: output/2026-10-07-block-systems-degree16.md` · 15927 Б · document,result_candidate · `cab5a6b405db3f95b15a28ca1ea08249af0bb2328234824814200c20ad28e063` D0245
- `3: project_sources/09-markdown-1-.md` · 7250 Б · document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169

## A0180

PDF: group-actions-minaev · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/group-actions-minaev.pdf` · 155827 Б · document · `005c4f833348d4740ddac676cdba381dbdec7c1bce4831642107eccbe1e0c8ad`  · pdf_document

## A0181

PDF: imprimitivity-03 · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/imprimitivity-03.pdf` · 541306 Б · document · `1fbf2db323438ec2adf7cadaa3e6f23d09e577aae4e5fe5bf8e5f081476ddaf9`  · pdf_document

## A0182

Архив: imprimitivity-03 · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/imprimitivity-03.zip` · 593508 Б · zip · `23fb09e838ffdf98b677d895a8bb3eecadf7b1f12e824a1a6faf0862a9edb7c1`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/imprimitivity-03.zip`

Записей: 17 · CRC: passed · 

- `0: imprimitivity-03/` · 0 Б · directory · `—` 
- `1: imprimitivity-03/article.pdf` · 516218 Б · document · `84bd064c3123d104ef37fa0770c35e8a6655db6fb2aad207159fb47782f17aca` 
- `2: imprimitivity-03/notes.txt` · 5367 Б · document · `bd3ccaa57dbd19587467faafb2b8c75f89a9e7ac8c5f97760fbf33637227935d` 
- `3: imprimitivity-03/figures/` · 0 Б · directory · `—` 
- `4: imprimitivity-03/figures/2.svg` · 124728 Б · graphic · `273726b95b8c63e859e36445c8dd46a624a6224e53d43987147ed284d57ddb24` 
- `5: imprimitivity-03/figures/5.svg` · 216636 Б · graphic · `d6d80a7679b776a59c64b6df667443d64f531c14b78d7bf468f387519bd2b2eb` 
- `6: imprimitivity-03/figures/3.svg` · 214531 Б · graphic · `952679b378161ccc81e633755f028a52a0704e1032fbc593a3f61da307739016` 
- `7: imprimitivity-03/figures/1.svg` · 187818 Б · graphic · `7313da3d8df1cb12330845bee4a249448163867576bf82014fab0fbeb7f8340b` 
- `8: imprimitivity-03/figures/6.svg` · 55860 Б · graphic · `819a00f52a3411b708c642aa41ab04ea4162cfe839f6c0c946660f90162c48f7` 
- `9: imprimitivity-03/figures/4.svg` · 220131 Б · graphic · `41a4bcf92b5626efb8903ab740c40e5cd5654470c8948609e50316a3d0728ce2` 
- `10: imprimitivity-03/correspondence.json` · 8116 Б · result_candidate · `98a5760942bfa9df30c60f290d232aaa48e505f095b5554460aa3f4f42963006` 
- `11: imprimitivity-03/draw.py` · 6325 Б · code · `9b9fd0ce0a8769e8b03e0b9b3f54cd14a327fdc919a2eb9e613a8c6d55c0e7af` 
- `12: imprimitivity-03/operators.json` · 1613 Б · result_candidate · `19faf7c7e01176c51cb39db58ed651f44ca7bb0a097d7e86e20c1601f3fc23bc` 
- `13: imprimitivity-03/article.typ` · 60303 Б · other · `9166bcd6feae0d7db4bf223aa8e8886cb35dfbe83b1257a34e3b5c2f86c5add6` 
- `14: imprimitivity-03/build.py` · 283 Б · code · `e333819172c50be58f09a42fb61a1fc12c9e2c1384cb463a22049c418ff9daf3` 
- `15: imprimitivity-03/verify.py` · 2369 Б · code · `f61592427a7fa9408e27b3992b7341d45f4abb54d579cf6752186a9997fe8e8f` 
- `16: imprimitivity-03/README.txt` · 2151 Б · README · `092dc05676653d2405f312be5554861321e1159b9f0fcfb852d6718b58dee01d` 

## A0183

Архив: imprimitivity-diagram-sources · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/imprimitivity-diagram-sources.zip` · 597086 Б · zip · `5c86a166d72c735980ee490847cc577814080953f14d0813f3097fe26f385045`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/imprimitivity-diagram-sources.zip`

Записей: 10 · CRC: passed · 

- `0: imprimitivity-diagram-sources/README.md` · 2464 Б · README · `3c4b12586e3ae3d40cb3374a63c4ce21e6ecd0ff53192b2a3fe4f7fc089df8b9` 
- `1: imprimitivity-diagram-sources/requirements.txt` · 31 Б · document · `16310ceebb733ff75c5447cf160d8379f5ac80af7eb61bd5d70ea95f4b3caf47` 
- `2: imprimitivity-diagram-sources/render.py` · 8649 Б · code · `568b3d6b30a6602e65363e122035b27f64b474bd85dee70051fc5243cd6e4bff` 
- `3: imprimitivity-diagram-sources/draw_lattice.py` · 1983 Б · code · `d74138f8a369e9ce9278c60f384dc70f8ce1476800ded952760681c991ba2584` 
- `4: imprimitivity-diagram-sources/data/relations.md` · 1221 Б · document · `a53aa8316a9918a9f7ad368d5d13754de4758fe2105e5f344424cc28409951f4` 
- `5: imprimitivity-diagram-sources/fonts/DejaVuSans.ttf` · 759720 Б · other · `57f73e11f51999432bf7ab22ce55b6f945d5eca1bf824404cfa9ec2e3718c84e` 
- `6: imprimitivity-diagram-sources/fonts/IBMPlexSans_400Regular.ttf` · 218236 Б · other · `8685116dfbcfa639621631c4af0ad62e52ddeb9979acbec0007ccef2e4801a27` 
- `7: imprimitivity-diagram-sources/fonts/IBMPlexSans_700Bold.ttf` · 218212 Б · other · `cf74841e461235ac7205369329b14fd13a126af4c93927f8b287cad9aa6ffaab` 
- `8: imprimitivity-diagram-sources/fonts/LICENSE-DEJAVU.txt` · 3859 Б · document · `63d3ba759d12804c5b31a9d5940d855c1820d1f5999e6b0872eb1c7ff045fbc9` 
- `9: imprimitivity-diagram-sources/fonts/LICENSE-IBM-PLEX.txt` · 4456 Б · document · `7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da` 

## A0184

Архив: invariants-audit-vosstanovlenie · research_package · found_readable

- M0002 · partial_candidate
- `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit-vosstanovlenie.zip` · 36478 Б · zip · `b2774475d746419381469d36888bde6c1781c71e857ab30099e7001258cce71f`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit-vosstanovlenie.zip`

Записей: 7 · CRC: passed · 

- `0: invariants-audit/README.md` · 16098 Б · README · `48c379bed6292feff74603fa4f838efbd808c71b57662c334a579b4f1866c6bd` 
- `1: invariants-audit/formal-description.md` · 42036 Б · document · `0ba2210154d70ea1eb7668aea5fa84e741d500a2819db25e643410b4c48e6227` D0009
- `2: invariants-audit/catalogue.md` · 44514 Б · document · `3e2f0b6ed3b584a3d4fa30d96dab97bbe6e00969da47bc267175c22848253b35` D0065
- `3: invariants-audit/inputs.json` · 44342 Б · result_candidate · `0faa90642d1b7bdf4f5b0843906994aa4a5f1051508755e2dd8ed1176072db82` 
- `4: invariants-audit/audit.py` · 21905 Б · code · `f5769fcdbcf145cd95c5ec7f0ba6a4f535919d9a97969dc7217b276c57e832f9` 
- `5: invariants-audit/statistics.json` · 1659 Б · result_candidate · `cbe1ee01e7e7c55e3031d8c2032979d08d2f050aef9343fdb0289f7741c157bc` 
- `6: ВОССТАНОВЛЕНИЕ.txt` · 494 Б · document · `d2d3973ca8aee842657cd938d1ac6c7769917e16a7fd5c8c403e68e399936853` 

## A0185

Архив: invariants-audit · research_package · damaged

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit.zip` · 1609412 Б · zip · `fad60ac1176d017a1f5880dd8b128e9ed39e573c6c67034a6d246502aee743d9`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit.zip`

Записей: 0 · CRC: not_checked · BadZipFile('File is not a zip file')


## A0186

Реестр публикаций по математической соционике · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/mathematical-socionics-publications-registry.md` · 54671 Б · document · `c8244afb9e5656b3af17fdec23086fd21643c44f3bbb6d40ee64f911eef80bb7`  · research_text

## A0187

Архив: minaev_E8_algebra_package · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/minaev_E8_algebra_package.zip` · 765017 Б · zip · `af41a15eaba7cbd582336d25e81032839bd8eead6e8de4b463095dd5bbd8fb61`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/minaev_E8_algebra_package.zip`

Записей: 15 · CRC: passed · 

- `0: ╨ö╨╡╨╣╤ü╤é╨▓╨╕╤Å_E8_╨╛╤é╨▓╨╡╤é_╨£╨╕╨╜╨░╨╡╨▓╤â.md` · 32154 Б · document · `026fe682bec764fa20457d210add5fec5a28b5ffb53b9b63b134563ea6a0bd26` D0002
- `1: ╨ö╨╡╨╣╤ü╤é╨▓╨╕╤Å_E8_╨╛╤é╨▓╨╡╤é_╨£╨╕╨╜╨░╨╡╨▓╤â.pdf` · 435745 Б · document · `2de40f62b1533e8e4a2b9536bc3df904764624c68685eeae1b9497cd6f5423d7` 
- `2: README.txt` · 1446 Б · README · `2fa286f4aa06fc61ee702f3d9335c8c1a63b15a206f41d0e87a08fa3b349bfb2` 
- `3: source_tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `4: verify_actions.py` · 7181 Б · code · `4313969fc0c02c62b1e3d8c818c72e1058b47fff0d3f8386dfec98ddb8bdc83e` 
- `5: draw_diagrams.py` · 8100 Б · code · `bd7d8ac8e222c26c61e46313fa4e24a3fc5b6fd5f662ea470c8b240cdaf38f45` 
- `6: figures/` · 0 Б · directory · `—` 
- `7: figures/04_coset_signs.svg` · 5778 Б · graphic · `20001dfd88a8bcbf84469b55aa8c0ac46dc8adf85f7927556d1d2f16b8577faa` 
- `8: figures/03_orbits_e8.png` · 102209 Б · graphic · `e923746d5db3cbc978af0be1b2791ac963492fbbf7fbb8cd7ff2ea9d6918b38d` 
- `9: figures/02_square_reflection_rotation.png` · 67708 Б · graphic · `97e917806377e30b57e2717c8cd3d4e44bd4c450f95ada08552b99e1828a896b` 
- `10: figures/02_square_reflection_rotation.svg` · 9882 Б · graphic · `d53b72ee41a69e867122ca617a7ece297673999d332683c7b361b09b92b590ca` 
- `11: figures/01_prism_reflections.svg` · 22161 Б · graphic · `222c736aa4b72ac6f2066560b808c51ce5c66e552554970f9ec670aca99b0e22` 
- `12: figures/04_coset_signs.png` · 93269 Б · graphic · `b4cd0979b13d1cbb7b94361db63cdd21ad8bfe0fe65ee0ca6b81e849554bcc8c` 
- `13: figures/01_prism_reflections.png` · 108991 Б · graphic · `c9196159f06d80b90aaf07ba7d629533340396006d3d6460bf397de820b4b4eb` 
- `14: figures/03_orbits_e8.svg` · 25585 Б · graphic · `79b243f40bab95de1165fea694614547731353bcb97cf23e20046bc8db801c1e` 

## A0188

PDF: minaiev-s616 · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/minaiev-s616.pdf` · 887438 Б · document · `04d3ba42bfd7a2aa50433e6726bc997354739fefaba6e9de88c44ca0d828c848`  · pdf_document

## A0189

Октохотомии · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/oktohotomii.md` · 484914 Б · document · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103 · research_text

## A0190

Инварианты признаков Рейнина: проверка и дополнения · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/reinin-invariants-review.md` · 29323 Б · document · `62c0b57d0cdcbe1e9f9f732dfb0155d14dc8c21f96b8398f767663b758d7c988`  · research_text

## A0191

Архив: socionics-axiomatic-reconstruction-computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip` · 23653 Б · zip · `f7b6a3aaf29aa435cf81148858e59457480ef355bd3ca9b4e28ae135c1b94e6b`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip`

Записей: 8 · CRC: passed · 

- `0: README.md` · 1572 Б · README · `3d1f4fa80cd27bf1a0f142891dbab658cf828f6b0ae1997c093290860390466e` 
- `1: baseline/results.json` · 3789 Б · result_candidate · `94ce7af6fc34027ea6b197205503d48170190c3cb7714ed93683bc7ed695ea6e` D0171
- `2: baseline/sources/09-markdown-1-.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `3: baseline/sources/10-01b-gulenko-newman.md` · 7011 Б · document,input · `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33` D0200
- `4: baseline/verify.py` · 12250 Б · code · `b67d80baa08d99deff0be46cefdf6dd4e20240b8454e9b8c00e7a88c5eacf08a` D0223
- `5: reconstruct.py` · 10049 Б · code · `8263844bfb6906c3d1bb0d697de56efc9bb661d0bfbf7da6a9b6b83f8c26eaab` 
- `6: reconstruction-results.json` · 3144 Б · result_candidate · `0be54e554b71950526838172b87402071a3735327b8722bd2a292503efc11b22` 
- `7: socionics-axiomatic-reconstruction.md` · 26425 Б · document · `cf67016b8f936973969449721c5bda099fa9dbafaf96adf6ad68efd23a30d771` D0254

## A0192

Аксиоматическое восстановление соционической структуры · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction.md` · 26425 Б · document · `cf67016b8f936973969449721c5bda099fa9dbafaf96adf6ad68efd23a30d771` D0254 · research_text

## A0193

Архив: socionics-model-theory-computations · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip` · 21485 Б · zip · `ebc5950df29ad99bf989d78049e8868a1e4ca44c844de68181f321faee7709cb`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip`

Записей: 7 · CRC: passed · 

- `0: README.md` · 1919 Б · README · `94c6e43ccb14c16a443546dfdca0eaef4b021e562fbb720a8fdee41311715097` 
- `1: results.json` · 3789 Б · result_candidate · `94ce7af6fc34027ea6b197205503d48170190c3cb7714ed93683bc7ed695ea6e` D0171
- `2: socionics-model-theory.md` · 34473 Б · document · `44e1d63746c8c890ca3d2c622743bf495614d217c93b425959752cf1a42b5b07` D0075
- `3: source_manifest.json` · 1535 Б · manifest · `e0d9ef5a2bb08a77920770e9842d485a1548d86a7e8fd7f54bcb1de810614e10` 
- `4: sources/09-markdown-1-.md` · 7250 Б · document,input · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `5: sources/10-01b-gulenko-newman.md` · 7011 Б · document,input · `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33` D0200
- `6: verify.py` · 12250 Б · code · `b67d80baa08d99deff0be46cefdf6dd4e20240b8454e9b8c00e7a88c5eacf08a` D0223

## A0194

Формализация соционики с точки зрения теории моделей · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory.md` · 34473 Б · document · `44e1d63746c8c890ca3d2c622743bf495614d217c93b425959752cf1a42b5b07` D0075 · research_text

## A0195

Tencer Minaev and Reinin dichotomies formulae · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/tencer-minaev-and-reinin-dichotomies-formulae.md` · 6469 Б · document · `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35` D0117 · research_text

## A0196

Два вложения $E_8$ в группу операторов ИТО: призма, перестановки и действия на модели А · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Действия_E8_ответ_Минаеву.md` · 32154 Б · document · `026fe682bec764fa20457d210add5fec5a28b5ffb53b9b63b134563ea6a0bd26` D0002 · research_text

## A0197

PDF: Действия_E8_ответ_Минаеву · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Действия_E8_ответ_Минаеву.pdf` · 472954 Б · document · `67f8e4e41c5a81be30318ff6be1ed297d051a86581f6996108e6da61ecf5ed1b` D0122 · pdf_document

## A0198

Архив: 2026-09-07-tencer-minaev-audit · research_package · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip` · 5434900 Б · zip · `27d5987a4fcc1fe7b02dd703d2f9e8a33009c5b26aae234009ebb33df158f528`  · archive

### `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip`

Записей: 25 · CRC: passed · 

- `0: tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md` · 121571 Б · document · `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e` D0061
- `1: tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf` · 164282 Б · document · `831e8e3c1792f5c04027615a895a515f808208fea9067358cb3aabc4a3b7effc` D0154
- `2: tencer-minaev-audit/README.md` · 10498 Б · README · `2a650c621040a94a1d3fcfd3928d3a50b4859e8f8a5ef3f6a0feb0bfe5997c2a` D0047
- `3: tencer-minaev-audit/audit.py` · 25534 Б · code · `e08eaf24aea0067ac8198938ad54fedb053512661cca0ec73e8db6d17fca44f4` D0282
- `4: tencer-minaev-audit/build_pdf.py` · 1033 Б · code · `8eee055ab449be323ade2b1aeac3c0afb68b12119e3d19e5929950b292fdbc4d` D0164
- `5: tencer-minaev-audit/build_report.py` · 52212 Б · code · `7ac9772fe7ad5df99d3ba131bafbba60211d8af967515b7e6af4808cd5f3a2b1` D0140
- `6: tencer-minaev-audit/catalogue.json` · 9419788 Б · result_candidate · `4c9e5976c3d01646562ef306c92fc493fb6bfa7992d2c4fa875cf7c04b42359a` D0085
- `7: tencer-minaev-audit/emitted-formulas.json` · 42908 Б · result_candidate · `0ad087889491f422e6544dd14afcc3fe3d02139a47ef0355465f1ff2d724acae` D0008
- `8: tencer-minaev-audit/inputs.json` · 238228 Б · result_candidate · `f5c7d5a3cdc40f8557fa927d3e284130d57f97b35fd1e6f4317e148a6140eb61` D0311
- `9: tencer-minaev-audit/package-manifest.json` · 3785 Б · manifest · `d527f1ee3fa34a59dc57898aeb861e231ae282442aca620d950fb46007dce66e` D0261
- `10: tencer-minaev-audit/pdf-header.tex` · 743 Б · document · `4f87dc4b442f96d5f8d0ddb83540b1213d3c2dfa587eac7a0464ca772f507c52` D0092
- `11: tencer-minaev-audit/pdf-layout.lua` · 2740 Б · code · `16707d21078af85cc06831c4ddb5a3efb73a6752b5126480411cd175b4378ced` D0023
- `12: tencer-minaev-audit/report-verification.json` · 299 Б · result_candidate · `f33f00c9f65a46c6aa17a41f88d35260ce8b1ee98de36b7bfd8e160b4763eddc` D0302
- `13: tencer-minaev-audit/source-manifest.json` · 2223 Б · manifest · `c5d0b6d10de8a814bdf47f5f8452b7a10f76bb707fd7c158b33f2ab105c6f5b3` D0239
- `14: tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `15: tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f` · 131072 Б · input · `aa1e7a0aebb1ffda0a97d8d6679240efab05ba0c55ffdde9457377473f3a8098` D0204
- `16: tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `17: tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59` · 196608 Б · input · `99978e1ece668a7aac1dd9e9072bde56091cc3be35eb2b9e139dca1a20b631be` D0176
- `18: tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532` · 180169 Б · input · `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019` D0056
- `19: tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb` · 659186 Б · input · `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f` D0219
- `20: tencer-minaev-audit/sources/.codex-upload-6a83d91047714bdba4669fd6bda48e71` · 1136724 Б · input · `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b` D0301
- `21: tencer-minaev-audit/sources/.codex-upload-6e1a86afa65a4cfabfbb397c01c0efd1` · 0 Б · input · `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` D0284
- `22: tencer-minaev-audit/sources/.codex-upload-6f77ab2b01c24b2dbf05a07e99139d62` · 484914 Б · input · `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf` D0103
- `23: tencer-minaev-audit/statistics.json` · 6540 Б · result_candidate · `40e6316b17cc28c1f558aab066656966cfc20c36e82010011251929163f93038` 
- `24: tencer-minaev-audit/verify_report.py` · 5927 Б · code · `f2ad40d858ad8d5c94a17c66f91e97a75e1f31c2d045ae753198200c2027896f` 

## A0199

PDF: 2026-09-07-tencer-minaev-invariants · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-invariants.pdf` · 250045 Б · document · `0a9dffde93a0310ef06f4abfcb4322b2f73ab2b929e90508e6a11eac3f27c3a6`  · pdf_document

## A0200

Теория сплетения в соционике · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-14-teoriya-spleteniya.md` · 44807 Б · document · `4b74cb7c96c51f7699102ec453f6c8afc3afcc4221f14882c545c670c4536dad` D0084 · research_text

## A0201

Действия подгрупп социона на восьми функциях · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-24-subgroup-actions.md` · 28713 Б · document · `cd453a8e7c8114374ff7f0856757eba0b8de5a2e85b6ae15145db7ef0e2b1613` D0247 · research_text

## A0202

Инварианты АРП в модели А: исследовательские и дидактические задачи · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-24-zadachi-invarianty-arp.md` · 28061 Б · document · `0215207184384c7c3cd0b6eaa8a9f032f4e614886e750f1e129448a0ce984ff2`  · research_text

## A0203

PDF: 2026-09-25-orbit-kernels · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-25-orbit-kernels.pdf` · 124269 Б · document · `4eae7e4964b98ccdba3693ae93657b191b259507d3fca739e9c5a4697c253f18`  · pdf_document

## A0204

PDF: 2026-09-28-tetrad-classification · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-28-tetrad-classification.pdf` · 124166 Б · document · `3a4f00ca59ecd65643d07be047ae514c1f4fffcde30e3ace4372a32b2fb2f493`  · pdf_document

## A0205

PDF: 2026-09-29-dichotomy-formalization · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-29-dichotomy-formalization.pdf` · 161933 Б · document · `98d5589f6c4018eacf557bd735c0d5a4f09134a9f89d1dea100adab49cae4f56`  · pdf_document

## A0206

PDF: 2026-09-29-fraktal-H16-i-gruppa-8T9 · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-29-fraktal-H16-i-gruppa-8T9.pdf` · 117560 Б · document · `f6128fdb60eccb92009e65c498905013bb690e5066fdaed0592a0fb9e390fef0`  · pdf_document

## A0207

PDF: 2026-09-29_8T9-chetnost-funkciy-i-most-E16 · research_document · not_assessed

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-29_8T9-chetnost-funkciy-i-most-E16.pdf` · 108047 Б · document · `b26ff8f201473c63c190ce8fad1c7d1e9143764ffedd98040f460e9ad383a6b0`  · pdf_document

## A0208

Каталог дихотомических и тетрахотомических инвариантов · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/catalogue.md` · 44514 Б · document · `3e2f0b6ed3b584a3d4fa30d96dab97bbe6e00969da47bc267175c22848253b35` D0065 · research_text

## A0209

Логическая формализация инвариантов АРП — черновик · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/chernovik-logicheskaya-formalizatsiya-arp.md` · 38470 Б · document · `2c4e6b562ad822c8722206d5ffa510ddc96dac70f133208e752f81c183651df2`  · research_text

## A0210

ОСНОВНЫЕ ЧАСТИ ЛЕКЦИИ · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/Pasted markdown(1).md` · 93278 Б · document · `8ab3c14aab022a84e6459e29f7a01207bd2ce522f135f110c6012c7f01586722`  · research_text

## A0211

Cullinane / Diamond Theorem ↔ socionics: reproducible computations · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/README.md` · 1446 Б · README · `f3dce0033133390afb16ce7bbf030f18b61d3fa928ababaa2d045a3293cf3696` D0305 · research_text

## A0212

Соответствие 35 тетрахотомий Рейнина и Тенсера—Минаева · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/sootvetstvie-35-tetrahotoimij-reinina-tencera-minaeva.md` · 12303 Б · document · `2b595015e6bbbf6feaa9c711cec5269db1be9d7e2d47caf60c00aae875ede047`  · research_text

## A0213

Инварианты восьми тетрахотомий с +/− и ?/! · research_report · found_readable

- `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/tetrad-invariants-positivism-questimity.md` · 17186 Б · document · `911d7122be070f6bc20fb55097af0bdf27bda3d36851b34e9995d6c553e57f1b`  · research_text

## A0214

Файл: prism_orbits · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/prism_orbits.png` · 72749 Б · graphic · `79b482f23e328368a45b003174f41e9eaebf5990ad5b056386f97d48552a57b7` D0138 · supporting_file

## A0215

Схема: prism_orbits · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/prism_orbits.svg` · 7314 Б · graphic · `22a031da18cf46505d2f5f9fcd318a12731f924fc385bee2a0c020e33c0b09c9` D0039 · supporting_file

## A0216

Файл: socionics_group_actions · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/socionics_group_actions.png` · 118895 Б · graphic · `dd2303b884f457a67f78982df5115c11de9a713c6b88abcf7b82e4947698e493` D0275 · supporting_file

## A0217

Схема: socionics_group_actions · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/socionics_group_actions.svg` · 22149 Б · graphic · `936295a511cd1df1b85076dd03d43af29f107444e0045bd6bf0efd4358de6b5e` D0170 · supporting_file

## A0218

Программа: make_figures · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/make_figures.py` · 6912 Б · code · `e8add4c4e0e421855cf5bd11d96ff8dd00d04cb13c4dfd977f41ea65cd3641dc` D0290 · supporting_file

## A0219

Два действия группы ИТО · research_report · found_readable

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/README.md` · 1573 Б · README · `c732134f8102453d598fed31037407e75e8869ee223fb750365b96fe98d73312` D0240 · research_text

## A0220

source_tables · research_report · found_readable

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/source_tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169 · research_text

## A0221

Данные: verification_result · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/verification_result.json` · 2669 Б · result_candidate · `f389b1c83732fb7442df51cdcdfa1a77f680d07c34a66e9ce752d4d2c903add9` D0304 · supporting_file

## A0222

Программа: verify_orbits · research_document · not_assessed

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/verify_orbits.py` · 5130 Б · code · `87a69c4a653f2778e2f07d06236f74daf6b8f54f69cc547e55d3b82fb02ca9d5` D0160 · supporting_file

## A0223

Два действия группы интертипных отношений: орбиты типов и функций модели А · research_report · found_readable

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/Статья_два_действия_группы_ИТО.md` · 20787 Б · document · `806693c9be6701b514662a5521c83a0406e1597513d5164893752e6e4cc4abee` D0150 · research_text

## A0224

Архив: Действия_группы_ИТО_статья_схемы_проверка · research_package · found_readable

- `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip` · 196614 Б · zip · `6aa3925111638c8380667b2bda2f4eff574672acb13b5da2925e20e57d8e56c6`  · archive

### `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip`

Записей: 12 · CRC: passed · 

- `0: socionics_actions/` · 0 Б · directory · `—` 
- `1: socionics_actions/make_figures.py` · 6912 Б · code · `e8add4c4e0e421855cf5bd11d96ff8dd00d04cb13c4dfd977f41ea65cd3641dc` D0290
- `2: socionics_actions/README.md` · 1573 Б · README · `c732134f8102453d598fed31037407e75e8869ee223fb750365b96fe98d73312` D0240
- `3: socionics_actions/╨í╤é╨░╤é╤î╤Å_╨┤╨▓╨░_╨┤╨╡╨╣╤ü╤é╨▓╨╕╤Å_╨│╤Ç╤â╨┐╨┐╤ï_╨ÿ╨ó╨₧.md` · 20787 Б · document · `806693c9be6701b514662a5521c83a0406e1597513d5164893752e6e4cc4abee` D0150
- `4: socionics_actions/source_tables.md` · 7250 Б · table,document · `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0` D0169
- `5: socionics_actions/figures/` · 0 Б · directory · `—` 
- `6: socionics_actions/figures/prism_orbits.png` · 72749 Б · graphic · `79b482f23e328368a45b003174f41e9eaebf5990ad5b056386f97d48552a57b7` D0138
- `7: socionics_actions/figures/socionics_group_actions.svg` · 22149 Б · graphic · `936295a511cd1df1b85076dd03d43af29f107444e0045bd6bf0efd4358de6b5e` D0170
- `8: socionics_actions/figures/socionics_group_actions.png` · 118895 Б · graphic · `dd2303b884f457a67f78982df5115c11de9a713c6b88abcf7b82e4947698e493` D0275
- `9: socionics_actions/figures/prism_orbits.svg` · 7314 Б · graphic · `22a031da18cf46505d2f5f9fcd318a12731f924fc385bee2a0c020e33c0b09c9` D0039
- `10: socionics_actions/verification_result.json` · 2669 Б · result_candidate · `f389b1c83732fb7442df51cdcdfa1a77f680d07c34a66e9ce752d4d2c903add9` D0304
- `11: socionics_actions/verify_orbits.py` · 5130 Б · code · `87a69c4a653f2778e2f07d06236f74daf6b8f54f69cc547e55d3b82fb02ca9d5` D0160

## A0225

Два действия группы интертипных отношений: орбиты типов и функций модели А · research_report · found_readable

- `agent-researches/Статья_два_действия_группы_ИТО.md` · 20787 Б · document · `806693c9be6701b514662a5521c83a0406e1597513d5164893752e6e4cc4abee` D0150 · research_text

## A0226

PDF: Формальная алгебра АРП_ замыкание _(E_{16}_), семь разложений Пц_Рз и циклический инвариант _(Дм_Ар_ · research_document · not_assessed

- `agent-researches/Формальная алгебра АРП_ замыкание _(E_{16}_), семь разложений Пц_Рз и циклический инвариант _(Дм_Ар_.pdf` · 574959 Б · document · `7a89bf9bea97d2729875fbb2234a0e7aa4e1bcb1f79cde25f7bc5f4a541a446f`  · pdf_document

## A0227

Построение модели А по базису Юнга: пакет конечной проверки · computation_package · found_readable

- `audits/jung-basis-construction/build_model_a.py` · 4962 Б · code · `adf3f3d3f48718cc5777910adc3d9fc57230a69d702e9ff1bee29166930a18ae`  · saved_computational_package
- `audits/jung-basis-construction/candidates.jsonl.gz` · 130297 Б · result_candidate · `5d47e2b38cf1e21fc11ecb0aac5b8731b7497beb1fd0ec3712200a8e0b0cb4a8`  · saved_computational_package
- `audits/jung-basis-construction/inputs.json` · 857 Б · result_candidate · `6051787814c256e891ea481f0026d846314cedfdad04b4a9e69a4301b9d1a8fc`  · saved_computational_package
- `audits/jung-basis-construction/manifest.json` · 532 Б · manifest · `7fe57e65f6d00a24a119edbad17f0289bdfddcb803c43d8958dcafe62147f3f3`  · saved_computational_package
- `audits/jung-basis-construction/summary.json` · 4185 Б · result_candidate · `1e73413ec11e6f14dc30260b6421b055bf2432967533ecfff608df2e1a3fe616`  · saved_computational_package

## Дубли

- D0001 `00bd4e445dc78e5a7a9e0da5618a17b6d6714f331e17f83c5134c26fa0f664ef`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!39:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/inert_contact.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!13:torus_socionics_analysis/outputs/inert_contact.png`
- D0002 `026fe682bec764fa20457d210add5fec5a28b5ffb53b9b63b134563ea6a0bd26`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/minaev_E8_algebra_package.zip!0:╨ö╨╡╨╣╤ü╤é╨▓╨╕╤Å_E8_╨╛╤é╨▓╨╡╤é_╨£╨╕╨╜╨░╨╡╨▓╤â.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Действия_E8_ответ_Минаеву.md`
- D0003 `02f5ef8ccd88482cd22d861212d849c0d357b20fdda717498af9b0bbc76b9930`: `agent-researches/2026-09-25-orbit-kernels.zip!12:baseline-results/summary.json`; `agent-researches/2026-09-28-tetrad-classification.zip!21:2026-09-28-tetrad-classification/data/summary.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!16:results/summary.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!10:2026-09-28-classification-status/baseline-results/summary.json`
- D0004 `0455e8fc34ac8dcddba8b16da303d3e5e5b2f97a73617cbfcd6e80f5fc29c99f`: `agent-researches/2026-09-25-orbit-kernels.zip!9:baseline-results/run.log`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!13:results/run.log`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!7:2026-09-28-classification-status/baseline-results/run.log`
- D0005 `04d2d70bd52d58299b912fb5d0e74430e18f5557bb4de3c89665e0a07fe880d1`: `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!7:invariant-completeness/inputs/exact_invariant_orbits.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!19:new-system-invariants/results/exact_invariant_orbits.json`
- D0006 `06e8fe2344369fa815cf4a6731ce59d0863f7a418b2d011fdef09b92cf78755f`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!7:project_sources/08-formuly-dihotomij-arp.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/08-formuly-dihotomij-arp.md`; `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/formuly-dihotomij-arp.md`; `agent-researches/2026-09-28-tetrad-classification.zip!31:2026-09-28-tetrad-classification/originals/07-formuly-dihotomij-arp.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!12:2026-09-29-dichotomy-formalization/originals/author-formulae.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!27:superego-cocycle/sources/07-formuly-dihotomij-arp.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!18:octochotomies-audit/sources/08-formuly-dihotomij-arp.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!10:sources/08-formuly-dihotomij-arp.md`
- D0007 `08238e0812d13f814f930e4ba3f213022c941b0b53224fd9178f2984ee689c87`: `agent-researches/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4.md`; `agent-researches/2026-09-28-tetrad-classification.zip!13:2026-09-28-tetrad-classification/data/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4(1).md`; `agent-researches/2026-09-28-tetrad-classification.zip!34:2026-09-28-tetrad-classification/originals/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4(1).md`
- D0008 `0ad087889491f422e6544dd14afcc3fe3d02139a47ef0355465f1ff2d724acae`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!7:tencer-minaev-audit/emitted-formulas.json`; `agent-researches/tencer-minaev-audit/emitted-formulas.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!7:tencer-minaev-audit/emitted-formulas.json`
- D0009 `0ba2210154d70ea1eb7668aea5fa84e741d500a2819db25e643410b4c48e6227`: `agent-researches/invariants-dichotomies-tetrachotomies.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit-vosstanovlenie.zip!1:invariants-audit/formal-description.md`
- D0010 `0c72e06a9a3e2c4747e2c530de3ee42677e855efaeda60d211e146fb0b1ec702`: `agent-researches/2026-09-25-orbit-kernels.zip!24:results/formula_groups.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!23:2026-09-28-classification-status/results/formula_groups.json`
- D0011 `0c90195f195e2d8ad098941fd30ab34baebbd808bc43e93d0d460bafc884a9cd`: `agent-researches/2026-09-08_trait-systems_computations.zip!1:REPORT.md`; `agent-researches/2026-09-08_trait-systems_selectors_model-a.md`; `agent-researches/reinin_audit_reproducible.zip!141:reinin_audit/research_sources/repository/agent-researches/2026-09-08_trait-systems_selectors_model-a.md`
- D0012 `0cb200186a379c68e3cb6424ae3db61f9de1d51b54d0737e25edb893c511a047`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!59:2026-09-07_reinin_relations_research.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/2026-09-07_reinin_relations_research.md`
- D0013 `0d48a39c738924f13d5fc8daf1faf1b03c19aa8a5ab4cea89aaf9b3f769325d6`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!26:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/README.md`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!0:torus_socionics_analysis/README.md`
- D0014 `0e181ac5af9128dcf9bbd7660b37acd85a991442ad372a9e8edea0b0ec0fcbe6`: `agent-researches/reinin_audit_reproducible.zip!65:reinin_audit/audit/independent_archive/package_protocol/replay/manifest.json`; `agent-researches/reinin_audit_reproducible.zip!80:reinin_audit/audit/independent_archive/replay/manifest.json`; `agent-researches/reinin_audit_reproducible.zip!202:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/manifest.json`
- D0015 `0e4d76433996cd88e00001480e2d782008ce284d6e311644e5bf7f00e6b24f3e`: `agent-researches/2026-09-24-d8xc2-actions-plan.md`; `agent-researches/reinin_audit_reproducible.zip!146:reinin_audit/research_sources/repository/agent-researches/2026-09-24-d8xc2-actions-plan.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!0:2026-09-24-d8xc2-actions-plan.md`
- D0016 `0e869a7501d9c4e16e3c6369009cff5a4a6524cbcd762c27cbfc3f530e575473`: `agent-researches/reinin_audit_reproducible.zip!43:reinin_audit/audit/independent_archive/extracted_sources/audits/tetrachotomy-source/2026-10-12-reader-r2/corrected.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!33:tetrad-source/corrected.md`; `agent-researches/reinin_audit_reproducible.zip!269:reinin_audit/validation/reproduced/tetrad-source/corrected.md`
- D0017 `0ecb2168feb83cf813b8dae45663acb455b2ce32fb5d3fb5242febc9921a2721`: `agent-researches/2026-09-25-orbit-kernels.zip!29:results/subgroup_incidence.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!28:2026-09-28-classification-status/results/subgroup_incidence.json`
- D0018 `0f7634a582e660bbb0e63797f232c56b0da0c4298787825d68433c7ffe7485ae`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!47:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/02_reconstruct_torus_spectra.py`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!21:torus_socionics_analysis/scripts/02_reconstruct_torus_spectra.py`
- D0019 `0fb925bfc84c6e7b53a01b4cea0b0d3a1f8be4b982d4b0b7f47d6d718f197cf6`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!40:tetrad-source/summary.json`; `agent-researches/reinin_audit_reproducible.zip!233:reinin_audit/validation/logs/archive_tetrads.stdout.txt`; `agent-researches/reinin_audit_reproducible.zip!276:reinin_audit/validation/reproduced/tetrad-source/summary.json`
- D0020 `10e680dab894370ae8e9cb4a556f621779cbdee5b57740cf289c751d3caf8563`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!39:research_work/trans8.grp`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/trans8.grp`
- D0021 `113a2e92b4752b365eef89dacaf4ff0a40a5f742c2773c5808f6d9b0b0de99e3`: `agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip!1:2026-09-29-fraktal-H16-i-gruppa-8T9.md`; `agent-researches/2026-09-29-fraktal-H16-i-gruppa-8T9.md`; `agent-researches/reinin_audit_reproducible.zip!152:reinin_audit/research_sources/repository/agent-researches/2026-09-29-fraktal-H16-i-gruppa-8T9.md`
- D0022 `1610e6c5b94f18bbda96eb971c1801f9729bb98e4ebc9da1b913d4e7e5c120e0`: `agent-researches/2026-09-25-orbit-kernels.zip!23:results/diagonal_D8.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!22:2026-09-28-classification-status/results/diagonal_D8.json`
- D0023 `16707d21078af85cc06831c4ddb5a3efb73a6752b5126480411cd175b4378ced`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!11:tencer-minaev-audit/pdf-layout.lua`; `agent-researches/tencer-minaev-audit/pdf-layout.lua`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!11:tencer-minaev-audit/pdf-layout.lua`
- D0024 `17ec437cb275a868997b1270c72c8443e94d1dbbc16fdb3aec4d1ac49650d17c`: `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!5:invariant-completeness/inputs/best_formulas.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!15:joint-formulas/results/best_formulas.json`
- D0025 `18b23e56695fd7a57b9213fd7ec4d8e92374335cbfeef758d4d13a1dd8bfa24a`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!10:upload/Twisting Elementary Abelian Groups via Cocycles_ From E16 to D8 x C2.pdf`; `agent-researches/2026-09-07_reinin_relations_reproducible/upload/Twisting Elementary Abelian Groups via Cocycles_ From E16 to D8 x C2.pdf`
- D0026 `191adccf468bcd1b402d78086c8c7a6ddecee5e3af58b3c67cebce2d1424b08c`: `agent-researches/2026-09-24-zadachi-invarianty-arp.md`; `agent-researches/reinin_audit_reproducible.zip!148:reinin_audit/research_sources/repository/agent-researches/2026-09-24-zadachi-invarianty-arp.md`
- D0027 `1a33e365969601cdf77b950c44c60073b2cf1da2f96a968b94a73744c550fb9d`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!41:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/speak_listen.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!15:torus_socionics_analysis/outputs/speak_listen.png`
- D0028 `1ad5a6c993b2622520d1d2774619037620f0dfa339e2a976b720d22e1f609e46`: `agent-researches/socion-research.zip!42:translations/README.md`; `agent-researches/translations.zip!0:README.md`
- D0029 `1b551a1c85a07e4d083a73d38430b5f36c103bb5aae9499e86acd02635bf3954`: `agent-researches/reinin_audit_reproducible.zip!172:reinin_audit/research_sources/repository/sources/primary/metapriznaki.md`; `sources/primary/metapriznaki.md`
- D0030 `1b6225f3e5759a2a7ec6a8b355acd2a900f2da546c2ed1b7f1680ba38d367218`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!53:research_work/audit_sources_final_run.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/audit_sources_final_run.txt`
- D0031 `1b66d31d52d18e6d085d5dffa378d8ee6bb4c0588de581eb6070d3a784ee49bf`: `agent-researches/2026-10-01_8T9-permutation-passport.zip!15:2026-10-01_8T9-permutation-passport/results/arp4_verification_2026-09-30.json`; `agent-researches/arp4-proverka-i-ispravleniya.zip!3:verification.json`
- D0032 `1bda78a11008bbabf7930ca4e98cacaa1a2203452f5913fff51d3fd6f08961c8`: `agent-researches/socion-braces.zip!28:subgroups.json`; `agent-researches/socion-research.zip!40:socion-braces/subgroups.json`
- D0033 `1bde849c80b0f219f535c44a0ed695ea39ebbb04f4abbdb871b59e12423da2e2`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!19:research_work/04-4-svezhak.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/04-4-svezhak.md.clean.txt`
- D0034 `1c2580f482d0ad910d7f4dd15475200ef4f81b91d8f70a6a7ca78794fc19cdd9`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!21:research_work/06-md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/06-md.clean.txt`
- D0035 `1db16cacd65e5c111019ff46de04f429c94d49e2bb053cca632947f0f541d4df`: `agent-researches/socion-research.zip!47:translations/translations.md`; `agent-researches/translations.md`
- D0036 `1eaf24f1ad7dc522c1f29fff46a5e1034472dba0ba58c8d12cb3dd2f73b1704c`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!29:research_work/verify.py`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verify.py`
- D0037 `20471760a1bc56f304bd859ff6fad5030226b4a12b9eb83b0f34d1712b03a701`: `agent-researches/2026-09-25-orbit-kernels.zip!15:baseline-results/type_to_relation.json`; `agent-researches/2026-09-28-tetrad-classification.zip!23:2026-09-28-tetrad-classification/data/type_to_relation.json`; `agent-researches/2026-09-29-dichotomy-formalization.zip!11:2026-09-29-dichotomy-formalization/data/type_to_relation.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!19:results/type_to_relation.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!13:2026-09-28-classification-status/baseline-results/type_to_relation.json`
- D0038 `20f1362c86fc0699bf838016746c93cab20b25bfb3c2c12e526b233fb6c3089f`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!27:reports/tetrachotomy-changes.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!28:tetrad-source/ACCEPTANCE.md`; `agent-researches/reinin_audit_reproducible.zip!264:reinin_audit/validation/reproduced/tetrad-source/ACCEPTANCE.md`
- D0039 `22a031da18cf46505d2f5f9fcd318a12731f924fc385bee2a0c020e33c0b09c9`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!9:socionics_actions/figures/prism_orbits.svg`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/prism_orbits.svg`
- D0040 `237b2b4e913cb8864a8625a732657a067b4d744bbee32d3843b118631bca10b4`: `agent-researches/reinin_audit_reproducible.zip!59:reinin_audit/audit/independent_archive/package_protocol/replay/audit_tetrachotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!74:reinin_audit/audit/independent_archive/replay/audit_tetrachotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!6:calculation/audit_tetrachotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!30:tetrad-source/audit_tetrachotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!196:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_tetrachotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!266:reinin_audit/validation/reproduced/tetrad-source/audit_tetrachotomy_source.py`
- D0041 `24cea9ffbab5d85f5cb74971148ca09951504140a27a9f2d36bc7b36e49f42b9`: `agent-researches/socion-braces.zip!21:mixed.json`; `agent-researches/socion-research.zip!33:socion-braces/mixed.json`
- D0042 `2518ec96a4af1e482f40ba8316a5c6398be54fd140b5ef1a2a7f8b48b846da8c`: `agent-researches/socion-affine-checks.zip!3:group.json`; `agent-researches/socion-braces.zip!17:group.json`; `agent-researches/socion-research.zip!7:socion-affine-checks/group.json`; `agent-researches/socion-research.zip!29:socion-braces/group.json`; `agent-researches/socion-research.zip!44:translations/group.json`; `agent-researches/translations.zip!2:group.json`
- D0043 `26e005a9fa33e238554581b054cd32c34ce8f718b07aea1c3e98d06f75876efd`: `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/spisok-formul-arp.md`; `agent-researches/reinin_audit_reproducible.zip!174:reinin_audit/research_sources/repository/sources/primary/spisok-formul-arp.md`; `sources/primary/spisok-formul-arp.md`
- D0044 `271f79136855a5b4aca3306e5aca166957d7c06314b2253c99801da0ca3248e7`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!47:research_work/tables/positional_bounds.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/positional_bounds.csv`
- D0045 `27c73f1efc4059ca65d2e939a229c5951d6002c710ab8ac98fdc5c91e22f88ed`: `agent-researches/2026-09-30_reinin_model_A_audit_python.zip!5:audit_reinin_package/data/model_a.csv`; `agent-researches/2026-10-01_8T9-permutation-passport.zip!40:2026-10-01_8T9-permutation-passport/input/model_A.csv`
- D0046 `28b173e13fdf2fd3b4c970b0b81ea33ff2046f93c5fba01d6fa82eb8e655561c`: `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!6:invariant-completeness/inputs/block_orbits.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!15:new-system-invariants/results/block_orbits.json`
- D0047 `2a650c621040a94a1d3fcfd3928d3a50b4859e8f8a5ef3f6a0feb0bfe5997c2a`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!2:tencer-minaev-audit/README.md`; `agent-researches/tencer-minaev-audit/README.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!2:tencer-minaev-audit/README.md`
- D0048 `2a9cc20037270521e904317c063c0c81a968dafaa6953e1038a98b30e7d2bd18`: `agent-researches/2026-09-28-tetrad-classification.md`; `agent-researches/reinin_audit_reproducible.zip!150:reinin_audit/research_sources/repository/agent-researches/2026-09-28-tetrad-classification.md`
- D0049 `2d0a88812de78e88375e6e3090f37f63bc016dad41146deebbd34ec9fc39b854`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!28:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/ito_affine_torus_representation.csv`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!2:torus_socionics_analysis/data/ito_affine_torus_representation.csv`
- D0050 `2d61eda9207352e7d3c8101798f8d85dfbc6887297d46f0871b1f077b07eae73`: `agent-researches/reinin_audit_reproducible.zip!63:reinin_audit/audit/independent_archive/package_protocol/replay/inclusions.jsonl.gz`; `agent-researches/reinin_audit_reproducible.zip!78:reinin_audit/audit/independent_archive/replay/inclusions.jsonl.gz`; `agent-researches/reinin_audit_reproducible.zip!200:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inclusions.jsonl.gz`
- D0051 `2fc6fe155c1260e329948e2eaca891722eb47964d74576a4b1dc567fb1cd158b`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!36:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/cardinal_accepting_producing.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!10:torus_socionics_analysis/outputs/cardinal_accepting_producing.png`
- D0052 `2fed6fecc5d04abb087bb74925a3ed4993fda6c2517c2050fb9536040d3a0b10`: `agent-researches/reinin_audit_reproducible.zip!167:reinin_audit/research_sources/repository/sources/primary/formuly-dihotomij-arp.md`; `sources/primary/formuly-dihotomij-arp.md`
- D0053 `337937fa18cc816c1c740733389ee367795b34ec885344f494eb1346824407ec`: `agent-researches/2026-09-08_trait-systems_computations.zip!6:inputs/systems.json`; `agent-researches/2026-09-08_waffle-systems_computations.zip!7:inputs/systems.json`; `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!11:inputs/systems.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip!9:inputs/systems.json`
- D0054 `347b41e766247dcd59b4ed33268e5e78346accf4f47cfc27174f24bc717e2f94`: `agent-researches/2026-09-08_traits-relations_cocycles-braces_explained.md`; `agent-researches/reinin_audit_reproducible.zip!142:reinin_audit/research_sources/repository/agent-researches/2026-09-08_traits-relations_cocycles-braces_explained.md`
- D0055 `379ef320b63f35024d8d53e23ff6e4688d4b13dfd6afab9e7fd087901ae1dea2`: `agent-researches/2026-09-14-teoriya-spleteniya.md`; `agent-researches/reinin_audit_reproducible.zip!144:reinin_audit/research_sources/repository/agent-researches/2026-09-14-teoriya-spleteniya.md`
- D0056 `37fe6fd18c7c79f096b3234cda0c111ffcc19cfdd6731bf1c162064a338e6019`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!18:tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!3:project_sources/04-4-svezhak.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/04-4-svezhak.md`; `agent-researches/2026-09-28-tetrad-classification.zip!27:2026-09-28-tetrad-classification/originals/03-4-svezhak.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!23:superego-cocycle/sources/03-4-svezhak.md`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-15-dual-tetrachotomies-computations.zip!8:2026-09-15-dual-tetrachotomies/inputs/tetrachotomies.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!6:sources/04-4-svezhak.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/4-svezhak.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!18:tencer-minaev-audit/sources/.codex-upload-1bc2daef8ed94733a6ce54683fef1532`
- D0057 `386f91f93789ff08611cedd1dd298a73ceab752e3c13b228e22ff6551f5f3859`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!23:research_work/08-formuly-dihotomij-arp.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/08-formuly-dihotomij-arp.md.clean.txt`
- D0058 `38755389e6d70f54ba2b2229f714d235d040142f40287d19fbd348b272a2c5ea`: `agent-researches/reinin_audit_reproducible.zip!20:reinin_audit/audit/core_results/model_audit_results.json`; `agent-researches/reinin_audit_reproducible.zip!185:reinin_audit/validation/audit/core_results/model_audit_results.json`
- D0059 `39b1a8b879cab421d5d6f923ab9281122e6f4054893c771258d9d26fe32f20b4`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!42:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/strong_weak.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!16:torus_socionics_analysis/outputs/strong_weak.png`
- D0060 `3a31c3fb0912524a346a721cd4727ca55100b1e285062d73a3c41e8bbaae8874`: `agent-researches/socion-braces.zip!5:GN_pairs.json`; `agent-researches/socion-research.zip!17:socion-braces/GN_pairs.json`
- D0061 `3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!0:tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md`; `agent-researches/2026-09-07-tencer-minaev-invariants.md`; `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!0:tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.md`
- D0062 `3c8d3fbf64f524d29be22a1d0fb91f6c97746f220e6f065fa43e50fdc9c51a0b`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!37:research_work/input_manifest.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/input_manifest.json`
- D0063 `3ca8d59bcbfe3a6d5a3ed7a4e26849ad37633917cd5594a061a51f250621e878`: `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md`; `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip!0:research_8t9_2026-09-29/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md`; `agent-researches/2026-10-01_8T9-permutation-passport.zip!3:2026-10-01_8T9-permutation-passport/notes/previous_report_2026-09-29.md`; `agent-researches/reinin_audit_reproducible.zip!153:reinin_audit/research_sources/repository/agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.md`
- D0064 `3deff7338e8de523f21bb7500ab0d508e9cbca6a33fd35f553f588c1a03518a0`: `agent-researches/2026-09-25-orbit-kernels.zip!32:src/report.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!31:2026-09-28-classification-status/src/report.py`
- D0065 `3e2f0b6ed3b584a3d4fa30d96dab97bbe6e00969da47bc267175c22848253b35`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/invariants-audit-vosstanovlenie.zip!2:invariants-audit/catalogue.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/catalogue.md`
- D0066 `3e36ff5cc85d6e763c41e30cf294d878686b10231df8352fd244850e1b5c5979`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!1:project_sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!17:research_work/02-klassifikaciya-pravilnyh-razbienij-sociona.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/02-klassifikaciya-pravilnyh-razbienij-sociona.md.clean.txt`; `agent-researches/2026-09-28-tetrad-classification.zip!26:2026-09-28-tetrad-classification/originals/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!22:superego-cocycle/sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/reinin_audit_reproducible.zip!168:reinin_audit/research_sources/repository/sources/primary/klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!13:octochotomies-audit/sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!4:sources/02-klassifikaciya-pravilnyh-razbienij-sociona.md`; `sources/primary/klassifikaciya-pravilnyh-razbienij-sociona.md`
- D0067 `3e8c45823a22b5c13466bd86ea6dc2797f46d5741bba2e700d7b059b20a02fe0`: `agent-researches/reinin_audit_reproducible.zip!170:reinin_audit/research_sources/repository/sources/primary/logicheskoe-postroenie-formul-arp.md`; `sources/primary/logicheskoe-postroenie-formul-arp.md`
- D0068 `3fd8ccb2f41dbb20f2900143dc713c8ae3149a7734318e0e0d7d7a200fcf8f79`: `agent-researches/reinin_audit_reproducible.zip!21:reinin_audit/audit/core_results/primary_tables.json`; `agent-researches/reinin_audit_reproducible.zip!186:reinin_audit/validation/audit/core_results/primary_tables.json`
- D0069 `4019d99f5515f5dd6664a978998204eb55b61da47d71f698e1094a60f98214f5`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!41:research_work/tables/cayley.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/cayley.csv`
- D0070 `408559b35b3e37e0cf8656d3acac7fbf056f5b90c9f7ff887dfa0cd2b331b886`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!46:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/01_verify_discrete_algebra.py`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!20:torus_socionics_analysis/scripts/01_verify_discrete_algebra.py`
- D0071 `40f82b9f772394bec0f72164b436d6d7bd673667355025c7eaeb958340592fdf`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!32:research_work/catalogue.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue.json`
- D0072 `415cac764e5ceddc26313307e39f03983bb751aff5b1b2548850191c17c64dc2`: `agent-researches/reinin_audit_reproducible.zip!61:reinin_audit/audit/independent_archive/package_protocol/replay/catalogue.json`; `agent-researches/reinin_audit_reproducible.zip!76:reinin_audit/audit/independent_archive/replay/catalogue.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!8:calculation/catalogue.json`; `agent-researches/reinin_audit_reproducible.zip!198:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/catalogue.json`
- D0073 `4254c38e790bfd5a70cc55473aa81f2c146f8c86a5d1efe6d93aafda8199de5c`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!60:SHA256SUMS.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/SHA256SUMS.json`
- D0074 `43633e141becc2278e2e307cdda2a33145ed0c19ff7a83fefa865620e2017e1e`: `agent-researches/socion-braces.zip!19:log`; `agent-researches/socion-research.zip!31:socion-braces/log`
- D0075 `44e1d63746c8c890ca3d2c622743bf495614d217c93b425959752cf1a42b5b07`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip!2:socionics-model-theory.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory.md`
- D0076 `451375904630afdf94f2ed4174597dd6710d3434fe11d5f5089d7d049b16cb68`: `agent-researches/reinin_audit_reproducible.zip!46:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01b-gulenko-newman.md`; `agent-researches/reinin_audit_reproducible.zip!112:reinin_audit/audit/repository/formalization/base/01b-gulenko-newman.md`; `agent-researches/reinin_audit_reproducible.zip!159:reinin_audit/research_sources/repository/formalization/base/01b-gulenko-newman.md`
- D0077 `45e5c8d3ae1a446c4ffa2a917bd6d3ec83d29d0641ac1b8e04abee11d37ea2f3`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!38:research_work/full_input_manifest.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/full_input_manifest.json`
- D0078 `4631e4c42fa99e6280538e16353cec9bf8a8c88df01eb45c20244f88f2265516`: `agent-researches/2026-09-09_new-systems_invariants.md`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!10:new-system-invariants/report.md`
- D0079 `4792e52bfe2b443a0ca37891c4a0be3bddc8f5ea13f46b6c64320c46d9790b4d`: `agent-researches/2026-09-25-orbit-kernels.zip!10:baseline-results/subgroups.csv`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!14:results/subgroups.csv`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!8:2026-09-28-classification-status/baseline-results/subgroups.csv`
- D0080 `47ab3f5d67d776551ef39bbe7f7724f087e42e77e53b5154535ca67de6df04ac`: `agent-researches/socion-braces.zip!15:classes.json`; `agent-researches/socion-research.zip!27:socion-braces/classes.json`
- D0081 `47ca45feb5d8a615cfb3648deb446d3c98741b33afd26f55df998d795b5f02e2`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!35:research_work/atoms.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/atoms.json`
- D0082 `480fd99f85aa8c8fe058ffdee6e39ffc60d7fc7d0faa74f5e05aa1f478b6f201`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИИ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИИ_0.json`
- D0083 `4a607eeae211ad7ba26cdd8c2534a2ff25d56bbda31d9ba20601366837e362be`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/arp-orders-calculations.zip!4:arp-orders/arp-orders-jung-basis.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/arp-orders-jung-basis.md`
- D0084 `4b74cb7c96c51f7699102ec453f6c8afc3afcc4221f14882c545c670c4536dad`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip!0:teoriya-spleteniya/2026-09-14-teoriya-spleteniya.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-14-teoriya-spleteniya.md`
- D0085 `4c9e5976c3d01646562ef306c92fc493fb6bfa7992d2c4fa875cf7c04b42359a`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!6:tencer-minaev-audit/catalogue.json`; `agent-researches/tencer-minaev-audit/catalogue.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!6:tencer-minaev-audit/catalogue.json`
- D0086 `4d332e6afe676a52e99a6aa0ee366649e350a86e8b8e341ae81602261d9c61fa`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!44:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/verification_log.txt`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!18:torus_socionics_analysis/outputs/verification_log.txt`
- D0087 `4d7097d8a7725f82dfa6717c7192ca398ca591b51f199af7f979f48932fa86d3`: `agent-researches/2026-09-08_model-a_2-cocycle.md`; `agent-researches/reinin_audit_reproducible.zip!139:reinin_audit/research_sources/repository/agent-researches/2026-09-08_model-a_2-cocycle.md`
- D0088 `4dd1d0e4776510133d6cedf5585a4f60d10131f8af6060b4d4fde3490ecbb83d`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!58:README.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/README.md`
- D0089 `4dd80ee19d2361eddec686fa2a8c5d3dbfcbcba8052407d09344fc78ddb9a968`: `agent-researches/2026-09-09_model-a_automorphisms_orbits (1).md`; `agent-researches/2026-09-09_model-a_automorphisms_orbits.md`; `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!2:REPORT.md`
- D0090 `4e645778ef7b40b45f5da83d42b322ad0c648331e19a4c04b052b466a68a98db`: `agent-researches/reinin_audit_reproducible.zip!86:reinin_audit/audit/independent_archive/results/independent_results.json`; `agent-researches/reinin_audit_reproducible.zip!209:reinin_audit/validation/audit/independent_archive/results/independent_results.json`
- D0091 `4e8f9d2048caa9febad587c43e4256062f8986b469da8370c62c0f9548391ad9`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!27:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/conditional_function_pairs.csv`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!1:torus_socionics_analysis/data/conditional_function_pairs.csv`
- D0092 `4f87dc4b442f96d5f8d0ddb83540b1213d3c2dfa587eac7a0464ca772f507c52`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!10:tencer-minaev-audit/pdf-header.tex`; `agent-researches/tencer-minaev-audit/pdf-header.tex`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!10:tencer-minaev-audit/pdf-header.tex`
- D0093 `503532cbbae55280a435a64ba32a47a5469945baed7d2f2192efe231c783373d`: `agent-researches/reinin_audit_reproducible.zip!42:reinin_audit/audit/independent_archive/extracted_sources/audits/octochotomy-source/remediation-v2/corrected.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!18:octochotomy-source/corrected.md`; `agent-researches/reinin_audit_reproducible.zip!257:reinin_audit/validation/reproduced/octochotomy-source/corrected.md`
- D0094 `5226d1244a37cee893aafbf804e6b2ccc9bef32642838fe766cae4ca261e9dbd`: `agent-researches/socion-affine-checks.zip!5:marked.json`; `agent-researches/socion-braces.zip!20:marked.json`; `agent-researches/socion-research.zip!9:socion-affine-checks/marked.json`; `agent-researches/socion-research.zip!32:socion-braces/marked.json`
- D0095 `524ead75e2ad466a633a0a1541edf78844eab772608947908e7452f7db64eccd`: `agent-researches/reinin_audit_reproducible.zip!52:reinin_audit/audit/independent_archive/integrity.json`; `agent-researches/reinin_audit_reproducible.zip!55:reinin_audit/audit/independent_archive/package_protocol/integrity.json`; `agent-researches/reinin_audit_reproducible.zip!192:reinin_audit/validation/audit/independent_archive/new_package_protocol/integrity.json`
- D0096 `5336bf11cdb2887639a8683fae3747b909d68b3dc0f0abd63989839fef6c5031`: `agent-researches/socion-braces.zip!9:SHA256.txt`; `agent-researches/socion-research.zip!21:socion-braces/SHA256.txt`
- D0097 `53544b54316668e2d05b89449e2966c75fb297434cdc023d5a5430f2ac8476fb`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!40:research_work/tables/blocks.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/blocks.csv`
- D0098 `559da7687d313e8b232a174166a74b8b07f76febc26a137573bd4c1ee08b4dfd`: `agent-researches/socion-research.zip!43:translations/check.py`; `agent-researches/translations.zip!1:check.py`
- D0099 `58c6ae378d00696a3542072ee65cc6c416110c7b3b1bc0b47343ac8a4735321b`: `agent-researches/2026-09-08_trait-systems_computations.zip!12:results/run.log`; `agent-researches/2026-09-08_trait-systems_computations.zip!14:results/systems_summary.json`
- D0100 `59e09ca22d9dd8ccc5f2c51d78aec7d8fbcb938854958eb21efbc06876e1b6b8`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!11:research_work/.codex-upload-2fa897d46d0e4b43b7c47942e54a09d5.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-2fa897d46d0e4b43b7c47942e54a09d5.clean.txt`
- D0101 `5a927558a87bafabb04e007df94417921c51875f5bc31f6eabbc1bdf9e26c5ef`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-19_visual_group_theory_socionics_bundle.zip!0:2026-09-19_visual_group_theory_socionics_report.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-19_visual_group_theory_socionics_report.md`
- D0102 `5aa5cc6ae8668d0cddd61d4c9435332bf92259558c455a2bcf61a0cd9c290c48`: `agent-researches/2026-09-08_waffle-systems_computations.zip!22:results/system_index.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip!21:results/source_systems.json`
- D0103 `5ab9ffda5bb417b42eab4e41128ae918ae5400041c7a66751131e0181b975ebf`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!4:project_sources/05-oktohotomii.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/05-oktohotomii.md`; `agent-researches/2026-09-28-tetrad-classification.zip!28:2026-09-28-tetrad-classification/originals/04-oktohotomii.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!24:superego-cocycle/sources/04-oktohotomii.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!21:octochotomy-source/original.md`; `agent-researches/reinin_audit_reproducible.zip!260:reinin_audit/validation/reproduced/octochotomy-source/original.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!15:octochotomies-audit/sources/05-oktohotomii.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!7:sources/05-oktohotomii.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/oktohotomii.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!22:tencer-minaev-audit/sources/.codex-upload-6f77ab2b01c24b2dbf05a07e99139d62`; `sources/primary/oktohotomii.md`
- D0104 `5bcf0904f63be284dd834fc7da4cf3ee77409abfdfe748c20f21988bd65cd0fc`: `agent-researches/2026-09-24-subgroup-actions.md`; `agent-researches/reinin_audit_reproducible.zip!147:reinin_audit/research_sources/repository/agent-researches/2026-09-24-subgroup-actions.md`
- D0105 `5be5cc33b0a59056ecc301b189e464f3a4edcf9184b21124a662bb17657f290a`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!34:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/04_reinin_minaiev_blue.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!8:torus_socionics_analysis/inputs/04_reinin_minaiev_blue.png`
- D0106 `5c6c368cfa8c6ec1d47c8fc0030d14a6f6a38f93c3c14018e9ef7fed399cd865`: `agent-researches/reinin_audit_reproducible.zip!47:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/02-generations-and-invariant-formulas.md`; `agent-researches/reinin_audit_reproducible.zip!113:reinin_audit/audit/repository/formalization/base/02-generations-and-invariant-formulas.md`; `agent-researches/reinin_audit_reproducible.zip!160:reinin_audit/research_sources/repository/formalization/base/02-generations-and-invariant-formulas.md`
- D0107 `5c6db5cd8673f9cc35d533024a5c8f4cfe56d829adad9334619fbef5cffa0ffb`: `agent-researches/socion-braces.zip!26:run.py`; `agent-researches/socion-research.zip!38:socion-braces/run.py`
- D0108 `5f95ffa211731de289fad29bc3501714295ff33999b9c553d92548ce60cdc59b`: `agent-researches/2026-09-15-dual-tetrachotomies.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-15-dual-tetrachotomies-computations.zip!0:2026-09-15-dual-tetrachotomies/2026-09-15-dual-tetrachotomies.md`
- D0109 `6012739ce225be2c423c9e2f68ad1992d18586cdbdbcce590168d1f032b1c505`: `agent-researches/2026-09-30-pc-rz-additional-tacts.md`; `agent-researches/pc-rz-additional-tacts.zip!0:2026-09-30-pc-rz-additional-tacts.md`
- D0110 `60e1ec1ac3b16153c5edabb77079d48d9ece38976fa79e3e8e6f1f40973b6a18`: `agent-researches/2026-09-25-orbit-kernels.zip!8:baseline-results/permutations.json`; `agent-researches/2026-09-28-tetrad-classification.zip!19:2026-09-28-tetrad-classification/data/permutations.json`; `agent-researches/2026-09-29-dichotomy-formalization.zip!6:2026-09-29-dichotomy-formalization/data/permutations.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!12:results/permutations.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!6:2026-09-28-classification-status/baseline-results/permutations.json`
- D0111 `6142f2fd117200078fd4d6b355276c8361c4fa0313a0d922e6269347bfdab10e`: `agent-researches/2026-09-28-tetrad-classification.zip!16:2026-09-28-tetrad-classification/data/klassifikaciya-tetrahotomij-po-formulam.md`; `agent-researches/2026-09-28-tetrad-classification.zip!35:2026-09-28-tetrad-classification/originals/klassifikaciya-tetrahotomij-po-formulam.md`; `agent-researches/reinin_audit_reproducible.zip!50:reinin_audit/audit/independent_archive/extracted_sources/sources/primary/klassifikaciya-tetrahotomij-po-formulam.md`; `agent-researches/reinin_audit_reproducible.zip!169:reinin_audit/research_sources/repository/sources/primary/klassifikaciya-tetrahotomij-po-formulam.md`; `sources/primary/klassifikaciya-tetrahotomij-po-formulam.md`
- D0112 `6261fe25b81eb70bfe5b2dc21d670b332fb02fe830314b510d56fc052b594760`: `agent-researches/2026-09-25-orbit-kernels.zip!25:results/input_sha256.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!24:2026-09-28-classification-status/results/input_sha256.json`
- D0113 `63269ebcbbeae613c357728a7e3853fee1c8b4184d0e3f613ca08efbd17d3d14`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!51:research_work/tables/source_errors.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/source_errors.csv`
- D0114 `63447a47b7ab29bf9e0b72782d5d5c5abeca38ef8915420ade7e5f452685e8bb`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!34:research_work/verification_results.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verification_results.json`
- D0115 `6498273927245c6ce37d26cbe711185828e7b15f441af11fa81de8ebba309a49`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!31:tetrad-source/baseline-corrected.md`; `agent-researches/reinin_audit_reproducible.zip!267:reinin_audit/validation/reproduced/tetrad-source/baseline-corrected.md`
- D0116 `64ac625e8d4d4003a022a21e0d78b1f2feb70d2352fcff71c6d0f44a8f628517`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!36:tetrad-source/original.md`; `agent-researches/reinin_audit_reproducible.zip!272:reinin_audit/validation/reproduced/tetrad-source/original.md`; `sources/primary/4-svezhak.md`
- D0117 `64c64c31fa378c4a471ed0338e964658e9e9142e3c35c0db1f45668b12bf7e35`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!8:project_sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!24:research_work/09-tencer-minaev-and-reinin-dichotomies-formulae.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/09-tencer-minaev-and-reinin-dichotomies-formulae.md.clean.txt`; `agent-researches/2026-09-28-tetrad-classification.zip!32:2026-09-28-tetrad-classification/originals/08-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!28:superego-cocycle/sources/08-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/socion-braces.zip!0:08-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/socion-research.zip!12:socion-braces/08-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!11:sources/09-tencer-minaev-and-reinin-dichotomies-formulae.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/tencer-minaev-and-reinin-dichotomies-formulae.md`; `sources/primary/tencer-minaev-and-reinin-dichotomies-formulae.md`
- D0118 `65b286816199586298cf795459fb108c03d3dd7695fd84904ef510dd72dddb83`: `agent-researches/2026-10-02_hadamard-layouts-computations.zip!5:hadamard-layouts/report.md`; `agent-researches/2026-10-02_hadamard-superego-process-layouts.md`
- D0119 `66729c7c03a39781976034103fa25fc2b6f09591f11f8e92622675a50531879d`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!49:research_work/tables/relative_operators.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/relative_operators.csv`
- D0120 `66b2d28dab9d65914014c9b59dfc7ba80c43b7ac277e04b6f83cfde5d1f486cc`: `agent-researches/reinin_audit_reproducible.zip!155:reinin_audit/research_sources/repository/agent-researches/tetrad-invariants-positivism-questimity.md`; `agent-researches/tetrad-invariants-positivism-questimity.md`
- D0121 `6741da69bae596efd60ae98f72693315d63728ad62a7c2b902c9232b40543c87`: `agent-researches/formalizaciya-sistemy-gulenko-nyumana.md`; `agent-researches/reinin_audit_reproducible.zip!154:reinin_audit/research_sources/repository/agent-researches/formalizaciya-sistemy-gulenko-nyumana.md`
- D0122 `67f8e4e41c5a81be30318ff6be1ed297d051a86581f6996108e6da61ecf5ed1b`: `agent-researches/94B5B98182B2B88F_E8_BE82B2B582_9CB8BDB0B5B283.pdf`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Действия_E8_ответ_Минаеву.pdf`
- D0123 `6a31bc2ac4f98cf7c6b2be3ae971bb7132e9c202976516602dcebd0682666fe9`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!43:research_work/tables/models.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/models.csv`
- D0124 `6b9311d0d849e9f1e791cdff922e5740bd7af88008a38e9587d4f89a4841d109`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!29:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/ito_permutations.json`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!3:torus_socionics_analysis/data/ito_permutations.json`
- D0125 `6bc839aa1259b49ed332651ac8fab03c09466042ea38af4a3340da9a86b7d86a`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛИ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭИ_0.json`
- D0126 `6caea292d8e27ce422006672beebd67d1934fc091402b0e7f5b8541ea59ee93b`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!33:research_work/source_audit.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/source_audit.json`
- D0127 `6d4cdf924e8b6fe2cf827f647ca740148e2e8b4c44ea31578dbea46cbd403417`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!45:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/requirements.txt`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!19:torus_socionics_analysis/requirements.txt`
- D0128 `6faa293a8687fe80ebd7d6c673880d9244287f291b6fbd62d2b30051f800881e`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!48:research_work/tables/reinin.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/reinin.csv`
- D0129 `6fe186314479aa49beee9078f93adb0babdb0dc478b049554530e0369c7dc4d7`: `agent-researches/2026-09-28-tetrad-classification.zip!10:2026-09-28-tetrad-classification/data/07-formuly-dihotomij-arp.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!4:2026-09-29-dichotomy-formalization/data/author-formulae.md`
- D0130 `702a2e8f8b6a38f8510fc7d9ba84eca12951e3db0b1ce7d3004d5b995d4fc0f2`: `agent-researches/2026-09-25-orbit-kernels.zip!17:data/classification.md`; `agent-researches/2026-09-28-tetrad-classification.zip!24:2026-09-28-tetrad-classification/data/классификация разбиений и подгрупп.md`; `agent-researches/2026-09-28-tetrad-classification.zip!36:2026-09-28-tetrad-classification/originals/классификация разбиений и подгрупп.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!5:data/classification.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!16:2026-09-28-classification-status/data/classification.md`; `sources/primary/классификация разбиений и подгрупп.md`
- D0131 `718ccf7380a192bf59c6399a1bcbb01108310780b15e59347baa4d27881b05e8`: `agent-researches/2026-10-02_hadamard-layouts-computations.zip!4:hadamard-layouts/extract_inputs.py`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!3:superego-cocycle/extract_inputs.py`
- D0132 `73f4e0903ac34aa4d44f8bb4cafaca846fe2af1b15472d47a93123cc96c9dca9`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!20:research_work/05-oktohotomii.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/05-oktohotomii.md.clean.txt`
- D0133 `74a1750c9a02b4610e4b885cefdcbbb262cf8d632202dc2400fa81950aecc7c5`: `agent-researches/socion-braces.zip!22:mixed_full.json`; `agent-researches/socion-research.zip!34:socion-braces/mixed_full.json`
- D0134 `754f9f5a4cd2d3103a792da49f15e599aa633f301a6910fb70248b7e577eb91a`: `agent-researches/socion-braces.zip!24:pi.bin`; `agent-researches/socion-research.zip!36:socion-braces/pi.bin`
- D0135 `793a4342440fbfcacf051f8beebc2a765a03f71d9682ad130016317510029eef`: `agent-researches/2026-09-25-orbit-kernels.zip!7:baseline-results/multiplication.json`; `agent-researches/2026-09-28-tetrad-classification.zip!18:2026-09-28-tetrad-classification/data/multiplication.json`; `agent-researches/2026-09-29-dichotomy-formalization.zip!5:2026-09-29-dichotomy-formalization/data/multiplication.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!11:results/multiplication.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!5:2026-09-28-classification-status/baseline-results/multiplication.json`
- D0136 `796516f8b05b23a750a32c9e2507ea52a4a4664c1f3d159a5c5ca7d8ae1c259f`: `agent-researches/reinin_audit_reproducible.zip!19:reinin_audit/audit/core_results/all_bijections.jsonl.gz`; `agent-researches/reinin_audit_reproducible.zip!184:reinin_audit/validation/audit/core_results/all_bijections.jsonl.gz`
- D0137 `796e8d46c320a7b4618ec7338f6e73f023f022d490d3adbcb38f5888d5a86522`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!9:upload/Pasted markdown.md`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!25:research_work/Pasted markdown.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/Pasted markdown.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/upload/Pasted markdown.md`
- D0138 `79b482f23e328368a45b003174f41e9eaebf5990ad5b056386f97d48552a57b7`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!6:socionics_actions/figures/prism_orbits.png`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/prism_orbits.png`
- D0139 `79bcc1427a6c5bde9925d50ed3a5b8e45ef4274950b5a37ce179cde74123e349`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!22:octochotomy-source/prepare_octochotomy_remediation.py`; `agent-researches/reinin_audit_reproducible.zip!261:reinin_audit/validation/reproduced/octochotomy-source/prepare_octochotomy_remediation.py`
- D0140 `7ac9772fe7ad5df99d3ba131bafbba60211d8af967515b7e6af4808cd5f3a2b1`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!5:tencer-minaev-audit/build_report.py`; `agent-researches/tencer-minaev-audit/build_report.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!5:tencer-minaev-audit/build_report.py`
- D0141 `7b6282f855e23ebe9d27b5ba3b8e7d0030f61cf216510fac665b8b896a06ca9a`: `agent-researches/socion-braces.md`; `agent-researches/socion-braces.zip!27:socion-braces.md`; `agent-researches/socion-research.zip!39:socion-braces/socion-braces.md`
- D0142 `7ba1178010d926c0f342327c006a6408bae1e227884e625b5c02bcf367616fd7`: `agent-researches/reinin_audit_reproducible.zip!173:reinin_audit/research_sources/repository/sources/primary/sootvetstvie-formul-arp-tmp.md`; `sources/primary/sootvetstvie-formul-arp-tmp.md`
- D0143 `7c0879c07c9c502774e4143517ce918fe790a859a19247478a2c3544ccab955f`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!27:research_work/audit_sources.py`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/audit_sources.py`
- D0144 `7c660e4f18def555df2879782f706ce8b94b80d6ed825778c04acdf7962b7566`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!40:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/mental_vital.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!14:torus_socionics_analysis/outputs/mental_vital.png`
- D0145 `7cb0166646ebb3a2c12fac1f32a4bea41bcb6ce0fda9137472fcf2a637bb30f9`: `agent-researches/socion-braces.zip!11:actions.json`; `agent-researches/socion-research.zip!23:socion-braces/actions.json`
- D0146 `7d89c9ccb3967963bfb8a3885ccaee4a33e7d24818962a4fba2e4a182d7a3421`: `agent-researches/2026-09-25-orbit-kernels.zip!21:results/all_orbit_profiles.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!20:2026-09-28-classification-status/results/all_orbit_profiles.json`
- D0147 `7dffba3c748d96fbc5f0c64260d6c47b3b25ebaa6a1ceba9e5f3d7eea8c1145a`: `agent-researches/socion-braces.zip!6:H2.json`; `agent-researches/socion-research.zip!18:socion-braces/H2.json`
- D0148 `7ece175bfecb37297a1ce4495b425f86035b25a787046e8acd47a0f08792e2d8`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!55:research_work/compute_final_run.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/compute_final_run.txt`
- D0149 `7eeb4cef7768ff8b42ce3af644f05c28c991dbf63f3a993e1b15754fcf53efed`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!31:research_work/normalized_data.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/normalized_data.json`
- D0150 `806693c9be6701b514662a5521c83a0406e1597513d5164893752e6e4cc4abee`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!3:socionics_actions/╨í╤é╨░╤é╤î╤Å_╨┤╨▓╨░_╨┤╨╡╨╣╤ü╤é╨▓╨╕╤Å_╨│╤Ç╤â╨┐╨┐╤ï_╨ÿ╨ó╨₧.md`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/Статья_два_действия_группы_ИТО.md`; `agent-researches/Статья_два_действия_группы_ИТО.md`
- D0151 `8086c94e3e7891e2c52e4f9b813c3c22e223734abcadc94b45ec776882f63122`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!50:research_work/tables/source_all_formulas.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/source_all_formulas.csv`
- D0152 `80906610c362034afb7a1778f9329e9dd6b2403700b77f468518c6206c1faf57`: `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!34:results/table_automorphisms1024.json`; `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!13:invariant-completeness/inputs/table_automorphisms1024.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!9:new-system-invariants/inputs/table_automorphisms1024.json`
- D0153 `82bd59a3177427f5e364d992e4cc76211b1286d3becc8a8ea8a022b132f7faab`: `agent-researches/2026-09-29-dichotomy-formalization.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!0:2026-09-29-dichotomy-formalization/2026-09-29-dichotomy-formalization.md`; `agent-researches/reinin_audit_reproducible.zip!151:reinin_audit/research_sources/repository/agent-researches/2026-09-29-dichotomy-formalization.md`
- D0154 `831e8e3c1792f5c04027615a895a515f808208fea9067358cb3aabc4a3b7effc`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!1:tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf`; `agent-researches/tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!1:tencer-minaev-audit/2026-09-07-tencer-minaev-invariants.pdf`
- D0155 `8500df53be413124252ee3db7162c2b4b6645e6f49cd30bf8e5fbb44281cb45a`: `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip!0:spletenie-2026-09-15/2026-09-15-spletenie-mental-i-tor.md`; `agent-researches/2026-09-15-spletenie-mental-i-tor.md`; `agent-researches/reinin_audit_reproducible.zip!145:reinin_audit/research_sources/repository/agent-researches/2026-09-15-spletenie-mental-i-tor.md`
- D0156 `85a3917a3d0fdc5b25df169d319e3732edf3f99fd03921245474b337d0caf8c5`: `agent-researches/torus_minaiev_reinin_extended_analysis.md`; `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!52:torus_minaiev_reinin_extended/torus_minaiev_reinin_extended_analysis.md`
- D0157 `86160a164a0604d2e32412fadf7733956b2ac59c474b9d82a9a0fb6b6a8696e8`: `agent-researches/reinin_audit_reproducible.zip!25:reinin_audit/audit/formula_architecture/literal_equivariance_results.json`; `agent-researches/reinin_audit_reproducible.zip!188:reinin_audit/validation/audit/formula_architecture/literal_equivariance_results.json`
- D0158 `86f195452c86651d1e5c22f3a08fcb8ac74d253ee328fc2e2f1a3a37c9fefb9b`: `agent-researches/socion-research.zip!45:translations/structures.csv`; `agent-researches/translations.zip!3:structures.csv`
- D0159 `878ea2f3c8716ab4c33c514cff7b5b5351d315ce7638c15a3f96e97e9c303c74`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!2:project_sources/03-markdown-.md`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!18:research_work/03-markdown-.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/03-markdown-.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/03-markdown-.md.clean.txt`; `agent-researches/2026-09-08_trait-systems_computations.zip!4:inputs/model_a_source.md`; `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/markdown таблицы.md`; `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!10:inputs/project_tables.md`; `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!11:invariant-completeness/inputs/project_tables.md`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!7:new-system-invariants/inputs/project_tables.md`; `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip!5:spletenie-2026-09-15/source-tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!14:octochotomies-audit/sources/03-markdown-.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip!8:inputs/project_tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!12:joint-formulas/inputs/project_tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip!5:teoriya-spleteniya/source-tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-15-dual-tetrachotomies-computations.zip!7:2026-09-15-dual-tetrachotomies/inputs/tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!5:sources/03-markdown-.md`
- D0160 `87a69c4a653f2778e2f07d06236f74daf6b8f54f69cc547e55d3b82fb02ca9d5`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!11:socionics_actions/verify_orbits.py`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/verify_orbits.py`
- D0161 `8aae6b51040cbc9dd46831a83b42554134df92b75f2aadb5abd8a66e305e9b4a`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!45:research_work/tables/partition_orbits.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/partition_orbits.csv`
- D0162 `8adcb1138be37e0cd1724020bef57e653583631ad5cb30168ea511d2cc6e2d7e`: `agent-researches/socion-braces.zip!12:all_four.json`; `agent-researches/socion-research.zip!24:socion-braces/all_four.json`
- D0163 `8d430e60c94f521cc575b0b137bf8776a7d5d62a0dfbdb7f661454a69ef353f4`: `agent-researches/2026-09-25-orbit-kernels.zip!11:baseline-results/subgroups.json`; `agent-researches/2026-09-28-tetrad-classification.zip!20:2026-09-28-tetrad-classification/data/subgroups.json`; `agent-researches/2026-09-29-dichotomy-formalization.zip!7:2026-09-29-dichotomy-formalization/data/subgroups.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!15:results/subgroups.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!9:2026-09-28-classification-status/baseline-results/subgroups.json`
- D0164 `8eee055ab449be323ade2b1aeac3c0afb68b12119e3d19e5929950b292fdbc4d`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!4:tencer-minaev-audit/build_pdf.py`; `agent-researches/tencer-minaev-audit/build_pdf.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!4:tencer-minaev-audit/build_pdf.py`
- D0165 `9005c5c94207952b55c1287ff50e4e5c6dc993326fc10e1beafd8ce4ec06b260`: `agent-researches/2026-10-01_8T9-permutation-passport.zip!4:2026-10-01_8T9-permutation-passport/notes/arp4_audit_2026-09-30.md`; `agent-researches/arp4-proverka-i-ispravleniya.zip!4:proverka-formul-4-pokoleniya.md`; `agent-researches/proverka-formul-4-pokoleniya.md`
- D0166 `9090ef8d9143de4eac10f0879840f4ab3f20ba6e0c12dc2f65ec930731372ed3`: `agent-researches/arp4-proverka-i-ispravleniya.zip!5:chernovik-logicheskaya-formalizatsiya-arp-ispravleno.md`; `agent-researches/chernovik-logicheskaya-formalizatsiya-arp-ispravleno.md`
- D0167 `912c92c4334023367982ee675ca448a5da9bdd19201b7324cd1dbad3a009d779`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!49:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/04_plot_reconstructed_fields.py`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!23:torus_socionics_analysis/scripts/04_plot_reconstructed_fields.py`
- D0168 `923b1436a70e0127f050573a19b7e4ff8bec92abd3e90e8ab4d3978ebe163f88`: `agent-researches/2026-09-25-orbit-kernels.zip!31:src/recompute_baseline.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!30:2026-09-28-classification-status/src/recompute_baseline.py`
- D0169 `92f80485da50f096f4094668db9a36be735e75c468e59adeef05c14f8fbea5f0`: `agent-researches/2026-09-25-orbit-kernels.zip!18:data/tables.md`; `agent-researches/2026-09-28-tetrad-classification.zip!12:2026-09-28-tetrad-classification/data/09-markdown-1-.md`; `agent-researches/2026-09-28-tetrad-classification.zip!33:2026-09-28-tetrad-classification/originals/09-markdown-1-.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!8:2026-09-29-dichotomy-formalization/data/tables.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!13:2026-09-29-dichotomy-formalization/originals/tables.md`; `agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip!5:project_sources/09-markdown-1-.md`; `agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip!7:research_8t9_2026-09-29/source/markdown_tables.md`; `agent-researches/2026-10-01_8T9-permutation-passport.zip!37:2026-10-01_8T9-permutation-passport/input/markdown_tables.md`; `agent-researches/2026-10-02_hadamard-layouts-computations.zip!10:hadamard-layouts/sources/09-markdown-1-.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!29:superego-cocycle/sources/09-markdown-1-.md`; `agent-researches/2026-10-27_harmonic_analysis_socionics.zip!4:source_tables.md`; `agent-researches/arp4-proverka-i-ispravleniya.zip!2:source-tables.md`; `agent-researches/pc-rz-additional-tacts.zip!2:source-tables.md`; `agent-researches/reinin_audit_reproducible.zip!34:reinin_audit/audit/groups_cocycles/inputs/primary_tables.md`; `agent-researches/reinin_audit_reproducible.zip!51:reinin_audit/audit/independent_archive/extracted_sources/sources/primary/markdown таблицы.md`; `agent-researches/reinin_audit_reproducible.zip!116:reinin_audit/audit/repository/sources/primary/markdown таблицы.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!38:tetrad-source/primary-models.md`; `agent-researches/reinin_audit_reproducible.zip!171:reinin_audit/research_sources/repository/sources/primary/markdown таблицы.md`; `agent-researches/reinin_audit_reproducible.zip!274:reinin_audit/validation/reproduced/tetrad-source/primary-models.md`; `agent-researches/socio_class_invariants_verification.zip!1:markdown таблицы(1).md`; `agent-researches/socion-affine-checks.zip!6:09-markdown-1-.md`; `agent-researches/socion-braces.zip!1:09-markdown-1-.md`; `agent-researches/socion-research.zip!2:socion-affine-checks/09-markdown-1-.md`; `agent-researches/socion-research.zip!13:socion-braces/09-markdown-1-.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!6:data/tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!17:2026-09-28-classification-status/data/tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/degree16-block-systems-computations.zip!3:project_sources/09-markdown-1-.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/minaev_E8_algebra_package.zip!3:source_tables.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip!2:baseline/sources/09-markdown-1-.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip!4:sources/09-markdown-1-.md`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!4:socionics_actions/source_tables.md`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/source_tables.md`; `formalization/equivariant-8T9/project_sources/09-markdown-1-.md`; `sources/primary/markdown таблицы.md`
- D0170 `936295a511cd1df1b85076dd03d43af29f107444e0045bd6bf0efd4358de6b5e`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!7:socionics_actions/figures/socionics_group_actions.svg`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/socionics_group_actions.svg`
- D0171 `94ce7af6fc34027ea6b197205503d48170190c3cb7714ed93683bc7ed695ea6e`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip!1:baseline/results.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip!1:results.json`
- D0172 `97483e20a323fd39d56c5f3f856c1ee077f7e3586c0de668f3b72fbe9c6ab56d`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!14:joint-formulas/report.md`
- D0173 `97c08f04957e14f4d16829027f5398304c2a4e2f4e4a5748ad85971bcbed44eb`: `agent-researches/reinin_audit_reproducible.zip!49:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/03-xnor-components.md`; `agent-researches/reinin_audit_reproducible.zip!115:reinin_audit/audit/repository/formalization/base/03-xnor-components.md`; `agent-researches/reinin_audit_reproducible.zip!162:reinin_audit/research_sources/repository/formalization/base/03-xnor-components.md`
- D0174 `986257c82bee4173b443477d07e9cbb2577bb608752ed44e95477a60c54a790c`: `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip!7:spletenie-2026-09-15/verify_base.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip!6:teoriya-spleteniya/verify.py`
- D0175 `98df73c0e406929de07d0a99b9533d1cc162daad557bc8fb102331e4d129fbf7`: `agent-researches/8T9_orbitals_association_scheme.md`; `agent-researches/8T9_orbitals_association_scheme_computations.zip!0:8T9_orbitals_association_scheme.md`
- D0176 `99978e1ece668a7aac1dd9e9072bde56091cc3be35eb2b9e139dca1a20b631be`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!17:tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!17:tencer-minaev-audit/sources/.codex-upload-0ef26f656b794715ab92c2f650df8d59`
- D0177 `99d972758bf1a6f2e4da82ba736bb36acef572aa3857c81b28e8397d91151087`: `agent-researches/reinin_audit_reproducible.zip!57:reinin_audit/audit/independent_archive/package_protocol/replay/audit_base_tables.py`; `agent-researches/reinin_audit_reproducible.zip!72:reinin_audit/audit/independent_archive/replay/audit_base_tables.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!4:calculation/audit_base_tables.py`; `agent-researches/reinin_audit_reproducible.zip!194:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_base_tables.py`
- D0178 `99dde374ac7b92f649fb818fc866506fff99a0cf7254983f9a17bcb16f8ce107`: `agent-researches/2026-10-02_hadamard-layouts-computations.zip!3:hadamard-layouts/data/tables_raw.json`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!2:superego-cocycle/data/tables_raw.json`
- D0179 `9af1e23adb13a10438cdc1c4231aa30e1ac7a32182ff956f99b9c7b10fea6f30`: `agent-researches/socion-affine.md`; `agent-researches/socion-research.zip!11:socion-affine-checks/socion-affine.md`
- D0180 `9b43499bab38eaa01f2ac59934326f5348774b9dbd32775fb408932ba6031320`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!50:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/run_all.py`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!24:torus_socionics_analysis/scripts/run_all.py`
- D0181 `9b74f7c864ba46d2d776120e0200c45f3c5d956ca22034c463a557fc473bdcc6`: `agent-researches/socion-affine-checks.zip!1:Reinin.json`; `agent-researches/socion-braces.zip!8:Reinin.json`; `agent-researches/socion-research.zip!4:socion-affine-checks/Reinin.json`; `agent-researches/socion-research.zip!20:socion-braces/Reinin.json`
- D0182 `9c719c489bb656dc4dad742ec8e34e0cf0b92314823cff4deec115219be1795d`: `agent-researches/socion-affine-checks.zip!8:TM.json`; `agent-researches/socion-braces.zip!10:TM.json`; `agent-researches/socion-research.zip!5:socion-affine-checks/TM.json`; `agent-researches/socion-research.zip!22:socion-braces/TM.json`
- D0183 `9c902727b59b553a74cf77e40272ac0c4d672754bf7c679bc52a73c273619137`: `agent-researches/socion-braces.zip!18:hyperplanes.json`; `agent-researches/socion-research.zip!30:socion-braces/hyperplanes.json`
- D0184 `9d8c4d2699d2cfb5f892e3be88bcf7f72cc0e4cc7e195ed722b6a116f84a6d43`: `agent-researches/2026-09-08_trait-systems_computations.zip!5:inputs/models.txt`; `agent-researches/2026-09-08_waffle-systems_computations.zip!6:inputs/models.txt`; `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!8:inputs/models.txt`; `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!8:invariant-completeness/inputs/models.txt`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!5:new-system-invariants/inputs/models.txt`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip!7:inputs/models.txt`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!8:joint-formulas/inputs/models.txt`
- D0185 `9e2ef540b023d7a12b8d09ecc30ad989f955919c25cf748c5be6fada62bfef55`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!28:research_work/catalogue.py`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue.py`
- D0186 `9fb333d86303ee1920723788cc290047460e28ba0998c351ac896731b837c2c2`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!37:tetrad-source/prepare_tetrachotomy_release.py`; `agent-researches/reinin_audit_reproducible.zip!273:reinin_audit/validation/reproduced/tetrad-source/prepare_tetrachotomy_release.py`
- D0187 `a1263e1d447716d1c24ff96b65843561c85e020fef97400147d64723c771772c`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛИЭ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭИЭ_0.json`
- D0188 `a196d6a8d693b55f395200413bed7c42a08e5e24ffc709c38e3b2baeb51e3789`: `agent-researches/reinin_audit_reproducible.zip!60:reinin_audit/audit/independent_archive/package_protocol/replay/build_partition_classification.py`; `agent-researches/reinin_audit_reproducible.zip!75:reinin_audit/audit/independent_archive/replay/build_partition_classification.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!7:calculation/build_partition_classification.py`; `agent-researches/reinin_audit_reproducible.zip!197:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/build_partition_classification.py`
- D0189 `a19705818cbcb6742c05cc10c7dc210fc486fccf687de26aeb8719c6678052d8`: `agent-researches/instrument_matrix.html`; `agent-researches/reinin_audit_reproducible.zip!103:reinin_audit/audit/report/instrument_matrix.html`
- D0190 `a1ae958343772f5a411ce4cf070f1465fc7143322e01dd96a326440fddcd957a`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!20:octochotomy-source/manifest.json`; `agent-researches/reinin_audit_reproducible.zip!259:reinin_audit/validation/reproduced/octochotomy-source/manifest.json`
- D0191 `a2ce24b455914e87a5aefc9d19889e02c916bc75dd7d6f841026aee084b25ae9`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!26:research_work/compute.py`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/compute.py`
- D0192 `a35790b01c7682417d9e1f2e7d6ea4d1d26a958cb498949276d353436414e6fb`: `agent-researches/reinin_audit_reproducible.zip!89:reinin_audit/audit/independent_archive/reviewer_checks.json`; `agent-researches/reinin_audit_reproducible.zip!212:reinin_audit/validation/audit/independent_archive/reviewer_checks.json`; `agent-researches/reinin_audit_reproducible.zip!249:reinin_audit/validation/logs/review.stdout.txt`
- D0193 `a359c7ff4225b89d322c00a081db8d0782ea2e1f89ef1cfba8b1b270a0efc7a9`: `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!33:results/systems24.json`; `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!12:invariant-completeness/inputs/systems24.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!8:new-system-invariants/inputs/systems24.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!13:joint-formulas/inputs/systems24.json`
- D0194 `a36ed8c9b91fb329914c87e3f66104ae8ef631d8ef20aca7882214009560fbf5`: `agent-researches/2026-09-08_model-a_systems_interpretation.md`; `agent-researches/reinin_audit_reproducible.zip!140:reinin_audit/research_sources/repository/agent-researches/2026-09-08_model-a_systems_interpretation.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-08_model-a_systems_interpretation_computations.zip!2:REPORT.md`
- D0195 `a42fa78e3d2149f2274b9821692e41a82ba92fde49f275cc7375347c36da0a9c`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!36:research_work/matching_predicates.json`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/matching_predicates.json`
- D0196 `a4d7e41172cc22355357e403ba01eb641b549799c8e8ec8b68424504e9185724`: `agent-researches/torus_minaiev_reinin_analysis.md`; `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!51:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/torus_minaiev_reinin_analysis.md`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!25:torus_socionics_analysis/torus_minaiev_reinin_analysis.md`
- D0197 `a54c0b4d383d128ec86e1cf3908597ea61396316d2d676c550228f498398c924`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!33:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/03_minaiev_reinin_orange.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!7:torus_socionics_analysis/inputs/03_minaiev_reinin_orange.png`
- D0198 `a5646cbb43220a44e4c823e11de49ca50d66227deea398d02e8cd75b0bcd16d6`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!54:research_work/catalogue_final_run.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/catalogue_final_run.txt`
- D0199 `a5aaca7c0919bb587a6bc2a580e107a6b83ffe4d88a4a00a76bfa0c9f5696c31`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!17:octochotomy-source/change-ledger.json`; `agent-researches/reinin_audit_reproducible.zip!256:reinin_audit/validation/reproduced/octochotomy-source/change-ledger.json`
- D0200 `a64189b0617366f47e6633cbcd7d8a04e0341cbf84e280430251594d1b272d33`: `agent-researches/2026-10-02_superego-cocycle-computations.zip!30:superego-cocycle/sources/10-01b-gulenko-newman.md`; `agent-researches/socion-braces.zip!2:10-01b-gulenko-newman.md`; `agent-researches/socion-research.zip!14:socion-braces/10-01b-gulenko-newman.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip!3:baseline/sources/10-01b-gulenko-newman.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip!5:sources/10-01b-gulenko-newman.md`
- D0201 `a668be8813c7d36a9beb6174997f9eb860933bdfdae023967fe53701fdab794d`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!38:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/evaluatory_situational.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!12:torus_socionics_analysis/outputs/evaluatory_situational.png`
- D0202 `a87c0e321b1517dbf0ce8af9210416a0b028531acab48d48500c39fd479aa5d4`: `agent-researches/2026-09-08_waffle-systems_computations.zip!2:REPORT.md`; `agent-researches/2026-09-08_waffle-systems_pairings.md`
- D0203 `a97a95a31f8d71e65461bf56e4429a75a879b3af7e4c957b0963ff4548865e2f`: `agent-researches/2026-09-25-orbit-kernels.zip!28:results/run.log`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!27:2026-09-28-classification-status/results/run.log`
- D0204 `aa1e7a0aebb1ffda0a97d8d6679240efab05ba0c55ffdde9457377473f3a8098`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!15:tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!15:tencer-minaev-audit/sources/.codex-upload-03d1c9dc6d1c4e83b764bb6e9cceca5f`
- D0205 `aaaab5a01e3c3dad739e12883d1bae8478a4a2414c79de06a4bfa2891ea91186`: `agent-researches/2026-09-25-orbit-kernels.zip!4:baseline-results/dichotomies.json`; `agent-researches/2026-09-28-tetrad-classification.zip!14:2026-09-28-tetrad-classification/data/dichotomies.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!8:results/dichotomies.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!2:2026-09-28-classification-status/baseline-results/dichotomies.json`
- D0206 `ab27db5738ceb104692118dba880328bf8e0d5a597a2bcc4c8137d1592c87d68`: `agent-researches/reinin_audit_reproducible.zip!35:reinin_audit/audit/groups_cocycles/inputs/prompt.md`; `agent-researches/reinin_audit_reproducible.zip!180:reinin_audit/upload/reinin-formal-tools-deep-research-prompt.md`
- D0207 `ab931af39bdc0cead8bc6a3207186c63ebb4d2972bccf69cdc7bd3d3a3cd5934`: `agent-researches/2026-09-25-orbit-kernels.zip!22:results/checks.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!21:2026-09-28-classification-status/results/checks.json`
- D0208 `abf30f7596fe258781259c69c8c37474873456cf94bb64e929f49e04850fc0e9`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!0:2026-09-28-classification-status/2026-09-28-classification-status.md`
- D0209 `ac2763a1c507f9ba5939aae24116acebd7019db94bd9349849a06fa762981a60`: `agent-researches/reinin_audit_reproducible.zip!58:reinin_audit/audit/independent_archive/package_protocol/replay/audit_octochotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!73:reinin_audit/audit/independent_archive/replay/audit_octochotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!5:calculation/audit_octochotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!16:octochotomy-source/audit_octochotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!195:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/audit_octochotomy_source.py`; `agent-researches/reinin_audit_reproducible.zip!255:reinin_audit/validation/reproduced/octochotomy-source/audit_octochotomy_source.py`
- D0210 `b02596e1c0cc911d1ec09503dacb5a08d4f60d2242296a76dd9627dadaedc889`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!56:research_work/export_tables_final_run.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/export_tables_final_run.txt`
- D0211 `b04056b30bb516f262f38567f2addadd74e9ff84bd43c8f9e2c982bcc2f88067`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЛЭ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_СЭЭ_0.json`
- D0212 `b08d9d0d49e08b0545125a1a1f53e83e3c1cb2d89be9dc19243db2aaee59764e`: `agent-researches/2026-09-25-orbit-kernels.zip!14:baseline-results/tetrachotomies.json`; `agent-researches/2026-09-28-tetrad-classification.zip!22:2026-09-28-tetrad-classification/data/tetrachotomies.json`; `agent-researches/2026-09-29-dichotomy-formalization.zip!10:2026-09-29-dichotomy-formalization/data/tetrachotomies.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!18:results/tetrachotomies.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!12:2026-09-28-classification-status/baseline-results/tetrachotomies.json`
- D0213 `b117ba1a1432ac78c6e676a7e8645baf1ee65303db762e5dd0574b46a353b3de`: `agent-researches/2026-09-06-octochotomies.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!0:octochotomies-audit/2026-09-06-octochotomies.md`
- D0214 `b1891d6caf6803ccaa40f3e856c00694ffb85aa33987622e7c8a27bef8d7a998`: `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/Полная Формализация соционики.md`; `agent-researches/reinin_audit_reproducible.zip!176:reinin_audit/research_sources/repository/sources/primary/Полная Формализация соционики.md`; `sources/primary/Полная Формализация соционики.md`
- D0215 `b193df9f10a5e1a3f47de7fdfa333729bdd0db535386f27d1eea53af1c81f47d`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!42:research_work/tables/missing_pairs.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/missing_pairs.csv`
- D0216 `b279b7f45a71b13c6d468443946b8cc1be4edc0d7329ccbe67686ab15d758e67`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!32:tetrad-source/baseline-ledger.json`; `agent-researches/reinin_audit_reproducible.zip!268:reinin_audit/validation/reproduced/tetrad-source/baseline-ledger.json`
- D0217 `b2f8206b53bbeeb3f507553f3ee6ee96bf90c77e61f225abd523fd4619f530b6`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!31:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/01_torus_function_spectrums.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!5:torus_socionics_analysis/inputs/01_torus_function_spectrums.png`
- D0218 `b4d2d79b20cd81609584f1a96e038ab964c42196588c48ddccc3069906f992a6`: `agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip!3:2026-09-29-fractal-8T9-check.py`; `formalization/equivariant-8T9/2026-09-29-fractal-8T9-check.py`
- D0219 `b4e17c984ae6cf98f02e3941cac152f61a81ab57de79fb86c267be3f0588153f`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!16:tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e`; `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!19:tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!5:project_sources/06-md`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/06-md`; `agent-researches/2026-09-28-tetrad-classification.zip!29:2026-09-28-tetrad-classification/originals/05-md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!25:superego-cocycle/sources/05-md`; `agent-researches/reinin_audit_reproducible.zip!177:reinin_audit/research_sources/repository/sources/primary/Системы Импримитивности в Соционике.md`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!16:octochotomies-audit/sources/06-md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!8:sources/06-md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!16:tencer-minaev-audit/sources/.codex-upload-0b144ff3bb4c4acda04e951ebdab9d9e`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!19:tencer-minaev-audit/sources/.codex-upload-5292485034794826927931f372ddd4fb`; `sources/primary/Системы Импримитивности в Соционике.md`
- D0220 `b551ed475abe18b485d3bfaccdaa6c3b0c641c49225b7c1fb787cdd78b151b31`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!43:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/valued_subdued.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!17:torus_socionics_analysis/outputs/valued_subdued.png`
- D0221 `b56dd914893e1953e21a89947a9f28b644162d250635590d7180818316087b5b`: `agent-researches/reinin_audit_reproducible.zip!67:reinin_audit/audit/independent_archive/package_protocol/replay/summary.json`; `agent-researches/reinin_audit_reproducible.zip!82:reinin_audit/audit/independent_archive/replay/summary.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!14:calculation/summary.json`; `agent-researches/reinin_audit_reproducible.zip!204:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/summary.json`
- D0222 `b57620ec4bf97873ca1c869a0668e69b56711efefbf0bfbd11db516bfd712fb5`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!57:research_work/verify_final_run.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/verify_final_run.txt`
- D0223 `b67d80baa08d99deff0be46cefdf6dd4e20240b8454e9b8c00e7a88c5eacf08a`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip!4:baseline/verify.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-model-theory-computations.zip!6:verify.py`
- D0224 `b68e20d2cd7bb1798496e786dc53224cc9ca80ece7ef820d6e3c6531a538492f`: `agent-researches/reinin_audit_reproducible.zip!88:reinin_audit/audit/independent_archive/results/parsed_primary.json`; `agent-researches/reinin_audit_reproducible.zip!211:reinin_audit/validation/audit/independent_archive/results/parsed_primary.json`
- D0225 `b776a5d63113c348439d76ed1b62f06ee2844e5e31180f28436984e445a672e7`: `agent-researches/2026-09-15-spletenie-mental-i-tor-computations.zip!4:spletenie-2026-09-15/results.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-14-teoriya-spleteniya-computations.zip!4:teoriya-spleteniya/results.json`
- D0226 `bd3080023fd28ca562833e77e40f9f45571083593c973887acfe80c28c302bb9`: `agent-researches/2026-09-30_audit_formalizacii_reinin_model_A.md`; `agent-researches/2026-09-30_reinin_model_A_audit_python.zip!0:audit_reinin_package/2026-09-30_audit_formalizacii_reinin_model_A.md`
- D0227 `bd4afafb26969a45821e1e55e2cdd2b9b031c3a508435e04fe6ef68896e46fa5`: `agent-researches/socion-braces.zip!14:central.json`; `agent-researches/socion-research.zip!26:socion-braces/central.json`
- D0228 `bdad1896dbbe01a96b25c2cc18d9206e70898ba29366ab217333ae4db1a166ac`: `agent-researches/socion-braces.zip!23:pairs.csv`; `agent-researches/socion-research.zip!35:socion-braces/pairs.csv`
- D0229 `be5471c412f29a9d7021b87792e85943dba2f2aad7dad9077a4b6e31ad0d5aff`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!37:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/charge_control.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!11:torus_socionics_analysis/outputs/charge_control.png`
- D0230 `c03b7f0154c4c8598ab90631aa05f29dbd122e1894c0a09b158a5f7a273477a5`: `agent-researches/2026-09-09_new-systems_invariant-completeness.md`; `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!14:invariant-completeness/report.md`
- D0231 `c06fca259871aec390320bf2b7453af1c13b6aa2ffa8cd43807ca0e82724b912`: `agent-researches/socion-affine-checks.zip!2:laws.csv`; `agent-researches/socion-research.zip!8:socion-affine-checks/laws.csv`
- D0232 `c13f51315c6ec40edcfefa13ba8376914acf18f3620edd91c5abd48d2b9eebdf`: `agent-researches/socion-affine-checks.zip!4:check.py`; `agent-researches/socion-research.zip!6:socion-affine-checks/check.py`
- D0233 `c195460752921cabe7939388c8a53d55eeae486de1574875b7f09a12e4d1c550`: `agent-researches/reinin_audit_reproducible.zip!26:reinin_audit/audit/formula_architecture/structural_mechanism_results.json`; `agent-researches/reinin_audit_reproducible.zip!189:reinin_audit/validation/audit/formula_architecture/structural_mechanism_results.json`
- D0234 `c1ab63ff3e41bc8e78c5a0a0955ac9a5b96e87512a12977facc2d7e999574150`: `agent-researches/2026-09-25-orbit-kernels.md`; `agent-researches/2026-09-25-orbit-kernels.zip!0:2026-09-25-orbit-kernels.md`; `agent-researches/reinin_audit_reproducible.zip!149:reinin_audit/research_sources/repository/agent-researches/2026-09-25-orbit-kernels.md`
- D0235 `c29df58383fa271564d799d6f896b215d39223fdb83be4a8314f6a94d078effa`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!35:tetrad-source/manifest.json`; `agent-researches/reinin_audit_reproducible.zip!271:reinin_audit/validation/reproduced/tetrad-source/manifest.json`
- D0236 `c2c0734f8f881ce0b94e6d493cb56d8c100a6e01182a7f7561fdc6d49419f270`: `agent-researches/2026-09-25-orbit-kernels.zip!16:data/catalog.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!4:data/catalog.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!15:2026-09-28-classification-status/data/catalog.json`
- D0237 `c35eedd622b3017556e5c340c0e1f6c8d11242d7973f52939b63d372ef4b4aa5`: `agent-researches/reinin_audit_reproducible.zip!48:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/02a-fourth-generation-algebra.md`; `agent-researches/reinin_audit_reproducible.zip!114:reinin_audit/audit/repository/formalization/base/02a-fourth-generation-algebra.md`; `agent-researches/reinin_audit_reproducible.zip!161:reinin_audit/research_sources/repository/formalization/base/02a-fourth-generation-algebra.md`
- D0238 `c3ef47574846cc2b9331d1e9a8aa507a592e7feee04703b4dbcae868e7d291a5`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!0:project_sources/01-generations-list.md`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!16:research_work/01-generations-list.md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/01-generations-list.md`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/01-generations-list.md.clean.txt`; `agent-researches/2026-09-09_fractal-generator-enumeration/inputs/generations-list.md`; `agent-researches/2026-09-28-tetrad-classification.zip!25:2026-09-28-tetrad-classification/originals/01-generations-list.md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!21:superego-cocycle/sources/01-generations-list.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!12:octochotomies-audit/sources/01-generations-list.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!3:sources/01-generations-list.md`; `sources/primary/generations-list.md`
- D0239 `c5d0b6d10de8a814bdf47f5f8452b7a10f76bb707fd7c158b33f2ab105c6f5b3`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!13:tencer-minaev-audit/source-manifest.json`; `agent-researches/tencer-minaev-audit/source-manifest.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!13:tencer-minaev-audit/source-manifest.json`
- D0240 `c732134f8102453d598fed31037407e75e8869ee223fb750365b96fe98d73312`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!2:socionics_actions/README.md`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/README.md`
- D0241 `c7e0409a76ffafe057c6d81b5b7f428bf962c71ca25b7a89e2c6ae390aa342c8`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЛИ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ИЭИ_0.json`
- D0242 `c8a100e14bb19131c2c110770cb9ab6f0ab0e96e47d08c572fc36ee46fa4ab33`: `agent-researches/reinin_audit_reproducible.zip!128:reinin_audit/new_checks/expected_invariant_tools.json`; `agent-researches/reinin_audit_reproducible.zip!245:reinin_audit/validation/logs/invariant_tools.stdout.txt`; `agent-researches/reinin_audit_reproducible.zip!254:reinin_audit/validation/new_checks/invariant_tools_results.json`
- D0243 `c8a9ebc23a2d62998cd037b93731f7a3d7972637c422cc8145e5b99fb243488c`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!12:research_work/.codex-upload-43f4140529764d56be77c6c0641bb95c.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!15:research_work/.codex-upload-dadbd0fdb09443e78e22f1e3c333fadc.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!22:research_work/07-md.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-43f4140529764d56be77c6c0641bb95c.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-dadbd0fdb09443e78e22f1e3c333fadc.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/07-md.clean.txt`
- D0244 `c98f827b9ce2c6ec034b31176be764b483b9ac31c2992ed6bfcd8939f9e5659d`: `agent-researches/2026-09-08_waffle-systems_computations.zip!11:results/checks.json`; `agent-researches/2026-09-08_waffle-systems_computations.zip!21:results/run.log`
- D0245 `cab5a6b405db3f95b15a28ca1ea08249af0bb2328234824814200c20ad28e063`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-07-block-systems-degree16.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/degree16-block-systems-computations.zip!2:output/2026-10-07-block-systems-degree16.md`
- D0246 `cc98cede6c7fbe562b05b15f9d6f970d1feb9577a9d552dacaa5351a23359b08`: `agent-researches/socion-braces.zip!3:GL.bin`; `agent-researches/socion-research.zip!15:socion-braces/GL.bin`
- D0247 `cd453a8e7c8114374ff7f0856757eba0b8de5a2e85b6ae15145db7ef0e2b1613`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!0:2026-09-24-subgroup-actions.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-24-subgroup-actions.md`
- D0248 `cd53707962ded183277f8632ed769294fed41097e8e78ea4443ab4f466971087`: `agent-researches/2026-09-25-orbit-kernels.zip!20:results/all_140_tetrads.csv`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!19:2026-09-28-classification-status/results/all_140_tetrads.csv`
- D0249 `cd9ede3fd3355bb5b0428c1c2db0743859a411902795c9d59409bf5e0bf19944`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!24:octochotomy-source/summary.json`; `agent-researches/reinin_audit_reproducible.zip!263:reinin_audit/validation/reproduced/octochotomy-source/summary.json`
- D0250 `cddeeaf7ba55b687ff233ae882b2ea3075aa34b2e5fa00efb25813e643dc80c4`: `agent-researches/socion-braces.zip!7:RT_isos.json`; `agent-researches/socion-research.zip!19:socion-braces/RT_isos.json`
- D0251 `cec2a603995230b9a8d768d203a207e9719ba9df5e2c7845ec995d894475e7a3`: `agent-researches/reinin_audit_reproducible.zip!87:reinin_audit/audit/independent_archive/results/independent_summary.json`; `agent-researches/reinin_audit_reproducible.zip!210:reinin_audit/validation/audit/independent_archive/results/independent_summary.json`; `agent-researches/reinin_audit_reproducible.zip!243:reinin_audit/validation/logs/inclusions.stdout.txt`
- D0252 `cecd55196994e7fc046265e93bbd6aee13fbe9b8ae8fa02936b37c66ef3f2d55`: `agent-researches/2026-09-14-memorandum-dlya-pereproverki-teorii-spleteniya.md`; `agent-researches/reinin_audit_reproducible.zip!143:reinin_audit/research_sources/repository/agent-researches/2026-09-14-memorandum-dlya-pereproverki-teorii-spleteniya.md`
- D0253 `cf557e9c5351b98e12496333fa091453318dd0e0f28cf1094889d207fbf14efb`: `agent-researches/2026-09-25-orbit-kernels.zip!13:baseline-results/tetrachotomies.csv`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!17:results/tetrachotomies.csv`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!11:2026-09-28-classification-status/baseline-results/tetrachotomies.csv`
- D0254 `cf67016b8f936973969449721c5bda099fa9dbafaf96adf6ad68efd23a30d771`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction-computations.zip!7:socionics-axiomatic-reconstruction.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/socionics-axiomatic-reconstruction.md`
- D0255 `d06b5e76cedfdbe9b97257b8a8992ef04c25d4c9dfed7b5e05af48dc213da112`: `agent-researches/reinin_audit_reproducible.zip!68:reinin_audit/audit/independent_archive/package_protocol/replay/tetrachotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!83:reinin_audit/audit/independent_archive/replay/tetrachotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!15:calculation/tetrachotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!205:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/tetrachotomy-source-check.json`
- D0256 `d086e781ab3a8322526e7f288cdb6c5ef6a2407f6cde312b266c5fcd0333251c`: `agent-researches/socion-affine-checks.zip!7:README.md`; `agent-researches/socion-research.zip!3:socion-affine-checks/README.md`
- D0257 `d09d1df4ebf78013a245790de47cfdd5b2bc6e41cbdd29923ee645e44912e7c1`: `agent-researches/2026-09-25-orbit-kernels.zip!30:src/analyze_kernels.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!29:2026-09-28-classification-status/src/analyze_kernels.py`
- D0258 `d124c8cf863d6c25617fa1abd29b5d0686105e79501bef1de6f65e7b7c54ffd4`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_computations.zip!24:cullinane_diamond_socionics_report.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_report.md`
- D0259 `d1e8fd01c60b33a235a07100f751ade5fbc0a04a689d33204b849cf0bb2247f0`: `agent-researches/2026-10-02_superego-cocycle-computations.zip!4:superego-cocycle/report.md`; `agent-researches/2026-10-02_superego-cocycle-process-result (1).md`; `agent-researches/2026-10-02_superego-cocycle-process-result.md`
- D0260 `d40dd664dcd2acb31d1ad1d8357e1013e4e2ed7e4403f0b50f0897fa4065420b`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!52:research_work/tables/trait_dictionary.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/trait_dictionary.csv`
- D0261 `d527f1ee3fa34a59dc57898aeb861e231ae282442aca620d950fb46007dce66e`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!9:tencer-minaev-audit/package-manifest.json`; `agent-researches/tencer-minaev-audit/package-manifest.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!9:tencer-minaev-audit/package-manifest.json`
- D0262 `d654a95e68d397cea225d4fa2caf20330452e1589eb54863bc4d27bd1014ae23`: `agent-researches/reinin_audit_reproducible.zip!18:reinin_audit/audit/canonical_results/canonical_algebra_results.json`; `agent-researches/reinin_audit_reproducible.zip!183:reinin_audit/validation/audit/canonical_results/canonical_algebra_results.json`
- D0263 `d6e4c69f2626b5122adac5fe5e1b173036ff19ed54d6dd7fb0a61f6fce0d2082`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!35:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/outputs/bold_cautious.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!9:torus_socionics_analysis/outputs/bold_cautious.png`
- D0264 `d72f13152f661ad15daa7e01d4652913bf227fced21671ddf5cbdddb9bf59a91`: `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!10:invariant-completeness/inputs/profiles.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!23:new-system-invariants/results/profiles.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!11:joint-formulas/inputs/profiles.json`
- D0265 `d783c4c8cebc9861ea4e7a24ecc15394a6c085c7b783a11b5e67a0000c812596`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!34:tetrad-source/ledger.json`; `agent-researches/reinin_audit_reproducible.zip!270:reinin_audit/validation/reproduced/tetrad-source/ledger.json`
- D0266 `d7afde0f0b775a9f6f9e08fe4caad02a5f75d8a9d949f3c0c0284ae4dd53246d`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!48:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/scripts/03_verify_affine_8T9.py`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!22:torus_socionics_analysis/scripts/03_verify_affine_8T9.py`
- D0267 `d8052c386e6ecd95dd2046f763b50e4d95643a9be8a71832a0e0bc4796cea524`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!32:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/inputs/02_mental_bold_accepting_product.png`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!6:torus_socionics_analysis/inputs/02_mental_bold_accepting_product.png`
- D0268 `d82f0d4c1d065c9b4b4f1312f21052a0b765accdbb1ee5798d36695ab90d4123`: `agent-researches/torus_minaiev_reinin_extended_reproducibility.zip!30:torus_minaiev_reinin_extended/previous/torus_socionics_analysis/data/model_a_torus_coordinates_and_traits.csv`; `agent-researches/torus_minaiev_reinin_reproducibility.zip!4:torus_socionics_analysis/data/model_a_torus_coordinates_and_traits.csv`
- D0269 `d99a13488b5611fa6b7f2d04397204883dab36b61adc82fdbdac8dd3ffc09da8`: `agent-researches/socion-braces.zip!4:GN.json`; `agent-researches/socion-research.zip!16:socion-braces/GN.json`
- D0270 `d99a750ed7cb83c171f9138ed2b46f07c591fd4da495c9e1689db9453aeea14c`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!39:tetrad-source/results.json`; `agent-researches/reinin_audit_reproducible.zip!275:reinin_audit/validation/reproduced/tetrad-source/results.json`
- D0271 `d9d8dd87e49704f80df1d8badea9505cc89052c87e3c6c6c994c303aaba78ef9`: `agent-researches/reinin_audit_reproducible.zip!38:reinin_audit/audit/groups_cocycles/run.log`; `agent-researches/reinin_audit_reproducible.zip!131:reinin_audit/packaging_checks/groups.stdout.txt`; `agent-researches/reinin_audit_reproducible.zip!241:reinin_audit/validation/logs/groups.stdout.txt`
- D0272 `dafa7fdf0170381ead106766dca5439ce6bfe8e7754d43eaf499ac22889af75d`: `agent-researches/socion-braces.zip!13:both.json`; `agent-researches/socion-research.zip!25:socion-braces/both.json`
- D0273 `db5781aff6e444e2f2cc51c99df1bd3d47e95ba4c638896d69009d9bf9a674f7`: `agent-researches/reinin_audit_reproducible.zip!69:reinin_audit/audit/independent_archive/package_protocol/replay_comparison.json`; `agent-researches/reinin_audit_reproducible.zip!206:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay_comparison.json`
- D0274 `dbe9783152cf976f873ce0346038f4217a6d2f959bc6574a57819e31590801a8`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСИ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСИ_0.json`
- D0275 `dd2303b884f457a67f78982df5115c11de9a713c6b88abcf7b82e4947698e493`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!8:socionics_actions/figures/socionics_group_actions.png`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/figures/socionics_group_actions.png`
- D0276 `dd61276be58ec7a70b92f8b8d77a2186921d065804a45e85e93c42a79a71fd2a`: `agent-researches/reinin_audit_reproducible.zip!27:reinin_audit/audit/formula_architecture/structural_mechanism_stdout.json`; `agent-researches/reinin_audit_reproducible.zip!253:reinin_audit/validation/logs/structural.stdout.txt`
- D0277 `df011b62058c29ab3dc2d9d5d63e36834a82b04f2ec92dc8b96e2ecd075bfc0f`: `agent-researches/socion-braces.zip!25:read.py`; `agent-researches/socion-research.zip!37:socion-braces/read.py`
- D0278 `dfa4d194c863b2a22b0ae113e648a336d53245644bc011f3de429119a66d011a`: `agent-researches/reinin_audit_reproducible.zip!45:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01a-hadamard-technical.md`; `agent-researches/reinin_audit_reproducible.zip!111:reinin_audit/audit/repository/formalization/base/01a-hadamard-technical.md`; `agent-researches/reinin_audit_reproducible.zip!158:reinin_audit/research_sources/repository/formalization/base/01a-hadamard-technical.md`
- D0279 `e029d2581b82cf990d030c1c48ca95841b6a32ce69e3507ac2fb5860ae89e01a`: `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЛСЭ_0.json`; `agent-researches/2026-09-09_fractal-generator-enumeration/results/identity_ЭСЭ_0.json`
- D0280 `e02bed03ac98eef1b19e25a68940bf7c9ecee23e91ff6715c5a475856fc9376d`: `agent-researches/reinin_audit_reproducible.zip!92:reinin_audit/audit/independent_archive/reviewer_equivariance_checks.json`; `agent-researches/reinin_audit_reproducible.zip!213:reinin_audit/validation/audit/independent_archive/reviewer_equivariance_checks.json`; `agent-researches/reinin_audit_reproducible.zip!251:reinin_audit/validation/logs/review_equivariance.stdout.txt`
- D0281 `e08994f1e29219551af90d27dbf7ad1c6a599f702a5b4ed1fae8c16f3eade9da`: `agent-researches/reinin_audit_reproducible.zip!44:reinin_audit/audit/independent_archive/extracted_sources/formalization/base/01-hadamard-and-correspondence.md`; `agent-researches/reinin_audit_reproducible.zip!110:reinin_audit/audit/repository/formalization/base/01-hadamard-and-correspondence.md`; `agent-researches/reinin_audit_reproducible.zip!157:reinin_audit/research_sources/repository/formalization/base/01-hadamard-and-correspondence.md`
- D0282 `e08eaf24aea0067ac8198938ad54fedb053512661cca0ec73e8db6d17fca44f4`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!3:tencer-minaev-audit/audit.py`; `agent-researches/tencer-minaev-audit/audit.py`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!3:tencer-minaev-audit/audit.py`
- D0283 `e23f67e7a4d9818e11b97920e6e18973eda8bcd80c2e4107ab788890ec6f9a6d`: `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!9:inputs/new_systems_seed.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!6:new-system-invariants/inputs/new_systems_seed.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!9:joint-formulas/inputs/new_systems_seed.json`
- D0284 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!13:research_work/.codex-upload-614b735688994bbb847faab1bcdf2bf2.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!14:research_work/.codex-upload-c2bf6d54dfcf41f6a27a11193d0cbaeb.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-614b735688994bbb847faab1bcdf2bf2.clean.txt`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/.codex-upload-c2bf6d54dfcf41f6a27a11193d0cbaeb.clean.txt`; `agent-researches/reinin_audit_reproducible.zip!119:reinin_audit/audit/test_replay/check_1.stdout.txt`; `agent-researches/reinin_audit_reproducible.zip!120:reinin_audit/audit/test_replay/check_2.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!123:reinin_audit/audit/test_replay/check_3.stdout.txt`; `agent-researches/reinin_audit_reproducible.zip!130:reinin_audit/packaging_checks/groups.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!228:reinin_audit/validation/logs/archive_pairs.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!230:reinin_audit/validation/logs/archive_replay.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!232:reinin_audit/validation/logs/archive_tetrads.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!234:reinin_audit/validation/logs/bridge.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!236:reinin_audit/validation/logs/canonical.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!238:reinin_audit/validation/logs/core.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!240:reinin_audit/validation/logs/groups.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!242:reinin_audit/validation/logs/inclusions.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!244:reinin_audit/validation/logs/invariant_tools.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!246:reinin_audit/validation/logs/literal.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!248:reinin_audit/validation/logs/review.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!250:reinin_audit/validation/logs/review_equivariance.stderr.txt`; `agent-researches/reinin_audit_reproducible.zip!252:reinin_audit/validation/logs/structural.stderr.txt`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!21:tencer-minaev-audit/sources/.codex-upload-6e1a86afa65a4cfabfbb397c01c0efd1`
- D0285 `e53398bef9324d2e689b751bdb179cc9bf4693e58a7341129012673033a39aec`: `agent-researches/2026-09-28-tetrad-classification.zip!4:2026-09-28-tetrad-classification/data/01-generations-list.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!29:tetrad-source/archive-generations.md`; `agent-researches/reinin_audit_reproducible.zip!265:reinin_audit/validation/reproduced/tetrad-source/archive-generations.md`
- D0286 `e53b8ae595268e875489feaa765c60922f01775c28301f7a03f52d4f81caa730`: `agent-researches/2026-09-25-orbit-kernels.zip!6:baseline-results/manifest.json`; `agent-researches/2026-09-28-tetrad-classification.zip!17:2026-09-28-tetrad-classification/data/manifest.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!10:results/manifest.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!4:2026-09-28-classification-status/baseline-results/manifest.json`
- D0287 `e72580744d425f54be4f10e265f00fbee44ffba847455029b7426d608390ada0`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-18_temperament_blocks_report.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-18_temperament_blocks_research_bundle.zip!0:2026-09-18_temperament_blocks_report.md`
- D0288 `e7a29e5d803e926c453d869557029da8d81ff5394126083ad9abb7eabd6a9a14`: `agent-researches/arp4-proverka-i-ispravleniya.zip!6:original-draft.md`; `agent-researches/chernovik-logicheskaya-formalizatsiya-arp.md`
- D0289 `e7d22971430d80ff377c5dc79bd817ed079f3fe93ac91ea8dcc5eb916dfed860`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!30:research_work/export_tables.py`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/export_tables.py`
- D0290 `e8add4c4e0e421855cf5bd11d96ff8dd00d04cb13c4dfd977f41ea65cd3641dc`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!1:socionics_actions/make_figures.py`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/make_figures.py`
- D0291 `eba050c0bf399d5c0989317c3b594f0b1446b8d6f52bafdf9707c4ed554b474a`: `agent-researches/2026-10-01_8T9-four-corefree-actions.md`; `agent-researches/2026-10-01_8T9-four-corefree-actions.zip!19:2026-10-01_8T9-four-corefree-actions/2026-10-01_8T9-four-corefree-actions.md`
- D0292 `ecebc02f8f55203b9475ad358bcf3e2646dfbd325f2e071188963d83e55468cb`: `agent-researches/2026-09-25-orbit-kernels.zip!26:results/nality_fiber_product.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!25:2026-09-28-classification-status/results/nality_fiber_product.json`
- D0293 `edf2d8ef33f3a6899cd6bd27de1daefec9b817976e6d06ec79da39c987018f7e`: `agent-researches/socion-braces.zip!29:verify.py`; `agent-researches/socion-research.zip!41:socion-braces/verify.py`
- D0294 `ee118504ca20f977d11333ce40d7ba968b092ead20f0c3e3b0504b8665320de2`: `agent-researches/reinin_audit_reproducible.zip!62:reinin_audit/audit/independent_archive/package_protocol/replay/inclusion-language.json`; `agent-researches/reinin_audit_reproducible.zip!77:reinin_audit/audit/independent_archive/replay/inclusion-language.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!9:calculation/inclusion-language.json`; `agent-researches/reinin_audit_reproducible.zip!199:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inclusion-language.json`
- D0295 `ee35fc0c193f47b10711fde7518e610c3452977935b50bf1c136d2341fc01555`: `agent-researches/arp_tables_with_captions.zip!21:arp_tables_with_captions/manifest.csv`; `agent-researches/manifest.csv`
- D0296 `ee669ff7ba6d6b420d62327ae087e727e6d16ef4bf458d63d47d00fd353e3434`: `agent-researches/2026-09-09_model-a_automorphisms_orbits_computations.zip!15:results/compatible_structures_orbits.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!7:joint-formulas/inputs/compatible_structures_orbits.json`
- D0297 `ee6a67d5233633d266dd2ea65cde0d58e0b88d8f259b59f3db5fc0d8054d81ef`: `agent-researches/socion-research.zip!46:translations/subgroups.csv`; `agent-researches/translations.zip!4:subgroups.csv`
- D0298 `ee706554efa304a32854d58d4143e7120de270af4f630227696c327ceaddec8f`: `agent-researches/2026-09-25-orbit-kernels.zip!27:results/point_stabilizer_rule.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!26:2026-09-28-classification-status/results/point_stabilizer_rule.json`
- D0299 `f079bd4799db1d01d7ae381085859b786e9c26789fa7abda35ebfc7c61ae113e`: `agent-researches/socion-braces.zip!16:fixed.json`; `agent-researches/socion-research.zip!28:socion-braces/fixed.json`
- D0300 `f277c52edc707b5b411db5da890d2b7fbff9927eb85247c3c4aeb208929532eb`: `agent-researches/socion-affine-checks.zip!0:models.csv`; `agent-researches/socion-research.zip!10:socion-affine-checks/models.csv`
- D0301 `f279abc0fb2ce14bb38778c3d8ef72d416e6be7edc5c983c11132af27b981e3b`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!14:tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159`; `agent-researches/2026-09-07_reinin_relations_reproducible.zip!6:project_sources/07-md`; `agent-researches/2026-09-07_reinin_relations_reproducible/project_sources/07-md`; `agent-researches/2026-09-28-tetrad-classification.zip!30:2026-09-28-tetrad-classification/originals/06-md`; `agent-researches/2026-10-02_superego-cocycle-computations.zip!26:superego-cocycle/sources/06-md`; `agent-researches/reinin_audit_reproducible.zip!175:reinin_audit/research_sources/repository/sources/primary/Обзор связи АРП и мА.md`; `agent-researches/tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06-octochotomies-audit.zip!17:octochotomies-audit/sources/07-md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip!9:sources/07-md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!14:tencer-minaev-audit/sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!20:tencer-minaev-audit/sources/.codex-upload-6a83d91047714bdba4669fd6bda48e71`; `sources/primary/Обзор связи АРП и мА.md`
- D0302 `f33f00c9f65a46c6aa17a41f88d35260ce8b1ee98de36b7bfd8e160b4763eddc`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!12:tencer-minaev-audit/report-verification.json`; `agent-researches/tencer-minaev-audit/report-verification.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!12:tencer-minaev-audit/report-verification.json`
- D0303 `f33f431de0e5116c49f73042515d0dac2c100eec65656e47d72e37cd943b6eeb`: `agent-researches/2026-09-30_reinin_model_A_audit_python.zip!6:audit_reinin_package/data/reinin.csv`; `agent-researches/2026-10-01_8T9-permutation-passport.zip!38:2026-10-01_8T9-permutation-passport/input/reinin_traits.csv`
- D0304 `f389b1c83732fb7442df51cdcdfa1a77f680d07c34a66e9ce752d4d2c903add9`: `agent-researches/Действия_группы_ИТО_статья_схемы_проверка.zip!10:socionics_actions/verification_result.json`; `agent-researches/Действия_группы_ИТО_статья_схемы_проверка/socionics_actions/verification_result.json`
- D0305 `f3dce0033133390afb16ce7bbf030f18b61d3fa928ababaa2d045a3293cf3696`: `agent-researches/vospolnenie_issledovaniy_2026-12-13/cullinane_diamond_socionics_computations.zip!23:cullinane_socionics_computations/README.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/README.md`
- D0306 `f421f39e97f2fa2c9715ba83b2a3195dde4c92f0fffe66d4fa5a5d1654306306`: `agent-researches/2026-10-01_8T9-four-corefree-actions.zip!4:2026-10-01_8T9-four-corefree-actions/input/intertype_permutations.csv`; `agent-researches/2026-10-01_8T9-permutation-passport.zip!39:2026-10-01_8T9-permutation-passport/input/intertype_permutations.csv`
- D0307 `f4f3ba5945d866ed6a965560fed75f2522c1d42e217676f41628ebf077531458`: `agent-researches/reinin_audit_reproducible.zip!24:reinin_audit/audit/formula_architecture/exceptional_bridge_results.json`; `agent-researches/reinin_audit_reproducible.zip!187:reinin_audit/validation/audit/formula_architecture/exceptional_bridge_results.json`
- D0308 `f4faaab05fae0399455be51e012b7197f0c2e3ef0929bc08a16247da42a077c9`: `agent-researches/reinin_audit_reproducible.zip!56:reinin_audit/audit/independent_archive/package_protocol/replay/CATALOGUE.md`; `agent-researches/reinin_audit_reproducible.zip!71:reinin_audit/audit/independent_archive/replay/CATALOGUE.md`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!3:calculation/CATALOGUE.md`; `agent-researches/reinin_audit_reproducible.zip!193:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/CATALOGUE.md`
- D0309 `f54681e3be0fe3e1c2e3ecf2b970edec9c8890d2c24453f12413a8e3fdcaf698`: `agent-researches/2026-09-25-orbit-kernels.zip!5:baseline-results/inclusions.json`; `agent-researches/2026-09-28-tetrad-classification.zip!15:2026-09-28-tetrad-classification/data/inclusions.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!9:results/inclusions.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!3:2026-09-28-classification-status/baseline-results/inclusions.json`
- D0310 `f59a134cd20f0dbb2868e5abe26361b7633aa1e7a0654190a9bff69c338f8192`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!44:research_work/tables/operator_dictionary.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/operator_dictionary.csv`
- D0311 `f5c7d5a3cdc40f8557fa927d3e284130d57f97b35fd1e6f4317e148a6140eb61`: `agent-researches/2026-09-07-tencer-minaev-audit-FIXED.zip!8:tencer-minaev-audit/inputs.json`; `agent-researches/tencer-minaev-audit/inputs.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/2026-09-07-tencer-minaev-audit.zip!8:tencer-minaev-audit/inputs.json`
- D0312 `f6d961d4b19a60d35dd4e7ebd4c1bad351ebc7620ac6054a7fd329ec010c0f46`: `agent-researches/2026-09-07_reinin_relations_reproducible.zip!46:research_work/tables/partitions.csv`; `agent-researches/2026-09-07_reinin_relations_reproducible/research_work/tables/partitions.csv`
- D0313 `f75f84f4196dc7ef5682a70696524ad08c3af36381a5298ee63066693e2caa5c`: `agent-researches/FORMALIZATION research`; `agent-researches/FORMALIZATION.md`; `agent-researches/reinin_audit_reproducible.zip!165:reinin_audit/research_sources/repository/formalization/equivariant-8T9/FORMALIZATION.md`; `formalization/equivariant-8T9/FORMALIZATION.md`
- D0314 `f7d0cbf5ec62d7e631a729ccde8923ef1abe4839760c76180fd8789a105e6007`: `agent-researches/reinin_audit_reproducible.zip!66:reinin_audit/audit/independent_archive/package_protocol/replay/octochotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!81:reinin_audit/audit/independent_archive/replay/octochotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!13:calculation/octochotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!23:octochotomy-source/results.json`; `agent-researches/reinin_audit_reproducible.zip!203:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/octochotomy-source-check.json`; `agent-researches/reinin_audit_reproducible.zip!262:reinin_audit/validation/reproduced/octochotomy-source/results.json`
- D0315 `f9baabe939f54f9ca365f3b3b5d631810db56184686bf0d14b3d970ab34f96cf`: `agent-researches/2026-09-29-dichotomy-formalization.zip!9:2026-09-29-dichotomy-formalization/data/terminology-draft.md`; `agent-researches/2026-09-29-dichotomy-formalization.zip!14:2026-09-29-dichotomy-formalization/originals/terminology-draft.md`; `agent-researches/reinin_audit_reproducible.zip!166:reinin_audit/research_sources/repository/sources/context/gpt-output.md`; `agent-researches/reinin_audit_reproducible.zip!179:reinin_audit/upload/gpt output.md`; `sources/context/gpt-output.md`
- D0316 `fa1683a9f12894d13c2fb1c9cfaa560e240a6e35c0bc191a365cef112b0051df`: `agent-researches/2026-09-09_new-systems_invariant-completeness_computations.zip!9:invariant-completeness/inputs/partitions.json`; `agent-researches/2026-09-09_new-systems_invariants_computations.zip!22:new-system-invariants/results/partitions.json`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-09_joint-invariants_minimal-formulas_computations.zip!10:joint-formulas/inputs/partitions.json`
- D0317 `ff443aea50617f80f703cf96abd525d40ef905356d9fade44a19b063554e3da5`: `agent-researches/2026-09-25-orbit-kernels.zip!19:data/tetrachotomies-source-text.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip!7:data/tetrachotomies-source-text.md`; `agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip!18:2026-09-28-classification-status/data/tetrachotomies-source-text.md`
- D0318 `ffa0e304809fe984592a30c1e5cd6ddbf4b383acaca76b1a56fbedfd42a9dfdb`: `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!19:octochotomy-source/inputs.json`; `agent-researches/reinin_audit_reproducible.zip!258:reinin_audit/validation/reproduced/octochotomy-source/inputs.json`
- D0319 `ffd95b7282c190bf40f159c93e90e5f42b90374fe7330cbdb5c8efc373de6ee9`: `agent-researches/reinin_audit_reproducible.zip!64:reinin_audit/audit/independent_archive/package_protocol/replay/inputs.json`; `agent-researches/reinin_audit_reproducible.zip!79:reinin_audit/audit/independent_archive/replay/inputs.json`; `agent-researches/reinin_audit_reproducible.zip!133:reinin_audit/project_sources/01-socion-partitions-2026-10-12.zip!11:calculation/inputs.json`; `agent-researches/reinin_audit_reproducible.zip!201:reinin_audit/validation/audit/independent_archive/new_package_protocol/replay/inputs.json`

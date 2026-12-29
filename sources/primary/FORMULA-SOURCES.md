# Актуальные источники формул тетрахотомий и октохотомий / Current formula sources

Сверено 27.12.2026 с веткой main репозитория [socionics-wiki](https://github.com/sergeshaneri/socionics-wiki). Обе рабочие копии заменены точным содержанием соответствующих статей (LF).

| Файл | Опубликованный источник | Git blob | Числовая проверка |
|---|---|---|---|
| 4-svezhak.md | https://fractalsocionics.ru/signs/4-svezhak/ | 948d74de97a75467a969ce5bca3f7486f25791da | 140/140 тетрад, 704 числовые строки |
| oktohotomii.md | https://fractalsocionics.ru/signs/oktohotomii/ | 7eb0fbfb8e9cedf13d7efcf1cc976302b851a66a | 120/120 пар, 1160 числовых строк |

Проверка: для каждого блока вычислялось пересечение условий на всех 16 моделях А из sources/primary/markdown таблицы.md; равенство означало принадлежность указанному набору номеров функций, ~ — равенство неупорядоченных разбиений на пары, > — совпадение циклического порядка пар с точностью до общего сдвига, без отражения. Численная согласованность не заменяет проверки словесной семантики или авторской приёмки реконструированных частей октохотомий.

Исторические копии и вычислительные пакеты в agent-researches/ не изменены. В старых редакциях из agent-researches/vospolnenie_issledovaniy_2026-12-13 (A0170 и A0189) обнаружены 8 расхождений в тетрадах и 13 в парах. Использовать их для исторического воспроизведения, а для новых расчётов и визуализаций — актуальные рабочие источники из этой папки.

provenance/import-manifest.json сохраняет хэши первоначального импортированного снимка. Для точного воспроизведения старых редакций используйте коммит [a2a7a4d](https://github.com/sergeshaneri/socionics-formalization/tree/a2a7a4d4dfa5b3bab1c1bca70bb48d218c8ab64f) или соответствующие входные файлы исторического пакета. Не переписывать хэши старого импорта.

## Версии / Versions

| Файл | Предыдущий Git blob | Текущий Git blob | SHA-256 (LF) | Байты |
|---|---|---|---|---|
| 4-svezhak.md | 8e24a16d4e2370e91488d49d9a862bfa6cd106cb | 948d74de97a75467a969ce5bca3f7486f25791da | dd1088f2a5f3d3599f745be9218f4e3c94c57ecf3adb6ceebf68d5afd7fae5d5 | 152583 |
| oktohotomii.md | 22ade3413563875cac2d1c71d9a3d787f417ac02 | 7eb0fbfb8e9cedf13d7efcf1cc976302b851a66a | 192d631b1139271875c38c6871d96c1c45bfa85438349a64ef8ef3e05e0961c1 | 198024 |

## English

For new calculations and visualizations use the two current, byte-identical wiki texts above. The numerical audit checks all 16 predefined Model A permutations (140 tetrads and 120 pairs); agreement does not certify verbal meanings or authorial acceptance of reconstructed sections. Historical files and archives are unchanged; their original hashes remain in the import manifest and the pinned commit.


## Исправления от 29.12.2026 / Corrections of 29 December 2026

В четырёх рабочих английских текстах исправлено 47 записей разбиения длинных вертикалей: 16, 25, 38, 46 → 16, 25, 38, 47. Контроль: в корректной записи каждый номер функции Модели А встречается ровно один раз; разбиения аспектов для демократии и аристократии подтверждены на всех 16 ТИМах. Изменения сделаны только внутри соответствующего блока long vertical, остальные употребления 46 не менялись. К пяти ранее исправленным строкам formuly-dihotomij-arp.md (см. audits/dichotomy-definitions-and-corrections.md) новых поправок в этом источнике не требуется. Историческую редакцию английских файлов сохраняет [коммит aa3b1e5](https://github.com/sergeshaneri/socionics-formalization/tree/aa3b1e5139e3f093b29f3a2403103d4df0868f0d); для новых расчётов используйте исправленные рабочие файлы.

| Файл / File | Записей / occurrences | Строки / lines | Прежний SHA-256 | Новый SHA-256 |
|---|---:|---|---|---|
| dichotomies-formulas.md | 2 | 209, 222 | `ee6747c193e3427cde89ec5547ee4fe7ab5f34e019fa5b31d761eecede7afabf` | `a120500c9d64c0d3d5ada7dc703d100f8cb03070c582fdbb4ba2a39f40577e8e` |
| itr-dichotomies-formulae.md | 4 | 131, 138, 139 | `ee78a92ce151079313f7c86f500054e24d33ed375ca6ce766badcf1f44b9c40c` | `d04aac64b8cb0307ff633aed18857e556e8df309862fd23146deacb5c8436928` |
| octa-chotomies-8.md | 14 | 1470, 1495, 1520, 1545, 1570, 1595, 1637, 1665, 1683, 1701, 1719, 1737, 1755, 1773 | `8383e522d10072630bd2fee7fa73e7747f16595f0ef48771a6476f4952897ec3` | `a3f17142d560f719f72deae56dfa180c533e5e1a5dfd09b61f0fcd16d7363b17` |
| socion tetrachotomies _4 сlean.md | 27 | 82, 98, 113, 491, 502, 513, 524, 882, 893, 904, 915, 1246, 1256, 1266, 1276, 1307, 1317, 1327, 1337, 1374, 1388, 1403, 1418, 1450, 1466, 1482, 1498 | `2b686f65e5b8807f93122714db2161b4d22faf8be9debccaebca95cf52d75e5b` | `e418d9f5357431566653804ca67c1cd81188cdb27c600d5797658f27f8ce427e` |
 
The 47 erroneous occurrences of the long-vertical pairing have been corrected in the four working English files. The corrected partition 16, 25, 38, 47 covers all eight Model A functions exactly once; both aspect pairings agree with the democracy/aristocracy poles on the 16 canonical models. Other occurrences of 46 are unchanged. Previous versions and archival computations remain available as historical evidence, not current inputs.


### Октябрьские исправления тетрахотомий / October tetrachotomy corrections

Дополнительно перенесено 33 адресных изменения в `socion tetrachotomies _4 сlean.md` по отчёту «4-svezhak — отчет о правках 2026-10-12.md»: 20 подписей аспектов, четыре состава тетрад, одна отметка поколения, четыре парные формулы T28, две подписи и две циклические формулы T30. Источник: проверенная октябрьская редакция RU; шесть числовых изменений проверены по 16 моделям. Никакие исторические архивы и первоначальные хэши не заменены.

Transferred 33 additional October 12 corrections to the working English tetrachotomy document, with the six numerical changes verified on the 16 models. The SHA-256 after the long-vertical stage is e418d9f5357431566653804ca67c1cd81188cdb27c600d5797658f27f8ce427e; the SHA-256 after both stages is a80af1048b6030a27085afdd542b426b2e78ac2815197b932dbbaab0b830c936.


### Октябрьские формулы октохотомий / October octochotomy corrections

Перенесены 26 адресных исправлений формул для существующих англоязычных диад и восемь исправлений подписей функций 3 и 5 (Accepting вместо Producing) на основе проверенной русской редакции от 10.10.2026 и таблицы моделей. Полные старые версии сохранены в Git; неполные блоки проверяются отдельно. 

Applied 26 verified numerical corrections and 8 label corrections from the October 10 corrected Russian text. SHA-256 before this stage: a3f17142d560f719f72deae56dfa180c533e5e1a5dfd09b61f0fcd16d7363b17; after: ecf8acec50f5ccb93ab8e11051fa398ca761ed96a4e10d308cfb02a8dcfe2a5b.


Дополнены 27 неполных или отсутствующих групп (204 числовые формулы) в английском тексте октохотомий по канонической русской редакции. 120 уникальных пар по разделам согласованы с источником; пустой повтор заголовка сохранён до решения автора. Реконструированные блоки требуют авторской приёмки. Переведены только метки формульных строк, без изменения чисел и состава пар.

Added 204 verified formula lines in 27 incomplete or missing pair groups from the corrected Russian text; the historical duplicate heading was retained. SHA-256 before supplementation: ecf8acec50f5ccb93ab8e11051fa398ca761ed96a4e10d308cfb02a8dcfe2a5b; after: 6d79e419179a68b8358daf94a06a83d543a09fe2ea7c30550edcca2b732daf87.

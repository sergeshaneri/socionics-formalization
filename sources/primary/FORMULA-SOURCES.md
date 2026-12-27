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

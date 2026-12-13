# Ожидаемые приложения и пробелы охвата

После пополнения 13 декабря выполнена повторная сверка четырёх заявленных пакетов по составу и совпадению отчётов. Остальные записи сохраняют прежние основания. Одинаковое имя само по себе не подтверждает принадлежность пакету.

## M0001 — Заявленный вычислительный пакет

- Связанный артефакт: [A0010 — Множество систем признаков модели А: интерпретация, инварианты и алгебраическая программа](artifacts/A0010/card.md)
- Статус: `resolved_found` — соответствующий пакет найден; его воспроизводимость требует отдельной проверки.
- Основание: Сверены все конкретные имена, перечисленные в ожидании; SHA-256 копии отчёта внутри архива совпадает с отдельным отчётом.

Пакет найден в дополнении 13 декабря. Проверка CRC и состав доступны в манифесте карточки. Независимый повтор расчётов не выполнялся.

### Ожидалось

- `inputs/project_tables.md`
- `inputs/models.txt`
- `inputs/systems.json`
- `code/reproduce.py`
- `results/all_30_affine_structures.json`
- `results/compatible_4_structures.json`
- `results/affine_coefficients.csv`
- `results/coefficient_groups.csv`
- `results/balanced_coefficient_subspaces.json`
- `results/minimal_model_a_invariants.json`
- `results/system_invariant_profiles.json`
- `results/partition_stabilizers.json`
- `AFFINE_TRAITS_AND_NEW_SYSTEMS.md`
- `results/checks.json`
- `results/run.log`
- `code/build_report.py`
- `code/report_template.md`
- `code/probe_affine.py`
- `results/affine_probe.json`
- `README.md`
- `SHA256SUMS.txt`

### Наблюдаемые совпадения/кандидаты

- `inputs/project_tables.md`
- `inputs/models.txt`
- `inputs/systems.json`
- `code/reproduce.py`
- `results/all_30_affine_structures.json`
- `results/compatible_4_structures.json`
- `results/affine_coefficients.csv`
- `results/coefficient_groups.csv`
- `results/balanced_coefficient_subspaces.json`
- `results/minimal_model_a_invariants.json`
- `results/system_invariant_profiles.json`
- `results/partition_stabilizers.json`
- `AFFINE_TRAITS_AND_NEW_SYSTEMS.md`
- `results/checks.json`
- `results/run.log`
- `code/build_report.py`
- `code/report_template.md`
- `code/probe_affine.py`
- `results/affine_probe.json`
- `README.md`
- `SHA256SUMS.txt`
- `В архиве сохранена побайтовая копия отдельного отчёта.`

### Не найдено в подтверждённом составе

- Нет зарегистрированных записей.

Кандидаты для ручной сверки: [A0108](artifacts/A0108/card.md).

## M0002 — Заявленный вычислительный пакет

- Связанный артефакт: [A0047 — Инварианты дихотомий и тетрахотомий: формальное описание и полнота](artifacts/A0047/card.md)
- Статус: `partial_candidate` — кандидат содержит часть заявленных файлов; связь не установлена.
- Основание: В восстановленном пакете A0184 обнаружены пять из шести конкретно названных файлов и побайтовая копия отчёта под именем formal-description.md.

Восстановленный пакет имеет прямую связь с отчётом, но не содержит catalogue.json. Оригинальный архив и восстановление необходимо различать.

### Ожидалось

- `catalogue.md`
- `catalogue.json`
- `inputs.json`
- `audit.py`
- `statistics.json`
- `README.md`
- `копия формального отчёта внутри пакета`

### Наблюдаемые совпадения/кандидаты

- `catalogue.md`
- `inputs.json`
- `audit.py`
- `statistics.json`
- `README.md`
- `formal-description.md: побайтовая копия отчёта A0047`

### Не найдено в подтверждённом составе

- `catalogue.json`

Кандидаты для ручной сверки: [A0044](artifacts/A0044/card.md), [A0184](artifacts/A0184/card.md).

## M0003 — Заявленный вычислительный пакет

- Связанный артефакт: [A0050 — Октохотомии социона: классификация и инварианты моделей А](artifacts/A0050/card.md)
- Статус: `resolved_found` — соответствующий пакет найден; его воспроизводимость требует отдельной проверки.
- Основание: Сверены все конкретные имена, перечисленные в ожидании; SHA-256 копии отчёта внутри архива совпадает с отдельным отчётом.

Пакет найден в дополнении 13 декабря. Проверка CRC и состав доступны в манифесте карточки. Независимый повтор расчётов не выполнялся.

### Ожидалось

- `inputs.json`
- `catalogue.json`
- `audit.py`
- `build_report.py`
- `statistics.json`
- `README.md`
- `source-conflict-semantics.png`

### Наблюдаемые совпадения/кандидаты

- `inputs.json`
- `catalogue.json`
- `audit.py`
- `build_report.py`
- `statistics.json`
- `README.md`
- `source-conflict-semantics.png`
- `В архиве сохранена побайтовая копия отдельного отчёта.`

### Не найдено в подтверждённом составе

- Нет зарегистрированных записей.

Кандидаты для ручной сверки: [A0100](artifacts/A0100/card.md).

## M0004 — Заявленный вычислительный пакет

- Связанный артефакт: [A0030 — Действия подгрупп социона на восьми функциях](artifacts/A0030/card.md)
- Статус: `candidate_not_verified` — содержательно близкий пакет не подтверждён как тот же выпуск.
- Основание: A0118 содержит заявленные имена программ и тематически соответствующие результаты; Markdown внутри архива отличается от опубликованного A0030 по SHA-256.

Пакет найден, но связь двух редакций отчёта требует содержательной сверки. A0034 сохранён как ранее обнаруженный тематический кандидат.

### Ожидалось

- `src/analyze.py`
- `src/report.py`
- `README.md`
- `таблицы исходных данных (имена не указаны)`
- `35 подгрупп и данные включений`
- `результаты для 140 тетрад`
- `отчёт и PDF`

### Наблюдаемые совпадения/кандидаты

- `README.md`
- `src/analyze.py`
- `src/report.py`
- `таблицы data/`
- `результаты по подгруппам и тетрахотомиям`
- `отчёт и PDF в архиве A0118`

### Не найдено в подтверждённом составе

- `побайтовое совпадение архивной и опубликованной редакций отчёта не установлено`

Кандидаты для ручной сверки: [A0034](artifacts/A0034/card.md), [A0118](artifacts/A0118/card.md).

## M0005 — Внешние входы для воспроизведения

- Связанный артефакт: [A0043 — Аудит соответствия авторских определений и формул дихотомий](artifacts/A0043/card.md)
- Статус: `inputs_absent_from_scope` — исходные входы или скрипт находятся вне охвата.
- Основание: Раздел повторного запуска A0043 указывает внешний исходник, скрипт и архивный вход; исходник и скрипт находятся вне выбранных корней.

Отчёт и два JSON-результата доступны. Повторить аудит исходных формул только по этому репозиторию нельзя.

### Ожидалось

- `исходный Markdown из отдельного репозитория`
- `tools/audit_dichotomy_source.py`

### Наблюдаемые совпадения/кандидаты

- `audits/dichotomy-source-audit.json (снимок исходных значений)`
- `audits/aspect-pattern-checks.json (зафиксированные конечные проверки)`

### Не найдено в подтверждённом составе

- `исходный Markdown-файл`
- `tools/audit_dichotomy_source.py`

Кандидаты для ручной сверки: [A0036](artifacts/A0036/card.md).

## M0006 — Неполный состав по внутреннему манифесту

- Связанный артефакт: [A0003 — Вычислительный пакет классификации тетрахотомий и тетрад (2026-09-28)](artifacts/A0003/card.md)
- Статус: `incomplete_by_internal_manifest` — внутренний манифест указывает на отсутствующие файлы.
- Основание: Внутренний data/manifest.json перечисляет четыре SHA-256; их сопоставили по содержимому со всеми 63 ZIP-членами.

Два ожидаемых содержимых присутствуют под другими именами; два не найдены ни по пути, ни по SHA-256. Отдельный CHECKSUMS.json подтверждает 62/62 фактически перечисленных файла и не отменяет этот пробел.

### Ожидалось

- `data/catalog.json`
- `data/classification.md`
- `data/tables.md`
- `data/tetrachotomies-source-text.md`

### Наблюдаемые совпадения/кандидаты

- `data/classification.md: тот же SHA-256 у data/классификация разбиений и подгрупп.md`
- `data/tables.md: тот же SHA-256 у data/09-markdown-1-.md`

### Не найдено в подтверждённом составе

- `data/catalog.json`
- `data/tetrachotomies-source-text.md`

## M0007 — Неполный состав по внутреннему манифесту

- Связанный артефакт: [A0006 — Исправленный пакет аудита Тенсера—Минаева](artifacts/A0006/card.md)
- Статус: `incomplete_by_internal_manifest` — внутренний манифест указывает на отсутствующие файлы.
- Основание: Сопоставлены package-manifest.json (24 записи) и source-manifest.json (9 записей) с членами ZIP по относительному пути, размеру и SHA-256.

Манифест пакета: 19 точных совпадений, одно совпадение содержимого под другим путём, четыре отсутствующих содержимых. Манифест источников: 6 точных совпадений, одно под другим путём и два отсутствующих содержимых.

### Ожидалось

- `sources/.codex-upload-6a83d91047714bdba4669fd6bda48e71`
- `sources/.codex-upload-6e1a86afa65a4cfabfbb397c01c0efd1`
- `sources/.codex-upload-6f77ab2b01c24b2dbf05a07e99139d62`
- `statistics.json`
- `verify_report.py`

### Наблюдаемые совпадения/кандидаты

- `sources/.codex-upload-6a83d91047714bdba4669fd6bda48e71: такой же SHA-256 имеет sources/.codex-upload-01e6b54f44f84d1e9359afde19d38159`

### Не найдено в подтверждённом составе

- `sources/.codex-upload-6e1a86afa65a4cfabfbb397c01c0efd1 (нулевой размер по манифесту; путь отсутствует)`
- `sources/.codex-upload-6f77ab2b01c24b2dbf05a07e99139d62`
- `statistics.json`
- `verify_report.py`

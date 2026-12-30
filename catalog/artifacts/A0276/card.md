---
id: "A0276"
title: "R0028 · Семантические поля аспектов и проверка дихотомий: протокол (итерация II)"
kind: "research_package"
source_paths:
  - "agent-researches/future-research/R0028/Fields-RU-02.md"
  - "agent-researches/future-research/R0028/Fields-RU-02.zip"
  - "agent-researches/future-research/R0028/Fields-RU-02.zip.sha256"
  - "agent-researches/future-research/R0028/LICENSE-code"
  - "agent-researches/future-research/R0028/protocol.py"
  - "agent-researches/future-research/R0028/README.md"
  - "agent-researches/future-research/R0028/SHA256SUMS"
  - "agent-researches/future-research/R0028/site.csv"
  - "agent-researches/future-research/R0028/sources.csv"
  - "agent-researches/future-research/R0028/templates/codebook.csv"
  - "agent-researches/future-research/R0028/templates/codes.csv"
  - "agent-researches/future-research/R0028/templates/contexts.csv"
  - "agent-researches/future-research/R0028/templates/coverage.csv"
  - "agent-researches/future-research/R0028/templates/criteria.csv"
  - "agent-researches/future-research/R0028/templates/decisions.csv"
  - "agent-researches/future-research/R0028/templates/exclusions.csv"
  - "agent-researches/future-research/R0028/templates/features.csv"
  - "agent-researches/future-research/R0028/templates/items.csv"
  - "agent-researches/future-research/R0028/templates/mapping.csv"
  - "agent-researches/future-research/R0028/templates/membership.csv"
  - "agent-researches/future-research/R0028/templates/models.csv"
  - "agent-researches/future-research/R0028/templates/pairs.csv"
  - "agent-researches/future-research/R0028/templates/people.csv"
  - "agent-researches/future-research/R0028/templates/plan.json"
  - "agent-researches/future-research/R0028/templates/ratings.csv"
  - "agent-researches/future-research/R0028/templates/results.csv"
  - "agent-researches/future-research/R0028/templates/semes.csv"
  - "agent-researches/future-research/R0028/templates/senses.csv"
  - "agent-researches/future-research/R0028/templates/sources.csv"
  - "agent-researches/future-research/R0028/templates/splits.csv"
  - "agent-researches/future-research/R0028/templates/texts.csv"
  - "agent-researches/future-research/R0028/templates/votes.csv"
  - "agent-researches/future-research/R0028/test_synthetic.py"
representations: []
documented_date: "2026-12-29"
origin: "R0028, 2026-12-29, GPT-6.3 Astra High Standard. Продолжение A0275."
model: "не установлено"
prompt: "не установлено"
topics:
  - "semantics-literature"
  - "research-planning"
  - "trait-systems"
related_artifacts: []
---

# R0028 · Семантические поля аспектов и проверка дихотомий: протокол (итерация II)

## Описание

Уточнены девять приоритетных проверок семантики аспектов и АРП, 50 источников и ресурсов, 41 паспорт страницы сайта. Выделены ранние авторские материалы ЛСП 2017 и Лингвосоционика 2021, необходимость различить редакции и психонимические ядра. Предложен прогноз расстояния между двумя скрытыми классами из трёх остальных пар того же интераспектного отношения и сравнение всех 30 систем. Выявлены алгебраические вырождения суммарного отступа и равнопараметрической ridge-модели. Дополнительные проверки: граф RuWordNet, эквонимия, полисемия, сопоставление CLICS, независимые критерии 15 АРП. Пакет включает 22 шаблона CSV, JSON-план и валидатор; сообщено о 14 пройденных синтетических тестах. Эмбеддинги авторских материалов и реальные эксперименты не рассчитывались.

## Заявленные результаты

- Уточнены девять приоритетных проверок семантики аспектов и АРП, 50 источников и ресурсов, 41 паспорт страницы сайта. Выделены ранние авторские материалы ЛСП 2017 и Лингвосоционика 2021, необходимость различить редакции и психонимические ядра. Предложен прогноз расстояния между двумя скрытыми классами из трёх остальных пар того же интераспектного отношения и сравнение всех 30 систем. Выявлены алгебраические вырождения суммарного отступа и равнопараметрической ridge-модели. Дополнительные проверки: граф RuWordNet, эквонимия, полисемия, сопоставление CLICS, независимые критерии 15 АРП. Пакет включает 22 шаблона CSV, JSON-план и валидатор; сообщено о 14 пройденных синтетических тестах. Эмбеддинги авторских материалов и реальные эксперименты не рассчитывались. **Основание:** Fields-RU-02.md §§1–11; protocol and reported synthetic checks; no empirical validation.

## Исходные материалы и чтение

- В карточке не установлены отдельные исходные файлы.

**Открыть сначала:**
- [Fields-RU-02.md](<../../../agent-researches/future-research/R0028/Fields-RU-02.md>)
- [Fields-RU-02.zip](<../../../agent-researches/future-research/R0028/Fields-RU-02.zip>)

**Уровень чтения:** `full_report_and_package`.

## Происхождение

R0028, 2026-12-29, GPT-6.3 Astra High Standard. Продолжение A0275.

## Статус и проверки

- Состояние артефакта: `found_readable`.
- Состояние вычислительной проверки: `integrity_only`.
- CRC, 30 inner SHA-256 checks and separate MD verified; 50 source records and 41 site records independently counted. ZIP SHA-256 recorded. Child reported 14 synthetic tests passed; tests not rerun.

## Ограничения и неопределённости

- Авторская редакция словника и метки ядер, полей и сомнений требуют подтверждения; фактические версии локальных моделей не сверены.
- Независимые данные по типированным участникам и связи слов с ТИМами отсутствуют; эмпирическая валидность не установлена.
- Визуализации не готовы.
- Для будущих экспериментов используются опубликованные расширенные тезаурусы 2026 года; набросок ЛСП 2017 года сохраняется как исторический источник.

---

[Манифест файлов](manifest.json) · [Журнал проверок](verification.md)

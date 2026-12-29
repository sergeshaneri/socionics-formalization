# Пустой протокол следующей итерации

Заполняется до просмотра результатов. Это заготовка, не регистрация и не выполненный анализ.

- Версия, дата, ответственный, статус согласования и права доступа.
- Один основной вопрос, ID из methods.csv, единица наблюдения и единица переноса.
- Первичный исход и направление эффекта, минимальная полезная величина, зона эквивалентности и основания выбора.
- Позитивный и негативный контроли, критерий работоспособности измерения.
- Файлы, версии словарей и моделей, SHA-256, регистр, морфология, неизвестные слова, источник частот.
- Определение единицы смысла, правила работы с пропусками, совместными и альтернативными прочтениями, границы единиц, ядра и периферия.
- Критерии отбора, дедупликация и разбиение по семьям, документам, авторам и источникам, способ контроля темы.
- Число независимых единиц, пилотный расчёт точности, критерии завершения, доля тестовых данных.
- Базовые и полные модели, список ковариат и возможных посредников, алгоритм подбора и диагностика баланса.
- Обменные блоки и нулевая модель, правило интервалов, количество повторов, seed, поправка на множественность.
- Внешняя проверка, анализ чувствительности, заранее определённые неинтерпретируемые случаи.
- Для людей — согласие, минимизация данных, повторные оценки, раздельные роли, способ получения независимого критерия и хранения ключей.
- Отдельный журнал изменений после замораживания. Не переименовывать поисковые проверки в подтверждающие.

## Поля таблиц будущего проекта

Предполагаемые схемы. Никаких строк авторских данных в пакете нет.

- lexicon — item_id, source_version, source_locator, raw_form, lemma, pos, family_id, sense_hint, aspect_set, microfield, core_status, origin, frequency_source, log_frequency, oov_by_model.
- contexts — passage_id, item_id, corpus, genre, period, doc_group, author_group, topic_group, target_span, local_reference, selection_reason, fold.
- judgments — passage_id, panel, rater_code, round, span, sense_code, multiple_readings, focus_set, certainty, evidence, speaker, polarity, modality, discourse_relation, abstention_reason.
- pairs — pair_id, left_id, right_id, task, direction, control_block, outcome, rater_code, fold.
- provenance — source_id, label_source, corpus_source, lexical_overlap, shared_origin, training_exposure, independence_unknown.
- results — hypothesis_id, estimand, primary, split_unit, n_independent, point, lower, upper, p_raw, p_adjusted, positive_control, exclusions, conclusion, deviations.

Для персональных данных использовать псевдонимы. Ключ соответствий и текстовые оригиналы хранить отдельно от аналитической выгрузки. Выбор режима хранения и доступа согласовать до сбора.

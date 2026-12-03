"""Подписи таблиц для отчёта. В CSV сохраняются исходные имена колонок."""

COLUMNS = {
    "rows": "Строк",
    "unique_users": "Уникальных игроков",
    "duplicate_or_null_user_rows": "Повторов или пустых ID",
    "rows_with_nulls": "Строк с пропусками",
    "invalid_versions": "Некорректных групп",
    "invalid_rounds": "Некорректных раундов",
    "rounds_threshold": "Порог суммарных раундов (≥)",
    "share": "Доля игроков",
    "version": "Группа",
    "players": "Игроков",
    "retention_d1": "Удержание D1",
    "retention_d7": "Удержание D7",
    "mean_rounds": "Среднее раундов",
    "median_rounds": "Медиана раундов",
    "max_rounds": "Максимум раундов",
    "metric": "Метрика",
    "control": "Контроль",
    "treatment": "Эксперимент",
    "difference": "Разность",
    "relative_pct": "Относительное изменение, %",
    "ci_low": "Нижняя граница 95% ДИ",
    "ci_high": "Верхняя граница 95% ДИ",
    "permutation_p": "p перестановочного теста",
    "analytical_p": "p аналитического теста",
    "fdr_q": "q после BH FDR",
    "scenario": "Сценарий",
    "n": "Игроков",
    "control_mean": "Среднее в контроле",
    "treatment_mean": "Среднее в эксперименте"
}

VALUES = {
    "gate_30": "Барьер 30",
    "gate_40": "Барьер 40",
    "retention_1": "Удержание D1",
    "retention_7": "Удержание D7",
    "sum_gamerounds": "Раунды на игрока",
    "all_players": "Все наблюдения",
    "exclude_global_max": "Без максимума",
    "pooled_p99_winsorization": "Ограничение общим p99"
}


def russian_table(frame):
    """Вернуть копию таблицы с русскими заголовками и обозначениями строк."""
    result = frame.copy()
    for column in result.select_dtypes(include=["object", "string", "category"]).columns:
        result[column] = result[column].map(
            lambda value: VALUES.get(value, value) if isinstance(value, str) else value,
            na_action="ignore",
        )
    return result.rename(columns=COLUMNS)

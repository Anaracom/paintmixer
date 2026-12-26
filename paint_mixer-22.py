# === Stage 22: Аномальные значения ===
# Project: PaintMixer
from statistics import median, stdev


def detect_anomalies(record, field, k=1.5, reference=None):
    """
    Выявляет аномальные значения числового поля рецепта простым
    статистическим методом на основе квартилей.

    record: объект рецепта с доступом к полю через атрибут.
    field: название числового поля (например, "volume").
    k: коэффициент ИКП, множитель для определения порога аномалии.
    reference: справочный список значений поля для расчёта статистик.
                Если не задан, берётся из списка всех рецептов.

    Возвращает список кортежей (рецепт, значение, отклонение).
    """
    values = []
    if reference is not None:
        for item in reference:
            values.append(getattr(item, field))
    else:
        values = [getattr(item, field) for item in record]

    if len(values) < 4:
        return []

    lower_quartile = median(sorted(values)[: len(values) // 2])
    upper_quartile = median(sorted(values)[(len(values) + 1) // 2:])
    interquartile_range = upper_quartile - lower_quartile
    lower_bound = lower_quartile - k * interquartile_range
    upper_bound = upper_quartile + k * interquartile_range

    anomalies = []
    for item in record:
        value = getattr(item, field)
        if value < lower_bound or value > upper_bound:
            deviation = value - median(values)
            anomalies.append((item, value, deviation))

    return anomalies

# === Stage 21: Скользящее среднее ===
# Project: PaintMixer
from collections import deque


def moving_average(values, window):
    """Возвращает список скользящего среднего от числового показателя.

    window - размер скользящего окна (целое >= 1).
    Для первых window-1 значений результат усредняется по доступным данным.
    """
    if window < 1:
        raise ValueError("Размер окна должен быть не меньше 1")

    result = []
    window = deque(maxlen=window)
    for value in values:
        window.append(value)
        result.append(sum(window) / len(window))
    return result


def moving_average_by_recipe(recipes, field, window):
    """Вычисляет скользящее среднее числа, связанного с рецептом.

    recipes - итерируемый объект с рецептами.
    field - имя атрибута или метода, возвращающего числовое значение.
    window - размер скользящего окна.
    """
    values = []
    for recipe in recipes:
        value = getattr(recipe, field)() if callable(field) else getattr(recipe, field)
        values.append(value)
    return moving_average(values, window)

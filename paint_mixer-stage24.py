# === Stage 24: Топ записей ===
# Project: PaintMixer
def top_n_recipes(recipes, field, n):
    """

    Возвращает топ-N записей «рецепт» по выбранному показателю.

    recipes — список объектов с полем field; n — положительное целое число.

    """

    if n <= 0:
        return []

    if field not in recipes[0].__dict__:
        raise KeyError("Показатель не найден среди полей записи")

    return sorted(
        recipes,
        key=lambda recipe: getattr(recipe, field),
        reverse=True,
    )[:n]

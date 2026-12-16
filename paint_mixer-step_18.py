# === Stage 18: Просмотр истории ===
# Project: PaintMixer
def format_recipe_record(recipe):
    title = recipe.get("title", "")
    hue = recipe.get("hue", "")
    volume = recipe.get("volume", 0)
    date = recipe.get("date", "")
    return f"Рецепт: {title} | Оттенок: {hue} | Объём: {volume} мл | Дата: {date}"

def format_recipe_history(recipes):
    if not recipes:
        return "История пуста."
    lines = [f"История рецептов ({len(recipes)} записей):"]
    for index, recipe in enumerate(recipes, start=1):
        lines.append(f"{index}. {format_recipe_record(recipe)}")
    return "\n".join(lines)

def render_recipe_card(recipe):
    title = recipe.get("title", "")
    hue = recipe.get("hue", "")
    volume = recipe.get("volume", 0)
    date = recipe.get("date", "")
    lines = ["+" + "-" * 40 + "+",
             "| " + " " * 40 + " |",
             "| " + f"Название: {title}".ljust(40) + " |",
             "| " + f"Оттенок: {hue}".ljust(40) + " |",
             "| " + f"Объём: {volume} мл".ljust(40) + " |",
             "| " + f"Дата: {date}".ljust(40) + " |",
             "+" + "-" * 40 + "+"]
    return "\n".join(lines)

def summarize_recipe(recipe):
    title = recipe.get("title", "")
    hue = recipe.get("hue", "")
    volume = recipe.get("volume", 0)
    return f"Рецепт «{title}» ({hue}), {volume} мл"

def format_recipe_history_compact(recipes):
    if not recipes:
        return "История пуста."
    lines = [f"История ({len(recipes)} записей):"]
    for recipe in recipes:
        lines.append(summarize_recipe(recipe))
    return "\n".join(lines)

if __name__ == "__main__":
    sample = [
        {"title": "Бежевый", "hue": "70YR 8/3", "volume": 250, "date": "2024-05-01"},
        {"title": "Серый", "hue": "5YR 6/2", "volume": 180, "date": "2024-05-02"},
    ]
    print(format_recipe_history_compact(sample))
    print("\n")
    print(render_recipe_card(sample[0]))

# === Stage 23: Пересчёт пропорций ===
# Project: PaintMixer
from dataclasses import dataclass, field
from datetime import date
from typing import List, Dict


@dataclass
class Recipe:
    name: str
    shade: str
    volume: float
    date: date = field(default_factory=date)


@dataclass
class Pigment:
    name: str
    grams: float


@dataclass
class RecipeWithPigments:
    recipe: Recipe
    pigments: List[Pigment] = field(default_factory=list)


def recalculate_recipe(original: RecipeWithPigments, target_volume: float) -> RecipeWithPigments:
    if target_volume <= 0:
        raise ValueError("Объём пересчёта должен быть положительным")

    scale_factor = target_volume / original.recipe.volume
    if scale_factor < 0:
        raise ValueError("Объём пересчёта должен быть положительным")

    new_recipe = Recipe(
        name=original.recipe.name,
        shade=original.recipe.shade,
        volume=target_volume,
        date=original.recipe.date,
    )

    recalculated_pigments: List[Pigment] = []
    for pigment in original.pigments:
        new_grams = pigment.grams * scale_factor
        recalculated_pigments.append(Pigment(name=pigment.name, grams=new_grams))

    return RecipeWithPigments(recipe=new_recipe, pigments=recalculated_pigments)


def format_recipe(recipe: RecipeWithPigments) -> str:
    lines = [
        f"Рецепт: {recipe.recipe.name}",
        f"Оттенок: {recipe.recipe.shade}",
        f"Объём: {recipe.recipe.volume:.2f} мл",
        f"Дата: {recipe.recipe.date.isoformat()}",
        "",
        "Пигменты:",
    ]
    for pigment in recipe.pigments:
        lines.append(f"  {pigment.name}: {pigment.grams:.2f} г")
    return "\n".join(lines)


if __name__ == "__main__":
    original_recipe = RecipeWithPigments(
        recipe=Recipe(name="Синий", shade="Бирюзовый", volume=100.0, date=date(2024, 1, 15)),
        pigments=[
            Pigment(name="Голубой", grams=60.0),
            Pigment(name="Белый", grams=40.0),
        ],
    )

    recalc_recipe = recalculate_recipe(original_recipe, target_volume=250.0)
    print(format_recipe(recalc_recipe))

# === Stage 11: Группировка ===
# Project: PaintMixer
from collections import Counter


def group_by_hue(recipes):
    grouped = {}
    for recipe in recipes:
        hue = recipe.get("оттенок")
        grouped.setdefault(hue, []).append(recipe)
    return grouped


def count_by_hue(recipes):
    return Counter(recipe.get("оттенок") for recipe in recipes)

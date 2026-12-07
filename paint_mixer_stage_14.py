# === Stage 14: Поиск дубликатов ===
# Project: PaintMixer
import re
from datetime import datetime


def normalize_hue(value):
    text = str(value).strip().lower()
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"№|номер|номера?|№№", "", text, flags=re.IGNORECASE)
    text = re.sub(r"т\.?\.?е\.?|те\.?\.?е\.?", "те", text, flags=re.IGNORECASE)
    text = re.sub(r"об\.?\.?ъ\.?", "объём", text, flags=re.IGNORECASE)
    text = re.sub(r"мл\.?|м\.?л\.?", "мл", text, flags=re.IGNORECASE)
    text = re.sub(r"л\.?|л", "л", text, flags=re.IGNORECASE)
    text = re.sub(r"см\.?\.?3|см3", "см3", text, flags=re.IGNORECASE)
    text = re.sub(r"мл\.?|м\.?л", "мл", text, flags=re.IGNORECASE)
    text = re.sub(r"кг\.?|к\.?г\.?", "кг", text, flags=re.IGNORECASE)
    text = re.sub(r"гр\.?|г\.?р\.?", "г", text, flags=re.IGNORECASE)
    text = re.sub(r"мл\.?|м\.?л", "мл", text, flags=re.IGNORECASE)
    text = re.sub(r"[^a-z0-9а-яё\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_volume(value):
    text = normalize_hue(value)
    return text


def normalize_date(value):
    if not value:
        return ""
    text = str(value).strip()
    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%Y.%m.%d", "%m.%d.%Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%d.%m.%Y")
        except ValueError:
            continue
    return str(text)


def normalize_recipe(recipe):
    return {
        "name": normalize_hue(getattr(recipe, "name", getattr(recipe, "title", "") or "")),
        "hue": normalize_hue(getattr(recipe, "hue", getattr(recipe, "shade", "") or "")),
        "volume": normalize_volume(getattr(recipe, "volume", getattr(recipe, "volume_ml", "") or "")),
        "date": normalize_date(getattr(recipe, "date", getattr(recipe, "created", "") or "")),
    }


def canonical_key(normalized):
    return "|".join([normalize_hue(normalized["name"]),
                     normalize_hue(normalized["hue"]),
                     normalize_hue(normalized["volume"]),
                     normalize_hue(normalized["date"])])


def find_duplicate_recipes(recipes):
    duplicates = {}
    seen = {}
    for recipe in recipes:
        normalized = normalize_recipe(recipe)
        key = canonical_key(normalized)
        if key and key not in seen:
            seen[key] = normalized
    for recipe in recipes:
        normalized = normalize_recipe(recipe)
        key = canonical_key(normalized)
        if key and key in seen and seen[key] is not normalized:
            duplicates.setdefault(key, []).append(recipe)
    return duplicates

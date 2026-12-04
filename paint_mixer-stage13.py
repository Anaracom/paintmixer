# === Stage 13: Быстрые фильтры ===
# Project: PaintMixer
from datetime import date, timedelta


def _today():
    return date.today()


def _days_ago(days):
    return _today() - timedelta(days=days)


def is_recipe_today(recipe, today=None):
    if today is None:
        today = _today()
    return recipe.get("date") == today


def is_recipe_this_week(recipe, today=None):
    if today is None:
        today = _today()
    start = _days_ago((today.weekday() + 1) % 7)
    end = start + timedelta(days=6)
    return start <= recipe.get("date") <= end


def is_recipe_expired(recipe, today=None):
    if today is None:
        today = _today()
    return recipe.get("date") < today

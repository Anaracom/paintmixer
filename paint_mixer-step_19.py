# === Stage 19: Недельный отчёт ===
# Project: PaintMixer
from datetime import datetime, timedelta


def build_week_report(recipes, pigments, start_date):
    """Собрать недельный отчёт по рецептам и пигментам.

    recipes: список объектов с полями name, shade, volume, date.
    pigments: список объектов с полями name и used_volume.
    start_date: дата начала отчётного периода.
    """
    end_date = start_date + timedelta(days=6)
    window_start = start_date.strftime("%Y-%m-%d")
    window_end = end_date.strftime("%Y-%m-%d")
    lines = []
    lines.append("Недельный отчёт PaintMixer")
    lines.append("=" * 40)
    lines.append(f"Период: {window_start} - {window_end}")
    lines.append("")
    lines.append("Рецепты:")
    lines.append("-" * 40)
    lines.append(f"{'Название':<20} {'Оттенок':<12} {'Объём (мл)':>12} {'Дата':>12}")
    lines.append("-" * 56)
    for recipe in recipes:
        if window_start <= recipe.date <= window_end:
            lines.append(
                f"{recipe.name:<20} {recipe.shade:<12} "
                f"{recipe.volume:>12} {recipe.date:>12}"
            )
    lines.append("")
    lines.append("Пигменты:")
    lines.append("-" * 40)
    lines.append(f"{'Пигмент':<20} {'Использовано (г)':>18}")
    lines.append("-" * 38)
    for pigment in pigments:
        lines.append(f"{pigment.name:<20} {pigment.used_volume:>18.2f}")
    total_volume = sum(r.volume for r in recipes if window_start <= r.date <= window_end)
    total_mass = sum(p.used_volume for p in pigments)
    lines.append("")
    lines.append(f"Всего отлитых смесей: {len([r for r in recipes if window_start <= r.date <= window_end])} шт.")
    lines.append(f"Общий объём: {total_volume:.2f} мл")
    lines.append(f"Общее потребление пигмента: {total_mass:.2f} г")
    return "\n".join(lines)

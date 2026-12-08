# === Stage 15: Массовое обновление ===
# Project: PaintMixer
from dataclasses import dataclass, field
from datetime import date
from typing import List, Callable


@dataclass
class Recipe:
    name: str
    shade: str
    volume: float
    created: date = date.today()


@dataclass
class Pigment:
    name: str
    color: str
    price: float


class PaintMixer:
    def __init__(self):
        self._recipes: List[Recipe] = []
        self._pigments: List[Pigment] = []

    def add_recipe(self, recipe: Recipe) -> None:
        self._recipes.append(recipe)

    def add_pigment(self, pigment: Pigment) -> None:
        self._pigments.append(pigment)

    def preview(self, predicate: Callable[[Recipe], bool]) -> List[dict]:
        result = []
        for recipe in self._recipes:
            if predicate(recipe):
                result.append({
                    "id": id(recipe),
                    "name": recipe.name,
                    "shade": recipe.shade,
                    "volume": recipe.volume,
                    "created": recipe.created.isoformat(),
                })
        return result

    def update(self, predicate: Callable[[Recipe], bool],
               new_volume: float, new_created: date = None) -> List[dict]:
        if new_created is None:
            new_created = date.today()
        changed = []
        for recipe in self._recipes:
            if predicate(recipe):
                old_volume = recipe.volume
                recipe.volume = new_volume
                recipe.created = new_created
                changed.append({
                    "id": id(recipe),
                    "name": recipe.name,
                    "old_volume": old_volume,
                    "new_volume": new_volume,
                    "new_created": new_created.isoformat(),
                })
        return changed

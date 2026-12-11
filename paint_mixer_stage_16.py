# === Stage 16: Смена статуса ===
# Project: PaintMixer
from datetime import date
from enum import Enum


class RecipeStatus(Enum):
    DRAFT = "черновик"
    MIXED = "смешан"
    USED = "использован"
    ARCHIVED = "архив"


class Recipe:
    def __init__(self, name, shade, volume, created):
        self.name = name
        self.shade = shade
        self.volume = volume
        self.created = created
        self.status = RecipeStatus.DRAFT
        self.reason = None

    def set_status(self, new_status, reason):
        valid_transitions = {
            RecipeStatus.DRAFT: {RecipeStatus.MIXED, RecipeStatus.ARCHIVED},
            RecipeStatus.MIXED: {RecipeStatus.USED, RecipeStatus.ARCHIVED},
            RecipeStatus.USED: {RecipeStatus.ARCHIVED},
            RecipeStatus.ARCHIVED: set(),
        }
        allowed = valid_transitions.get(self.status, set())
        if new_status not in allowed:
            raise ValueError(
                f"Запрещённый переход из '{self.status.value}' "
                f"в '{new_status.value}'"
            )
        if not reason or not reason.strip():
            raise ValueError("Причина перехода обязательна")
        self.status = new_status
        self.reason = reason.strip()

    def __repr__(self):
        return (
            f"Recipe(name={self.name!r}, status={self.status.value!r}, "
            f"reason={self.reason!r})"
        )

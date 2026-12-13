# === Stage 17: История изменений ===
# Project: PaintMixer
from datetime import datetime


class RecipeHistoryEntry:
    def __init__(self, field_name, old_value, new_value, changed_at):
        self.field_name = field_name
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at

    def __repr__(self):
        return (
            f"RecipeHistoryEntry(field={self.field_name!r}, "
            f"old={self.old_value!r}, new={self.new_value!r}, "
            f"at={self.changed_at!r})"
        )


class RecipeHistory:
    def __init__(self):
        self._entries = []

    def add(self, field_name, old_value, new_value):
        self._entries.append(
            RecipeHistoryEntry(
                field_name=field_name,
                old_value=old_value,
                new_value=new_value,
                changed_at=datetime.now(),
            )
        )

    def __iter__(self):
        return iter(self._entries)

    def __len__(self):
        return len(self._entries)

    def __repr__(self):
        return f"RecipeHistory(entries={self._entries!r})"

    def to_lines(self):
        lines = []
        for entry in self._entries:
            lines.append(
                f"[{entry.changed_at}] {entry.field_name}: {entry.old_value!r} -> {entry.new_value!r}"
            )
        return lines


def record_change(history, field_name, old_value, new_value):
    history.add(field_name, old_value, new_value)
    return new_value


def format_history(history):
    if not history:
        return "История изменений пуста."
    return "\n".join(history.to_lines())

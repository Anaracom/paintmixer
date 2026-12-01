# === Stage 12: Постраничный вывод ===
# Project: PaintMixer
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date


@dataclass
class Recipe:
    title: str
    tint: str
    volume: int
    created: date


class Paginator(ABC):
    @abstractmethod
    def page(self, recipes, page_number, page_size):
        ...


class SimplePaginator(Paginator):
    def page(self, recipes, page_number, page_size):
        if page_size <= 0:
            raise ValueError("page_size должен быть положительным")
        if page_number <= 0:
            raise ValueError("page_number должен быть положительным")
        start = (page_number - 1) * page_size
        end = start + page_size
        return recipes[start:end], page_number, page_size


def paginate(recipes, page_number, page_size):
    paginator = SimplePaginator()
    return paginator.page(recipes, page_number, page_size)


def total_pages(recipes, page_size):
    if page_size <= 0:
        raise ValueError("page_size должен быть положительным")
    if len(recipes) <= 0:
        return 0
    return (len(recipes) + page_size - 1) // page_size


def has_next_page(recipes, page_number, page_size):
    return page_number * page_size < len(recipes)


def has_previous_page(recipes, page_number):
    return page_number > 1


if __name__ == "__main__":
    sample = [
        Recipe("Красный", "red", 100, date(2024, 1, 1)),
        Recipe("Синий", "blue", 200, date(2024, 1, 2)),
        Recipe("Зелёный", "green", 300, date(2024, 1, 3)),
        Recipe("Жёлтый", "yellow", 400, date(2024, 1, 4)),
        Recipe("Фиолетовый", "purple", 500, date(2024, 1, 5)),
    ]

    page_number, page_size = 1, 2
    page_recipes, current, current_size = paginate(sample, page_number, page_size)
    print("Страница", current, "из", total_pages(sample, page_size))
    print("Элементов на странице:", len(page_recipes))
    print("Есть следующая:", has_next_page(sample, current, current_size))
    print("Есть предыдущая:", has_previous_page(sample, current))

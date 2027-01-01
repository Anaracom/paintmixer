# === Stage 25: Текстовая гистограмма ===
# Project: PaintMixer
from statistics import median


def build_histogram(values):
    if not values:
        return []
    buckets = 10
    minimum = min(values)
    maximum = max(values)
    if minimum == maximum:
        width = 1
    else:
        width = (maximum - minimum) / buckets
        if width == 0:
            width = 1
    ranges = []
    for index in range(buckets):
        lower = minimum + index * width
        upper = minimum + (index + 1) * width
        ranges.append((lower, upper))
    counts = [0] * buckets
    for value in values:
        for index, (lower, upper) in enumerate(ranges):
            if lower <= value < upper:
                counts[index] += 1
                break
    blocks = []
    for count in counts:
        blocks.append('#' * count)
    lines = []
    for index, (lower, upper) in enumerate(ranges):
        label = f'{lower:g}-{upper:g}'
        lines.append(f'{label:<12} {blocks[index]}')
    lines.append('-' * 12 + ' ' + '-' * max(len(str(c)) for c in counts))
    lines.append('Среднее: ' + f'{sum(values) / len(values):g}')
    lines.append('Медиана: ' + f'{median(values):g}')
    lines.append('Объектов: ' + str(len(values)))
    return lines


def print_histogram(values):
    for line in build_histogram(values):
        print(line)

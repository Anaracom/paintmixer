# === Stage 20: Месячный отчёт ===
# Project: PaintMixer
from datetime import datetime, timedelta


def month_start(date):
    return date.replace(day=1)


def month_end(date):
    return month_start(date) + timedelta(days=30)


def same_month(a, b):
    return a.year == b.year and a.month == b.month


def month_label(date):
    return f"{date.year}-{date.month:02d}"


class MonthlyReport:
    def __init__(self, date, last_date):
        self.date = date
        self.last_date = last_date
        self.current = {}
        self.last = {}

    def add(self, key, value):
        self.current[key] = self.current.get(key, 0) + value

    def add_last(self, key, value):
        self.last[key] = self.last.get(key, 0) + value

    def totals(self, source):
        return sum(source.values())

    def compare(self):
        cur = self.totals(self.current)
        last = self.totals(self.last)
        diff = cur - last
        return {
            "month": month_label(self.date),
            "current": cur,
            "last": last,
            "difference": diff,
            "percent": round(diff / last * 100, 2) if last else 0,
        }


def build_report(records, current_date, last_date):
    report = MonthlyReport(current_date, last_date)
    for record in records:
        date = record.get("date")
        if date is None:
            continue
        if same_month(date, current_date):
            report.add(record.get("key", "default"), record.get("value", 0))
        elif same_month(date, last_date):
            report.add_last(record.get("key", "default"), record.get("value", 0))
    return report

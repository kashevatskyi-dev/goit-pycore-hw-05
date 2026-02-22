#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, List, Optional


def parse_log_line(line: str) -> Optional[dict]:
    """
    Парсить рядок логу формату:
    YYYY-MM-DD HH:MM:SS LEVEL Message...

    Повертає словник:
    {"date": "...", "time": "...", "level": "...", "message": "..."}
    або None, якщо рядок не відповідає формату.
    """
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return None

    date_part, time_part, level_part, message_part = parts
    return {
        "date": date_part,
        "time": time_part,
        "level": level_part.upper(),
        "message": message_part,
    }


def load_logs(file_path: str) -> List[dict]:
    """
    Завантажує лог-файл та повертає список розпарсених записів.
    Некоректні рядки пропускає.
    """
    logs: List[dict] = []
    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                parsed = parse_log_line(line)
                if parsed is not None:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено: {file_path}")
        return []
    except PermissionError:
        print(f"Помилка: немає прав доступу до файлу: {file_path}")
        return []
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return []

    return logs


def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    """
    Повертає тільки записи заданого рівня (регістр неважливий).
    Використовує filter (елемент функціонального програмування).
    """
    level = level.upper()
    return list(filter(lambda item: item.get("level") == level, logs))


def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    """
    Підраховує кількість записів за рівнями.
    """
    counts: Dict[str, int] = {}
    for item in logs:
        lvl = item.get("level", "UNKNOWN")
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    """
    Виводить таблицю з кількістю записів за рівнями.
    """
    if not counts:
        print("Немає даних для відображення.")
        return

    # Показуємо відомі рівні першими, потім інші (якщо раптом зустрінуться)
    known = ["INFO", "ERROR", "DEBUG", "WARNING"]
    ordered_levels = [lvl for lvl in known if lvl in counts] + sorted(
        [lvl for lvl in counts if lvl not in known]
    )

    col1 = "Рівень"
    col2 = "Кількість"
    w1 = max(len(col1), *(len(lvl) for lvl in ordered_levels))
    w2 = max(len(col2), *(len(str(counts[lvl])) for lvl in ordered_levels))

    print(f"{col1:<{w1}} | {col2:>{w2}}")
    print(f"{'-' * w1}-+-{'-' * w2}")

    for lvl in ordered_levels:
        print(f"{lvl:<{w1}} | {counts[lvl]:>{w2}}")


def display_filtered_logs(filtered: List[dict], level: str) -> None:
    """
    Виводить відфільтровані записи у читабельному вигляді.
    """
    level = level.upper()
    if not filtered:
        print(f"\nЗаписів рівня {level} не знайдено.")
        return

    print(f"\nЗаписи рівня {level}:")
    for item in filtered:
        print(f"{item['date']} {item['time']} {item['level']} {item['message']}")


def main(argv: List[str]) -> int:
    """
    CLI:
      python log_analyzer.py /path/to/log.txt
      python log_analyzer.py /path/to/log.txt error
    """
    if len(argv) < 2:
        print("Використання:")
        print("  python log_analyzer.py <шлях_до_логу> [level]")
        print("Приклад:")
        print("  python log_analyzer.py logs.txt error")
        return 1

    file_path = argv[1]
    level = argv[2] if len(argv) >= 3 else None

    logs = load_logs(file_path)
    if not logs:
        # або файл порожній/нечитабельний, або всі рядки некоректні
        return 1

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        filtered = filter_logs_by_level(logs, level)
        display_filtered_logs(filtered, level)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

import datetime
from pathlib import Path
from typing import List, Optional
import openpyxl

from manual_events import MANUAL_EVENTS

# Основна директорія проекту:
BASE_DIR = Path(__file__).resolve().parent

# Місце збереження готового Excel (тут gitignore)
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "Sport_Calendar_2027.xlsx"

def build_workbook(
    events: Optional[List] = None,
    output_path: Path = OUTPUT_FILE,
    year: int = 2027,
) -> Path:
    """Головна функція збірки календаря:"""
    # Якщо події не передались, підтягуємо джерела та мануал ввід
    if events is None:
        events = list(MANUAL_EVENTS)

    # Перед збереженням перевіримо, що папка output існує:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    #  Крок 2: створити книгу та аркуш openpyxl + шапку таблиці
    #  Крок 3: пройтися по тижнях року, розставити дати, сезони та події
    #  Крок 4: додати легенду праворуч, ширину колонок, закріплення панелей і зберегти

    return output_path


if __name__ == "__main__":
    # Тестовий запуск
    target_path = build_workbook()
    print(f"[Крок 1 ОК] шлях {target_path}")
    print(f"[Крок 1 ОК] мануал події {len(MANUAL_EVENTS)}")
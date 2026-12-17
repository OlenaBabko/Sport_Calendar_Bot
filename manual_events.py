import datetime
from typing import List, Tuple


# Легенда:
# Формат: (start_date, end_date, label, category, summary_text, is_approx_month) 
# label - назва змагань, 
# category: "FootO" | "TrailO" | "ARDF"
# summary_text - інфо,
# is_approx_month - False якщо відома точна дата, 
                    # True коли тільки місяць - інший шрифт, розміщення в кінці міс)


EventItem = Tuple[datetime.date, datetime.date, str, str, str, bool]

MANUAL_EVENTS: List[EVENTItem] = [
    # Ручне додавання (вийнятки):
    (   datetime.date(2027, 1, 5),
        datetime.date(2027, 1, 18),
        "Швеція, Міро",
        "FootO",
        "5-18.01_Швеція (Міро)",
        False,
    ),

    # 

]

from collections import defaultdict
from typing import Any, Dict, List, Tuple
from tabulate import tabulate
from .base import Report




class PerformanceReport(Report):
    """
    Реализация отчёта, агрегирующего показатели "performance"
    по должностям и выводящего среднее значение.
    """


    def run(self, rows: List[Dict[str, Any]]) -> Tuple[List[str], List[Tuple[str, float]]]:
        """
        Вычисляет среднее значение производительности для каждой должности.


        Параметры
        ---------
        rows : List[Dict[str, Any]]
        Список словарей, представляющих строки CSV. Каждая строка должна
        содержать ключи `position` и `performance`. Строки без этих полей
        или с некорректным значением производительности пропускаются.


        Возвращает
        ----------
        Tuple[List[str], List[Tuple[str, float]]]
        Заголовки и список кортежей: (должность, среднее значение).
        """
        sums: Dict[str, float] = defaultdict(float)
        counts: Dict[str, int] = defaultdict(int)


        for r in rows:
            pos = r.get("position")
            perf_raw = r.get("performance")


            if not pos or perf_raw is None:
                    continue

            try:
                perf = float(perf_raw)
            except (TypeError, ValueError):
                continue


            sums[pos] += perf
            counts[pos] += 1


        result: List[Tuple[str, float]] = [
            (pos, round(sums[pos] / counts[pos], 2)) for pos in sums
            ]


        result.sort(key=lambda x: x[1], reverse=True)


        headers = ["Должность", "Средняя производительность"]
        return headers, result


    def print(self, result: Tuple[List[str], List[Tuple[str, float]]]) -> None:
            """
            Выводит обработанный отчёт в виде таблицы с форматированием GitHub.


            Параметры
            ---------
            result : Tuple[List[str], List[Tuple[str, float]]]
            Результат работы метода `run`.
            """
            headers, rows = result
            print(tabulate(rows, headers=headers, tablefmt="github"))
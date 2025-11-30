from abc import ABC, abstractmethod
from typing import Any, Dict, List, Tuple

class Report(ABC):
    """
    Абстрактный базовый класс для всех типов отчётов.


    Каждый отчёт должен реализовать два метода:
    - run: обрабатывает входные строки и возвращает структурированный результат.
    - print: выводит обработанный результат в человеко-читаемом виде.
    """


    @abstractmethod
    def run(self, rows: List[Dict[str, Any]]) -> Tuple[List[str], List[Tuple[str, float]]]:
        """
        Обрабатывает входные данные и формирует отчёт.


        Параметры
        ---------
        rows : List[Dict[str, Any]]
        Список словарей, представляющих строки CSV-файлов.


        Возвращает
        ----------
        Tuple[List[str], List[Tuple[str, float]]]
        Кортеж, где первый элемент — список заголовков колонок,
        второй — список строк отчёта. Каждая строка — кортеж.
        """
        raise NotImplementedError


    @abstractmethod
    def print(self, result: Tuple[List[str], List[Tuple[str, float]]]) -> None:
        """
        Выводит или печатает сформированный отчёт.


        Параметры
        ---------
        result : Tuple[List[str], List[Tuple[str, float]]]
        Результат, возвращённый методом `run`.
        """
        raise NotImplementedError
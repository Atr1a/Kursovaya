# analysis_service.py
from typing import Dict, List
from strategy import SumStrategy, MeanStrategy, MinStrategy, MaxStrategy
from models import Settlement


class AnalysisService:
    def __init__(self):
        self._strategies = {
            "sum": SumStrategy(),
            "mean": MeanStrategy(),
            "min": MinStrategy(),
            "max": MaxStrategy()
        }

    def get_statistics(self, settlements: List[Settlement]) -> Dict[str, float]:
        populations = [s.population for s in settlements]
        budgets = [s.budget for s in settlements]

        return {
            "population_sum": self._strategies["sum"].aggregate(populations),
            "population_mean": self._strategies["mean"].aggregate(populations),
            "population_min": self._strategies["min"].aggregate(populations),
            "population_max": self._strategies["max"].aggregate(populations),

            "budget_sum": self._strategies["sum"].aggregate(budgets),
            "budget_mean": self._strategies["mean"].aggregate(budgets),
            "budget_min": self._strategies["min"].aggregate(budgets),
            "budget_max": self._strategies["max"].aggregate(budgets)
        }

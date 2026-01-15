# strategy.py
from abc import ABC, abstractmethod
from typing import List


class AggregationStrategy(ABC):
    @abstractmethod
    def aggregate(self, values: List[float]) -> float:
        pass


class SumStrategy(AggregationStrategy):
    def aggregate(self, values: List[float]) -> float:
        return sum(values) if values else 0.0


class MeanStrategy(AggregationStrategy):
    def aggregate(self, values: List[float]) -> float:
        return (sum(values) / len(values)) if values else 0.0


class MinStrategy(AggregationStrategy):
    def aggregate(self, values: List[float]) -> float:
        return min(values) if values else 0.0


class MaxStrategy(AggregationStrategy):
    def aggregate(self, values: List[float]) -> float:
        return max(values) if values else 0.0

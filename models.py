# models.py
from typing import Optional
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Settlement(Base):
    __tablename__ = "settlements"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    settlement_type = Column(String, nullable=False)
    parent = Column(String)
    population = Column(Integer, default=0)
    budget = Column(Integer, default=0)
    head = Column(String)

    def __init__(self, name: str, settlement_type: str, parent: Optional[str],
                 population: int, budget: int, head: Optional[str]):
        self.name = name
        self.settlement_type = settlement_type
        self.parent = parent
        self.population = int(population)
        self.budget = int(budget)
        self.head = head

    def to_dict(self):
        return {
            "id": getattr(self, "id", None),
            "name": self.name,
            "settlement_type": self.settlement_type,
            "parent": self.parent,
            "population": self.population,
            "budget": self.budget,
            "head": self.head
        }


class SettlementFactory:
    @staticmethod
    def create(name: str, settlement_type: str, parent: Optional[str],
               population: int, budget: int, head: Optional[str]) -> Settlement:
        return Settlement(name, settlement_type, parent, population, budget, head)

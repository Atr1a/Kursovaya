# repository.py
import csv
from typing import List
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Settlement, Base, SettlementFactory

DATABASE_URL = "sqlite:///settlements.db"

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine)


Base.metadata.create_all(engine)


class SettlementRepository:
    def __init__(self):
        self._session: Session = SessionLocal()

    def add(self, settlement: Settlement):
        self._session.add(settlement)
        self._session.commit()
        self._session.refresh(settlement)
        return settlement

    def get_all(self) -> List[Settlement]:
        return self._session.query(Settlement).all()

    def clear(self):
        self._session.query(Settlement).delete()
        self._session.commit()

    def load_from_csv(self, file_path: str) -> int:
        count = 0
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                s = SettlementFactory.create(
                    name=row.get("name", ""),
                    settlement_type=row.get("settlement_type", ""),
                    parent=row.get("parent"),
                    population=int(row.get("population", 0)),
                    budget=int(row.get("budget", 0)),
                    head=row.get("head")
                )
                self.add(s)
                count += 1
        return count

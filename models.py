from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


# Modele ORM
class Course(Base):
    __tablename__ = "courses"

    # Colonnes
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    coach: Mapped[str] = mapped_column(String(100), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    registered_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    price: Mapped[float] = mapped_column(Float, nullable=False)

    def remaining_places(self) -> int:
        return self.capacity - self.registered_count

    def potential_revenue(self) -> float:
        return self.capacity * self.price

    def current_revenue(self) -> float:
        return self.registered_count * self.price

    # Inscription
    def is_full(self) -> bool:
        return self.registered_count >= self.capacity

    def register_person(self) -> None:
        if self.is_full():
            raise ValueError("Ce cours est complet.")
        self.registered_count += 1

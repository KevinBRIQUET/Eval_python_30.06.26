from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Course


# Creation
def create_course(
    session: Session,
    name: str,
    coach: str,
    capacity: int,
    price: float,
) -> Course:
    name = name.strip()
    coach = coach.strip()

    if not name:
        raise ValueError("Le nom du cours est obligatoire.")
    if not coach:
        raise ValueError("Le nom du coach est obligatoire.")
    if capacity <= 0:
        raise ValueError("La capacite doit etre superieure a 0.")
    if price < 0:
        raise ValueError("Le prix ne peut pas etre negatif.")

    course = Course(
        name=name,
        coach=coach,
        capacity=capacity,
        registered_count=0,
        price=price,
    )
    session.add(course)
    session.commit()
    session.refresh(course)
    return course


# Lecture
def get_all_courses(session: Session) -> list[Course]:
    statement = select(Course).order_by(Course.id)
    return list(session.scalars(statement))


def get_course_by_id(session: Session, course_id: int) -> Course | None:
    return session.get(Course, course_id)


# Inscription
def register_to_course(session: Session, course_id: int) -> str:
    course = get_course_by_id(session, course_id)

    if course is None:
        return "not_found"
    if course.is_full():
        return "full"

    course.register_person()
    session.commit()
    session.refresh(course)
    return "ok"


# Filtrage
def get_full_courses(session: Session) -> list[Course]:
    statement = (
        select(Course)
        .where(Course.registered_count == Course.capacity)
        .order_by(Course.id)
    )
    return list(session.scalars(statement))

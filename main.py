from database import SessionLocal, init_db
from models import Course
from services import (
    create_course,
    get_all_courses,
    get_full_courses,
    register_to_course,
)


# Formatage
def format_money(amount: float) -> str:
    return f"{amount:.2f}".replace(".", ",") + " EUR"


# Saisie utilisateur
def ask_required_text(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ce champ est obligatoire.")


def ask_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Veuillez saisir un nombre entier valide.")
            continue

        if value > 0:
            return value
        print("Veuillez saisir un nombre superieur a 0.")


def ask_course_id(prompt: str) -> int | None:
    try:
        return int(input(prompt))
    except ValueError:
        print("Identifiant invalide.")
        return None


def ask_price(prompt: str) -> float:
    while True:
        raw_value = input(prompt).replace(",", ".")
        try:
            value = float(raw_value)
        except ValueError:
            print("Veuillez saisir un prix valide.")
            continue

        if value >= 0:
            return value
        print("Le prix ne peut pas etre negatif.")


# Affichage
def display_course(course: Course) -> None:
    print(f"#{course.id} - {course.name}")
    print(f"Coach : {course.coach}")
    print(f"Places : {course.registered_count} / {course.capacity}")
    print(f"Places restantes : {course.remaining_places()}")
    print(f"Prix du cours : {format_money(course.price)}")
    print(f"CA potentiel : {format_money(course.potential_revenue())}")
    print(f"CA actuel : {format_money(course.current_revenue())}")


def display_full_course(course: Course) -> None:
    print(f"#{course.id} - {course.name}")
    print(f"Coach : {course.coach}")
    print(f"Places : {course.registered_count} / {course.capacity}")


# Ecrans
def create_course_screen(session) -> None:
    name = ask_required_text("Nom du cours : ")
    coach = ask_required_text("Coach : ")
    capacity = ask_positive_int("Capacite : ")
    price = ask_price("Prix : ")

    try:
        create_course(session, name, coach, capacity, price)
    except ValueError as error:
        print(error)
    else:
        print("Cours ajoute avec succes.")


def show_courses_screen(session) -> None:
    courses = get_all_courses(session)

    if not courses:
        print("Aucun cours enregistre.")
        return

    for course in courses:
        display_course(course)
        print()


def register_screen(session) -> None:
    course_id = ask_course_id("Identifiant du cours : ")
    if course_id is None:
        return

    result = register_to_course(session, course_id)
    if result == "ok":
        print("Inscription validee.")
    elif result == "full":
        print("Impossible : ce cours est complet.")
    else:
        print("Cours introuvable.")


def show_full_courses_screen(session) -> None:
    courses = get_full_courses(session)

    if not courses:
        print("Aucun cours complet.")
        return

    print("Cours complets :")
    for course in courses:
        display_full_course(course)
        print()


# Menu
def show_menu() -> None:
    print("=== Group Classes Manager ===")
    print("1. Creer un cours")
    print("2. Afficher les cours")
    print("3. Inscrire une personne a un cours")
    print("4. Afficher les cours complets")
    print("5. Quitter")


# Programme principal
def main() -> None:
    init_db()

    with SessionLocal() as session:
        while True:
            show_menu()
            choice = input("Votre choix : ").strip()

            if choice == "1":
                create_course_screen(session)
            elif choice == "2":
                show_courses_screen(session)
            elif choice == "3":
                register_screen(session)
            elif choice == "4":
                show_full_courses_screen(session)
            elif choice == "5":
                print("Fermeture de l'application.")
                break
            else:
                print("Choix invalide.")


if __name__ == "__main__":
    main()

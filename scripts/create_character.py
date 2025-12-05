from tinydb import TinyDB
from scripts.menu import select_option

db = TinyDB('db.json')

def write_character_to_db(name, age, sex, race, char_class):
    db.insert({'name': name, 'age': age, 'sex': sex, 'race': race, 'class': char_class})

def ask_age(min_age=20, max_age=500):
    """Prompt until the user provides an age within the allowed range."""
    while True:
        raw = input(f"Enter your age ({min_age} - {max_age}): ").strip()
        try:
            age = int(raw)
        except ValueError:
            print("Not a number. Try again.")
            continue
        if min_age <= age <= max_age:
            return age
        print(f"Age must be between {min_age} and {max_age}. Try again.")

def create_character():
    name = input("Enter your name: ")

    chosen_class = select_option(
        options=["Demon", "Angel"],
        title="Choose your class (Up/Down then Enter)",
    )

    age = ask_age()

    chosen_sex = select_option(
        options=["Male", "Female", "Hermaphrodite"],
        title="Choose your sex (Up/Down then Enter)",
    )

    if chosen_class == "Demon":
        chosen_race = select_option(
            options=["Valkognar", "Kallikantzaros", "Nachzehrer", "Tikbalang"],
            title="Choose your race (Up/Down then Enter)",
        )
    else:
        chosen_race = select_option(
            options=["Shen", "Eudaemon", "Lysari", "Alfar"],
            title="Choose your race (Up/Down then Enter)",
        )
    
    write_character_to_db(name, age, chosen_sex, chosen_class, chosen_race)
    print(f"\nWelcome, {name} the {chosen_sex} {chosen_class}!")
    

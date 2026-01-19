"""

Deste islemleri

"""

from storage import load_data, save_data

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

DECK_FILE = "deck.json"

def add_deck(username):
    decks = load_data(DECK_FILE)

    name = input("Deste adi: ")
    description = input("Aciklama: ")

    deck_id = len(decks) + 1

    deck = {
        "id": deck_id,
        "username": username,
        "name": name,
        "description": description,
    }

    decks.append(deck)
    save_data(DECK_FILE, decks)

    print("✔ Deste basariyla eklendi.")

#kullanici destelerinin listelenmesi fonksiyonu
def list_decks(username):

    decks = load_data(DECK_FILE)

    print("--- Desteleriniz ---")

    bulundu = False
    for deck in decks:
        if deck["username"] == username:
            print(f"{deck['id']} - {deck['name']}")
            bulundu = True

    if not bulundu:
        print(RED + "Henuz bir desteniz yok." + RESET)
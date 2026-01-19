"""

Kart (Card) islemleri
- Kart ekleme
- Kart listeleme (deste bazli)

"""

from storage import load_data, save_data

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

CARDS_FILE = "cards.json"
DECK_FILE = "deck.json"


#Kart ekleme fonksuyonu:
def add_card(username):

    decks = load_data(DECK_FILE)
    user_decks = [d for d in decks if d["username"] == username]

    if not user_decks:
        print(RED + "Once bir deste olusturun." + RESET)
        return

    print("--- Desteler ---")
    for d in user_decks:
        print(f"{d['id']} - {d['name']}")

    deck_id = input("Kart ID: ")
    if not deck_id.isdigit():
        print(RED + "Gecersiz ID." + RESET)
        return

    deck_id = int(deck_id)

    if deck_id not in [d["id"] for d in user_decks]:
        print(RED + "Bu deste size ait degil." + RESET)
        return

    front = input("Soru (front): ")
    back = input("Cevap (back): ")

    cards = load_data(CARDS_FILE)
    card_id = len(cards) + 1

    card ={
        "card_id": card_id,
        "deck_id": deck_id,
        "front": front,
        "back": back
    }

    cards.append(card)
    save_data(CARDS_FILE, cards)

    print(GREEN + "✔ Kart basariyla eklendi." + RESET)

def list_cards(username):
    decks = load_data(DECK_FILE)
    cards = load_data(CARDS_FILE)

    user_deck_ids = [d["id"] for d in decks if d["username"] == username]

    if not user_deck_ids:
        print(RED + "Gosterilecek kart yok" + RESET)
        return

    print("--- Kartlar ---")
    bulundu = False

    for card in cards:
        if card["deck_id"] in user_deck_ids:
            print(f"{card['card_id']} | {card['front']}")
            bulundu = True

    if not bulundu:
        print(RED + "Kart eklenmemis." + RESET)


"""
Calisma (review) islemleri
"""

from datetime import datetime, timedelta
from storage import load_data, save_data

CARDS_FILE = "cards.json"
REVIEWS_FILE = "reviews.json"
SRS_FILE = "srs_state.json"


def start_review(username):
    cards = load_data(CARDS_FILE)
    reviews = load_data(REVIEWS_FILE)
    srs_list = load_data(SRS_FILE)

    if not cards:
        print("Calisilacak kart yok.")
        return

    print("Calisma basladi.")
    today = datetime.now().date()

    for card in cards:

        # Kullaniciya ait SRS kaydi var mi?
        srs = next(
            (s for s in srs_list
             if s["username"] == username and s["card_id"] == card["card_id"]),
            None
        )

        # Yoksa yeni SRS kaydi olustur
        if not srs:
            srs = {
                "username": username,
                "card_id": card["card_id"],
                "repetition": 0,
                "interval": 1,
                "ef": 2.5,
                "due_date": today.isoformat()
            }
            srs_list.append(srs)

        # Tarihi gelmemis karti gec
        if datetime.fromisoformat(srs["due_date"]).date() > today:
            continue

        # Soru - cevap akisi
        print("\nSoru:", card["front"])
        input("Cevabi gormek icin ENTER'a bas")

        print("Cevap:", card["back"])
        puan = input("Puan (0-5): ")

        # Gecerli puan kontrolu
        if not puan.isdigit():
            print("Lutfen 0-5 arasi sayi giriniz.")
            continue

        q = int(puan)
        if q < 0 or q > 5:
            print("Puan 0 ile 5 arasinda olmali.")
            continue

        # Review kaydi
        reviews.append({
            "username": username,
            "card_id": card["card_id"],
            "quantity": q,
            "reviewed_at": datetime.now().isoformat()
        })

        # SRS guncelleme
        if q < 3:
            srs["repetition"] = 0
            srs["interval"] = 1
        else:
            srs["repetition"] += 1
            if srs["repetition"] == 1:
                srs["interval"] = 1
            elif srs["repetition"] == 2:
                srs["interval"] = 6
            else:
                srs["interval"] = round(srs["interval"] * srs["ef"])

        # Ease factor
        srs["ef"] = srs["ef"] + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
        if srs["ef"] < 1.3:
            srs["ef"] = 1.3

        # Yeni tekrar tarihi
        srs["due_date"] = (today + timedelta(days=srs["interval"])).isoformat()

    save_data(REVIEWS_FILE, reviews)
    save_data(SRS_FILE, srs_list)
    print("\nCalisilma tamamlandi.")

"""

ANA DOSYAMIZ: UYGULAMAMIZI CALISTIRMA DOSYASI

"""

from auth import add_user
from review import start_review

#Konsoldaki renkli yazilar icin
RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"


#Kayit fonksyonu
def main():
    print("~~~~Kullanici Kayit Sistemi~~~~")
    print("1)  Kayit ol")
    print("2)  Cikis")

    secim = input("Seciminiz:")

    if secim == "1":
        username = input("Kullanici adi: ")
        password = input("Sifre giriniz: ")

        success, suggestions = add_user(username, password)

        if success:
            print(GREEN + "✔ Kullanici adi olusturuldu." + RESET)
            start_review(username)
        else:
            print(RED + "X Kullanici adi mevcut" + RESET)

            if suggestions:
                print("Onerilen adlar: ")
                for s in suggestions:
                    print(f" -{s}")

    elif secim == "2":
        print("Cikis yapiliyor...")

    else:
        print(RED + "Dogru secimi yapiniz! (1 ve ya 2)"+ RESET)

if __name__ == "__main__":
    main()

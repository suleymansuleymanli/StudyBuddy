"""

KULLANICI ISLEMLERI

"""

from storage import load_data, save_data

USERS_FILE = 'users.json'


#Kullanici okuma fonksiyonu
def get_users():
    return load_data(USERS_FILE)


#Yeni Kullanici eklemek icin
def add_user(username, password):
    #bosluklari silmek ve kucuk harfe cevirmek icin
    username = username.lower().strip()

    #Kullanci adi uygunlugu kontrol edilir
    is_available, suggestions = check_username(username)

    #eger ayni kullanici adiysa ya false doner yada oneriler sunulur
    if not is_available:
        return  False, suggestions

    users = get_users()

    new_user = {
        "username": username,
        "password": password
    }

    users.append(new_user)
    save_data(USERS_FILE, users)

    return True, []


#Kullaniciadi kontrol fonksonu
#Varmi Yokmu diye kontrol edilir(Ek olarak oneriler sunulur)
def check_username(username, max_suggestions=3):
    #Ayni kontrol burada da yapilir
    username = username.lower().strip()

    #Kayitli kullanicilar alinir
    users = get_users()
    existing_usernames = {user["username"] for user in users}

    #Kullanici adi ilkse yani yoksa
    if username not in existing_usernames:
        return True, []

    #Ayni kullanici adindan varsa -> uyari verir ve alternativ oneriler
    suggestions = []
    counter = 1

    while len(suggestions) < max_suggestions:
        new_username = f"{username}{counter}"

        if new_username not in existing_usernames:
            suggestions.append(new_username)

        counter += 1

    return False, suggestions
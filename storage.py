"""

DOSYA OKUMA YAZMA DOSYASI (JSON)

"""

import json
from pathlib import Path

# Programın tüm verilerini saklayacağımız ana klasör
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

def load_data(filname):
    # Okutanacagimiz dosyanın tam yolunu gosterir
    file_path = DATA_DIR / filname

    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)



    #Dosya kaydetme yolu icin kullanilir
def save_data(filname, data):
    file_path = DATA_DIR / filname

    #Json dosya kaydeder
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


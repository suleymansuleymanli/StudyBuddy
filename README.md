# StudyBuddy

StudyBuddy, Python ile gelistirilmis, konsol uzerinden calisan basit bir calisma (review) uygulamasidir.  
Kullanici, kendi olusturdugu soru–cevap kartlariyla tekrar yapar ve calisma gecmisi JSON dosyalarina kaydedilir.  
Proje sade tutulmus, temel Python yapilari kullanilarak gelistirilmistir.

## Ozet (Kisa Anlatim)

Bu projede:
- Fonksiyon yapisi
- if / for kontrol yapilari
- JSON ile veri saklama
- Konsol tabanli kullanici etkilesimi

sade ve anlasilir sekilde uygulanmistir.

## Genel Calisma Mantigi

Uygulama calistiginda:
- Kullanici kaydi yapilir
- Kayit basariliysa calisma (review) baslar
- Kartlar sirayla sorulur
- Kullanici cevabi gorur ve 0–5 arasi puan verir
- Sonuclar JSON dosyalarina kaydedilir

## Dosyalar ve Gorevleri

- **main.py**  
  Uygulamanin basladigi ana dosya, genel akisi yonetir.

- **auth.py**  
  Kullanici kayit ve kontrol islemleri.

- **storage.py**  
  JSON dosyalarini okuma ve yazma islemleri.

- **deck.py**  
  Deste (konu) ekleme ve listeleme islemleri.

- **card.py**  
  Soru–cevap kartlarinin eklenmesi ve listelenmesi.

- **review.py**  
  Kartlarla calisma (review) ve tekrar mantigi.

## Veri Dosyalari (JSON)

Veriler `data/` klasoru altinda tutulur:
- users.json
- deck.json
- cards.json
- reviews.json
- srs_state.json

Dosyalar bos olsa bile uygulama hata vermez.

## Konsol Kullanim

- Basarili islemler yesil renkle gosterilir
- Hatali veya gecersiz islemler kirmizi renkle gosterilir

## Calistirma

Uygulamayi calistirmak icin:

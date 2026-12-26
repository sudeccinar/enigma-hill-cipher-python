import math 

ALFABE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # Kullanılan 26 harf (A=0, ..., Z=25)
DOLGU_HARFİ = "X"  # Harf sayısı tek ise sona eklenecek harf

# 2x2 anahtar matrisi
ANAHTAR = [  # Şifrelemede kullanılan gizli matris
    [3, 3],  
    [2, 5], 
] 


def determinant(matris):  # Determinantı hesaplayan fonksiyon
    return matris[0][0] * matris[1][1] - matris[0][1] * matris[1][0]  # ad - bc formülü


def modüler_ters(sayı, mod=26):  # Sayının mod 26'ya göre tersini bulur
    for i in range(1, mod):  # 1'den 25'e kadar tüm sayıları dener
        if (sayı * i) % mod == 1:  # Çarpımın 26'ya bölümünden kalan 1 mi?
            return i  # Evetse aranan ters i'dir
    return None  # Hiçbiri sağlamazsa ters yoktur


def anahtarı_doğrula(anahtar):  # Anahtarın kullanılabilir olduğunu denetler
    if math.gcd(determinant(anahtar), 26) != 1:  # det ile 26 aralarında asal değilse
        raise ValueError("Anahtar matrisinin mod 26'da tersi yok!")  # Hata verip durdurur


def metni_temizle(metin):  # Metni şifrelemeye hazırlar
    metin = metin.upper()  # Bütün harfleri büyütür
    return "".join(h for h in metin if h in ALFABE)  # A-Z dışındakileri atıp birleştirir


def metinden_sayılara(metin):  # Harfleri sayılara çevirir
    return [ALFABE.index(h) for h in metin]  # Her harfin alfabedeki sırasını listeler


def sayılardan_metne(sayılar):  # Sayıları tekrar harfe çevirir
    return "".join(ALFABE[s % 26] for s in sayılar)  # Her sayının harfini alıp birleştirir


def blokları_çarp(sayılar, matris):   #Sayıları 2'li bloklara ayırır ve her bloğu matrisle çarpar (mod 26).
    sonuç = []  # Çıkan sayıların toplanacağı boş liste
    for i in range(0, len(sayılar), 2):  # Listeyi ikişer ikişer gezer
        x, y = sayılar[i], sayılar[i + 1]  # Bloktaki iki sayıyı alır
        sonuç.append((matris[0][0] * x + matris[0][1] * y) % 26)  # 1. satır ile çarpım
        sonuç.append((matris[1][0] * x + matris[1][1] * y) % 26)  # 2. satır ile çarpım
    return sonuç  # Yeni sayı listesini döndürür


def şifrele(düz_metin, anahtar):  # Düz metni şifreler
    anahtarı_doğrula(anahtar)  # Önce anahtarı denetler
    sayılar = metinden_sayılara(düz_metin)  # Harfleri sayıya çevirir

    # Harf sayısı tek ise X ile tamamlanır
    if len(sayılar) % 2 != 0:  # 2'ye bölümünden kalan varsa (tek sayıda harf)
        sayılar.append(ALFABE.index(DOLGU_HARFİ))  # Sona X'in sayısını (23) ekler

    return sayılardan_metne(blokları_çarp(sayılar, anahtar))  # Çarpar ve harfe çevirir


def şifre_çöz(şifreli_metin, anahtar):  # Şifreli metni çözer
    anahtarı_doğrula(anahtar)  # Anahtarın tersi olduğunu denetler
    if len(şifreli_metin) % 2 != 0:  # Şifreli metnin uzunluğu tek mi?
        raise ValueError("Şifreli metnin uzunluğu çift olmalıdır!")  # Tekse hata verir

    det_tersi = modüler_ters(determinant(anahtar) % 26)  # Determinantın mod 26 tersini bulur

    # Ek (adjoint) matris
    ek_matris = [                       # Ters matrisi bulmak için gereken matris
        [anahtar[1][1], -anahtar[0][1]],  # [ d, -b]
        [-anahtar[1][0], anahtar[0][0]],  # [-c,  a]
    ]  

    # Mod 26'ya göre ters anahtar matrisi
    ters_anahtar = [[(det_tersi * eleman) % 26 for eleman in satır]  # Her elemanı ters ile çarpar
                    for satır in ek_matris]  # Bunu iki satır için de yapar

    return sayılardan_metne(blokları_çarp(metinden_sayılara(şifreli_metin), ters_anahtar))  


if __name__ == "__main__": 
    ham_metin = input("Şifrelenecek metni girin: ")  # Kullanıcıdan metni alır
    metin = metni_temizle(ham_metin)  # Metni temizler

    if not metin:  # Temizlenince hiç harf kalmadıysa
        print("Lütfen geçerli bir metin girin (yalnızca A-Z harfleri).")  # Uyarı verir
    else:  # Geçerli metin varsa
        if len(metin) != len([k for k in ham_metin if not k.isspace()]):  # Silinen karakter var mı?
                                  # .isspace bu karakter boş mu yu kontrol eder true false döndürür.
            print("Not: İngiliz alfabesi dışındaki karakterler çıkarıldı.")  # Kullanıcıya bildirir

        şifreli_metin = şifrele(metin, ANAHTAR)  # Metni şifreler
        çözülmüş_metin = şifre_çöz(şifreli_metin, ANAHTAR)  # Şifreyi geri çözer

        print("Temizlenmiş metin :", metin)  # Temizlenen metni yazar
        print("Şifreli metin     :", şifreli_metin)  # Şifreli sonucu yazar
        print("Çözülmüş metin    :", çözülmüş_metin)  # Çözülen sonucu yazar

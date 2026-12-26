import string

ALFABE = string.ascii_uppercase  # A'dan Z'ye 26 büyük İngiliz harfi getirttim

# Rotor kablolamaları ve çentik harfleri (Enigma I rotorları)
ROTOR_I = ("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q")    # 1. rotor: (kablolama, çentik harfi)
ROTOR_II = ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E")   # 2. rotor: (kablolama, çentik harfi)
ROTOR_III = ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V")  # 3. rotor: (kablolama, çentik harfi)
# buradaki kablomalar tarihsel Enigma I değerleridir, rastgele kafamızdan yazmıyoruz

# B tipi yansıtıcı (reflektör)
YANSITICI = "YRUHQSLDPXNGOKMIEBFZCWVJAT"  # Harfleri çiftler hâlinde eşleyip akımı geri yollar
# A ve C tipi yansıtıcılar da var fakat en yaygın kullanılanı B tipi olanmış bu yüzden B tipini kullandım

class Rotor:  # Tek bir rotoru temsil eden sınıf
    def __init__(self, kablolama, centik, konum="A"):  # Rotor oluşturulurken çalışır
        self.kablolama = kablolama  # Rotorun iç harf eşlemesini saklar
        self.centik = ALFABE.index(centik)  # Çentik harfini sayıya çevirir (A=0, Z=25)
        self.konum = ALFABE.index(konum)  # Başlangıç harfini sayıya çevirir

    def centikte_mi(self):  # Rotorun çentik konumunda olup olmadığını denetler
        return self.konum == self.centik  # Konum çentiğe eşitse True döndürür

    def dondur(self):  # Rotoru bir adım döndürür
        self.konum = (self.konum + 1) % 26  # Konumu 1 artırır; Z'den sonra A'ya döner

    def ileri(self, harf):  # Sinyalin yansıtıcıya giderken rotordan geçişi
        indeks = (ALFABE.index(harf) + self.konum) % 26  # Harfin sırasına dönüş miktarını ekler
        sifreli = self.kablolama[indeks]  # Kablolamada o sıradaki harfi alır
        return ALFABE[(ALFABE.index(sifreli) - self.konum) % 26]  # Dönüş miktarını geri çıkarır

    def geri(self, harf):  # Sinyalin yansıtıcıdan dönerken rotordan geçişi
        indeks = (ALFABE.index(harf) + self.konum) % 26  # Harfin sırasına dönüş miktarını ekler
        temas = self.kablolama.index(ALFABE[indeks])  # Kablolamayı tersten okur
        return ALFABE[(temas - self.konum) % 26]  # Dönüş miktarını geri çıkarır


class FisPanosu:  # Harf çiftlerini kabloyla değiştiren fiş panosu
    def __init__(self, ciftler=()):  # Pano, verilen harf çiftleriyle kurulur
        self.esleme = {}  # Harf eşlemelerini tutan boş sözlük
        for a, b in ciftler:  # Her harf çiftini sırayla işler
            a, b = a.upper(), b.upper()  # Harfleri büyük harfe çevirir
            if a == b or a in self.esleme or b in self.esleme:  # Aynı veya kullanılmış harf mi?
                raise ValueError(f"Geçersiz fiş panosu çifti: {a}{b}")  # Hata verip durdurur. raise bunun bir hata olduğunu söyler
            self.esleme[a] = b  # a harfini b'ye bağlar
            self.esleme[b] = a  # b harfini a'ya bağlar (çift yönlü)

    def degistir(self, harf):  # Harfi panodan geçirir
        return self.esleme.get(harf, harf)  # Eşi varsa onu, yoksa harfin kendisini döndürür
# burada get fonksiyonu değer okur

class Enigma:  # Tüm parçaları birleştiren makine sınıfı
    def __init__(self, konumlar="AAA", fis_ciftleri=()):  # Makineyi başlangıç ayarlarıyla kurar, konumu ben seçtim
        """konumlar: sol, orta ve sağ rotorların başlangıç harfleri."""
        konumlar = konumlar.upper()  # Girilen konumları büyük harfe çevirir
        if len(konumlar) != 3 or any(k not in ALFABE for k in konumlar):  # Tam 3 harf mi? Konumun içinde alfabede olmayan harf var mı?
            raise ValueError("Konumlar üç harf olmalıdır, örneğin 'AAA'.")  # Değilse hata verir

        self.sol = Rotor(*ROTOR_I, konumlar[0])  # Sol rotor (en yavaş dönen)
        self.orta = Rotor(*ROTOR_II, konumlar[1])  # Orta rotor
        self.sag = Rotor(*ROTOR_III, konumlar[2])  # Sağ rotor (her tuşta dönen)
        self.fis_panosu = FisPanosu(fis_ciftleri)  # Fiş panosunu kurar
# Buradaki rotorlar bir pakettir ve bunları açmak için " * " kullandım

    def adimla(self):  # Her harften önce rotorları ilerletir
        """Orta rotorun çifte adımlamasıyla rotor adımlama."""
        if self.orta.centikte_mi():  # Orta rotor çentikteyse
            self.sol.dondur()  # Sol rotoru döndürür
            self.orta.dondur()  # Orta rotoru da döndürür (çifte adım)
        elif self.sag.centikte_mi():  # Değilse ve sağ rotor çentikteyse
            self.orta.dondur()  # Orta rotoru döndürür
        self.sag.dondur()  # Sağ rotor her durumda döner

    def harf_sifrele(self, harf):  # Tek bir harfi şifreler
        self.adimla()  # Önce rotorları ilerletir

        harf = self.fis_panosu.degistir(harf)  # Fiş panosundan ilk geçiş

        # İleri yönlü yol: sağ -> orta -> sol
        harf = self.sag.ileri(harf)  # Sağ rotordan geçer
        harf = self.orta.ileri(harf)  # Orta rotordan geçer
        harf = self.sol.ileri(harf)  # Sol rotordan geçer

        harf = YANSITICI[ALFABE.index(harf)]  # Yansıtıcıda başka bir harfe dönüşür

        # Geriye doğru yol: sol -> orta -> sağ
        harf = self.sol.geri(harf)  # Sol rotordan ters yönde geçer
        harf = self.orta.geri(harf)  # Orta rotordan ters yönde geçer
        harf = self.sag.geri(harf)  # Sağ rotordan ters yönde geçer

        return self.fis_panosu.degistir(harf)  # Fiş panosundan son kez geçirip döndürür

    def sifrele(self, mesaj):  # Bütün metni şifreler
        sonuc = ""  # Çıktının biriktirileceği boş metin
        for harf in mesaj.upper():  # Metni büyük harfe çevirip karakter karakter gezer
            # A-Z harflerini şifreler; boşluk, rakam, noktalama vb. olduğu gibi kalır
            sonuc += self.harf_sifrele(harf) if harf in ALFABE else harf
        return sonuc  # Şifrelenmiş metni döndürür


if __name__ == "__main__":  # Dosya doğrudan çalıştırılırsa bu bölüm işler
    mesaj = input("Şifrelenecek metni girin: ")  # Kullanıcıdan metni alır
    baslangic = input("Başlangıç konumlarını girin (örn. AAA): ") or "AAA"  # Boşsa AAA kullanır
    ciftler = [("A", "B"), ("C", "D")]  # Örnek fiş panosu ayarı: A-B ve C-D

    sifreli_metin = Enigma(baslangic, ciftler).sifrele(mesaj)  # Metni şifreler
    print("Şifreli metin:", sifreli_metin)  # Şifreli sonucu ekrana yazar

    # Şifre çözme: aynı makine, aynı başlangıç ayarları.
    cozulmus_metin = Enigma(baslangic, ciftler).sifrele(sifreli_metin)  # Tekrar şifreleyince çözülür
    print("Çözülmüş metin:", cozulmus_metin)  # Çözülen metni ekrana yazar

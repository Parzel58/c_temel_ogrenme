# C Programlama Cozum Arshivi

Bu repo C programlama dilinde temel, orta ve zor seviye 100 soru-cozum dosyasindan olusur.
Her `.c` dosyasi tek basina derlenip calistirilabilir.

## Klasorler

- `temel/`: 1-40 arasi baslangic konulari
- `orta/`: 41-75 arasi fonksiyon, dizi, pointer, struct ve dosya konulari
- `zor/`: 76-100 arasi veri yapilari ve algoritmalar

## Derleme

Tek dosya derlemek icin:

```sh
gcc temel/001_hello_world.c -o build/001_hello_world
```

Tum dosyalari derlemek icin PowerShell'de:

```powershell
./scripts/compile_all.ps1
```

## Soru Listesi

| No | Seviye | Soru | Konu |
| --- | --- | --- | --- |
| 001 | temel | Hello World | Ekrana ilk metni yazdirir. |
| 002 | temel | Isim Okuma | Kullanicidan kelime okuma ve yazdirma. |
| 003 | temel | Iki Sayinin Toplami | Aritmetik toplama operatoru. |
| 004 | temel | Dort Islem | Temel aritmetik operatorleri. |
| 005 | temel | Daire Alan Cevre | Sabit deger ve formul kullanimi. |
| 006 | temel | Celsius Fahrenheit | Sicaklik donusumu. |
| 007 | temel | Iki Sayiyi Degistirme | Gecici degisken ile swap. |
| 008 | temel | Tek Cift Kontrolu | Modulo operatoru ile karar verme. |
| 009 | temel | Pozitif Negatif Sifir | if-else zinciri. |
| 010 | temel | Iki Sayidan Buyuk Olan | Karsilastirma operatorleri. |
| 011 | temel | Uc Sayidan Buyuk Olan | Maksimum deger bulma. |
| 012 | temel | Not Gecti Kaldi | Basit esik kontrolu. |
| 013 | temel | Basit Hesap Makinesi | switch-case kullanimi. |
| 014 | temel | Artik Yil | Mantiksal operatorlerle kosul kurma. |
| 015 | temel | Birden N E Kadar Yazdirma | for dongusu. |
| 016 | temel | Birden N E Kadar Toplam | Dongu ile toplama. |
| 017 | temel | Faktoriyel | Carpma birikimi. |
| 018 | temel | Carpim Tablosu | Dongu ile tablo uretme. |
| 019 | temel | Basamak Sayisi | while dongusu ve bolme. |
| 020 | temel | Basamak Toplami | Modulo ile basamak ayirma. |
| 021 | temel | Sayiyi Ters Cevirme | Basamaklari ters sirayla kurma. |
| 022 | temel | Palindrom Sayi | Ters sayi ile karsilastirma. |
| 023 | temel | Asal Sayi Kontrolu | Karekoke kadar bolen arama. |
| 024 | temel | N E Kadar Asallar | Ic ice dongu. |
| 025 | temel | Fibonacci Terimleri | Iki onceki degerden seri uretme. |
| 026 | temel | Sesli Harf Kontrolu | ctype.h ile karakter siniflandirma. |
| 027 | temel | ASCII Degeri | Karakterin sayisal karsiligi. |
| 028 | temel | Buyuk Kucuk Harf Donusumu | toupper ve tolower kullanimi. |
| 029 | temel | Satirdaki Karakter Sayisi | getchar ile satir okuma. |
| 030 | temel | Dizi Okuma Yazdirma | Diziye veri alma. |
| 031 | temel | Dizi Toplami | Dizi elemanlarini toplama. |
| 032 | temel | Dizide En Buyuk | Dizi icinde maksimum bulma. |
| 033 | temel | Dizide En Kucuk | Dizi icinde minimum bulma. |
| 034 | temel | Dizi Ortalamasi | Toplamdan ortalama hesaplama. |
| 035 | temel | Lineer Arama | Sirali olmayan dizide arama. |
| 036 | temel | Dizide Tek Cift Sayma | Dizide kosullu sayma. |
| 037 | temel | Diziyi Ters Yazdirma | Diziyi sondan basa gezme. |
| 038 | temel | Matris Okuma Yazdirma | Iki boyutlu dizi kullanimi. |
| 039 | temel | Iki Matris Toplami | Ayni boyuttaki matrisleri toplama. |
| 040 | temel | String Uzunlugu | String sonlandirici karakterini kullanma. |
| 041 | orta | String Ters Cevirme | Stringi tersten gezme. |
| 042 | orta | String Palindrom | Iki uctan karsilastirma. |
| 043 | orta | Karakter Turu Sayma | Metindeki karakterleri siniflandirma. |
| 044 | orta | Karakter Frekansi | Bir karakterin kac kez gectigini bulma. |
| 045 | orta | Bosluklari Silme | Yeni stringe sadece istenen karakterleri alma. |
| 046 | orta | Dizi Siralama Artan | Bubble sort ile artan siralama. |
| 047 | orta | Dizi Siralama Azalan | Bubble sort ile azalan siralama. |
| 048 | orta | Binary Search | Sirali dizide logaritmik arama. |
| 049 | orta | Ikinci En Buyuk | Tek geciste iki maksimumu tutma. |
| 050 | orta | Tekrar Eden Elemanlari Sayma | Dizide tekrar kontrolu. |
| 051 | orta | Iki Diziyi Birlestirme | Dizi birlestirme. |
| 052 | orta | Matris Toplama Fonksiyonlu | Matris islemini fonksiyonla ayirma. |
| 053 | orta | Matris Carpimi | Uc dongu ile matris carpimi. |
| 054 | orta | Matris Transpozu | Satir ve sutun yer degistirme. |
| 055 | orta | Kosegen Toplamlari | Kare matriste kosegen indeksleri. |
| 056 | orta | Fonksiyonla Faktoriyel | Tekrarlanabilir fonksiyon yazma. |
| 057 | orta | Recursive Faktoriyel | Recursion temel ornegi. |
| 058 | orta | Recursive Fibonacci | Recursive seri uretme. |
| 059 | orta | EBOB Euclid | Euclid algoritmasi. |
| 060 | orta | EKOK | EBOB yardimiyla EKOK. |
| 061 | orta | Armstrong Sayi | Basamak kuvvetleri toplami. |
| 062 | orta | Mukemmel Sayi | Pozitif bolenler toplami. |
| 063 | orta | Strong Sayi | Basamak faktoriyelleri toplami. |
| 064 | orta | Decimal Binary | 2 tabanina donusum. |
| 065 | orta | Binary Decimal | 2 tabanindan 10 tabanina donusum. |
| 066 | orta | Decimal Hexadecimal | 16 tabanina donusum. |
| 067 | orta | Pointer Ile Swap | Adrese giderek deger degistirme. |
| 068 | orta | Pointer Ile Dizi Toplami | Pointer aritmetigi. |
| 069 | orta | Struct Ogrenci Ortalama | struct ile ilgili verileri bir arada tutma. |
| 070 | orta | Struct Dizisinde En Yuksek Not | struct dizisi kullanma. |
| 071 | orta | Dosyaya Yazma Okuma | fopen, fprintf, fgets, fclose. |
| 072 | orta | Dosyada Satir Sayma | Dosyayi karakter karakter okuma. |
| 073 | orta | Menulu Hesap Makinesi | do-while ile menu. |
| 074 | orta | Dinamik Dizi Ortalama | malloc ve free kullanimi. |
| 075 | orta | Kelime Sayma | Bosluklara gore kelime siniri yakalama. |
| 076 | zor | Bagli Liste Ekle Yazdir | Dinamik dugumlerle bagli liste kurma. |
| 077 | zor | Bagli Listeden Deger Silme | Bagli listede dugum silme. |
| 078 | zor | Stack Array | LIFO veri yapisi. |
| 079 | zor | Circular Queue | FIFO veri yapisini dairesel diziyle kurma. |
| 080 | zor | Dengeli Parantez | Stack ile parantez eslestirme. |
| 081 | zor | Infix Postfix Donusumu | Operator onceligini stack ile yonetme. |
| 082 | zor | Postfix Degerlendirme | Postfix ifadeyi stack ile hesaplama. |
| 083 | zor | BST Ekle Inorder | Binary search tree ve inorder gezme. |
| 084 | zor | BST Arama Min Max | BST uzerinde arama ve uc degerler. |
| 085 | zor | Graph BFS | Kuyruk ile genislik oncelikli gezme. |
| 086 | zor | Graph DFS | Recursion ile derinlik oncelikli gezme. |
| 087 | zor | Dijkstra | Pozitif agirlikli graf icin en kisa yol. |
| 088 | zor | Quick Sort | Bol ve fethet siralama. |
| 089 | zor | Merge Sort | Birlesimli siralama. |
| 090 | zor | Heap Sort | Heap veri yapisi ile siralama. |
| 091 | zor | Hash Table Linear Probing | Carpisma durumunda lineer arama. |
| 092 | zor | Trie Insert Search | Prefix agaci ile kelime arama. |
| 093 | zor | Bitset Islemleri | Bit operatorleriyle kume tutma. |
| 094 | zor | Sudoku Dogrulama | Satir, sutun ve 3x3 blok kontrolu. |
| 095 | zor | N Queens Cozum Sayisi | Backtracking ile vezir yerlestirme. |
| 096 | zor | Maze Solver DFS | DFS ile labirent yolu bulma. |
| 097 | zor | Knapsack 0 1 DP | Dinamik programlama ile canta problemi. |
| 098 | zor | Longest Common Subsequence | Iki string arasindaki en uzun ortak alt dizi. |
| 099 | zor | Edit Distance | Ekleme, silme, degistirme maliyeti. |
| 100 | zor | Topological Sort | DAG icin Kahn algoritmasi. |

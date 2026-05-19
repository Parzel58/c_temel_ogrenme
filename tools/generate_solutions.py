from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def slug(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


problems = []


def add(level, no, title, code, note):
    problems.append(
        {
            "level": level,
            "no": no,
            "title": title,
            "code": code.strip() + "\n",
            "note": note,
        }
    )


# TEMEL: 1-40
add("temel", 1, "Hello World", r'''
#include <stdio.h>

int main(void) {
    printf("Merhaba, C!\n");
    return 0;
}
''', "Ekrana ilk metni yazdirir.")

add("temel", 2, "Isim Okuma", r'''
#include <stdio.h>

int main(void) {
    char isim[50];

    printf("Isminizi girin: ");
    scanf("%49s", isim);

    printf("Merhaba %s!\n", isim);
    return 0;
}
''', "Kullanicidan kelime okuma ve yazdirma.")

add("temel", 3, "Iki Sayinin Toplami", r'''
#include <stdio.h>

int main(void) {
    int a, b;

    printf("Iki tam sayi girin: ");
    scanf("%d %d", &a, &b);

    printf("Toplam = %d\n", a + b);
    return 0;
}
''', "Aritmetik toplama operatoru.")

add("temel", 4, "Dort Islem", r'''
#include <stdio.h>

int main(void) {
    double a, b;

    printf("Iki sayi girin: ");
    scanf("%lf %lf", &a, &b);

    printf("Toplam = %.2f\n", a + b);
    printf("Fark = %.2f\n", a - b);
    printf("Carpim = %.2f\n", a * b);
    if (b != 0.0) {
        printf("Bolum = %.2f\n", a / b);
    } else {
        printf("Bolme yapilamaz.\n");
    }
    return 0;
}
''', "Temel aritmetik operatorleri.")

add("temel", 5, "Daire Alan Cevre", r'''
#include <stdio.h>

int main(void) {
    const double pi = 3.141592653589793;
    double r;

    printf("Yaricap girin: ");
    scanf("%lf", &r);

    printf("Alan = %.2f\n", pi * r * r);
    printf("Cevre = %.2f\n", 2 * pi * r);
    return 0;
}
''', "Sabit deger ve formul kullanimi.")

add("temel", 6, "Celsius Fahrenheit", r'''
#include <stdio.h>

int main(void) {
    double celsius;

    printf("Celsius girin: ");
    scanf("%lf", &celsius);

    printf("Fahrenheit = %.2f\n", celsius * 9.0 / 5.0 + 32.0);
    return 0;
}
''', "Sicaklik donusumu.")

add("temel", 7, "Iki Sayiyi Degistirme", r'''
#include <stdio.h>

int main(void) {
    int a, b, temp;

    printf("Iki tam sayi girin: ");
    scanf("%d %d", &a, &b);

    temp = a;
    a = b;
    b = temp;

    printf("a = %d, b = %d\n", a, b);
    return 0;
}
''', "Gecici degisken ile swap.")

add("temel", 8, "Tek Cift Kontrolu", r'''
#include <stdio.h>

int main(void) {
    int n;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n % 2 == 0) {
        printf("Cift\n");
    } else {
        printf("Tek\n");
    }
    return 0;
}
''', "Modulo operatoru ile karar verme.")

add("temel", 9, "Pozitif Negatif Sifir", r'''
#include <stdio.h>

int main(void) {
    int n;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n > 0) {
        printf("Pozitif\n");
    } else if (n < 0) {
        printf("Negatif\n");
    } else {
        printf("Sifir\n");
    }
    return 0;
}
''', "if-else zinciri.")

add("temel", 10, "Iki Sayidan Buyuk Olan", r'''
#include <stdio.h>

int main(void) {
    int a, b;

    printf("Iki sayi girin: ");
    scanf("%d %d", &a, &b);

    if (a > b) {
        printf("Buyuk olan = %d\n", a);
    } else if (b > a) {
        printf("Buyuk olan = %d\n", b);
    } else {
        printf("Sayilar esit\n");
    }
    return 0;
}
''', "Karsilastirma operatorleri.")

add("temel", 11, "Uc Sayidan Buyuk Olan", r'''
#include <stdio.h>

int main(void) {
    int a, b, c, max;

    printf("Uc sayi girin: ");
    scanf("%d %d %d", &a, &b, &c);

    max = a;
    if (b > max) max = b;
    if (c > max) max = c;

    printf("En buyuk = %d\n", max);
    return 0;
}
''', "Maksimum deger bulma.")

add("temel", 12, "Not Gecti Kaldi", r'''
#include <stdio.h>

int main(void) {
    int not_degeri;

    printf("Not girin: ");
    scanf("%d", &not_degeri);

    if (not_degeri >= 50) {
        printf("Gecti\n");
    } else {
        printf("Kaldi\n");
    }
    return 0;
}
''', "Basit esik kontrolu.")

add("temel", 13, "Basit Hesap Makinesi", r'''
#include <stdio.h>

int main(void) {
    double a, b;
    char op;

    printf("Ornek: 10 + 5\n");
    scanf("%lf %c %lf", &a, &op, &b);

    switch (op) {
        case '+': printf("%.2f\n", a + b); break;
        case '-': printf("%.2f\n", a - b); break;
        case '*': printf("%.2f\n", a * b); break;
        case '/':
            if (b != 0.0) printf("%.2f\n", a / b);
            else printf("Bolme hatasi\n");
            break;
        default: printf("Bilinmeyen islem\n");
    }
    return 0;
}
''', "switch-case kullanimi.")

add("temel", 14, "Artik Yil", r'''
#include <stdio.h>

int main(void) {
    int yil;

    printf("Yil girin: ");
    scanf("%d", &yil);

    if ((yil % 400 == 0) || (yil % 4 == 0 && yil % 100 != 0)) {
        printf("Artik yil\n");
    } else {
        printf("Artik yil degil\n");
    }
    return 0;
}
''', "Mantiksal operatorlerle kosul kurma.")

add("temel", 15, "Birden N E Kadar Yazdirma", r'''
#include <stdio.h>

int main(void) {
    int n;

    printf("n girin: ");
    scanf("%d", &n);

    for (int i = 1; i <= n; i++) {
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
''', "for dongusu.")

add("temel", 16, "Birden N E Kadar Toplam", r'''
#include <stdio.h>

int main(void) {
    int n;
    long long toplam = 0;

    printf("n girin: ");
    scanf("%d", &n);

    for (int i = 1; i <= n; i++) {
        toplam += i;
    }

    printf("Toplam = %lld\n", toplam);
    return 0;
}
''', "Dongu ile toplama.")

add("temel", 17, "Faktoriyel", r'''
#include <stdio.h>

int main(void) {
    int n;
    unsigned long long sonuc = 1;

    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) {
        printf("Negatif sayinin faktoriyeli yoktur.\n");
        return 0;
    }

    for (int i = 2; i <= n; i++) {
        sonuc *= (unsigned long long)i;
    }

    printf("%d! = %llu\n", n, sonuc);
    return 0;
}
''', "Carpma birikimi.")

add("temel", 18, "Carpim Tablosu", r'''
#include <stdio.h>

int main(void) {
    int n;

    printf("Sayi girin: ");
    scanf("%d", &n);

    for (int i = 1; i <= 10; i++) {
        printf("%d x %d = %d\n", n, i, n * i);
    }
    return 0;
}
''', "Dongu ile tablo uretme.")

add("temel", 19, "Basamak Sayisi", r'''
#include <stdio.h>

int main(void) {
    int n, sayac = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n == 0) {
        sayac = 1;
    } else {
        if (n < 0) n = -n;
        while (n > 0) {
            sayac++;
            n /= 10;
        }
    }

    printf("Basamak sayisi = %d\n", sayac);
    return 0;
}
''', "while dongusu ve bolme.")

add("temel", 20, "Basamak Toplami", r'''
#include <stdio.h>

int main(void) {
    int n, toplam = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);
    if (n < 0) n = -n;

    while (n > 0) {
        toplam += n % 10;
        n /= 10;
    }

    printf("Basamak toplami = %d\n", toplam);
    return 0;
}
''', "Modulo ile basamak ayirma.")

add("temel", 21, "Sayiyi Ters Cevirme", r'''
#include <stdio.h>

int main(void) {
    int n, ters = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    while (n != 0) {
        ters = ters * 10 + n % 10;
        n /= 10;
    }

    printf("Ters = %d\n", ters);
    return 0;
}
''', "Basamaklari ters sirayla kurma.")

add("temel", 22, "Palindrom Sayi", r'''
#include <stdio.h>

int main(void) {
    int n, kopya, ters = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    kopya = n;
    while (kopya != 0) {
        ters = ters * 10 + kopya % 10;
        kopya /= 10;
    }

    if (n == ters) printf("Palindrom\n");
    else printf("Palindrom degil\n");
    return 0;
}
''', "Ters sayi ile karsilastirma.")

add("temel", 23, "Asal Sayi Kontrolu", r'''
#include <stdio.h>

int main(void) {
    int n, asal = 1;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n < 2) asal = 0;
    for (int i = 2; i * i <= n && asal; i++) {
        if (n % i == 0) asal = 0;
    }

    printf(asal ? "Asal\n" : "Asal degil\n");
    return 0;
}
''', "Karekoke kadar bolen arama.")

add("temel", 24, "N E Kadar Asallar", r'''
#include <stdio.h>

int main(void) {
    int n;

    printf("n girin: ");
    scanf("%d", &n);

    for (int sayi = 2; sayi <= n; sayi++) {
        int asal = 1;
        for (int bolen = 2; bolen * bolen <= sayi; bolen++) {
            if (sayi % bolen == 0) {
                asal = 0;
                break;
            }
        }
        if (asal) printf("%d ", sayi);
    }
    printf("\n");
    return 0;
}
''', "Ic ice dongu.")

add("temel", 25, "Fibonacci Terimleri", r'''
#include <stdio.h>

int main(void) {
    int n;
    long long a = 0, b = 1;

    printf("Terim sayisi girin: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        printf("%lld ", a);
        long long sonraki = a + b;
        a = b;
        b = sonraki;
    }
    printf("\n");
    return 0;
}
''', "Iki onceki degerden seri uretme.")

add("temel", 26, "Sesli Harf Kontrolu", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    ch = (char)tolower((unsigned char)ch);
    if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
        printf("Sesli harf\n");
    } else if (isalpha((unsigned char)ch)) {
        printf("Sessiz harf\n");
    } else {
        printf("Harf degil\n");
    }
    return 0;
}
''', "ctype.h ile karakter siniflandirma.")

add("temel", 27, "ASCII Degeri", r'''
#include <stdio.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    printf("ASCII = %d\n", (int)ch);
    return 0;
}
''', "Karakterin sayisal karsiligi.")

add("temel", 28, "Buyuk Kucuk Harf Donusumu", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    if (islower((unsigned char)ch)) {
        printf("%c\n", toupper((unsigned char)ch));
    } else if (isupper((unsigned char)ch)) {
        printf("%c\n", tolower((unsigned char)ch));
    } else {
        printf("Harf degil\n");
    }
    return 0;
}
''', "toupper ve tolower kullanimi.")

add("temel", 29, "Satirdaki Karakter Sayisi", r'''
#include <stdio.h>

int main(void) {
    int ch;
    int sayac = 0;

    printf("Bir satir yazin: ");
    while ((ch = getchar()) != '\n' && ch != EOF) {
        sayac++;
    }

    printf("Karakter sayisi = %d\n", sayac);
    return 0;
}
''', "getchar ile satir okuma.")

add("temel", 30, "Dizi Okuma Yazdirma", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
    }

    for (int i = 0; i < n; i++) {
        printf("%d ", a[i]);
    }
    printf("\n");
    return 0;
}
''', "Diziye veri alma.")

add("temel", 31, "Dizi Toplami", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];
    long long toplam = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        toplam += a[i];
    }

    printf("Toplam = %lld\n", toplam);
    return 0;
}
''', "Dizi elemanlarini toplama.")

add("temel", 32, "Dizide En Buyuk", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], max;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    max = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > max) max = a[i];
    }

    printf("En buyuk = %d\n", max);
    return 0;
}
''', "Dizi icinde maksimum bulma.")

add("temel", 33, "Dizide En Kucuk", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], min;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    min = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] < min) min = a[i];
    }

    printf("En kucuk = %d\n", min);
    return 0;
}
''', "Dizi icinde minimum bulma.")

add("temel", 34, "Dizi Ortalamasi", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];
    long long toplam = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        toplam += a[i];
    }

    if (n > 0) printf("Ortalama = %.2f\n", (double)toplam / n);
    return 0;
}
''', "Toplamdan ortalama hesaplama.")

add("temel", 35, "Lineer Arama", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], aranan, bulundu = -1;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Aranan: ");
    scanf("%d", &aranan);

    for (int i = 0; i < n; i++) {
        if (a[i] == aranan) {
            bulundu = i;
            break;
        }
    }

    if (bulundu == -1) printf("Bulunamadi\n");
    else printf("%d. indekste bulundu\n", bulundu);
    return 0;
}
''', "Sirali olmayan dizide arama.")

add("temel", 36, "Dizide Tek Cift Sayma", r'''
#include <stdio.h>

int main(void) {
    int n, x, tek = 0, cift = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x % 2 == 0) cift++;
        else tek++;
    }

    printf("Tek = %d, Cift = %d\n", tek, cift);
    return 0;
}
''', "Dizide kosullu sayma.")

add("temel", 37, "Diziyi Ters Yazdirma", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    for (int i = n - 1; i >= 0; i--) {
        printf("%d ", a[i]);
    }
    printf("\n");
    return 0;
}
''', "Diziyi sondan basa gezme.")

add("temel", 38, "Matris Okuma Yazdirma", r'''
#include <stdio.h>

int main(void) {
    int r, c, m[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) scanf("%d", &m[i][j]);
    }

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", m[i][j]);
        printf("\n");
    }
    return 0;
}
''', "Iki boyutlu dizi kullanimi.")

add("temel", 39, "Iki Matris Toplami", r'''
#include <stdio.h>

int main(void) {
    int r, c, a[10][10], b[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);

    printf("Birinci matris:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &a[i][j]);

    printf("Ikinci matris:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &b[i][j]);

    printf("Toplam:\n");
    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", a[i][j] + b[i][j]);
        printf("\n");
    }
    return 0;
}
''', "Ayni boyuttaki matrisleri toplama.")

add("temel", 40, "String Uzunlugu", r'''
#include <stdio.h>

int main(void) {
    char s[200];
    int len = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    while (s[len] != '\0' && s[len] != '\n') {
        len++;
    }

    printf("Uzunluk = %d\n", len);
    return 0;
}
''', "String sonlandirici karakterini kullanma.")


# ORTA: 41-75
add("orta", 41, "String Ters Cevirme", r'''
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[200];

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = '\0';

    for (int i = (int)strlen(s) - 1; i >= 0; i--) {
        putchar(s[i]);
    }
    putchar('\n');
    return 0;
}
''', "Stringi tersten gezme.")

add("orta", 42, "String Palindrom", r'''
#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(void) {
    char s[200];
    int i = 0, j;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = '\0';
    j = (int)strlen(s) - 1;

    while (i < j) {
        if (tolower((unsigned char)s[i]) != tolower((unsigned char)s[j])) {
            printf("Palindrom degil\n");
            return 0;
        }
        i++;
        j--;
    }

    printf("Palindrom\n");
    return 0;
}
''', "Iki uctan karsilastirma.")

add("orta", 43, "Karakter Turu Sayma", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300];
    int sesli = 0, sessiz = 0, rakam = 0, bosluk = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char ch = (unsigned char)s[i];
        char k = (char)tolower(ch);
        if (k == 'a' || k == 'e' || k == 'i' || k == 'o' || k == 'u') sesli++;
        else if (isalpha(ch)) sessiz++;
        else if (isdigit(ch)) rakam++;
        else if (isspace(ch)) bosluk++;
    }

    printf("Sesli=%d Sessiz=%d Rakam=%d Bosluk=%d\n", sesli, sessiz, rakam, bosluk);
    return 0;
}
''', "Metindeki karakterleri siniflandirma.")

add("orta", 44, "Karakter Frekansi", r'''
#include <stdio.h>

int main(void) {
    char s[300], aranan;
    int sayac = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);
    printf("Aranan karakter: ");
    scanf(" %c", &aranan);

    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == aranan) sayac++;
    }

    printf("Frekans = %d\n", sayac);
    return 0;
}
''', "Bir karakterin kac kez gectigini bulma.")

add("orta", 45, "Bosluklari Silme", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300], temiz[300];
    int j = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        if (!isspace((unsigned char)s[i])) {
            temiz[j++] = s[i];
        }
    }
    temiz[j] = '\0';

    printf("%s\n", temiz);
    return 0;
}
''', "Yeni stringe sadece istenen karakterleri alma.")

add("orta", 46, "Dizi Siralama Artan", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                int temp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = temp;
            }
        }
    }

    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Bubble sort ile artan siralama.")

add("orta", 47, "Dizi Siralama Azalan", r'''
#include <stdio.h>

int main(void) {
    int n, a[100];

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j] < a[j + 1]) {
                int temp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = temp;
            }
        }
    }

    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Bubble sort ile azalan siralama.")

add("orta", 48, "Binary Search", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], aranan;

    printf("Sirali dizinin eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Aranan: ");
    scanf("%d", &aranan);

    int sol = 0, sag = n - 1;
    while (sol <= sag) {
        int orta = sol + (sag - sol) / 2;
        if (a[orta] == aranan) {
            printf("%d. indekste bulundu\n", orta);
            return 0;
        }
        if (a[orta] < aranan) sol = orta + 1;
        else sag = orta - 1;
    }

    printf("Bulunamadi\n");
    return 0;
}
''', "Sirali dizide logaritmik arama.")

add("orta", 49, "Ikinci En Buyuk", r'''
#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, x, max1 = INT_MIN, max2 = INT_MIN;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x > max1) {
            max2 = max1;
            max1 = x;
        } else if (x > max2 && x != max1) {
            max2 = x;
        }
    }

    if (max2 == INT_MIN) printf("Ikinci farkli buyuk yok\n");
    else printf("Ikinci en buyuk = %d\n", max2);
    return 0;
}
''', "Tek geciste iki maksimumu tutma.")

add("orta", 50, "Tekrar Eden Elemanlari Sayma", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], tekrar = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    for (int i = 0; i < n; i++) {
        int once_goruldu = 0;
        for (int k = 0; k < i; k++) {
            if (a[k] == a[i]) once_goruldu = 1;
        }
        if (once_goruldu) continue;

        int adet = 0;
        for (int j = i + 1; j < n; j++) {
            if (a[j] == a[i]) adet++;
        }
        if (adet > 0) tekrar++;
    }

    printf("Tekrar eden farkli eleman sayisi = %d\n", tekrar);
    return 0;
}
''', "Dizide tekrar kontrolu.")

add("orta", 51, "Iki Diziyi Birlestirme", r'''
#include <stdio.h>

int main(void) {
    int n, m, a[200], b[100];

    printf("Birinci dizinin eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Ikinci dizinin eleman sayisi: ");
    scanf("%d", &m);
    for (int i = 0; i < m; i++) scanf("%d", &b[i]);

    for (int i = 0; i < m; i++) {
        a[n + i] = b[i];
    }

    for (int i = 0; i < n + m; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Dizi birlestirme.")

add("orta", 52, "Matris Toplama Fonksiyonlu", r'''
#include <stdio.h>

void oku(int m[10][10], int r, int c) {
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &m[i][j]);
}

int main(void) {
    int r, c, a[10][10], b[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);
    oku(a, r, c);
    oku(b, r, c);

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", a[i][j] + b[i][j]);
        printf("\n");
    }
    return 0;
}
''', "Matris islemini fonksiyonla ayirma.")

add("orta", 53, "Matris Carpimi", r'''
#include <stdio.h>

int main(void) {
    int r1, c1, r2, c2;
    int a[10][10], b[10][10], c[10][10] = {0};

    printf("Birinci matris satir sutun: ");
    scanf("%d %d", &r1, &c1);
    printf("Ikinci matris satir sutun: ");
    scanf("%d %d", &r2, &c2);

    if (c1 != r2) {
        printf("Carpim icin boyutlar uyumsuz\n");
        return 0;
    }

    for (int i = 0; i < r1; i++)
        for (int j = 0; j < c1; j++) scanf("%d", &a[i][j]);

    for (int i = 0; i < r2; i++)
        for (int j = 0; j < c2; j++) scanf("%d", &b[i][j]);

    for (int i = 0; i < r1; i++)
        for (int j = 0; j < c2; j++)
            for (int k = 0; k < c1; k++) c[i][j] += a[i][k] * b[k][j];

    for (int i = 0; i < r1; i++) {
        for (int j = 0; j < c2; j++) printf("%d ", c[i][j]);
        printf("\n");
    }
    return 0;
}
''', "Uc dongu ile matris carpimi.")

add("orta", 54, "Matris Transpozu", r'''
#include <stdio.h>

int main(void) {
    int r, c, a[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &a[i][j]);

    for (int j = 0; j < c; j++) {
        for (int i = 0; i < r; i++) printf("%d ", a[i][j]);
        printf("\n");
    }
    return 0;
}
''', "Satir ve sutun yer degistirme.")

add("orta", 55, "Kosegen Toplamlari", r'''
#include <stdio.h>

int main(void) {
    int n, a[10][10], ana = 0, yan = 0;

    printf("Kare matris boyutu: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &a[i][j]);

    for (int i = 0; i < n; i++) {
        ana += a[i][i];
        yan += a[i][n - 1 - i];
    }

    printf("Ana kosegen = %d\nYan kosegen = %d\n", ana, yan);
    return 0;
}
''', "Kare matriste kosegen indeksleri.")

add("orta", 56, "Fonksiyonla Faktoriyel", r'''
#include <stdio.h>

unsigned long long faktoriyel(int n) {
    unsigned long long sonuc = 1;
    for (int i = 2; i <= n; i++) sonuc *= (unsigned long long)i;
    return sonuc;
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) printf("Negatif sayi olmaz\n");
    else printf("%llu\n", faktoriyel(n));
    return 0;
}
''', "Tekrarlanabilir fonksiyon yazma.")

add("orta", 57, "Recursive Faktoriyel", r'''
#include <stdio.h>

unsigned long long faktoriyel(int n) {
    if (n <= 1) return 1;
    return (unsigned long long)n * faktoriyel(n - 1);
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) printf("Negatif sayi olmaz\n");
    else printf("%llu\n", faktoriyel(n));
    return 0;
}
''', "Recursion temel ornegi.")

add("orta", 58, "Recursive Fibonacci", r'''
#include <stdio.h>

long long fib(int n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        printf("%lld ", fib(i));
    }
    printf("\n");
    return 0;
}
''', "Recursive seri uretme.")

add("orta", 59, "EBOB Euclid", r'''
#include <stdio.h>

int ebob(int a, int b) {
    while (b != 0) {
        int kalan = a % b;
        a = b;
        b = kalan;
    }
    return a < 0 ? -a : a;
}

int main(void) {
    int a, b;
    printf("Iki sayi girin: ");
    scanf("%d %d", &a, &b);
    printf("EBOB = %d\n", ebob(a, b));
    return 0;
}
''', "Euclid algoritmasi.")

add("orta", 60, "EKOK", r'''
#include <stdio.h>

int ebob(int a, int b) {
    while (b != 0) {
        int kalan = a % b;
        a = b;
        b = kalan;
    }
    return a < 0 ? -a : a;
}

int main(void) {
    int a, b;
    printf("Iki sayi girin: ");
    scanf("%d %d", &a, &b);

    if (a == 0 || b == 0) printf("EKOK = 0\n");
    else printf("EKOK = %d\n", (a / ebob(a, b)) * b);
    return 0;
}
''', "EBOB yardimiyla EKOK.")

add("orta", 61, "Armstrong Sayi", r'''
#include <stdio.h>

int us(int taban, int kuvvet) {
    int sonuc = 1;
    for (int i = 0; i < kuvvet; i++) sonuc *= taban;
    return sonuc;
}

int main(void) {
    int n, kopya, basamak = 0, toplam = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);
    kopya = n;

    int temp = n;
    if (temp == 0) basamak = 1;
    while (temp != 0) {
        basamak++;
        temp /= 10;
    }

    temp = n;
    while (temp != 0) {
        int d = temp % 10;
        toplam += us(d, basamak);
        temp /= 10;
    }

    printf(toplam == kopya ? "Armstrong\n" : "Armstrong degil\n");
    return 0;
}
''', "Basamak kuvvetleri toplami.")

add("orta", 62, "Mukemmel Sayi", r'''
#include <stdio.h>

int main(void) {
    int n, toplam = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    for (int i = 1; i <= n / 2; i++) {
        if (n % i == 0) toplam += i;
    }

    printf(toplam == n && n > 0 ? "Mukemmel sayi\n" : "Mukemmel degil\n");
    return 0;
}
''', "Pozitif bolenler toplami.")

add("orta", 63, "Strong Sayi", r'''
#include <stdio.h>

int fakt(int n) {
    int sonuc = 1;
    for (int i = 2; i <= n; i++) sonuc *= i;
    return sonuc;
}

int main(void) {
    int n, kopya, toplam = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);
    kopya = n;

    while (n > 0) {
        toplam += fakt(n % 10);
        n /= 10;
    }

    printf(toplam == kopya ? "Strong sayi\n" : "Strong degil\n");
    return 0;
}
''', "Basamak faktoriyelleri toplami.")

add("orta", 64, "Decimal Binary", r'''
#include <stdio.h>

int main(void) {
    int n, bits[32], i = 0;

    printf("Ondalik sayi girin: ");
    scanf("%d", &n);

    if (n == 0) {
        printf("0\n");
        return 0;
    }

    while (n > 0) {
        bits[i++] = n % 2;
        n /= 2;
    }

    for (int j = i - 1; j >= 0; j--) printf("%d", bits[j]);
    printf("\n");
    return 0;
}
''', "2 tabanina donusum.")

add("orta", 65, "Binary Decimal", r'''
#include <stdio.h>

int main(void) {
    long long bin;
    int taban = 1, sonuc = 0;

    printf("Binary sayi girin: ");
    scanf("%lld", &bin);

    while (bin > 0) {
        int digit = (int)(bin % 10);
        sonuc += digit * taban;
        taban *= 2;
        bin /= 10;
    }

    printf("Ondalik = %d\n", sonuc);
    return 0;
}
''', "2 tabanindan 10 tabanina donusum.")

add("orta", 66, "Decimal Hexadecimal", r'''
#include <stdio.h>

int main(void) {
    unsigned int n;
    char hex[20];
    int i = 0;

    printf("Ondalik sayi girin: ");
    scanf("%u", &n);

    if (n == 0) {
        printf("0\n");
        return 0;
    }

    while (n > 0) {
        int kalan = n % 16;
        hex[i++] = (char)(kalan < 10 ? '0' + kalan : 'A' + kalan - 10);
        n /= 16;
    }

    for (int j = i - 1; j >= 0; j--) putchar(hex[j]);
    putchar('\n');
    return 0;
}
''', "16 tabanina donusum.")

add("orta", 67, "Pointer Ile Swap", r'''
#include <stdio.h>

void degistir(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main(void) {
    int x, y;
    printf("Iki sayi girin: ");
    scanf("%d %d", &x, &y);

    degistir(&x, &y);
    printf("x = %d, y = %d\n", x, y);
    return 0;
}
''', "Adrese giderek deger degistirme.")

add("orta", 68, "Pointer Ile Dizi Toplami", r'''
#include <stdio.h>

int main(void) {
    int n, a[100], toplam = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    int *p = a;
    for (int i = 0; i < n; i++) {
        toplam += *(p + i);
    }

    printf("Toplam = %d\n", toplam);
    return 0;
}
''', "Pointer aritmetigi.")

add("orta", 69, "Struct Ogrenci Ortalama", r'''
#include <stdio.h>

typedef struct {
    char ad[50];
    int vize;
    int final;
} Ogrenci;

int main(void) {
    Ogrenci o;

    printf("Ad vize final: ");
    scanf("%49s %d %d", o.ad, &o.vize, &o.final);

    double ort = o.vize * 0.4 + o.final * 0.6;
    printf("%s ortalama = %.2f\n", o.ad, ort);
    return 0;
}
''', "struct ile ilgili verileri bir arada tutma.")

add("orta", 70, "Struct Dizisinde En Yuksek Not", r'''
#include <stdio.h>

typedef struct {
    char ad[50];
    int notu;
} Ogrenci;

int main(void) {
    int n, en = 0;
    Ogrenci ogr[100];

    printf("Ogrenci sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%49s %d", ogr[i].ad, &ogr[i].notu);
        if (ogr[i].notu > ogr[en].notu) en = i;
    }

    printf("En yuksek: %s %d\n", ogr[en].ad, ogr[en].notu);
    return 0;
}
''', "struct dizisi kullanma.")

add("orta", 71, "Dosyaya Yazma Okuma", r'''
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("ornek.txt", "w");
    if (fp == NULL) {
        printf("Dosya acilamadi\n");
        return 1;
    }

    fprintf(fp, "C dosya islemleri\n");
    fprintf(fp, "Merhaba dosya\n");
    fclose(fp);

    fp = fopen("ornek.txt", "r");
    if (fp == NULL) {
        printf("Dosya okunamadi\n");
        return 1;
    }

    char satir[100];
    while (fgets(satir, sizeof(satir), fp) != NULL) {
        printf("%s", satir);
    }

    fclose(fp);
    return 0;
}
''', "fopen, fprintf, fgets, fclose.")

add("orta", 72, "Dosyada Satir Sayma", r'''
#include <stdio.h>

int main(void) {
    char dosya_adi[100];
    int ch;
    int satir = 0;

    printf("Dosya adi: ");
    scanf("%99s", dosya_adi);

    FILE *fp = fopen(dosya_adi, "r");
    if (fp == NULL) {
        printf("Dosya acilamadi\n");
        return 1;
    }

    while ((ch = fgetc(fp)) != EOF) {
        if (ch == '\n') satir++;
    }

    fclose(fp);
    printf("Satir sayisi = %d\n", satir);
    return 0;
}
''', "Dosyayi karakter karakter okuma.")

add("orta", 73, "Menulu Hesap Makinesi", r'''
#include <stdio.h>

int main(void) {
    int secim;
    double a, b;

    do {
        printf("\n1-Topla 2-Cikar 3-Carp 4-Bol 0-Cikis\nSecim: ");
        scanf("%d", &secim);

        if (secim == 0) break;
        printf("Iki sayi: ");
        scanf("%lf %lf", &a, &b);

        switch (secim) {
            case 1: printf("%.2f\n", a + b); break;
            case 2: printf("%.2f\n", a - b); break;
            case 3: printf("%.2f\n", a * b); break;
            case 4:
                if (b != 0.0) printf("%.2f\n", a / b);
                else printf("Bolme hatasi\n");
                break;
            default: printf("Hatali secim\n");
        }
    } while (secim != 0);

    return 0;
}
''', "do-while ile menu.")

add("orta", 74, "Dinamik Dizi Ortalama", r'''
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n;
    double toplam = 0.0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    double *a = malloc((size_t)n * sizeof(double));
    if (a == NULL) {
        printf("Bellek ayrilamadi\n");
        return 1;
    }

    for (int i = 0; i < n; i++) {
        scanf("%lf", &a[i]);
        toplam += a[i];
    }

    if (n > 0) printf("Ortalama = %.2f\n", toplam / n);
    free(a);
    return 0;
}
''', "malloc ve free kullanimi.")

add("orta", 75, "Kelime Sayma", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[500];
    int kelime = 0, icinde = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        if (isspace((unsigned char)s[i])) {
            icinde = 0;
        } else if (!icinde) {
            kelime++;
            icinde = 1;
        }
    }

    printf("Kelime sayisi = %d\n", kelime);
    return 0;
}
''', "Bosluklara gore kelime siniri yakalama.")


# ZOR: 76-100
add("zor", 76, "Bagli Liste Ekle Yazdir", r'''
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sonraki;
} Node;

Node *sona_ekle(Node *bas, int veri) {
    Node *yeni = malloc(sizeof(Node));
    if (yeni == NULL) exit(1);
    yeni->veri = veri;
    yeni->sonraki = NULL;

    if (bas == NULL) return yeni;

    Node *p = bas;
    while (p->sonraki != NULL) p = p->sonraki;
    p->sonraki = yeni;
    return bas;
}

void yazdir(Node *bas) {
    for (Node *p = bas; p != NULL; p = p->sonraki) printf("%d ", p->veri);
    printf("\n");
}

void temizle(Node *bas) {
    while (bas != NULL) {
        Node *sonraki = bas->sonraki;
        free(bas);
        bas = sonraki;
    }
}

int main(void) {
    Node *bas = NULL;
    int n, x;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        bas = sona_ekle(bas, x);
    }

    yazdir(bas);
    temizle(bas);
    return 0;
}
''', "Dinamik dugumlerle bagli liste kurma.")

add("zor", 77, "Bagli Listeden Deger Silme", r'''
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sonraki;
} Node;

Node *ekle(Node *bas, int veri) {
    Node *yeni = malloc(sizeof(Node));
    if (yeni == NULL) exit(1);
    yeni->veri = veri;
    yeni->sonraki = bas;
    return yeni;
}

Node *sil(Node *bas, int aranan) {
    while (bas != NULL && bas->veri == aranan) {
        Node *tmp = bas;
        bas = bas->sonraki;
        free(tmp);
    }

    Node *p = bas;
    while (p != NULL && p->sonraki != NULL) {
        if (p->sonraki->veri == aranan) {
            Node *tmp = p->sonraki;
            p->sonraki = tmp->sonraki;
            free(tmp);
        } else {
            p = p->sonraki;
        }
    }
    return bas;
}

void yazdir(Node *bas) {
    for (Node *p = bas; p != NULL; p = p->sonraki) printf("%d ", p->veri);
    printf("\n");
}

void temizle(Node *bas) {
    while (bas != NULL) {
        Node *tmp = bas;
        bas = bas->sonraki;
        free(tmp);
    }
}

int main(void) {
    Node *bas = NULL;
    int n, x, silinecek;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        bas = ekle(bas, x);
    }

    printf("Silinecek deger: ");
    scanf("%d", &silinecek);
    bas = sil(bas, silinecek);
    yazdir(bas);
    temizle(bas);
    return 0;
}
''', "Bagli listede dugum silme.")

add("zor", 78, "Stack Array", r'''
#include <stdio.h>

#define MAX 100

typedef struct {
    int veri[MAX];
    int tepe;
} Stack;

void push(Stack *s, int x) {
    if (s->tepe == MAX - 1) {
        printf("Stack dolu\n");
        return;
    }
    s->veri[++s->tepe] = x;
}

int pop(Stack *s, int *ok) {
    if (s->tepe == -1) {
        *ok = 0;
        return 0;
    }
    *ok = 1;
    return s->veri[s->tepe--];
}

int main(void) {
    Stack s = {.tepe = -1};
    int secim, x, ok;

    do {
        printf("1-Push 2-Pop 0-Cikis: ");
        scanf("%d", &secim);
        if (secim == 1) {
            scanf("%d", &x);
            push(&s, x);
        } else if (secim == 2) {
            x = pop(&s, &ok);
            if (ok) printf("Cikan = %d\n", x);
            else printf("Stack bos\n");
        }
    } while (secim != 0);

    return 0;
}
''', "LIFO veri yapisi.")

add("zor", 79, "Circular Queue", r'''
#include <stdio.h>

#define MAX 5

typedef struct {
    int veri[MAX];
    int on;
    int arka;
    int adet;
} Queue;

void enqueue(Queue *q, int x) {
    if (q->adet == MAX) {
        printf("Kuyruk dolu\n");
        return;
    }
    q->veri[q->arka] = x;
    q->arka = (q->arka + 1) % MAX;
    q->adet++;
}

int dequeue(Queue *q, int *ok) {
    if (q->adet == 0) {
        *ok = 0;
        return 0;
    }
    int x = q->veri[q->on];
    q->on = (q->on + 1) % MAX;
    q->adet--;
    *ok = 1;
    return x;
}

int main(void) {
    Queue q = {{0}, 0, 0, 0};
    int secim, x, ok;

    do {
        printf("1-Ekle 2-Cikar 0-Cikis: ");
        scanf("%d", &secim);
        if (secim == 1) {
            scanf("%d", &x);
            enqueue(&q, x);
        } else if (secim == 2) {
            x = dequeue(&q, &ok);
            if (ok) printf("Cikan = %d\n", x);
            else printf("Kuyruk bos\n");
        }
    } while (secim != 0);

    return 0;
}
''', "FIFO veri yapisini dairesel diziyle kurma.")

add("zor", 80, "Dengeli Parantez", r'''
#include <stdio.h>
#include <string.h>

int eslesir(char ac, char kapa) {
    return (ac == '(' && kapa == ')') ||
           (ac == '[' && kapa == ']') ||
           (ac == '{' && kapa == '}');
}

int main(void) {
    char s[300], stack[300];
    int top = -1;

    printf("Ifade girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (ch == '(' || ch == '[' || ch == '{') {
            stack[++top] = ch;
        } else if (ch == ')' || ch == ']' || ch == '}') {
            if (top == -1 || !eslesir(stack[top--], ch)) {
                printf("Dengesiz\n");
                return 0;
            }
        }
    }

    printf(top == -1 ? "Dengeli\n" : "Dengesiz\n");
    return 0;
}
''', "Stack ile parantez eslestirme.")

add("zor", 81, "Infix Postfix Donusumu", r'''
#include <stdio.h>
#include <ctype.h>

int oncelik(char op) {
    if (op == '+' || op == '-') return 1;
    if (op == '*' || op == '/') return 2;
    return 0;
}

int main(void) {
    char s[300], stack[300];
    int top = -1;

    printf("Bosluk kullanmadan ifade girin: ");
    scanf("%299s", s);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (isalnum((unsigned char)ch)) {
            putchar(ch);
        } else if (ch == '(') {
            stack[++top] = ch;
        } else if (ch == ')') {
            while (top != -1 && stack[top] != '(') putchar(stack[top--]);
            if (top != -1) top--;
        } else {
            while (top != -1 && oncelik(stack[top]) >= oncelik(ch)) {
                putchar(stack[top--]);
            }
            stack[++top] = ch;
        }
    }

    while (top != -1) putchar(stack[top--]);
    putchar('\n');
    return 0;
}
''', "Operator onceligini stack ile yonetme.")

add("zor", 82, "Postfix Degerlendirme", r'''
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300];
    int stack[300], top = -1;

    printf("Tek basamakli postfix ifade girin: ");
    scanf("%299s", s);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (isdigit((unsigned char)ch)) {
            stack[++top] = ch - '0';
        } else {
            int b = stack[top--];
            int a = stack[top--];
            switch (ch) {
                case '+': stack[++top] = a + b; break;
                case '-': stack[++top] = a - b; break;
                case '*': stack[++top] = a * b; break;
                case '/': stack[++top] = a / b; break;
            }
        }
    }

    printf("Sonuc = %d\n", stack[top]);
    return 0;
}
''', "Postfix ifadeyi stack ile hesaplama.")

add("zor", 83, "BST Ekle Inorder", r'''
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sol;
    struct Node *sag;
} Node;

Node *yeni_dugum(int veri) {
    Node *n = malloc(sizeof(Node));
    if (n == NULL) exit(1);
    n->veri = veri;
    n->sol = n->sag = NULL;
    return n;
}

Node *ekle(Node *kok, int veri) {
    if (kok == NULL) return yeni_dugum(veri);
    if (veri < kok->veri) kok->sol = ekle(kok->sol, veri);
    else if (veri > kok->veri) kok->sag = ekle(kok->sag, veri);
    return kok;
}

void inorder(Node *kok) {
    if (kok == NULL) return;
    inorder(kok->sol);
    printf("%d ", kok->veri);
    inorder(kok->sag);
}

void temizle(Node *kok) {
    if (kok == NULL) return;
    temizle(kok->sol);
    temizle(kok->sag);
    free(kok);
}

int main(void) {
    Node *kok = NULL;
    int n, x;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        kok = ekle(kok, x);
    }

    inorder(kok);
    printf("\n");
    temizle(kok);
    return 0;
}
''', "Binary search tree ve inorder gezme.")

add("zor", 84, "BST Arama Min Max", r'''
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sol;
    struct Node *sag;
} Node;

Node *dugum(int veri) {
    Node *n = malloc(sizeof(Node));
    if (n == NULL) exit(1);
    n->veri = veri;
    n->sol = n->sag = NULL;
    return n;
}

Node *ekle(Node *kok, int veri) {
    if (kok == NULL) return dugum(veri);
    if (veri < kok->veri) kok->sol = ekle(kok->sol, veri);
    else if (veri > kok->veri) kok->sag = ekle(kok->sag, veri);
    return kok;
}

int ara(Node *kok, int aranan) {
    if (kok == NULL) return 0;
    if (kok->veri == aranan) return 1;
    if (aranan < kok->veri) return ara(kok->sol, aranan);
    return ara(kok->sag, aranan);
}

int min_deger(Node *kok) {
    while (kok->sol != NULL) kok = kok->sol;
    return kok->veri;
}

int max_deger(Node *kok) {
    while (kok->sag != NULL) kok = kok->sag;
    return kok->veri;
}

void temizle(Node *kok) {
    if (kok == NULL) return;
    temizle(kok->sol);
    temizle(kok->sag);
    free(kok);
}

int main(void) {
    Node *kok = NULL;
    int n, x, aranan;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        kok = ekle(kok, x);
    }

    printf("Aranan: ");
    scanf("%d", &aranan);
    printf(ara(kok, aranan) ? "Bulundu\n" : "Bulunamadi\n");
    if (kok != NULL) printf("Min=%d Max=%d\n", min_deger(kok), max_deger(kok));
    temizle(kok);
    return 0;
}
''', "BST uzerinde arama ve uc degerler.")

add("zor", 85, "Graph BFS", r'''
#include <stdio.h>

#define MAX 50

int main(void) {
    int n, bas, g[MAX][MAX];
    int ziyaret[MAX] = {0}, kuyruk[MAX], on = 0, arka = 0;

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Komsluk matrisi:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic dugumu: ");
    scanf("%d", &bas);

    ziyaret[bas] = 1;
    kuyruk[arka++] = bas;

    while (on < arka) {
        int v = kuyruk[on++];
        printf("%d ", v);
        for (int i = 0; i < n; i++) {
            if (g[v][i] && !ziyaret[i]) {
                ziyaret[i] = 1;
                kuyruk[arka++] = i;
            }
        }
    }
    printf("\n");
    return 0;
}
''', "Kuyruk ile genislik oncelikli gezme.")

add("zor", 86, "Graph DFS", r'''
#include <stdio.h>

#define MAX 50

void dfs(int n, int g[MAX][MAX], int ziyaret[MAX], int v) {
    ziyaret[v] = 1;
    printf("%d ", v);

    for (int i = 0; i < n; i++) {
        if (g[v][i] && !ziyaret[i]) dfs(n, g, ziyaret, i);
    }
}

int main(void) {
    int n, bas, g[MAX][MAX], ziyaret[MAX] = {0};

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Komsluk matrisi:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic dugumu: ");
    scanf("%d", &bas);
    dfs(n, g, ziyaret, bas);
    printf("\n");
    return 0;
}
''', "Recursion ile derinlik oncelikli gezme.")

add("zor", 87, "Dijkstra", r'''
#include <stdio.h>
#include <limits.h>

#define MAX 50

int min_index(int dist[], int ziyaret[], int n) {
    int min = INT_MAX, idx = -1;
    for (int i = 0; i < n; i++) {
        if (!ziyaret[i] && dist[i] < min) {
            min = dist[i];
            idx = i;
        }
    }
    return idx;
}

int main(void) {
    int n, bas, g[MAX][MAX], dist[MAX], ziyaret[MAX] = {0};

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Agirlik matrisi, yoksa 0 girin:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic: ");
    scanf("%d", &bas);

    for (int i = 0; i < n; i++) dist[i] = INT_MAX;
    dist[bas] = 0;

    for (int say = 0; say < n - 1; say++) {
        int u = min_index(dist, ziyaret, n);
        if (u == -1) break;
        ziyaret[u] = 1;

        for (int v = 0; v < n; v++) {
            if (!ziyaret[v] && g[u][v] != 0 && dist[u] != INT_MAX &&
                dist[u] + g[u][v] < dist[v]) {
                dist[v] = dist[u] + g[u][v];
            }
        }
    }

    for (int i = 0; i < n; i++) {
        if (dist[i] == INT_MAX) printf("%d: ulasilamaz\n", i);
        else printf("%d: %d\n", i, dist[i]);
    }
    return 0;
}
''', "Pozitif agirlikli graf icin en kisa yol.")

add("zor", 88, "Quick Sort", r'''
#include <stdio.h>

void degistir(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int bol(int a[], int sol, int sag) {
    int pivot = a[sag];
    int i = sol - 1;

    for (int j = sol; j < sag; j++) {
        if (a[j] <= pivot) {
            i++;
            degistir(&a[i], &a[j]);
        }
    }
    degistir(&a[i + 1], &a[sag]);
    return i + 1;
}

void quicksort(int a[], int sol, int sag) {
    if (sol < sag) {
        int p = bol(a, sol, sag);
        quicksort(a, sol, p - 1);
        quicksort(a, p + 1, sag);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    quicksort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Bol ve fethet siralama.")

add("zor", 89, "Merge Sort", r'''
#include <stdio.h>

void merge(int a[], int sol, int orta, int sag) {
    int temp[200];
    int i = sol, j = orta + 1, k = 0;

    while (i <= orta && j <= sag) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else temp[k++] = a[j++];
    }
    while (i <= orta) temp[k++] = a[i++];
    while (j <= sag) temp[k++] = a[j++];

    for (i = 0; i < k; i++) a[sol + i] = temp[i];
}

void mergesort(int a[], int sol, int sag) {
    if (sol < sag) {
        int orta = sol + (sag - sol) / 2;
        mergesort(a, sol, orta);
        mergesort(a, orta + 1, sag);
        merge(a, sol, orta, sag);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    mergesort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Birlesimli siralama.")

add("zor", 90, "Heap Sort", r'''
#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void heapify(int a[], int n, int i) {
    int en_buyuk = i;
    int sol = 2 * i + 1;
    int sag = 2 * i + 2;

    if (sol < n && a[sol] > a[en_buyuk]) en_buyuk = sol;
    if (sag < n && a[sag] > a[en_buyuk]) en_buyuk = sag;

    if (en_buyuk != i) {
        swap(&a[i], &a[en_buyuk]);
        heapify(a, n, en_buyuk);
    }
}

void heapsort(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--) heapify(a, n, i);
    for (int i = n - 1; i > 0; i--) {
        swap(&a[0], &a[i]);
        heapify(a, i, 0);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    heapsort(a, n);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
''', "Heap veri yapisi ile siralama.")

add("zor", 91, "Hash Table Linear Probing", r'''
#include <stdio.h>

#define SIZE 11
#define EMPTY -1

int hash(int key) {
    return key % SIZE;
}

void ekle(int tablo[], int key) {
    int idx = hash(key);
    for (int i = 0; i < SIZE; i++) {
        int pos = (idx + i) % SIZE;
        if (tablo[pos] == EMPTY) {
            tablo[pos] = key;
            return;
        }
    }
    printf("Tablo dolu\n");
}

int ara(int tablo[], int key) {
    int idx = hash(key);
    for (int i = 0; i < SIZE; i++) {
        int pos = (idx + i) % SIZE;
        if (tablo[pos] == EMPTY) return 0;
        if (tablo[pos] == key) return 1;
    }
    return 0;
}

int main(void) {
    int tablo[SIZE], n, x, aranan;
    for (int i = 0; i < SIZE; i++) tablo[i] = EMPTY;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        ekle(tablo, x);
    }

    printf("Aranan: ");
    scanf("%d", &aranan);
    printf(ara(tablo, aranan) ? "Bulundu\n" : "Bulunamadi\n");
    return 0;
}
''', "Carpisma durumunda lineer arama.")

add("zor", 92, "Trie Insert Search", r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ALPHABET 26

typedef struct Trie {
    int son;
    struct Trie *cocuk[ALPHABET];
} Trie;

Trie *yeni(void) {
    Trie *t = calloc(1, sizeof(Trie));
    if (t == NULL) exit(1);
    return t;
}

void ekle(Trie *kok, const char *s) {
    Trie *p = kok;
    for (int i = 0; s[i] != '\0'; i++) {
        int idx = s[i] - 'a';
        if (idx < 0 || idx >= ALPHABET) continue;
        if (p->cocuk[idx] == NULL) p->cocuk[idx] = yeni();
        p = p->cocuk[idx];
    }
    p->son = 1;
}

int ara(Trie *kok, const char *s) {
    Trie *p = kok;
    for (int i = 0; s[i] != '\0'; i++) {
        int idx = s[i] - 'a';
        if (idx < 0 || idx >= ALPHABET) return 0;
        if (p->cocuk[idx] == NULL) return 0;
        p = p->cocuk[idx];
    }
    return p->son;
}

void temizle(Trie *kok) {
    if (kok == NULL) return;
    for (int i = 0; i < ALPHABET; i++) temizle(kok->cocuk[i]);
    free(kok);
}

int main(void) {
    Trie *kok = yeni();
    int n;
    char kelime[100];

    printf("Kelime sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%99s", kelime);
        ekle(kok, kelime);
    }

    printf("Aranan kelime: ");
    scanf("%99s", kelime);
    printf(ara(kok, kelime) ? "Bulundu\n" : "Bulunamadi\n");
    temizle(kok);
    return 0;
}
''', "Prefix agaci ile kelime arama.")

add("zor", 93, "Bitset Islemleri", r'''
#include <stdio.h>

void ekle(unsigned int *set, int x) {
    *set |= (1u << x);
}

void sil(unsigned int *set, int x) {
    *set &= ~(1u << x);
}

int var_mi(unsigned int set, int x) {
    return (set & (1u << x)) != 0;
}

int main(void) {
    unsigned int set = 0;
    int n, x;

    printf("0-31 arasi kac eleman eklenecek: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x >= 0 && x < 32) ekle(&set, x);
    }

    printf("Sorgu: ");
    scanf("%d", &x);
    printf(var_mi(set, x) ? "Var\n" : "Yok\n");

    printf("Silinecek: ");
    scanf("%d", &x);
    if (x >= 0 && x < 32) sil(&set, x);

    for (int i = 0; i < 32; i++) {
        if (var_mi(set, i)) printf("%d ", i);
    }
    printf("\n");
    return 0;
}
''', "Bit operatorleriyle kume tutma.")

add("zor", 94, "Sudoku Dogrulama", r'''
#include <stdio.h>

int grup_dogru(int say[]) {
    int goruldu[10] = {0};
    for (int i = 0; i < 9; i++) {
        if (say[i] < 1 || say[i] > 9 || goruldu[say[i]]) return 0;
        goruldu[say[i]] = 1;
    }
    return 1;
}

int main(void) {
    int s[9][9], grup[9];

    printf("9x9 sudoku girin:\n");
    for (int i = 0; i < 9; i++)
        for (int j = 0; j < 9; j++) scanf("%d", &s[i][j]);

    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) grup[j] = s[i][j];
        if (!grup_dogru(grup)) {
            printf("Gecersiz\n");
            return 0;
        }

        for (int j = 0; j < 9; j++) grup[j] = s[j][i];
        if (!grup_dogru(grup)) {
            printf("Gecersiz\n");
            return 0;
        }
    }

    for (int bi = 0; bi < 9; bi += 3) {
        for (int bj = 0; bj < 9; bj += 3) {
            int k = 0;
            for (int i = bi; i < bi + 3; i++)
                for (int j = bj; j < bj + 3; j++) grup[k++] = s[i][j];
            if (!grup_dogru(grup)) {
                printf("Gecersiz\n");
                return 0;
            }
        }
    }

    printf("Gecerli\n");
    return 0;
}
''', "Satir, sutun ve 3x3 blok kontrolu.")

add("zor", 95, "N Queens Cozum Sayisi", r'''
#include <stdio.h>
#include <stdlib.h>

int guvenli(int satir, int sutun, int pos[]) {
    for (int i = 0; i < satir; i++) {
        if (pos[i] == sutun) return 0;
        if (abs(pos[i] - sutun) == abs(i - satir)) return 0;
    }
    return 1;
}

void coz(int satir, int n, int pos[], int *adet) {
    if (satir == n) {
        (*adet)++;
        return;
    }

    for (int sutun = 0; sutun < n; sutun++) {
        if (guvenli(satir, sutun, pos)) {
            pos[satir] = sutun;
            coz(satir + 1, n, pos, adet);
        }
    }
}

int main(void) {
    int n, adet = 0, pos[15];

    printf("n girin: ");
    scanf("%d", &n);

    if (n < 1 || n > 15) {
        printf("1-15 arasi girin\n");
        return 0;
    }

    coz(0, n, pos, &adet);
    printf("Cozum sayisi = %d\n", adet);
    return 0;
}
''', "Backtracking ile vezir yerlestirme.")

add("zor", 96, "Maze Solver DFS", r'''
#include <stdio.h>

#define MAX 20

int r, c;
int lab[MAX][MAX];
int yol[MAX][MAX];
int dr[4] = {1, -1, 0, 0};
int dc[4] = {0, 0, 1, -1};

int icerde(int x, int y) {
    return x >= 0 && x < r && y >= 0 && y < c;
}

int dfs(int x, int y, int hedef_x, int hedef_y) {
    if (!icerde(x, y) || lab[x][y] == 1 || yol[x][y]) return 0;

    yol[x][y] = 1;
    if (x == hedef_x && y == hedef_y) return 1;

    for (int k = 0; k < 4; k++) {
        if (dfs(x + dr[k], y + dc[k], hedef_x, hedef_y)) return 1;
    }

    yol[x][y] = 0;
    return 0;
}

int main(void) {
    int sx, sy, ex, ey;

    printf("Satir sutun: ");
    scanf("%d %d", &r, &c);
    printf("Labirent, yol=0 duvar=1:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &lab[i][j]);

    printf("Baslangic ve hedef: ");
    scanf("%d %d %d %d", &sx, &sy, &ex, &ey);

    if (dfs(sx, sy, ex, ey)) {
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) printf("%d ", yol[i][j]);
            printf("\n");
        }
    } else {
        printf("Yol yok\n");
    }
    return 0;
}
''', "DFS ile labirent yolu bulma.")

add("zor", 97, "Knapsack 0 1 DP", r'''
#include <stdio.h>

int max(int a, int b) {
    return a > b ? a : b;
}

int main(void) {
    int n, kapasite;
    int agirlik[50], deger[50], dp[51][501] = {0};

    printf("Esya sayisi ve kapasite: ");
    scanf("%d %d", &n, &kapasite);

    for (int i = 1; i <= n; i++) {
        scanf("%d %d", &agirlik[i], &deger[i]);
    }

    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= kapasite; w++) {
            dp[i][w] = dp[i - 1][w];
            if (agirlik[i] <= w) {
                dp[i][w] = max(dp[i][w], dp[i - 1][w - agirlik[i]] + deger[i]);
            }
        }
    }

    printf("Maksimum deger = %d\n", dp[n][kapasite]);
    return 0;
}
''', "Dinamik programlama ile canta problemi.")

add("zor", 98, "Longest Common Subsequence", r'''
#include <stdio.h>
#include <string.h>

int max(int a, int b) {
    return a > b ? a : b;
}

int main(void) {
    char a[101], b[101];
    int dp[101][101] = {0};

    printf("Iki string girin: ");
    scanf("%100s %100s", a, b);

    int n = (int)strlen(a);
    int m = (int)strlen(b);

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;
            else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
        }
    }

    printf("LCS uzunlugu = %d\n", dp[n][m]);
    return 0;
}
''', "Iki string arasindaki en uzun ortak alt dizi.")

add("zor", 99, "Edit Distance", r'''
#include <stdio.h>
#include <string.h>

int min3(int a, int b, int c) {
    int m = a < b ? a : b;
    return m < c ? m : c;
}

int main(void) {
    char a[101], b[101];
    int dp[101][101];

    printf("Iki string girin: ");
    scanf("%100s %100s", a, b);

    int n = (int)strlen(a);
    int m = (int)strlen(b);

    for (int i = 0; i <= n; i++) dp[i][0] = i;
    for (int j = 0; j <= m; j++) dp[0][j] = j;

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else {
                dp[i][j] = 1 + min3(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]);
            }
        }
    }

    printf("Edit distance = %d\n", dp[n][m]);
    return 0;
}
''', "Ekleme, silme, degistirme maliyeti.")

add("zor", 100, "Topological Sort", r'''
#include <stdio.h>

#define MAX 50

int main(void) {
    int n, e, u, v;
    int g[MAX][MAX] = {0}, indeg[MAX] = {0}, kuyruk[MAX], on = 0, arka = 0;

    printf("Dugum ve kenar sayisi: ");
    scanf("%d %d", &n, &e);

    printf("Yonlu kenarlar u v:\n");
    for (int i = 0; i < e; i++) {
        scanf("%d %d", &u, &v);
        if (!g[u][v]) {
            g[u][v] = 1;
            indeg[v]++;
        }
    }

    for (int i = 0; i < n; i++) {
        if (indeg[i] == 0) kuyruk[arka++] = i;
    }

    int say = 0;
    while (on < arka) {
        int x = kuyruk[on++];
        printf("%d ", x);
        say++;

        for (int i = 0; i < n; i++) {
            if (g[x][i]) {
                indeg[i]--;
                if (indeg[i] == 0) kuyruk[arka++] = i;
            }
        }
    }

    if (say != n) printf("\nDongu var, siralama tamamlanamadi");
    printf("\n");
    return 0;
}
''', "DAG icin Kahn algoritmasi.")


def write_file(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    for problem in problems:
        filename = f"{problem['no']:03d}_{slug(problem['title'])}.c"
        write_file(ROOT / problem["level"] / filename, problem["code"])

    lines = [
        "# C Programlama Cozum Arshivi",
        "",
        "Bu repo C programlama dilinde temel, orta ve zor seviye 100 soru-cozum dosyasindan olusur.",
        "Her `.c` dosyasi tek basina derlenip calistirilabilir.",
        "",
        "## Klasorler",
        "",
        "- `temel/`: 1-40 arasi baslangic konulari",
        "- `orta/`: 41-75 arasi fonksiyon, dizi, pointer, struct ve dosya konulari",
        "- `zor/`: 76-100 arasi veri yapilari ve algoritmalar",
        "",
        "## Derleme",
        "",
        "Tek dosya derlemek icin:",
        "",
        "```sh",
        "gcc temel/001_hello_world.c -o build/001_hello_world",
        "```",
        "",
        "Tum dosyalari derlemek icin PowerShell'de:",
        "",
        "```powershell",
        "./scripts/compile_all.ps1",
        "```",
        "",
        "## Soru Listesi",
        "",
        "| No | Seviye | Soru | Konu |",
        "| --- | --- | --- | --- |",
    ]

    for p in problems:
        lines.append(f"| {p['no']:03d} | {p['level']} | {p['title']} | {p['note']} |")

    write_file(ROOT / "README.md", "\n".join(lines) + "\n")

    compile_script = r'''
$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Build = Join-Path $Root "build"
New-Item -ItemType Directory -Force -Path $Build | Out-Null

$files = Get-ChildItem -Path (Join-Path $Root "temel"), (Join-Path $Root "orta"), (Join-Path $Root "zor") -Filter *.c

foreach ($file in $files) {
    $out = Join-Path $Build ($file.BaseName + ".exe")
    gcc -std=c11 -Wall -Wextra -pedantic $file.FullName -o $out
    Write-Host "OK $($file.Name)"
}

Write-Host "Derlenen dosya sayisi: $($files.Count)"
'''.strip() + "\n"
    write_file(ROOT / "scripts" / "compile_all.ps1", compile_script)

    gitignore = "\n".join(
        [
            "build/",
            "cmake-build-*/",
            ".idea/",
            "*.exe",
            "*.o",
            "*.pyc",
            "__pycache__/",
            "ornek.txt",
            "",
        ]
    )
    write_file(ROOT / ".gitignore", gitignore)

    print(f"{len(problems)} C cozum dosyasi olusturuldu.")


if __name__ == "__main__":
    main()

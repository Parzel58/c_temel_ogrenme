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

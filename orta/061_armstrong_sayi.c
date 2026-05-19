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

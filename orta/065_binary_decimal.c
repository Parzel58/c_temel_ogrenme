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

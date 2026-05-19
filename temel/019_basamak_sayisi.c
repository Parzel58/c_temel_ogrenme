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

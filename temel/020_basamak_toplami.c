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

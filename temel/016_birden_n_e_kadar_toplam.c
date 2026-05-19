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

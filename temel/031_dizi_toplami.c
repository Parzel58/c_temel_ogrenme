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

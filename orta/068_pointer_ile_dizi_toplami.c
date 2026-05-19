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

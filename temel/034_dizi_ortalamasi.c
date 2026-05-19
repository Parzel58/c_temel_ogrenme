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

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

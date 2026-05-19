#include <stdio.h>

int main(void) {
    int n, a[100], aranan;

    printf("Sirali dizinin eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Aranan: ");
    scanf("%d", &aranan);

    int sol = 0, sag = n - 1;
    while (sol <= sag) {
        int orta = sol + (sag - sol) / 2;
        if (a[orta] == aranan) {
            printf("%d. indekste bulundu\n", orta);
            return 0;
        }
        if (a[orta] < aranan) sol = orta + 1;
        else sag = orta - 1;
    }

    printf("Bulunamadi\n");
    return 0;
}

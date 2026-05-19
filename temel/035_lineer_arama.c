#include <stdio.h>

int main(void) {
    int n, a[100], aranan, bulundu = -1;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Aranan: ");
    scanf("%d", &aranan);

    for (int i = 0; i < n; i++) {
        if (a[i] == aranan) {
            bulundu = i;
            break;
        }
    }

    if (bulundu == -1) printf("Bulunamadi\n");
    else printf("%d. indekste bulundu\n", bulundu);
    return 0;
}

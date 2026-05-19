#include <stdio.h>

int main(void) {
    int n, a[100], max;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    max = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > max) max = a[i];
    }

    printf("En buyuk = %d\n", max);
    return 0;
}

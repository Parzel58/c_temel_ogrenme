#include <stdio.h>

int main(void) {
    int n, a[100], min;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    min = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] < min) min = a[i];
    }

    printf("En kucuk = %d\n", min);
    return 0;
}

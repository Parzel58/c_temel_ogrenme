#include <stdio.h>

int main(void) {
    int n, a[100], tekrar = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    for (int i = 0; i < n; i++) {
        int once_goruldu = 0;
        for (int k = 0; k < i; k++) {
            if (a[k] == a[i]) once_goruldu = 1;
        }
        if (once_goruldu) continue;

        int adet = 0;
        for (int j = i + 1; j < n; j++) {
            if (a[j] == a[i]) adet++;
        }
        if (adet > 0) tekrar++;
    }

    printf("Tekrar eden farkli eleman sayisi = %d\n", tekrar);
    return 0;
}

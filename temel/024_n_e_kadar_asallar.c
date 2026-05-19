#include <stdio.h>

int main(void) {
    int n;

    printf("n girin: ");
    scanf("%d", &n);

    for (int sayi = 2; sayi <= n; sayi++) {
        int asal = 1;
        for (int bolen = 2; bolen * bolen <= sayi; bolen++) {
            if (sayi % bolen == 0) {
                asal = 0;
                break;
            }
        }
        if (asal) printf("%d ", sayi);
    }
    printf("\n");
    return 0;
}

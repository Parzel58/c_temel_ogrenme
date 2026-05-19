#include <stdio.h>
#include <stdlib.h>

int guvenli(int satir, int sutun, int pos[]) {
    for (int i = 0; i < satir; i++) {
        if (pos[i] == sutun) return 0;
        if (abs(pos[i] - sutun) == abs(i - satir)) return 0;
    }
    return 1;
}

void coz(int satir, int n, int pos[], int *adet) {
    if (satir == n) {
        (*adet)++;
        return;
    }

    for (int sutun = 0; sutun < n; sutun++) {
        if (guvenli(satir, sutun, pos)) {
            pos[satir] = sutun;
            coz(satir + 1, n, pos, adet);
        }
    }
}

int main(void) {
    int n, adet = 0, pos[15];

    printf("n girin: ");
    scanf("%d", &n);

    if (n < 1 || n > 15) {
        printf("1-15 arasi girin\n");
        return 0;
    }

    coz(0, n, pos, &adet);
    printf("Cozum sayisi = %d\n", adet);
    return 0;
}

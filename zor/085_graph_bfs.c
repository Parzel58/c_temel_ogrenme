#include <stdio.h>

#define MAX 50

int main(void) {
    int n, bas, g[MAX][MAX];
    int ziyaret[MAX] = {0}, kuyruk[MAX], on = 0, arka = 0;

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Komsluk matrisi:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic dugumu: ");
    scanf("%d", &bas);

    ziyaret[bas] = 1;
    kuyruk[arka++] = bas;

    while (on < arka) {
        int v = kuyruk[on++];
        printf("%d ", v);
        for (int i = 0; i < n; i++) {
            if (g[v][i] && !ziyaret[i]) {
                ziyaret[i] = 1;
                kuyruk[arka++] = i;
            }
        }
    }
    printf("\n");
    return 0;
}

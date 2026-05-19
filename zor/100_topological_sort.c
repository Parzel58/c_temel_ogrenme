#include <stdio.h>

#define MAX 50

int main(void) {
    int n, e, u, v;
    int g[MAX][MAX] = {0}, indeg[MAX] = {0}, kuyruk[MAX], on = 0, arka = 0;

    printf("Dugum ve kenar sayisi: ");
    scanf("%d %d", &n, &e);

    printf("Yonlu kenarlar u v:\n");
    for (int i = 0; i < e; i++) {
        scanf("%d %d", &u, &v);
        if (!g[u][v]) {
            g[u][v] = 1;
            indeg[v]++;
        }
    }

    for (int i = 0; i < n; i++) {
        if (indeg[i] == 0) kuyruk[arka++] = i;
    }

    int say = 0;
    while (on < arka) {
        int x = kuyruk[on++];
        printf("%d ", x);
        say++;

        for (int i = 0; i < n; i++) {
            if (g[x][i]) {
                indeg[i]--;
                if (indeg[i] == 0) kuyruk[arka++] = i;
            }
        }
    }

    if (say != n) printf("\nDongu var, siralama tamamlanamadi");
    printf("\n");
    return 0;
}

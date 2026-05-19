#include <stdio.h>

#define MAX 50

void dfs(int n, int g[MAX][MAX], int ziyaret[MAX], int v) {
    ziyaret[v] = 1;
    printf("%d ", v);

    for (int i = 0; i < n; i++) {
        if (g[v][i] && !ziyaret[i]) dfs(n, g, ziyaret, i);
    }
}

int main(void) {
    int n, bas, g[MAX][MAX], ziyaret[MAX] = {0};

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Komsluk matrisi:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic dugumu: ");
    scanf("%d", &bas);
    dfs(n, g, ziyaret, bas);
    printf("\n");
    return 0;
}

#include <stdio.h>
#include <limits.h>

#define MAX 50

int min_index(int dist[], int ziyaret[], int n) {
    int min = INT_MAX, idx = -1;
    for (int i = 0; i < n; i++) {
        if (!ziyaret[i] && dist[i] < min) {
            min = dist[i];
            idx = i;
        }
    }
    return idx;
}

int main(void) {
    int n, bas, g[MAX][MAX], dist[MAX], ziyaret[MAX] = {0};

    printf("Dugum sayisi: ");
    scanf("%d", &n);
    printf("Agirlik matrisi, yoksa 0 girin:\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Baslangic: ");
    scanf("%d", &bas);

    for (int i = 0; i < n; i++) dist[i] = INT_MAX;
    dist[bas] = 0;

    for (int say = 0; say < n - 1; say++) {
        int u = min_index(dist, ziyaret, n);
        if (u == -1) break;
        ziyaret[u] = 1;

        for (int v = 0; v < n; v++) {
            if (!ziyaret[v] && g[u][v] != 0 && dist[u] != INT_MAX &&
                dist[u] + g[u][v] < dist[v]) {
                dist[v] = dist[u] + g[u][v];
            }
        }
    }

    for (int i = 0; i < n; i++) {
        if (dist[i] == INT_MAX) printf("%d: ulasilamaz\n", i);
        else printf("%d: %d\n", i, dist[i]);
    }
    return 0;
}

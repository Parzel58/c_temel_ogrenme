#include <stdio.h>

int main(void) {
    int n, m, a[200], b[100];

    printf("Birinci dizinin eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    printf("Ikinci dizinin eleman sayisi: ");
    scanf("%d", &m);
    for (int i = 0; i < m; i++) scanf("%d", &b[i]);

    for (int i = 0; i < m; i++) {
        a[n + i] = b[i];
    }

    for (int i = 0; i < n + m; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}

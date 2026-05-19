#include <stdio.h>

int main(void) {
    int n, a[10][10], ana = 0, yan = 0;

    printf("Kare matris boyutu: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &a[i][j]);

    for (int i = 0; i < n; i++) {
        ana += a[i][i];
        yan += a[i][n - 1 - i];
    }

    printf("Ana kosegen = %d\nYan kosegen = %d\n", ana, yan);
    return 0;
}

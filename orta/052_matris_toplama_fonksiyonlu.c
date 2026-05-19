#include <stdio.h>

void oku(int m[10][10], int r, int c) {
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &m[i][j]);
}

int main(void) {
    int r, c, a[10][10], b[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);
    oku(a, r, c);
    oku(b, r, c);

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", a[i][j] + b[i][j]);
        printf("\n");
    }
    return 0;
}

#include <stdio.h>

int main(void) {
    int r, c, m[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) scanf("%d", &m[i][j]);
    }

    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", m[i][j]);
        printf("\n");
    }
    return 0;
}

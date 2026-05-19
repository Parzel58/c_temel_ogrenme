#include <stdio.h>

int main(void) {
    int r, c, a[10][10], b[10][10];

    printf("Satir ve sutun: ");
    scanf("%d %d", &r, &c);

    printf("Birinci matris:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &a[i][j]);

    printf("Ikinci matris:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &b[i][j]);

    printf("Toplam:\n");
    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) printf("%d ", a[i][j] + b[i][j]);
        printf("\n");
    }
    return 0;
}

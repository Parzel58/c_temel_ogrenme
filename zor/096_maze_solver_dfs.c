#include <stdio.h>

#define MAX 20

int r, c;
int lab[MAX][MAX];
int yol[MAX][MAX];
int dr[4] = {1, -1, 0, 0};
int dc[4] = {0, 0, 1, -1};

int icerde(int x, int y) {
    return x >= 0 && x < r && y >= 0 && y < c;
}

int dfs(int x, int y, int hedef_x, int hedef_y) {
    if (!icerde(x, y) || lab[x][y] == 1 || yol[x][y]) return 0;

    yol[x][y] = 1;
    if (x == hedef_x && y == hedef_y) return 1;

    for (int k = 0; k < 4; k++) {
        if (dfs(x + dr[k], y + dc[k], hedef_x, hedef_y)) return 1;
    }

    yol[x][y] = 0;
    return 0;
}

int main(void) {
    int sx, sy, ex, ey;

    printf("Satir sutun: ");
    scanf("%d %d", &r, &c);
    printf("Labirent, yol=0 duvar=1:\n");
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) scanf("%d", &lab[i][j]);

    printf("Baslangic ve hedef: ");
    scanf("%d %d %d %d", &sx, &sy, &ex, &ey);

    if (dfs(sx, sy, ex, ey)) {
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) printf("%d ", yol[i][j]);
            printf("\n");
        }
    } else {
        printf("Yol yok\n");
    }
    return 0;
}

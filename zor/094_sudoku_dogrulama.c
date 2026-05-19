#include <stdio.h>

int grup_dogru(int say[]) {
    int goruldu[10] = {0};
    for (int i = 0; i < 9; i++) {
        if (say[i] < 1 || say[i] > 9 || goruldu[say[i]]) return 0;
        goruldu[say[i]] = 1;
    }
    return 1;
}

int main(void) {
    int s[9][9], grup[9];

    printf("9x9 sudoku girin:\n");
    for (int i = 0; i < 9; i++)
        for (int j = 0; j < 9; j++) scanf("%d", &s[i][j]);

    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) grup[j] = s[i][j];
        if (!grup_dogru(grup)) {
            printf("Gecersiz\n");
            return 0;
        }

        for (int j = 0; j < 9; j++) grup[j] = s[j][i];
        if (!grup_dogru(grup)) {
            printf("Gecersiz\n");
            return 0;
        }
    }

    for (int bi = 0; bi < 9; bi += 3) {
        for (int bj = 0; bj < 9; bj += 3) {
            int k = 0;
            for (int i = bi; i < bi + 3; i++)
                for (int j = bj; j < bj + 3; j++) grup[k++] = s[i][j];
            if (!grup_dogru(grup)) {
                printf("Gecersiz\n");
                return 0;
            }
        }
    }

    printf("Gecerli\n");
    return 0;
}

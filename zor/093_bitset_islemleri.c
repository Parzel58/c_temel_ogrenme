#include <stdio.h>

void ekle(unsigned int *set, int x) {
    *set |= (1u << x);
}

void sil(unsigned int *set, int x) {
    *set &= ~(1u << x);
}

int var_mi(unsigned int set, int x) {
    return (set & (1u << x)) != 0;
}

int main(void) {
    unsigned int set = 0;
    int n, x;

    printf("0-31 arasi kac eleman eklenecek: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x >= 0 && x < 32) ekle(&set, x);
    }

    printf("Sorgu: ");
    scanf("%d", &x);
    printf(var_mi(set, x) ? "Var\n" : "Yok\n");

    printf("Silinecek: ");
    scanf("%d", &x);
    if (x >= 0 && x < 32) sil(&set, x);

    for (int i = 0; i < 32; i++) {
        if (var_mi(set, i)) printf("%d ", i);
    }
    printf("\n");
    return 0;
}

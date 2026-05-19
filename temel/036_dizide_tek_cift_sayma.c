#include <stdio.h>

int main(void) {
    int n, x, tek = 0, cift = 0;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x % 2 == 0) cift++;
        else tek++;
    }

    printf("Tek = %d, Cift = %d\n", tek, cift);
    return 0;
}

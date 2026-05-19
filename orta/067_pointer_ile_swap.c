#include <stdio.h>

void degistir(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main(void) {
    int x, y;
    printf("Iki sayi girin: ");
    scanf("%d %d", &x, &y);

    degistir(&x, &y);
    printf("x = %d, y = %d\n", x, y);
    return 0;
}

#include <stdio.h>

int main(void) {
    int a, b, c, max;

    printf("Uc sayi girin: ");
    scanf("%d %d %d", &a, &b, &c);

    max = a;
    if (b > max) max = b;
    if (c > max) max = c;

    printf("En buyuk = %d\n", max);
    return 0;
}

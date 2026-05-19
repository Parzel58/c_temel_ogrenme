#include <stdio.h>

int ebob(int a, int b) {
    while (b != 0) {
        int kalan = a % b;
        a = b;
        b = kalan;
    }
    return a < 0 ? -a : a;
}

int main(void) {
    int a, b;
    printf("Iki sayi girin: ");
    scanf("%d %d", &a, &b);

    if (a == 0 || b == 0) printf("EKOK = 0\n");
    else printf("EKOK = %d\n", (a / ebob(a, b)) * b);
    return 0;
}

#include <stdio.h>

int main(void) {
    int n, asal = 1;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n < 2) asal = 0;
    for (int i = 2; i * i <= n && asal; i++) {
        if (n % i == 0) asal = 0;
    }

    printf(asal ? "Asal\n" : "Asal degil\n");
    return 0;
}

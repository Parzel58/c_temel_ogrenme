#include <stdio.h>

int main(void) {
    int n;
    unsigned long long sonuc = 1;

    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) {
        printf("Negatif sayinin faktoriyeli yoktur.\n");
        return 0;
    }

    for (int i = 2; i <= n; i++) {
        sonuc *= (unsigned long long)i;
    }

    printf("%d! = %llu\n", n, sonuc);
    return 0;
}

#include <stdio.h>

int main(void) {
    int n;
    long long a = 0, b = 1;

    printf("Terim sayisi girin: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        printf("%lld ", a);
        long long sonraki = a + b;
        a = b;
        b = sonraki;
    }
    printf("\n");
    return 0;
}

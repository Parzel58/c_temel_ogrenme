#include <stdio.h>

int main(void) {
    int n, ters = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    while (n != 0) {
        ters = ters * 10 + n % 10;
        n /= 10;
    }

    printf("Ters = %d\n", ters);
    return 0;
}

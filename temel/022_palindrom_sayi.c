#include <stdio.h>

int main(void) {
    int n, kopya, ters = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    kopya = n;
    while (kopya != 0) {
        ters = ters * 10 + kopya % 10;
        kopya /= 10;
    }

    if (n == ters) printf("Palindrom\n");
    else printf("Palindrom degil\n");
    return 0;
}

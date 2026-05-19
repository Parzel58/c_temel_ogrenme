#include <stdio.h>

int main(void) {
    unsigned int n;
    char hex[20];
    int i = 0;

    printf("Ondalik sayi girin: ");
    scanf("%u", &n);

    if (n == 0) {
        printf("0\n");
        return 0;
    }

    while (n > 0) {
        int kalan = n % 16;
        hex[i++] = (char)(kalan < 10 ? '0' + kalan : 'A' + kalan - 10);
        n /= 16;
    }

    for (int j = i - 1; j >= 0; j--) putchar(hex[j]);
    putchar('\n');
    return 0;
}

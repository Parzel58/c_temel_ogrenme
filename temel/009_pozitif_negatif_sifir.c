#include <stdio.h>

int main(void) {
    int n;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n > 0) {
        printf("Pozitif\n");
    } else if (n < 0) {
        printf("Negatif\n");
    } else {
        printf("Sifir\n");
    }
    return 0;
}

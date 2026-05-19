#include <stdio.h>

int main(void) {
    char isim[50];

    printf("Isminizi girin: ");
    scanf("%49s", isim);

    printf("Merhaba %s!\n", isim);
    return 0;
}

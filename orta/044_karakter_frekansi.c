#include <stdio.h>

int main(void) {
    char s[300], aranan;
    int sayac = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);
    printf("Aranan karakter: ");
    scanf(" %c", &aranan);

    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == aranan) sayac++;
    }

    printf("Frekans = %d\n", sayac);
    return 0;
}

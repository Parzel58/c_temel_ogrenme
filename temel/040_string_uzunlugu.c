#include <stdio.h>

int main(void) {
    char s[200];
    int len = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    while (s[len] != '\0' && s[len] != '\n') {
        len++;
    }

    printf("Uzunluk = %d\n", len);
    return 0;
}

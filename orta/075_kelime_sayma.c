#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[500];
    int kelime = 0, icinde = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        if (isspace((unsigned char)s[i])) {
            icinde = 0;
        } else if (!icinde) {
            kelime++;
            icinde = 1;
        }
    }

    printf("Kelime sayisi = %d\n", kelime);
    return 0;
}

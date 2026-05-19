#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300], temiz[300];
    int j = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        if (!isspace((unsigned char)s[i])) {
            temiz[j++] = s[i];
        }
    }
    temiz[j] = '\0';

    printf("%s\n", temiz);
    return 0;
}

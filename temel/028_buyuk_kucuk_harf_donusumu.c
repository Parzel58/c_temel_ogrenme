#include <stdio.h>
#include <ctype.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    if (islower((unsigned char)ch)) {
        printf("%c\n", toupper((unsigned char)ch));
    } else if (isupper((unsigned char)ch)) {
        printf("%c\n", tolower((unsigned char)ch));
    } else {
        printf("Harf degil\n");
    }
    return 0;
}

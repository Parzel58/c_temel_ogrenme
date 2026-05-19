#include <stdio.h>
#include <ctype.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    ch = (char)tolower((unsigned char)ch);
    if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
        printf("Sesli harf\n");
    } else if (isalpha((unsigned char)ch)) {
        printf("Sessiz harf\n");
    } else {
        printf("Harf degil\n");
    }
    return 0;
}

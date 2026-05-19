#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(void) {
    char s[200];
    int i = 0, j;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\n")] = '\0';
    j = (int)strlen(s) - 1;

    while (i < j) {
        if (tolower((unsigned char)s[i]) != tolower((unsigned char)s[j])) {
            printf("Palindrom degil\n");
            return 0;
        }
        i++;
        j--;
    }

    printf("Palindrom\n");
    return 0;
}

#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300];
    int sesli = 0, sessiz = 0, rakam = 0, bosluk = 0;

    printf("Metin girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char ch = (unsigned char)s[i];
        char k = (char)tolower(ch);
        if (k == 'a' || k == 'e' || k == 'i' || k == 'o' || k == 'u') sesli++;
        else if (isalpha(ch)) sessiz++;
        else if (isdigit(ch)) rakam++;
        else if (isspace(ch)) bosluk++;
    }

    printf("Sesli=%d Sessiz=%d Rakam=%d Bosluk=%d\n", sesli, sessiz, rakam, bosluk);
    return 0;
}

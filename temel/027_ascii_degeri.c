#include <stdio.h>

int main(void) {
    char ch;

    printf("Karakter girin: ");
    scanf(" %c", &ch);

    printf("ASCII = %d\n", (int)ch);
    return 0;
}

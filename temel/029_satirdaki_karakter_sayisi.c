#include <stdio.h>

int main(void) {
    int ch;
    int sayac = 0;

    printf("Bir satir yazin: ");
    while ((ch = getchar()) != '\n' && ch != EOF) {
        sayac++;
    }

    printf("Karakter sayisi = %d\n", sayac);
    return 0;
}

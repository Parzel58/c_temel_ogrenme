#include <stdio.h>

int main(void) {
    int a, b;

    printf("Iki sayi girin: ");
    scanf("%d %d", &a, &b);

    if (a > b) {
        printf("Buyuk olan = %d\n", a);
    } else if (b > a) {
        printf("Buyuk olan = %d\n", b);
    } else {
        printf("Sayilar esit\n");
    }
    return 0;
}

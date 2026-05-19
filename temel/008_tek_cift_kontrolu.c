#include <stdio.h>

int main(void) {
    int n;

    printf("Sayi girin: ");
    scanf("%d", &n);

    if (n % 2 == 0) {
        printf("Cift\n");
    } else {
        printf("Tek\n");
    }
    return 0;
}

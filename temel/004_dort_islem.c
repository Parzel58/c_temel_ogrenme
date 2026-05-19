#include <stdio.h>

int main(void) {
    double a, b;

    printf("Iki sayi girin: ");
    scanf("%lf %lf", &a, &b);

    printf("Toplam = %.2f\n", a + b);
    printf("Fark = %.2f\n", a - b);
    printf("Carpim = %.2f\n", a * b);
    if (b != 0.0) {
        printf("Bolum = %.2f\n", a / b);
    } else {
        printf("Bolme yapilamaz.\n");
    }
    return 0;
}

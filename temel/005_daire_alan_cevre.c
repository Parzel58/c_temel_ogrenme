#include <stdio.h>

int main(void) {
    const double pi = 3.141592653589793;
    double r;

    printf("Yaricap girin: ");
    scanf("%lf", &r);

    printf("Alan = %.2f\n", pi * r * r);
    printf("Cevre = %.2f\n", 2 * pi * r);
    return 0;
}

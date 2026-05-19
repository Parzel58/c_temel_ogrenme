#include <stdio.h>

int main(void) {
    int secim;
    double a, b;

    do {
        printf("\n1-Topla 2-Cikar 3-Carp 4-Bol 0-Cikis\nSecim: ");
        scanf("%d", &secim);

        if (secim == 0) break;
        printf("Iki sayi: ");
        scanf("%lf %lf", &a, &b);

        switch (secim) {
            case 1: printf("%.2f\n", a + b); break;
            case 2: printf("%.2f\n", a - b); break;
            case 3: printf("%.2f\n", a * b); break;
            case 4:
                if (b != 0.0) printf("%.2f\n", a / b);
                else printf("Bolme hatasi\n");
                break;
            default: printf("Hatali secim\n");
        }
    } while (secim != 0);

    return 0;
}

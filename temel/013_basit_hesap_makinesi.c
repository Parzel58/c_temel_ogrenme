#include <stdio.h>

int main(void) {
    double a, b;
    char op;

    printf("Ornek: 10 + 5\n");
    scanf("%lf %c %lf", &a, &op, &b);

    switch (op) {
        case '+': printf("%.2f\n", a + b); break;
        case '-': printf("%.2f\n", a - b); break;
        case '*': printf("%.2f\n", a * b); break;
        case '/':
            if (b != 0.0) printf("%.2f\n", a / b);
            else printf("Bolme hatasi\n");
            break;
        default: printf("Bilinmeyen islem\n");
    }
    return 0;
}

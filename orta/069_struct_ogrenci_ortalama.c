#include <stdio.h>

typedef struct {
    char ad[50];
    int vize;
    int final;
} Ogrenci;

int main(void) {
    Ogrenci o;

    printf("Ad vize final: ");
    scanf("%49s %d %d", o.ad, &o.vize, &o.final);

    double ort = o.vize * 0.4 + o.final * 0.6;
    printf("%s ortalama = %.2f\n", o.ad, ort);
    return 0;
}

#include <stdio.h>

unsigned long long faktoriyel(int n) {
    unsigned long long sonuc = 1;
    for (int i = 2; i <= n; i++) sonuc *= (unsigned long long)i;
    return sonuc;
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) printf("Negatif sayi olmaz\n");
    else printf("%llu\n", faktoriyel(n));
    return 0;
}

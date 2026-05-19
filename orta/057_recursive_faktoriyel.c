#include <stdio.h>

unsigned long long faktoriyel(int n) {
    if (n <= 1) return 1;
    return (unsigned long long)n * faktoriyel(n - 1);
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    if (n < 0) printf("Negatif sayi olmaz\n");
    else printf("%llu\n", faktoriyel(n));
    return 0;
}

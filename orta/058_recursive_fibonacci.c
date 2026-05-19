#include <stdio.h>

long long fib(int n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main(void) {
    int n;
    printf("n girin: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        printf("%lld ", fib(i));
    }
    printf("\n");
    return 0;
}

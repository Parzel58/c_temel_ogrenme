#include <stdio.h>

int main(void) {
    int n, toplam = 0;

    printf("Sayi girin: ");
    scanf("%d", &n);

    for (int i = 1; i <= n / 2; i++) {
        if (n % i == 0) toplam += i;
    }

    printf(toplam == n && n > 0 ? "Mukemmel sayi\n" : "Mukemmel degil\n");
    return 0;
}

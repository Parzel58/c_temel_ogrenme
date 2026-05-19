#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, x, max1 = INT_MIN, max2 = INT_MIN;

    printf("Eleman sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        if (x > max1) {
            max2 = max1;
            max1 = x;
        } else if (x > max2 && x != max1) {
            max2 = x;
        }
    }

    if (max2 == INT_MIN) printf("Ikinci farkli buyuk yok\n");
    else printf("Ikinci en buyuk = %d\n", max2);
    return 0;
}

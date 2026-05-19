#include <stdio.h>

int max(int a, int b) {
    return a > b ? a : b;
}

int main(void) {
    int n, kapasite;
    int agirlik[50], deger[50], dp[51][501] = {0};

    printf("Esya sayisi ve kapasite: ");
    scanf("%d %d", &n, &kapasite);

    for (int i = 1; i <= n; i++) {
        scanf("%d %d", &agirlik[i], &deger[i]);
    }

    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= kapasite; w++) {
            dp[i][w] = dp[i - 1][w];
            if (agirlik[i] <= w) {
                dp[i][w] = max(dp[i][w], dp[i - 1][w - agirlik[i]] + deger[i]);
            }
        }
    }

    printf("Maksimum deger = %d\n", dp[n][kapasite]);
    return 0;
}

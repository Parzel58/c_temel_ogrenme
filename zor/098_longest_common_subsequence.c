#include <stdio.h>
#include <string.h>

int max(int a, int b) {
    return a > b ? a : b;
}

int main(void) {
    char a[101], b[101];
    int dp[101][101] = {0};

    printf("Iki string girin: ");
    scanf("%100s %100s", a, b);

    int n = (int)strlen(a);
    int m = (int)strlen(b);

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;
            else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
        }
    }

    printf("LCS uzunlugu = %d\n", dp[n][m]);
    return 0;
}

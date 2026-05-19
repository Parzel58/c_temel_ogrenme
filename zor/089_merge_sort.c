#include <stdio.h>

void merge(int a[], int sol, int orta, int sag) {
    int temp[200];
    int i = sol, j = orta + 1, k = 0;

    while (i <= orta && j <= sag) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else temp[k++] = a[j++];
    }
    while (i <= orta) temp[k++] = a[i++];
    while (j <= sag) temp[k++] = a[j++];

    for (i = 0; i < k; i++) a[sol + i] = temp[i];
}

void mergesort(int a[], int sol, int sag) {
    if (sol < sag) {
        int orta = sol + (sag - sol) / 2;
        mergesort(a, sol, orta);
        mergesort(a, orta + 1, sag);
        merge(a, sol, orta, sag);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    mergesort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}

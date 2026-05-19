#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void heapify(int a[], int n, int i) {
    int en_buyuk = i;
    int sol = 2 * i + 1;
    int sag = 2 * i + 2;

    if (sol < n && a[sol] > a[en_buyuk]) en_buyuk = sol;
    if (sag < n && a[sag] > a[en_buyuk]) en_buyuk = sag;

    if (en_buyuk != i) {
        swap(&a[i], &a[en_buyuk]);
        heapify(a, n, en_buyuk);
    }
}

void heapsort(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--) heapify(a, n, i);
    for (int i = n - 1; i > 0; i--) {
        swap(&a[0], &a[i]);
        heapify(a, i, 0);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    heapsort(a, n);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}

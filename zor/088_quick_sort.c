#include <stdio.h>

void degistir(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int bol(int a[], int sol, int sag) {
    int pivot = a[sag];
    int i = sol - 1;

    for (int j = sol; j < sag; j++) {
        if (a[j] <= pivot) {
            i++;
            degistir(&a[i], &a[j]);
        }
    }
    degistir(&a[i + 1], &a[sag]);
    return i + 1;
}

void quicksort(int a[], int sol, int sag) {
    if (sol < sag) {
        int p = bol(a, sol, sag);
        quicksort(a, sol, p - 1);
        quicksort(a, p + 1, sag);
    }
}

int main(void) {
    int n, a[100];
    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    quicksort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}

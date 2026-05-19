#include <stdio.h>

#define SIZE 11
#define EMPTY -1

int hash(int key) {
    return key % SIZE;
}

void ekle(int tablo[], int key) {
    int idx = hash(key);
    for (int i = 0; i < SIZE; i++) {
        int pos = (idx + i) % SIZE;
        if (tablo[pos] == EMPTY) {
            tablo[pos] = key;
            return;
        }
    }
    printf("Tablo dolu\n");
}

int ara(int tablo[], int key) {
    int idx = hash(key);
    for (int i = 0; i < SIZE; i++) {
        int pos = (idx + i) % SIZE;
        if (tablo[pos] == EMPTY) return 0;
        if (tablo[pos] == key) return 1;
    }
    return 0;
}

int main(void) {
    int tablo[SIZE], n, x, aranan;
    for (int i = 0; i < SIZE; i++) tablo[i] = EMPTY;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        ekle(tablo, x);
    }

    printf("Aranan: ");
    scanf("%d", &aranan);
    printf(ara(tablo, aranan) ? "Bulundu\n" : "Bulunamadi\n");
    return 0;
}

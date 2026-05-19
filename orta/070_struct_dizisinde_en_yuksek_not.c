#include <stdio.h>

typedef struct {
    char ad[50];
    int notu;
} Ogrenci;

int main(void) {
    int n, en = 0;
    Ogrenci ogr[100];

    printf("Ogrenci sayisi: ");
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        scanf("%49s %d", ogr[i].ad, &ogr[i].notu);
        if (ogr[i].notu > ogr[en].notu) en = i;
    }

    printf("En yuksek: %s %d\n", ogr[en].ad, ogr[en].notu);
    return 0;
}

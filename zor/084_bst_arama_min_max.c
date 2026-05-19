#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sol;
    struct Node *sag;
} Node;

Node *dugum(int veri) {
    Node *n = malloc(sizeof(Node));
    if (n == NULL) exit(1);
    n->veri = veri;
    n->sol = n->sag = NULL;
    return n;
}

Node *ekle(Node *kok, int veri) {
    if (kok == NULL) return dugum(veri);
    if (veri < kok->veri) kok->sol = ekle(kok->sol, veri);
    else if (veri > kok->veri) kok->sag = ekle(kok->sag, veri);
    return kok;
}

int ara(Node *kok, int aranan) {
    if (kok == NULL) return 0;
    if (kok->veri == aranan) return 1;
    if (aranan < kok->veri) return ara(kok->sol, aranan);
    return ara(kok->sag, aranan);
}

int min_deger(Node *kok) {
    while (kok->sol != NULL) kok = kok->sol;
    return kok->veri;
}

int max_deger(Node *kok) {
    while (kok->sag != NULL) kok = kok->sag;
    return kok->veri;
}

void temizle(Node *kok) {
    if (kok == NULL) return;
    temizle(kok->sol);
    temizle(kok->sag);
    free(kok);
}

int main(void) {
    Node *kok = NULL;
    int n, x, aranan;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        kok = ekle(kok, x);
    }

    printf("Aranan: ");
    scanf("%d", &aranan);
    printf(ara(kok, aranan) ? "Bulundu\n" : "Bulunamadi\n");
    if (kok != NULL) printf("Min=%d Max=%d\n", min_deger(kok), max_deger(kok));
    temizle(kok);
    return 0;
}

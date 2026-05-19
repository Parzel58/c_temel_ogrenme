#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sol;
    struct Node *sag;
} Node;

Node *yeni_dugum(int veri) {
    Node *n = malloc(sizeof(Node));
    if (n == NULL) exit(1);
    n->veri = veri;
    n->sol = n->sag = NULL;
    return n;
}

Node *ekle(Node *kok, int veri) {
    if (kok == NULL) return yeni_dugum(veri);
    if (veri < kok->veri) kok->sol = ekle(kok->sol, veri);
    else if (veri > kok->veri) kok->sag = ekle(kok->sag, veri);
    return kok;
}

void inorder(Node *kok) {
    if (kok == NULL) return;
    inorder(kok->sol);
    printf("%d ", kok->veri);
    inorder(kok->sag);
}

void temizle(Node *kok) {
    if (kok == NULL) return;
    temizle(kok->sol);
    temizle(kok->sag);
    free(kok);
}

int main(void) {
    Node *kok = NULL;
    int n, x;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        kok = ekle(kok, x);
    }

    inorder(kok);
    printf("\n");
    temizle(kok);
    return 0;
}

#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sonraki;
} Node;

Node *sona_ekle(Node *bas, int veri) {
    Node *yeni = malloc(sizeof(Node));
    if (yeni == NULL) exit(1);
    yeni->veri = veri;
    yeni->sonraki = NULL;

    if (bas == NULL) return yeni;

    Node *p = bas;
    while (p->sonraki != NULL) p = p->sonraki;
    p->sonraki = yeni;
    return bas;
}

void yazdir(Node *bas) {
    for (Node *p = bas; p != NULL; p = p->sonraki) printf("%d ", p->veri);
    printf("\n");
}

void temizle(Node *bas) {
    while (bas != NULL) {
        Node *sonraki = bas->sonraki;
        free(bas);
        bas = sonraki;
    }
}

int main(void) {
    Node *bas = NULL;
    int n, x;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        bas = sona_ekle(bas, x);
    }

    yazdir(bas);
    temizle(bas);
    return 0;
}

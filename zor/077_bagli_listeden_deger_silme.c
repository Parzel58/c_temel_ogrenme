#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int veri;
    struct Node *sonraki;
} Node;

Node *ekle(Node *bas, int veri) {
    Node *yeni = malloc(sizeof(Node));
    if (yeni == NULL) exit(1);
    yeni->veri = veri;
    yeni->sonraki = bas;
    return yeni;
}

Node *sil(Node *bas, int aranan) {
    while (bas != NULL && bas->veri == aranan) {
        Node *tmp = bas;
        bas = bas->sonraki;
        free(tmp);
    }

    Node *p = bas;
    while (p != NULL && p->sonraki != NULL) {
        if (p->sonraki->veri == aranan) {
            Node *tmp = p->sonraki;
            p->sonraki = tmp->sonraki;
            free(tmp);
        } else {
            p = p->sonraki;
        }
    }
    return bas;
}

void yazdir(Node *bas) {
    for (Node *p = bas; p != NULL; p = p->sonraki) printf("%d ", p->veri);
    printf("\n");
}

void temizle(Node *bas) {
    while (bas != NULL) {
        Node *tmp = bas;
        bas = bas->sonraki;
        free(tmp);
    }
}

int main(void) {
    Node *bas = NULL;
    int n, x, silinecek;

    printf("Eleman sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &x);
        bas = ekle(bas, x);
    }

    printf("Silinecek deger: ");
    scanf("%d", &silinecek);
    bas = sil(bas, silinecek);
    yazdir(bas);
    temizle(bas);
    return 0;
}

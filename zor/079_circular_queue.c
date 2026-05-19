#include <stdio.h>

#define MAX 5

typedef struct {
    int veri[MAX];
    int on;
    int arka;
    int adet;
} Queue;

void enqueue(Queue *q, int x) {
    if (q->adet == MAX) {
        printf("Kuyruk dolu\n");
        return;
    }
    q->veri[q->arka] = x;
    q->arka = (q->arka + 1) % MAX;
    q->adet++;
}

int dequeue(Queue *q, int *ok) {
    if (q->adet == 0) {
        *ok = 0;
        return 0;
    }
    int x = q->veri[q->on];
    q->on = (q->on + 1) % MAX;
    q->adet--;
    *ok = 1;
    return x;
}

int main(void) {
    Queue q = {{0}, 0, 0, 0};
    int secim, x, ok;

    do {
        printf("1-Ekle 2-Cikar 0-Cikis: ");
        scanf("%d", &secim);
        if (secim == 1) {
            scanf("%d", &x);
            enqueue(&q, x);
        } else if (secim == 2) {
            x = dequeue(&q, &ok);
            if (ok) printf("Cikan = %d\n", x);
            else printf("Kuyruk bos\n");
        }
    } while (secim != 0);

    return 0;
}

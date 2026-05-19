#include <stdio.h>

#define MAX 100

typedef struct {
    int veri[MAX];
    int tepe;
} Stack;

void push(Stack *s, int x) {
    if (s->tepe == MAX - 1) {
        printf("Stack dolu\n");
        return;
    }
    s->veri[++s->tepe] = x;
}

int pop(Stack *s, int *ok) {
    if (s->tepe == -1) {
        *ok = 0;
        return 0;
    }
    *ok = 1;
    return s->veri[s->tepe--];
}

int main(void) {
    Stack s = {.tepe = -1};
    int secim, x, ok;

    do {
        printf("1-Push 2-Pop 0-Cikis: ");
        scanf("%d", &secim);
        if (secim == 1) {
            scanf("%d", &x);
            push(&s, x);
        } else if (secim == 2) {
            x = pop(&s, &ok);
            if (ok) printf("Cikan = %d\n", x);
            else printf("Stack bos\n");
        }
    } while (secim != 0);

    return 0;
}

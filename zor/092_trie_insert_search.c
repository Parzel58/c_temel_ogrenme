#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define ALPHABET 26

typedef struct Trie {
    int son;
    struct Trie *cocuk[ALPHABET];
} Trie;

Trie *yeni(void) {
    Trie *t = calloc(1, sizeof(Trie));
    if (t == NULL) exit(1);
    return t;
}

void ekle(Trie *kok, const char *s) {
    Trie *p = kok;
    for (int i = 0; s[i] != '\0'; i++) {
        int idx = s[i] - 'a';
        if (idx < 0 || idx >= ALPHABET) continue;
        if (p->cocuk[idx] == NULL) p->cocuk[idx] = yeni();
        p = p->cocuk[idx];
    }
    p->son = 1;
}

int ara(Trie *kok, const char *s) {
    Trie *p = kok;
    for (int i = 0; s[i] != '\0'; i++) {
        int idx = s[i] - 'a';
        if (idx < 0 || idx >= ALPHABET) return 0;
        if (p->cocuk[idx] == NULL) return 0;
        p = p->cocuk[idx];
    }
    return p->son;
}

void temizle(Trie *kok) {
    if (kok == NULL) return;
    for (int i = 0; i < ALPHABET; i++) temizle(kok->cocuk[i]);
    free(kok);
}

int main(void) {
    Trie *kok = yeni();
    int n;
    char kelime[100];

    printf("Kelime sayisi: ");
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%99s", kelime);
        ekle(kok, kelime);
    }

    printf("Aranan kelime: ");
    scanf("%99s", kelime);
    printf(ara(kok, kelime) ? "Bulundu\n" : "Bulunamadi\n");
    temizle(kok);
    return 0;
}

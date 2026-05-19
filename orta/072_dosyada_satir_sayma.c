#include <stdio.h>

int main(void) {
    char dosya_adi[100];
    int ch;
    int satir = 0;

    printf("Dosya adi: ");
    scanf("%99s", dosya_adi);

    FILE *fp = fopen(dosya_adi, "r");
    if (fp == NULL) {
        printf("Dosya acilamadi\n");
        return 1;
    }

    while ((ch = fgetc(fp)) != EOF) {
        if (ch == '\n') satir++;
    }

    fclose(fp);
    printf("Satir sayisi = %d\n", satir);
    return 0;
}

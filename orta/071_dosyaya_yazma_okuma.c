#include <stdio.h>

int main(void) {
    FILE *fp = fopen("ornek.txt", "w");
    if (fp == NULL) {
        printf("Dosya acilamadi\n");
        return 1;
    }

    fprintf(fp, "C dosya islemleri\n");
    fprintf(fp, "Merhaba dosya\n");
    fclose(fp);

    fp = fopen("ornek.txt", "r");
    if (fp == NULL) {
        printf("Dosya okunamadi\n");
        return 1;
    }

    char satir[100];
    while (fgets(satir, sizeof(satir), fp) != NULL) {
        printf("%s", satir);
    }

    fclose(fp);
    return 0;
}

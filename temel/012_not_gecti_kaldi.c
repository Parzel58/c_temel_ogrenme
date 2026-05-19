#include <stdio.h>

int main(void) {
    int not_degeri;

    printf("Not girin: ");
    scanf("%d", &not_degeri);

    if (not_degeri >= 50) {
        printf("Gecti\n");
    } else {
        printf("Kaldi\n");
    }
    return 0;
}

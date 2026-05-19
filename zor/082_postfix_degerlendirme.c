#include <stdio.h>
#include <ctype.h>

int main(void) {
    char s[300];
    int stack[300], top = -1;

    printf("Tek basamakli postfix ifade girin: ");
    scanf("%299s", s);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (isdigit((unsigned char)ch)) {
            stack[++top] = ch - '0';
        } else {
            int b = stack[top--];
            int a = stack[top--];
            switch (ch) {
                case '+': stack[++top] = a + b; break;
                case '-': stack[++top] = a - b; break;
                case '*': stack[++top] = a * b; break;
                case '/': stack[++top] = a / b; break;
            }
        }
    }

    printf("Sonuc = %d\n", stack[top]);
    return 0;
}

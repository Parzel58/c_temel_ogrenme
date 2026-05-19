#include <stdio.h>
#include <ctype.h>

int oncelik(char op) {
    if (op == '+' || op == '-') return 1;
    if (op == '*' || op == '/') return 2;
    return 0;
}

int main(void) {
    char s[300], stack[300];
    int top = -1;

    printf("Bosluk kullanmadan ifade girin: ");
    scanf("%299s", s);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (isalnum((unsigned char)ch)) {
            putchar(ch);
        } else if (ch == '(') {
            stack[++top] = ch;
        } else if (ch == ')') {
            while (top != -1 && stack[top] != '(') putchar(stack[top--]);
            if (top != -1) top--;
        } else {
            while (top != -1 && oncelik(stack[top]) >= oncelik(ch)) {
                putchar(stack[top--]);
            }
            stack[++top] = ch;
        }
    }

    while (top != -1) putchar(stack[top--]);
    putchar('\n');
    return 0;
}

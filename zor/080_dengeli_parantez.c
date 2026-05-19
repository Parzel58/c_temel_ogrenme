#include <stdio.h>
#include <string.h>

int eslesir(char ac, char kapa) {
    return (ac == '(' && kapa == ')') ||
           (ac == '[' && kapa == ']') ||
           (ac == '{' && kapa == '}');
}

int main(void) {
    char s[300], stack[300];
    int top = -1;

    printf("Ifade girin: ");
    fgets(s, sizeof(s), stdin);

    for (int i = 0; s[i] != '\0'; i++) {
        char ch = s[i];
        if (ch == '(' || ch == '[' || ch == '{') {
            stack[++top] = ch;
        } else if (ch == ')' || ch == ']' || ch == '}') {
            if (top == -1 || !eslesir(stack[top--], ch)) {
                printf("Dengesiz\n");
                return 0;
            }
        }
    }

    printf(top == -1 ? "Dengeli\n" : "Dengesiz\n");
    return 0;
}

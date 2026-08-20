#include <stdio.h>

int count_chars(char *s) {
    int count = 0;
    while (*s != '\0') {
        count++;
        s++;
    }
    return count;
}

int main(void) {

char s[65];
for (int k = 0; k < 64; k++) s[k] = 'a' + (k % 26);
s[64] = '\0';
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += count_chars(s);
printf("%ld\n", acc);

    return 0;
}

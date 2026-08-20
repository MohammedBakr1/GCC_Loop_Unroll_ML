#include <stdio.h>

long compute_only_loop(int n) {
    long acc = 1;
    for (int i = 1; i <= n; i++) {
        acc = (acc * 31 + i) % 1000000007;
    }
    return acc;
}

int main(void) {

volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += compute_only_loop(30);
printf("%ld\n", acc);

    return 0;
}

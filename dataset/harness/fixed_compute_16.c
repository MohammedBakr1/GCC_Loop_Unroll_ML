#include <stdio.h>

long fixed_compute_16(long start) {
    long acc = start;
    for (int i = 0; i < 16; i++) {
        acc = acc * 3 + 1;
    }
    return acc;
}

int main(void) {

volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += fixed_compute_16(r % 97);
printf("%ld\n", acc);

    return 0;
}

#include <stdio.h>

void copy_array(int *dst, int *src, int n) {
    for (int i = 0; i < n; i++) {
        dst[i] = src[i];
    }
}

int main(void) {

int src[64], dst[64];
for (int k = 0; k < 64; k++) src[k] = k;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) { copy_array(dst, src, 32); acc += dst[0]; }
printf("%ld\n", acc);

    return 0;
}

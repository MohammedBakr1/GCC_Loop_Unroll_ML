#include <stdio.h>

int fixed_loop_64(int *arr) {
    int sum = 0;
    for (int i = 0; i < 64; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 11) % 40;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += fixed_loop_64(arr);
printf("%ld\n", acc);

    return 0;
}

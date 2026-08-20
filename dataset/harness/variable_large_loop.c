#include <stdio.h>

long variable_large_loop(int *arr, int n) {
    long sum = 0;
    for (int i = 0; i < n; i++) {
        sum += arr[i];
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 19) % 80;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += variable_large_loop(arr, 32);
printf("%ld\n", acc);

    return 0;
}

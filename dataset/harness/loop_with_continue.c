#include <stdio.h>

int loop_with_continue(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        if (arr[i] < 0) continue;
        sum += arr[i];
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 7) % 20 - 10;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += loop_with_continue(arr, 32);
printf("%ld\n", acc);

    return 0;
}

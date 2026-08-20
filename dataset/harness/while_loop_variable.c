#include <stdio.h>

int while_loop_variable(int *arr, int n) {
    int i = 0, sum = 0;
    while (i < n) {
        sum += arr[i];
        i++;
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 23) % 90;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += while_loop_variable(arr, 32);
printf("%ld\n", acc);

    return 0;
}

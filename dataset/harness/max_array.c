#include <stdio.h>

int max_array(int *arr, int n) {
    int m = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] > m) m = arr[i];
    }
    return m;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 53 + 7) % 1000;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += max_array(arr, 32);
printf("%ld\n", acc);

    return 0;
}

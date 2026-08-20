#include <stdio.h>

int count_positive(int *arr, int n) {
    int c = 0;
    for (int i = 0; i < n; i++) {
        if (arr[i] > 0) c++;
    }
    return c;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 17) % 41 - 20;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += count_positive(arr, 32);
printf("%ld\n", acc);

    return 0;
}

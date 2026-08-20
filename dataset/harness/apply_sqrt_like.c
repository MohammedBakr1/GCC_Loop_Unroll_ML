#include <stdio.h>

__attribute__((noinline))
static int square(int x) { return x * x; }
int apply_square(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += square(arr[i]);
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 13) % 50;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += apply_square(arr, 32);
printf("%ld\n", acc);

    return 0;
}

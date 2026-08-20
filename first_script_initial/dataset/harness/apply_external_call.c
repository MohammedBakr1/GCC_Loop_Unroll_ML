#include <stdio.h>

__attribute__((noinline))
int external_transform(int x) { return (x * 7 + 3) % 101; }
int apply_external(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += external_transform(arr[i]);
    }
    return sum;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 13) % 50;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += apply_external(arr, 32);
printf("%ld\n", acc);

    return 0;
}

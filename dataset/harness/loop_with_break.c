#include <stdio.h>

int loop_with_break(int *arr, int n, int target) {
    int idx = -1;
    for (int i = 0; i < n; i++) {
        if (arr[i] == target) {
            idx = i;
            break;
        }
    }
    return idx;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = k;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += loop_with_break(arr, 32, 17);
printf("%ld\n", acc);

    return 0;
}

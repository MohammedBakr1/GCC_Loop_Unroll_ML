#include <stdio.h>

int fixed_small_loop_4(int *arr) {
    int sum = 0;
    for (int i = 0; i < 4; i++) {
        sum += arr[i];
    }
    return sum;
}

int main(void) {

int arr[8] = {1,2,3,4,5,6,7,8};
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += fixed_small_loop_4(arr);
printf("%ld\n", acc);

    return 0;
}

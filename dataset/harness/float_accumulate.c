#include <stdio.h>

float float_accumulate(float *arr, int n) {
    float sum = 0.0f;
    for (int i = 0; i < n; i++) {
        sum += arr[i] * 0.5f;
    }
    return sum;
}

int main(void) {

float arr[64];
for (int k = 0; k < 64; k++) arr[k] = (float)(k % 10);
volatile float acc = 0;
for (long r = 0; r < 2000000; r++) acc += float_accumulate(arr, 32);
printf("%f\n", acc);

    return 0;
}

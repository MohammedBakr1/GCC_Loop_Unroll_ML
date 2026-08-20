#include <stdio.h>

float fixed_float_8(float *arr) {
    float sum = 0.0f;
    for (int i = 0; i < 8; i++) {
        sum += arr[i] * arr[i];
    }
    return sum;
}

int main(void) {

float arr[8] = {1.0f,2.0f,3.0f,4.0f,5.0f,6.0f,7.0f,8.0f};
volatile float acc = 0;
for (long r = 0; r < 2000000; r++) acc += fixed_float_8(arr);
printf("%f\n", acc);

    return 0;
}

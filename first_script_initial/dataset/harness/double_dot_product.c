#include <stdio.h>

double double_dot_product(double *a, double *b, int n) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) {
        sum += a[i] * b[i];
    }
    return sum;
}

int main(void) {

double a[64], b[64];
for (int k = 0; k < 64; k++) { a[k] = k % 10; b[k] = (k+1) % 7; }
volatile double acc = 0;
for (long r = 0; r < 2000000; r++) acc += double_dot_product(a, b, 32);
printf("%f\n", acc);

    return 0;
}

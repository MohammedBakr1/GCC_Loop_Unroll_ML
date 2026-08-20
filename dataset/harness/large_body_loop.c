#include <stdio.h>

int large_body_loop(int *arr, int n) {
    int a = 0, b = 0, c = 0, d = 0;
    for (int i = 0; i < n; i++) {
        a += arr[i];
        b += arr[i] * 2;
        c += arr[i] * arr[i];
        d = a + b - c;
        if (d > 1000) d = 1000;
        a = a % 97;
        b = b ^ c;
    }
    return a + b + c + d;
}

int main(void) {

int arr[64];
for (int k = 0; k < 64; k++) arr[k] = (k * 29 + 3) % 200;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += large_body_loop(arr, 32);
printf("%ld\n", acc);

    return 0;
}

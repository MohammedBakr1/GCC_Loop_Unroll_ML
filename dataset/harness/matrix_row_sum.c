#include <stdio.h>

int matrix_row_sum(int *row, int n) {
    int sum = 0;
    int prev = 0;
    for (int i = 0; i < n; i++) {
        int v = row[i];
        int delta = v - prev;
        sum += v + (delta > 0 ? delta : -delta);
        prev = v;
    }
    return sum;
}

int main(void) {

int row[64];
for (int k = 0; k < 64; k++) row[k] = (k * 41) % 300 - 150;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += matrix_row_sum(row, 32);
printf("%ld\n", acc);

    return 0;
}

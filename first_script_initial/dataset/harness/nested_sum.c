#include <stdio.h>

int nested_sum(int *matrix, int rows, int cols) {
    int sum = 0;
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            sum += matrix[i * cols + j];
        }
    }
    return sum;
}

int main(void) {

int mat[64];
for (int k = 0; k < 64; k++) mat[k] = k;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += nested_sum(mat, 8, 8);
printf("%ld\n", acc);

    return 0;
}

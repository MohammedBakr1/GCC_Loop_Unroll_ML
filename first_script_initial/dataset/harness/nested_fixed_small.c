#include <stdio.h>

int nested_fixed_small(int *matrix) {
    int sum = 0;
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            sum += matrix[i * 4 + j];
        }
    }
    return sum;
}

int main(void) {

int mat[16];
for (int k = 0; k < 16; k++) mat[k] = k;
volatile long acc = 0;
for (long r = 0; r < 2000000; r++) acc += nested_fixed_small(mat);
printf("%ld\n", acc);

    return 0;
}

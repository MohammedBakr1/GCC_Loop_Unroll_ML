int nested_fixed_small(int *matrix) {
    int sum = 0;
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            sum += matrix[i * 4 + j];
        }
    }
    return sum;
}

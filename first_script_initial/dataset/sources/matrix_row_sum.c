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

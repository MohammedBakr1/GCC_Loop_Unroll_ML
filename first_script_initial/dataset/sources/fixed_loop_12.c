int fixed_loop_12(int *arr) {
    int sum = 0;
    for (int i = 0; i < 12; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

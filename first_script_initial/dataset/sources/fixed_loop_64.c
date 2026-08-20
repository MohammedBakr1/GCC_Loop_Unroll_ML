int fixed_loop_64(int *arr) {
    int sum = 0;
    for (int i = 0; i < 64; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

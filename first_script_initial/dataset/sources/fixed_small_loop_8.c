int fixed_small_loop_8(int *arr) {
    int sum = 0;
    for (int i = 0; i < 8; i++) {
        sum += arr[i] * 2;
    }
    return sum;
}

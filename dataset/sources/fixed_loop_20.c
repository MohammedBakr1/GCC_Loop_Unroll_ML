int fixed_loop_20(int *arr) {
    int sum = 0;
    for (int i = 0; i < 20; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

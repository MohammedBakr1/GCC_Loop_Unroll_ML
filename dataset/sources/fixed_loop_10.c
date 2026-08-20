int fixed_loop_10(int *arr) {
    int sum = 0;
    for (int i = 0; i < 10; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

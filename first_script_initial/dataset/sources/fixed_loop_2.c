int fixed_loop_2(int *arr) {
    int sum = 0;
    for (int i = 0; i < 2; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

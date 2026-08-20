int fixed_loop_6(int *arr) {
    int sum = 0;
    for (int i = 0; i < 6; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

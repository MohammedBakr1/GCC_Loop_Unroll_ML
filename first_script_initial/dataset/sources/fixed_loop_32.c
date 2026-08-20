int fixed_loop_32(int *arr) {
    int sum = 0;
    for (int i = 0; i < 32; i++) {
        sum += arr[i] + i;
    }
    return sum;
}

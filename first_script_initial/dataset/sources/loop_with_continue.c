int loop_with_continue(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        if (arr[i] < 0) continue;
        sum += arr[i];
    }
    return sum;
}

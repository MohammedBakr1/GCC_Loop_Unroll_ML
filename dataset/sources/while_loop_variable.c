int while_loop_variable(int *arr, int n) {
    int i = 0, sum = 0;
    while (i < n) {
        sum += arr[i];
        i++;
    }
    return sum;
}

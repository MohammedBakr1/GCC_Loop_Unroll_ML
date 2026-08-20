float float_accumulate(float *arr, int n) {
    float sum = 0.0f;
    for (int i = 0; i < n; i++) {
        sum += arr[i] * 0.5f;
    }
    return sum;
}

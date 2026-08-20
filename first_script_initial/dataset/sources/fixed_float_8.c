float fixed_float_8(float *arr) {
    float sum = 0.0f;
    for (int i = 0; i < 8; i++) {
        sum += arr[i] * arr[i];
    }
    return sum;
}

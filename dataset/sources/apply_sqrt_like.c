__attribute__((noinline))
static int square(int x) { return x * x; }
int apply_square(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += square(arr[i]);
    }
    return sum;
}

__attribute__((noinline))
int external_transform(int x) { return (x * 7 + 3) % 101; }
int apply_external(int *arr, int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += external_transform(arr[i]);
    }
    return sum;
}

long fixed_compute_16(long start) {
    long acc = start;
    for (int i = 0; i < 16; i++) {
        acc = acc * 3 + 1;
    }
    return acc;
}

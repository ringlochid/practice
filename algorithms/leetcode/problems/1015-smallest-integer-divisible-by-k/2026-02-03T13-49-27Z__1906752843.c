int smallestRepunitDivByK(int k) {
    if (k % 2 == 0 || k % 5 == 0) return -1;

    bool *seen = (bool*)calloc(k, sizeof(bool));
    if (!seen) return -1;

    int rem = 0;
    for (int len = 1; len <= k; len++) {
        rem = (rem * 10 + 1) % k;
        if (rem == 0) { free(seen); return len; }
        if (seen[rem]) { free(seen); return -1; }
        seen[rem] = true;
    }

    free(seen);
    return -1;
}
bool canMakeArithmeticProgression(int* arr, int arrSize) {
    int* n = &arrSize;

    int max = 0x80000000;
    int min = 0x7fffffff;
    for (int i = 0; i < *n; i++) {
        max = arr[i] > max ? arr[i] : max;
        min = arr[i] < min ? arr[i] : min;
    }

    int span = max - min;
    if (span % (*n - 1) != 0) {
        return false;
    }

    if (span == 0) {
        for (int i = 0; i < *n; i++) {
            if (arr[i] != min) {
                return false;
            }
        }
        return true;
    }

    int k = span / (*n - 1);
    bool* seen = (bool*)calloc(*n, sizeof(bool));
    if (!seen) return false;

    for (int i = 0; i < *n; i++) {
        int d = arr[i] - min;
        if (d % k != 0) {
            return false;
        }
        int curr = d / k;
        if (curr < 0 || curr >= n || seen[curr]) {
            return false;
        }
        seen[curr] = true;
    }
    return true;
}
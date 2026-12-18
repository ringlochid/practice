static bool isSelfDividing(int x) {
    if (x <= 0) return false;
    int orig = x;

    while (x > 0) {
        int d = x % 10;
        if (d == 0) return false;
        if (orig % d != 0) return false;
        x /= 10;
    }
    return true;
}

int* selfDividingNumbers(int left, int right, int* returnSize) {
    int cap = right - left + 1;
    int* res = (int*)malloc(cap * sizeof(int));
    int cnt = 0;

    for (int n = left; n <= right; n++) {
        if (isSelfDividing(n)) {
            res[cnt++] = n;
        }
    }

    *returnSize = cnt;

    if (cnt == 0) {
        free(res);
        return (int*)malloc(0);
    }
    res = (int*)realloc(res, cnt * sizeof(int));
    return res;
}
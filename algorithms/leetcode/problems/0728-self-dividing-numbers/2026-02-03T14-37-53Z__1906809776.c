int* selfDividingNumbers(int left, int right, int* returnSize) {
    int digits[] = {1,2,3,4,5,6,7,8,9};
    int range = right - left + 1;

    bool* not_sdn = (bool*)calloc(range, sizeof(bool));
    if (!not_sdn) { *returnSize = 0; return NULL; }

    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < range; j++) {
            int x = j + left;
            int curr = x;

            bool has_digit = false;

            while (curr != 0) {
                int rem = curr % 10;
                if (rem == 0) { not_sdn[j] = true; break; }
                if (rem == digits[i]) has_digit = true;
                curr /= 10;
            }

            if (!not_sdn[j] && has_digit && (x % digits[i] != 0)) {
                not_sdn[j] = true;
            }
        }
    }

    int res_len = 0;
    for (int i = 0; i < range; i++) {
        if (!not_sdn[i]) res_len++;
    }

    *returnSize = res_len;
    if (res_len == 0) {
        free(not_sdn);
        return (int*)malloc(0);
    }

    int* res = (int*)malloc(res_len * sizeof(int));
    int idx = 0;
    for (int i = 0; i < range; i++) {
        if (!not_sdn[i]) res[idx++] = i + left;
    }

    free(not_sdn);
    return res;
}
int smallestRepunitDivByK(int k) {
    int rem = k;
    int curr = 0;
    int len = 0;
    bool* seen = (bool*)malloc((k + 1) * sizeof(bool));
    for (int i = 0; i <= k; i ++){
        seen[i] = false;
    }
    while (!seen[rem]){
        seen[rem] = true;
        curr = curr * 10 + 1;
        len ++;
        if (curr % k == 0){
            return len;
        }
        rem = curr % k;
        curr = rem;
    }
    return -1;
}
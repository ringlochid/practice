/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* constructTransformedArray(int* nums, int numsSize, int* returnSize) {
    if (numsSize == 1){
        *returnSize = numsSize;
        return nums;
    }
    int* res = malloc(numsSize * sizeof(int));
    for (int i = 0; i < numsSize; i ++){
        int curr = nums[i];
        int nxt_idx = i + curr;
        if(nxt_idx < 0){
            nxt_idx = nxt_idx % numsSize + numsSize;
            res[i] = nums[nxt_idx % numsSize];
            continue;
        }
        nxt_idx %= numsSize;
        res[i] = nums[nxt_idx];
    }
    *returnSize = numsSize;
    return res;
}
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
 void dfs(struct TreeNode* node, int* idx, int* res){
    if (node == NULL){
        return;
    }
    dfs(node->left, idx, res);
    res[*idx] = node->val;
    (*idx)++;
    dfs(node->right, idx, res);
    return;
}

int* inorderTraversal(struct TreeNode* root, int* returnSize) {
    int* res = (int*)malloc(100 * sizeof(int));
    int idx = 0;
    dfs(root, &idx, res);
    *returnSize = idx;
    return res;
}
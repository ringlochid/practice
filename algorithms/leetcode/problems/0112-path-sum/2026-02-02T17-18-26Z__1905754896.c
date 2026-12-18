/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
bool hasPathSum(struct TreeNode* root, int targetSum) {
    if (root == NULL) return false;
    
    struct TreeNode* stack[5000]; // Increased size for safety
    int idx = -1;
    
    int curr_sum = 0;
    struct TreeNode* curr = root;
    struct TreeNode* last_visited = NULL;
    
    while (curr != NULL || idx != -1) {
        while (curr != NULL) {
            stack[++idx] = curr;
            curr_sum += curr->val;
            curr = curr->left;
        }

        struct TreeNode* top = stack[idx];
        
        if (top->right != NULL && top->right != last_visited) {
            curr = top->right;
        } else {
            
            if (top->left == NULL && top->right == NULL) {
                if (curr_sum == targetSum) return true;
            }
            
            idx--; 
            curr_sum -= top->val;
            last_visited = top;
            curr = NULL;
        }
    }
    
    return false;
}
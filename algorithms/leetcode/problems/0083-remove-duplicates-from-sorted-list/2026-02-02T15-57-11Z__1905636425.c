/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* deleteDuplicates(struct ListNode* head) {
    struct ListNode* curr = head;
    while (curr != NULL && curr->next != NULL){
        struct ListNode* nxt = curr->next;
        while (nxt && curr->val == nxt->val){
            nxt = nxt->next;
        }
        curr->next = nxt;
        curr = curr->next;
    }
    return head;
}
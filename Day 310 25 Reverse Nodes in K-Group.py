'''You are given the head of a singly linked list head and a positive integer k.

You must reverse the first k nodes in the linked list, and then reverse the next k nodes, and so on. If there are fewer than k nodes left, leave the nodes as they are.

Return the modified list after reversing the nodes in each group of k.

You are only allowed to modify the nodes' next pointers, not the values of the nodes.

Example 1:



Input: head = [1,2,3,4,5,6], k = 3

Output: [3,2,1,6,5,4]
Example 2:



Input: head = [1,2,3,4,5], k = 3

Output: [3,2,1,4,5]
Constraints:

The length of the linked list is n.
1 <= k <= n <= 5000
0 <= Node.val <= 100'''

#recur
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        curr = head
        group = 0
        while curr and group < k:
            curr = curr.next
            group += 1
        if group == k:
            curr = self.reverseKGroup(curr, k)
            while group > 0:
                tmp = head.next
                head.next = curr
                curr = head
                head = tmp
                group -= 1
            head = curr
        return head
#time complexity: O(n)
#space complexity: O(n/k)
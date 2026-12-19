# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        ans = []
        while head:
            ans.append(head.val)
            head = head.next
        
        new = None

        for x in ans[::1]:
            new = ListNode(x,new)
        return new   
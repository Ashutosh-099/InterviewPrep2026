# Link: https://leetcode.com/problems/reverse-linked-list/
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None

        curr = head
        prev = None
        forw = curr.next

        while curr != None:
            curr.next = prev
            prev = curr
            curr = forw
            if forw:
                forw = forw.next

        return prev
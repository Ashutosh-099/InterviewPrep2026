# Link: https://leetcode.com/problems/add-two-numbers/
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        curr1 = l1
        curr2 = l2
        carry = 0
        result = curr = None

        while curr1 != None and curr2 != None:
            value = curr1.val + curr2.val + carry
            carry = 0
            if value > 9:
                last = value % 10
                value //= 10
                carry = value
                node = ListNode(last)
            else:
                node = ListNode(value)

            if result:
                curr.next = node
                curr = node
            else:
                result = node
                curr = node

            curr1 = curr1.next
            curr2 = curr2.next
        
        while curr1 != None:
            value = curr1.val + carry
            carry = 0
            if value > 9:
                last = value % 10
                value //= 10
                carry = value
                node = ListNode(last)
            else:
                node = ListNode(value)

            if result:
                curr.next = node
                curr = node
            else:
                result = node
                curr = node

            curr1 = curr1.next

        while curr2 != None:
            value = curr2.val + carry
            carry = 0
            if value > 9:
                last = value % 10
                value //= 10
                carry = value
                node = ListNode(last)
            else:
                node = ListNode(value)

            if result:
                curr.next = node
                curr = node
            else:
                result = node
                curr = node

            curr2 = curr2.next

        if carry > 0:
            node = ListNode(carry)
            curr.next = node
            curr = node
        
        return result
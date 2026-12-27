# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        temp1 = l1
        temp2 = l2
        carry = 0
        dummy = ListNode(0)
        curr = dummy
        while (temp1 != None or temp2 != None):
            sum = carry
            if temp1:
                sum+=temp1.val
            if temp2:
                sum+=temp2.val
            newnode = ListNode(sum % 10)
            carry = sum // 10
            curr.next = newnode
            curr = curr.next
            if temp1:
                temp1 = temp1.next
            if temp2:
                temp2 = temp2.next
        if carry:
            new = ListNode(carry)
            curr.next = new
            
        return dummy.next
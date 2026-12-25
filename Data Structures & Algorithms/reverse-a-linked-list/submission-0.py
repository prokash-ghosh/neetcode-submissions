# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        else:
            curr = head
            prev = None
            while curr is not None:
                nxt = curr.next     # 1. Save next node before overwriting link
                curr.next = prev    # 2. Reverse current node's pointer
                prev = curr         # 3. Advance prev to current node
                curr = nxt          # 4. Advance curr to saved next node

            return prev
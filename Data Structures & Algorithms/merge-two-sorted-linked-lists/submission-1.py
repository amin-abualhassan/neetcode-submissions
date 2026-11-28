# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        h1, h2 = list1, list2
        merged = ListNode()
        head = merged
        while h1 or h2:
            if (h1 and not h2) or (h1 and h1.val <= h2.val):
                merged.next = ListNode(h1.val)
                h1 = h1.next
            elif (h2 and not h1) or (h2 and h2.val <= h1.val):
                merged.next = ListNode(h2.val)
                h2 = h2.next

            merged = merged.next
        head = head.next
        return head



        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dif = 0
        fr = delete = head

        while fr and fr.next:
            if dif == n:
                fr = fr.next
                delete = delete.next
            else:
                fr = fr.next
                dif += 1
        else:
            if dif != n:
                head = delete.next
            else:
                delete.next = delete.next.next

        
        return head
        
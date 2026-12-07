# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        st = []
        cur = head
        length = 0
        while cur:
            length += 1
            st.append(cur)
            cur = cur.next

        cur = head
        for i in range(length):
            if i == length-1:
                cur.next = None
            elif i%2 == 0:
                cur.next = st[-1]
                st.pop(0)
            else:
                cur.next = st[0]
                st.pop()
            cur = cur.next


        
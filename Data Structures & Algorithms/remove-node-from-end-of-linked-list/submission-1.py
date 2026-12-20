# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        fake = ListNode()
        fake.next = head

        ptr1 = fake
        ptr2 = fake.next    # n >= 1
        if not ptr2:
            return None

        i = 1
        while (i < n) and ptr2.next:
            ptr2 = ptr2.next
            i += 1

        while ptr2.next:
            ptr1 = ptr1.next
            ptr2 = ptr2.next

        tmp = ptr1.next.next
        ptr1.next = tmp

        return fake.next
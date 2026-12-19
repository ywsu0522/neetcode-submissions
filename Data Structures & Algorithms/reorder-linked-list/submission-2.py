# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = slow
        while fast.next is not None:
            fast = fast.next
            slow = slow.next
            if fast.next is not None:
                fast = fast.next
            else:
                # fast point to the end
                break

        mid = slow.next
        slow.next = None
        if mid is None:
            return

        end = fast

        # Reverse
        prev = mid
        curr = mid.next
        prev.next = None
        while curr is not None:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # Alternative
        p1 = head
        p2 = end
        while (p1 is not None) and (p2 is not None):
            tmp1 = p1.next
            p1.next = p2
            p1 = tmp1

            tmp2 = p2.next
            p2.next = p1
            p2 = tmp2




        




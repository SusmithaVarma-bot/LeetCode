# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:

        # Base condition: empty list or single node
        if not head or not head.next:
            return head

        # Step 1: Find the middle of the linked list
        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Step 2: Divide the linked list into two halves
        prev.next = None

        # Step 3: Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # Step 4: Merge both sorted halves
        return self.merge(left, right)

    def merge(self, left, right):

        # Create a dummy node
        dummy = ListNode(0)
        current = dummy

        # Compare nodes from both lists
        while left and right:

            if left.val <= right.val:
                current.next = left
                left = left.next
            else:
                current.next = right
                right = right.next

            current = current.next

        # Attach the remaining nodes
        if left:
            current.next = left

        if right:
            current.next = right

        return dummy.next

        
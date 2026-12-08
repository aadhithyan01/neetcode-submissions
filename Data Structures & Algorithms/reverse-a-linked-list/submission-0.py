# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None
        while current:
            print(current.val,end='->')
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode
        print("None")
        return prev

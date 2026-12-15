# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return head
        current = head
        while current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next

        return head


s = Solution()

head1 = ListNode(2)
head2 = ListNode(3)
head3 = ListNode(4)
head4 = ListNode(5)
head5 = ListNode(6)
head6 = ListNode(6)
head7 = ListNode(7)

head1.next = head2
head2.next = head3
head3.next = head4
head4.next = head5
head5.next = head6
head6.next = head7
head7.next = None
c=s.deleteDuplicates(head1)

if not c.next:
    print(c)
current = c
while current != None:
    print(current.val)
    current=current.next

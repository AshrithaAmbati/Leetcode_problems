# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        f=head
        s=head
        while f!=None  and f.next!=None :
            s=s.next
            f=f.next.next
        c=s
        b=None
        while c!=None:
            a=c.next
            c.next=b
            b=c
            c=a
        # res=True
        while b!=None :
            if b.val!=head.val:
                return False
            if b!=None:
                b=b.next
            if head!=None:
                head=head.next
        return True

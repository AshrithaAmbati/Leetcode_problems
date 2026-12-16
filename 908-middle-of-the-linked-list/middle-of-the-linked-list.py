# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp=head
        l=[]
        while temp!=None:
            l.append(temp)
            temp=temp.next
        return l[len(l)//2]
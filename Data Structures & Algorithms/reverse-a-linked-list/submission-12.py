# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # je brouillonne
        # aux t1::t2::q [] = aux t2::q [t1] = aux q [t2, t1] ... = aux [tn] [tn-1, ..., t2, t1]
        # = aux [] [tn, tn-1, ..., t1] = [tn, tn-1, ..., t1]
        # en fait j'ai l'impression faut tout mettre dans une pile puis dépiler 
        if head is None:
            return None
        
        curr = head
        stack = []
        while curr is not None:
            stack.append(curr.val)
            curr = curr.next
        first_val = stack.pop()
        res = ListNode(first_val)
        curr_res = res
        while stack:
            val = stack.pop()
            dummy = ListNode(val)
            curr_res.next = dummy
            curr_res = curr_res.next
        return res


        # head=[0,1,2,3]
        # head = ListNode(0, 
                            #ListNode(1,
                                        #ListNode(2, 
                                                    #ListNode(3, 
                                                                #ListNode(4, None)))))
                
        

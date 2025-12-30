class Node:
    def __init__(self,val):
        self.val=val 
        self.next=None
def iterate(head):
    temp=head
    while temp!=None:
        print(temp.val,end=" ")
        temp=temp.next
def reverseList(head):
    st=[]
    temp=head
    while temp!=None:
        st.append(temp.val)
        temp=temp.next
    temp=head
    while temp!=None:
        temp.val=st.pop()
        temp=temp.next
    return head        
        
        
head=Node(1)
head.next=Node(3)
head.next.next=Node(5)
head.next.next.next=Node(7)
head.next.next.next.next=Node(9)
iterate(reverseList(head))

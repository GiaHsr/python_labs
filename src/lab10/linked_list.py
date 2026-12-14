class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values) -> Node | None:
    if len(values) == 0:
        return None

    first = Node(values[0])
    n = first
    for i in range(1, len(values)):
        n.next = Node(values[i])
        n = n.next

    return first

def ll_to_list(head: Node) -> list:
    ans = []
    ans.append(head.value)
    n = head
    while n.next != None:
        a = n.next
        ans.append(a.value)
        n = a
    return ans

def ll_length(head) -> int:
    ans = 0
    n = head
    while n.next != None:
        ans += 1
        n = n.next
    return ans

def ll_prepend(head, value) -> Node:
    value = Node(value, head)

    return value

def ll_append(head, value) -> Node:

    if head is None:
        return Node(value)
    
    n = head
    
    while n.next != None:
        n = n.next
    n.next = Node(value)

    return head

def ll_insert(head, idx: int, value) -> Node:
    if idx < 0:
        raise IndexError("индекс выходит за пределы списка")

    if idx == 0:
        return ll_prepend(head, value)

    a = head
    for i in range(idx - 1):
        if a == None:
            raise IndexError("индекс выходит за пределы списка")
        a = a.next

    a.next = Node(value, a.next)

    return head

def ll_remove(head, value) -> Node | None:
    if head == None:
        raise ValueError(f"в списке нет {value}")

    a = head
    if head.value == value:
        return head.next
    
    flag = False
    while a.next != None:
        n = a.next
        if n.value == value:
            a.next = n.next
            a = a.next
            flag = True
            continue
        a = n

    if not flag:
        raise ValueError(f"{value} нет в списке")

    return head

def ll_reverse(head) -> Node | None:
    pred = None
    now = head

    while now != None:
        nxt = now.next
        now.next = pred
        pred = now
        now = nxt

    return pred

def ll_repr(head) -> str:
    ans = ""

    if head is None:
        return "None"
    
    a = head
    while a != None:
        ans += f"{a.value} -> "
        a = a.next

    ans += "None"
    return ans

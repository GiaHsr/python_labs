from collections import deque

# stak
def stack_push(st: list, item) -> None:
    '''
    добавить элемент в конец стека
    Args:
        st: list - стек
        item: добавляемый элемент
    Returns:
        None
    '''
    st.append(item)

def stack_is_empty(st: list) -> bool:
    '''
    проверка, пустой ли стек
    Args:
        st: list - стек
    Returns:
        True: пустой
        False: не пустой
    '''
    if len(st) == 0:
        return True
    return False

def stack_pop(st: list) -> Any:
    '''
    удалить и вернуть верхний элемет стека
    Args:
        st: list - стек
    Raises:
        IndexError: стек пуст
    Returns:
        ans: верхний элемент
    '''
    if stack_is_empty(st):
        raise IndexError("стек пуст")
    ans = st[-1]
    st.pop()
    return ans

def stack_peek(st: list) -> Any | None:
    '''
    вернуть верхний элемет без удаления
    '''
    if stack_is_empty(st):
        return None
    return st[-1]

def is_balanced(s: str) -> bool:
    st = []
    for i in s:
        if i == ')':
            if stack_peek(st) != '(':
                return False
            stack_pop(st)
        elif i == ']':
            if stack_peek(st) != '[':
                return False
            stack_pop(st)
        elif i == '}':
            if stack_peek(st) != '{':
                return False
            stack_pop(st)
        else:
               stack_push(st, i)
    return True

# queue
def queue_enqueue(q: deque, item) -> None:
    q.append(item)

def queue_dequeue(q: deque) -> Any:
    if queue_is_empty(q):
         raise IndexError("очередь пуста")
    return q.popleft()

def queue_is_empty(q: deque) -> bool:
     return len(q) == 0

def queue_peek(q: deque) -> Any | None:
    if queue_is_empty(q):
         return None
    return q[0]


print(is_balanced("{(])}"))
print(is_balanced("{{[]}[]}"))
print(is_balanced(""))
print(is_balanced("[]"))
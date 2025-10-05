from __future__ import annotations
from typing import Optional, Iterable, List

# Вузол однозв'язного списку
class Node:
    def __init__(self, value: int, next: Optional["Node"] = None):
        self.value: int = value
        self.next: Optional["Node"] = next


# 1) Реверсування списку (зміною посилань)
def reverse(head: Optional[Node]) -> Optional[Node]:
    prev: Optional[Node] = None
    curr: Optional[Node] = head
    while curr is not None:
        nxt: Optional[Node] = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


# 2 a) Об'єднання двох відсортованих списків
def merge_sorted_lists(l1: Optional[Node], l2: Optional[Node]) -> Optional[Node]:
    dummy = Node(0)
    tail: Node = dummy

    a: Optional[Node] = l1
    b: Optional[Node] = l2

    while a is not None and b is not None:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next  # type: ignore[assignment]  # tail.next точно Node

    tail.next = a if a is not None else b
    return dummy.next


# 2 b) Сортування злиттям
def sort_list(head: Optional[Node]) -> Optional[Node]:
    if head is None or head.next is None:
        return head

    # На цьому етапі head гарантовано не None і має >=2 елементів
    slow: Node = head
    fast: Optional[Node] = head.next

    while fast is not None and fast.next is not None:
        # slow.next може бути None з точки зору типів — страхуємося
        slow = slow.next if slow.next is not None else slow
        fast = fast.next.next

    mid: Optional[Node] = slow.next
    slow.next = None
    if mid is None:
        # Теоретично не станеться для довжини >=2, написано щоб не було помилок типизації
        return head

    left = sort_list(head)
    right = sort_list(mid)
    return merge_sorted_lists(left, right)



# Приклади використання
def build_list(values: Iterable[int]) -> Optional[Node]:
    head: Optional[Node] = None
    tail: Optional[Node] = None
    for v in values:
        node = Node(v)
        if head is None:
            head = tail = node
        else:
            assert tail is not None
            tail.next = node
            tail = node
    return head

def to_list(head: Optional[Node]) -> List[int]:
    out: List[int] = []
    cur = head
    while cur is not None:
        out.append(cur.value)
        cur = cur.next
    return out


# 1) Реверсування
lst = build_list([1, 2, 3, 4])
rev = reverse(lst)
print("reverse:", to_list(rev)) # [4, 3, 2, 1]

# 2 a) Об'єднання відсортованих списків
a = build_list([1, 3, 5])
b = build_list([2, 4, 6, 7])
merged = merge_sorted_lists(a, b)
print("merge_sorted_lists:", to_list(merged)) # [1, 2, 3, 4, 5, 6, 7]

# 2 b) Сортування злиттям
unsorted_lst = build_list([4, 1, 3, 2, 2, 0])
sorted_lst = sort_list(unsorted_lst)
print("sort_list:", to_list(sorted_lst)) # [0, 1, 2, 2, 3, 4]

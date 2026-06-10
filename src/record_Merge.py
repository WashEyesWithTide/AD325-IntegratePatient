from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class PatientRecord:
    ssn: str          # e.g. "123-45-6789"
    age: int
    full_name: str
    next: Optional[PatientRecord] = None

    def __repr__(self) -> str:
        return f"({self.ssn}, {self.full_name})"


def merge_sorted_lists(
    l1: Optional[PatientRecord],
    l2: Optional[PatientRecord],
) -> Optional[PatientRecord]:
    """
    Merge two SSN-sorted linked lists of patient records into
    one sorted list.  Runs in O(m+n) time, O(1) extra space.
    """
    sentinel = PatientRecord(ssn="", age=0, full_name="")
    current = sentinel

    while l1 is not None and l2 is not None:
        if l1.ssn <= l2.ssn:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    # Attach the remaining non-empty tail directly
    current.next = l1 if l1 is not None else l2

    return sentinel.next


# ── helpers ──────────────────────────────────────────────
def build_list(records: list[tuple]) -> Optional[PatientRecord]:
    """Build a linked list from (ssn, age, name) tuples."""
    if not records:
        return None
    head = PatientRecord(*records[0])
    node = head
    for r in records[1:]:
        node.next = PatientRecord(*r)
        node = node.next
    return head


def to_list(head: Optional[PatientRecord]) -> list[str]:
    """Convert linked list to a list of SSN strings."""
    result, node = [], head
    while node:
        result.append(node.ssn)
        node = node.next
    return result
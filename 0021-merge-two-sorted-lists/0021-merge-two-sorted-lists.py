class Solution:
    def mergeTwoLists(self, list1, list2):
        s = []

        while list1:
            s.append(list1.val)
            list1 = list1.next

        while list2:
            s.append(list2.val)
            list2 = list2.next

        s.sort()

        dummy = cur = ListNode(0)

        for x in s:
            cur.next = ListNode(x)
            cur = cur.next

        return dummy.next
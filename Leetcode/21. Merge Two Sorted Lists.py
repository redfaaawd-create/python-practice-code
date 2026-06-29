import heapq
list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
add = list(heapq.merge(list1,list2))
print(add)
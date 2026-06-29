lst = list(map(int, input().split()))
if len(lst) != len(set(lst)):
    lst = list(set(lst))
    print(lst)

def removeDuplicates(nums):
    if not nums:
        return 0

    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]

    return i + 1



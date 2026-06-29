n = int(input())
nums = list(map(int, input().split()))

lowest = min(nums)
position = nums.index(lowest)

print("Menor valor:", lowest)
print("Posicao:", position)
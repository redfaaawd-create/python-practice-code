def longest_common_prefix(strs):
    if not strs:
        return ""

    strs.sort()
    first = strs[0]
    last = strs[-1]
    i = 0
    while i < len(first) and first[i] == last[i]:
        i += 1

    return first[:i]



strs = input().split()
result = longest_common_prefix(strs)

print(result)
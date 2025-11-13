def rotate(l, k):
    k = k % len(l)
    return l[-k:] + l[:-k]

nums = [1, 2, 3, 4, 5]
print(rotate(nums, 2))

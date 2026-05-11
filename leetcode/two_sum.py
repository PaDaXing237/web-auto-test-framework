def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

def two_sum_recursive(nums, target):
    seen={}
    for i,num in enumerate(nums):
        complement=target -num
        if complement in seen:
            return [seen[complement], i]
        else:
            seen[num] = i


if __name__ == "__main__":
    nums = [11, 7, 2, 15]
    target = 9
    result = two_sum_recursive(nums, target)
    print(f"结果: {result}")
    assert result == [0, 1], f"预期 [0, 1]，实际 {result}"
    print("通过!")

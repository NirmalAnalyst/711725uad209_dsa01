def max_sum_subarray(nums, k):

    # 1. Sum the first k items
    window = sum(nums[:k])

    # 2. Store the first window as maximum
    best = window

    # 3. Slide the window
    for i in range(k, len(nums)):

        # Add new item and remove old item
        window = window + nums[i] - nums[i-k]

        # Update maximum sum
        best = max(best, window)

    return best


print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
print(max_sum_subarray([2, 3, 4, 1, 5], 2))
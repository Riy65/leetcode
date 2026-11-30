class Solution(object):
    def topKFrequent(self, nums, k):
        freq = {}

        # Count frequency
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Create buckets
        buckets = [[] for _ in range(len(nums) + 1)]

        # Put elements into buckets based on frequency
        for num, count in freq.items():
            buckets[count].append(num)

        # Collect top k frequent elements
        res = []

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)

                if len(res) == k:
                    return res




      
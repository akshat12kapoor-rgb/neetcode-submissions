class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Create frequency map of nums: O(n) time, O(m) space
        freq_map = {}
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1

        # 2. Initialize array of length len(nums) + 1 with empty lists: O(n) space
        # Index = frequency, Value = list of numbers with that frequency
        buckets = [[] for _ in range(len(nums) + 1)]

        # 3. Populate the frequency buckets by traversing freq_map: O(m) time
        for num, freq in freq_map.items():
            buckets[freq].append(num)

        # 4. Traverse backwards until result has k values
        res = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res
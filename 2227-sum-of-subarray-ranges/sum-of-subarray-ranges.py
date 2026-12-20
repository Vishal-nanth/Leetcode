class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        if m == 1:
            return 0

        # Group indices by value without defaultdict
        pos = {}
        for i, x in enumerate(nums):
            if x not in pos:
                pos[x] = []
            pos[x].append(i)

        def merge_counts(ordered_vals: list[int]) -> list[int]:
            # Padded by 1 sentinel on each side to avoid boundary checks
            run = [0] * (n + 2)
            cur = 0
            counts = [0] * (m - 1)

            for k in range(m - 1):
                for i in pos[ordered_vals[k]]:
                    p = i + 1
                    left = run[p - 1]
                    right = run[p + 1]
                    merged = left + 1 + right

                    cur -= left * (left + 1) // 2
                    cur -= right * (right + 1) // 2
                    cur += merged * (merged + 1) // 2

                    # Only the outer endpoints need the updated length
                    run[p - left] = merged
                    run[p + right] = merged

                counts[k] = cur

            return counts

        zero_sub = merge_counts(vals)
        one_sub = merge_counts(vals[::-1])[::-1]

        total_subarrays = n * (n + 1) // 2
        area = 0
        for k in range(m - 1):
            g_k = total_subarrays - zero_sub[k] - one_sub[k]
            area += g_k * (vals[k + 1] - vals[k])

        return area        

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = set()

        for i in range(n):
            if hamsters[i] == 'H':

                # Already fed by the previous bucket
                if i - 1 in buckets:
                    continue

                # Prefer placing a bucket on the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets.add(i + 1)

                # Otherwise, place it on the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets.add(i - 1)

                else:
                    return -1

        return len(buckets)

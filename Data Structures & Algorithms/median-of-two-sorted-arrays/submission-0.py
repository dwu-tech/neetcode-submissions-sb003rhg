class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        total = len(nums1) + len(nums2)
        half = total // 2

        A = nums1
        B = nums2
        l = 0
        

        if len(nums2) < len(nums1):
            A = nums2
            B = nums1
        r = len(A) - 1
        
        while True:
            aIndex = (r+l) // 2
            bIndex = half - aIndex - 2

            aLeft = A[aIndex] if aIndex >= 0 else float("-inf")
            aRight = A[aIndex+1] if aIndex+1 < len(A) else float("inf")

            bLeft = B[bIndex] if bIndex >= 0 else float("-inf")
            bRight = B[bIndex+1] if bIndex+1 < len(B) else float("inf")

            if aLeft <= bRight and bLeft <= aRight:
                if total % 2:
                    return min(aRight, bRight)
                # even
                return (max(bLeft, aLeft) + min(aRight, bRight)) / 2
            elif aLeft > bRight:
                r = aIndex - 1
            else:
                l = aIndex + 1



        
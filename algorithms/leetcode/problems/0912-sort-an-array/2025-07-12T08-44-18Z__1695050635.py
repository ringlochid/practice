class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def quicksort(arr, low, high):
            if low >= high:
                return
            
            pivot_idx = random.randint(low, high)
            pivot = arr[pivot_idx]
            
            lt, i, gt = low, low, high
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            
            quicksort(arr, low, lt - 1)
            quicksort(arr, gt + 1, high)
        
        quicksort(nums, 0, len(nums) - 1)
        return nums
        
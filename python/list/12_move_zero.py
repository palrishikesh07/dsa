class Solution:
    def moveZeros(self,arr:list[int])->list[int]:
        n = len(arr)
        result = []
        for i in range(n):
            if arr[i]!=0:
                result.append(arr[i])
                
        resultN = len(result)
        
        for i in range(n - resultN,n-1):
            result.append(0)
            
        return result
        
    def moveZeroOptimize(self, arr:list[int])->list[int]:
        n = len(arr)
        i=0
        for j in range(n):
            if arr[j] != 0:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
                i+=1
        
        return arr
                
        
sol  = Solution()

print(sol.moveZeroOptimize([0, 1, 0, 3, 12]))
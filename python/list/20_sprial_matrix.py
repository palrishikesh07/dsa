class Solution:
    def spiralOrder(self, matrix:list[list[int]])->list[int]:
        n = len(matrix)
        m = len(matrix[0])

        total = n * m
        ans=[]
        count= 0

        colstart=0
        rowstart=0
        colend = m-1
        rowend = n-1

        while count < total:
            #row start, colstart ->colend
            for i in range(colstart,colend+1):
                ans.append(matrix[rowstart][i])
                count+=1
            rowstart+=1

            if count== total:
                break

            #colend rowstat->rowend
            for i in range(rowstart,rowend+1):
                ans.append(matrix[i][colend])
                count+=1
            colend-=1

            if count == total:
                break

            
            #rowend, colsend->colstart
            for i in range(colend,colstart-1,-1):
                ans.append(matrix[rowend][i])
                count+=1        
            rowend-=1

            if count == total:
                break

            #colstart rowned->rowstart
            for i in range(rowend,rowstart-1,-1):
                ans.append(matrix[i][colstart])
                count+=1
            colstart+=1

        return ans

sol = Solution()
print(sol.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))

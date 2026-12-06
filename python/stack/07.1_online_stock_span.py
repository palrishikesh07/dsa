    #https://www.geeksforgeeks.org/dsa/the-stock-span-problem/
def calculateSpanBruteForce(arr: list[int]) -> list[int]:
    n = len(arr)
    spanArray = [1]*n

    for i in range(0,n):
        count = 0
        ithValue = arr[i]

        for j in range(i,-1,-1):
            if arr[j] <= ithValue :
                count +=1
            else:
                break

        spanArray[i]=count
    return spanArray



def calculateSpan(arr: list[int]) -> list[int]:
    n = len(arr)
    span = [0] * n
    stack = []

    for i in range(n):
        # Remove smaller or equal prices
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        
        # Calculate span
        if not stack:
            span[i] = i+1
        else:
            span[i] = i - stack[-1]
        
        # Store current index
        stack.append(i)

    return span





arr = [10, 4, 5, 90, 120, 80]
result = calculateSpan(arr)
print(result)
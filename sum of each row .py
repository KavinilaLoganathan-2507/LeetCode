
arr = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# for i in range(len(arr)):
#    total =  sum(arr[i])
# print(total)
for j in range(len(arr[0])):
   
   total = 0 

   for i in range(len(arr)):
      total += arr[i][j]

   print(j + 1,total)

# list_1 = [3,6,5,4,5,6,3,5]
# first_sum =sum(list_1)
# second_sum =sum(set(list_1))*2
# res = second_sum-first_sum
# print(res)



# n = int(input("enter value"))
# fact = 1
# for i in range(n,0,-1):
#      fact =fact * i
# print(fact)


# x=abs(-5.2) 
# print(x)

# n = int(input("enter value"))
# a = 0
# for i in range(1,11):
#     a+=n*i
# print(a)





# list_1 = [1,7,9,7,4,6,2]
# target = 9
# for i in range(len(list_1)):
#     if target == list_1[i]:
#         print(i)
#         break




# list_1 = [1,2,3,4,5,6,7,8,9,10]
# target = 11
# start = 10 
# end = 0 
# index = -1
# while(start<=end):
#     middle = (start+end)//2  ==9
#     if list_1[middle]==target:
#         index =(middle)
#     elif list_1[middle]>target:
#          end = middle-1
#     elif list_1[middle]<target:
#         start-middle+1
# print(index)     





# n = int(input())
# for i in range(1,n+1):
#     print("*"*i)

# n = int(input())
# for i in range(n,0,-1):
#     print("*"*i)


# n = int(input())
# for i in range(0,n,1):
#     print("*"*i)



# n= int(input())
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*(2*i-1))
          



# n=int(input())
# for i in range(1,n+1):
#     print(" "*(n-i)+"+ "*i)
#     print(" "*(n-i)+"* "*i)



n=int(input())
for i in range(1,n+1):
     if i==1 or i==n:
          print("* "*i)
     else:     
         print("*"+" "*(2*i-3)+"*")
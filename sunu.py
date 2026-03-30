'''num = int(input())

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not prime")
            break
    else:
        print("Prime")
else:
    print("Not prime")'''

#2.find factorial of a given number what is factorial?
#-->A factorail is the product of all  positive integers up to a given non-negative integer
#->n! = nx(n-1)X(n-2)x...x1->formula  Day 7
#ex->5!=5x(5-1)X(5-2)x...(5-5)
#->5x4x3x2x1
#->120
#method 2
#->1.

'''num= int(input())
result=1
for i in range(1,num+1):
    result=result*i
print(result)'''



#2.method
'''def factorial(n):
    if n == 0 or n ==1:
        return 1
    else:
        return n * factorial(n-1)
num=int(input())
print(factorial(num))'''



#Day 8 prime number or not
#1.check if a number is prime number or not even number,odd,
#ex-->divided by 2
'''num=int(input())
if num > 1:
    for i in range(2,num):
        if num % 1== 0:
            print("Not prime")
            break
    else:
        print("Prime")
else:
    print("Not prime")'''

#day 11
#given a string and 10 repeat identify
#ex-->
'''text=input()
seen= " "
duplicates = " "
for char in text:
    if char in seen:
        if char not in duplicate:
            duplicates+=char
    else:
        seen+=char
print(duplicates) '''
#day 12
#given words are anagram or not
#ex-->listen
#--->silent
#code:
'''word1=input()
word2=input()
if sorted(word1)== sorted(word2):
    print("Anagram")
else:
    print("Not Anagram")'''
#day 13
#ex-->I lOVE PROGRAMMING
#words:
#I ->1
#LOVE-2
#PYTHON-3
#PROGRAMMING-4

#code:
'''sentence=input()
words=sentence.split()
count=len(words)
print(count)'''

#day 14
#ex->given a number n,fibonacci series 10 first n number print
#code-->
'''def fibinocci_series(n):
    standard_number = [0,1]
    for i in range(2,n):
        new = standard_number[-]+
              standard_number[-2]
        standard_numbers.append(new)
    return standard_numbers
n=int(input())
print(fibinocci_series)'''


#day 15
#ex1-->given an array and smallest number largest number find out
#ex-->
#numbers=[12,45,7,23,56]
#smallest->7
#largest->56
#length->5
#code-->
'''numbers=[12,45,7,23,56]
smallest=min(numbers)
largest=max(numbers)
length=len(numbers)
print(smallest)
print(largest)
print(length)'''

#day 16
# give a number n;
# stars(*) pattern print
#code:
'''n = int(input())
for i in range(1, n+1):
    print("*" * i)'''
#day 17
#now we will see reverse pattern printig
#code:
'''n=int(input())
for i in range(1,n+1):
    print("*"  *(n-i+1))'''


#day 18
#1.given a number n print a hollow source pattern
#simple logic:
#step -1:if i = 0->first raw->print full star
#step -2:if i == n-1->last raw->print full star
#step -3:attribute->middle raws middle raws 10
#first star print| spaces| last| star print
#code:
'''n=int(input())
for i in range(n):
    spaces= " " *(n-2)
    if i == 0 or i == n-1:
        print("*" *n)
    else:
        print("*" + spaces + "*")'''
#day 19
#1.A cholcalate factory is packing cholcalates here into the parts The cholcates packet here represent an array of N number of integer value
#-->the task is to find the empty packets(o)& push it to the end of conveyor belt(array)
#input : N = 8,arr=[4,5,0,1,9,0,5,0] 3 empty packets in given array-->mean shhould be pushed towards end of array
#output:4,5,1,9,5 0 0 0
#simple logic:
#step 1: integer on array
#step 2: check for conditions, if elements is equal to 'o' the will add into separte list-->else into Non zero list
#step 3: we will add both the list

#code:
'''arr=[4,5,0,1,9,0,5,0]
N = 8
Zeroes_list=[]
non_zeroes_list=[]

for i in range(N):
    if arr[i]== 0:
        Zeroes_list.append(arr[i])
    else:
        non_zeroes_list.append(arr[i])

result = non_zeroes_list + Zeroes_list

for num in result:
    print(num,end=" ")'''
#day 20
#given a string s constring of * and #
#string is considered valied if the number of "*" and "#" are equal
#task:
#if * and # number equal then we need to print 0
#if * and # -->positive number
#if * and # -->negative number
#ex:
#input= ##***
#count :   difference
# #=3
# *=3  output : 0
#simple logic:
#step 1 :string 10 * count
#step 2 :string 10 # count
#step 3 :difference calculate
#result = stars-hashes
#code:
'''s = input()
stars = s.count("*")
hashes = s.count("#")
result = stars + hashes
print(result)'''

#day 21
#Give  a array containing number 1 to N one number missing
#-->missing find
#ex:
#input:arr[1,2,3,5]
#number should be  but 4 missing
# 1 2 3 5
#simple logic
#step 1: first 1 to N number sum calculate
#step 2: array 10 number sum calculate
#step 3: difference missing number
#code:
n = int(input())
arr = list(map(int, input().split()))
expected_sum = (n) * (n + 1) // 2
actual_sum = sum(arr)
missing_number = expected_sum - actual_sum
print(missing_number)




















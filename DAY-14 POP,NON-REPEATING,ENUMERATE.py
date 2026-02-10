# USING POP()
'''fruits={"apple":1,"banana":2,"orange":3,"mango":1}
del_val=fruits.pop("banana")
print("del_val:",del_val)
print("updated_fruits:",fruits)
print(fruits["mango"])# O(n)-time complexity, index value
print(fruits.get("apple"))# O(1)-time complexity'''

#write a code to print the first non-repeating elelment using frequency and traverse order
'''input: [1,2,3,2,1]
   output: 3'''
   
'''arr=list(map(int,input("Enter Elements:").split()))
freq={}
for i in arr:
    freq[i]=freq.get(i,0)+1
for i in arr:
    if freq[i]==1:
        print(i)
        break'''
        
#write a code to group the string by values such as anagrams, lengths, categories, in this case
#we will consider length of the string as the value to group by key length of the string.

#write a code to group strings w.r.t lengths in a hash map technique

'''words=input("Enter a list of words seperated by space:").split()
groups={}
for w in words:
    l=len(w)
    if l not in groups:
        groups[l]=[]
    groups[l].append(w)
print(groups)'''
        
#write a code to find the word with longest frequency of data 
'''input:"cat rat bat cat cat mat"
   ouput:cat'''

'''words=input("Enter a string:").split()
freq={}
for w in words:
    freq[w]=freq.get(w,0)+1
res=words[0]
for w in freq:
    if freq[w]>freq[res]:
        res=w
print(res)'''

# write a code to check if a "array is subset of another array or not"
'''a=list(map(int,input("Enter the size of first array:").split()))
b=list(map(int,input("Enter the size of second array:").split()))
x={}
for i in a:
    x[i]=1
is_subset=True
for j in b:
    if j not in x:
        is_subset=False
        break
print(is_subset)'''


# how enumerate function works in python
'''nums=[2,4,6,7,8]
for i,num in enumerate(nums):
    print(f"Index: {i}, Value: {num}")'''
    
    
# TWO-SUM USING HASHING
# write a code to perform two sum problem
'''input:2,7,11,15
   target:9 or 15
   outout:1,2 or '''
nums=list(map(int,input("Enter the size of first array:").split()))
target=int(input("Enter Target:"))
result=[]
seen={}
for i,num in enumerate(nums):
    compliment=target-num
    if compliment in seen:
        result=[seen[compliment],i]
        break
    seen[num]=i  
print("Input Array:",nums,"target=",target,"Output:",result)

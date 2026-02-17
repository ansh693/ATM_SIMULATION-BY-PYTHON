def demo():
    print("Hi")
    return

x = demo()
print(x)
# hi \n none is the output aur none kyun aya kyunki return funtion empty hain 

def test():
    for i in range(4):
        if i == 2:
            return i
        print(i)

print(test())
# 2 pe exir hua loop 

def f():
    pass

print(f())
# pass matlab woh chezz bus asehi padi hain 
# agar pass ko hata na hain toh 
def f():
    pass
f()

def largest(nums):
    big = nums[0]
    for n in nums:
        if n > big:
            big = n
    return big
print(largest([1, 2, 3, 4, 5]))

# yahan pe var retrun ke liye loop se bhar lana tha return 


def check(nums):
    for n in nums:
        if n < 0:
            return "Invalid"
        
    return "All Positive"

print(check([2, 4, -1, 6]))

# funtion without return statement


num = [1,2,3,4,4,5,6,6,7,8,9]
def sum(num):
    s = 0
    for i in num:
        s = i + s
    return s
print(sum(num)) 
        
text = input('enter some text:')
def feq(text):
    feq ={}
    for ch in text:
        feq[ch] = feq.get(ch , 0 )+1
    return feq 
print(feq(text))


num = int(input('enter the num:'))
def checck(num):
    if num < 0 :
        print('invalid')
    elif num % 2 ==0 :
        print('even')
    else:
        print('odd')
checck(num) 
# funtion without return statement yey mene bas tukke se kiya hain yey mhuje ckear kar de na 

#print(function()) aur function() me difference? 
# jab hume value chahiye tab hum print(fun()) karte hain aur jab funtion ko call karna hian tab bas fun call karte hain 

# q10 nhi aa rha hain 
     
def demo(a, b=5):
    return a + b

print(demo(3))
print(demo(3, 7))
# pehle 3+5 aur phir 3+7 hota  
def change(x):
    x.append(4)

nums = [1, 2, 3]
change(nums)
print(nums)
# yey iska the o/p [1,2,3,4] hian par mhuje last ke 3 aur 4 line samjh nhi aya 
def change(x):
    x = x + [4]

nums = [1, 2, 3]
change(nums)
print(nums)
# is x ko properly define syad isliye o/p nhi aya 
# iska o/p bas samjah dena
# q4
# def variabe(funtion parameter)
# jo galat bata dena 

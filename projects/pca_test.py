
'''
# matrixes in python 
import numpy as np 
a = np.array([[1,2] , [3,4]])
b = np.array([[5,6] , [7,8]])
add = a+b
print('add is \n' , add)
sub = a-b 
print('sub is\n ', sub)
dot = np.dot(a,b)
print('dot is\n ' , dot )
trans1 = a.T
print('trans1 is \n ' ,trans1)
trans2 = b.T
print('trans2 is\n', trans2)
'''

''''
# multiple graph 
import numpy as np 
import matplotlib.pyplot as plot 
x  = np.linspace( 0 , 10 , 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)
plot.figure(figsize=(10 , 5))

plot.subplot(1,3,1)
plot.plot(x , y1 , color='blue')
plot.title('sin')
plot.xlabel('x')
plot.ylabel('sin(x)')

plot.subplot(1,3,2)
plot.plot(x , y2 , color='red')
plot.title('cos')
plot.xlabel('x')
plot.ylabel('cos(x)')

plot.subplot(1,3,3)
plot.plot(x , y3 , color='green')
plot.title('tan')
plot.xlabel('x')
plot.ylabel('tan(x)')

plot.tight_layout()
plot.show()
'''
'''
import numpy as np 
import matplotlib.pyplot as plt 
x = np.array([0 , 1,2,3,4])
y1 = x
y2 = x*2 
y3 = x**3
y4 = 2*x+3
plt.plot(x,y1,'r--',
         x , y2, 'b-.',
         x , y3, 'g:o',
         x , y4, 'y-*')
plt.title('multib line')
plt.xlabel('x') 
plt.ylabel('y')
plt.legend(['y1 =x' , 'y2 = x*2' , 'y3 = x**3' , 'y4 = 2*x+3'])
plt.grid(True)
plt.show() '''

import pandas as pb 
data = {
    'name' : ['ansh' , 'raj' , 'arvind'],
    'maths' : [85 ,96 ,89],
    'sci' : [85,85,63]
        }
df = pb.DataFrame(data)
print('student data')
print(df)
df['avg'] = (df['maths'] + df['sci'])/2
print('avg')
print(df)

low_math = df['maths'].min()
print('the low is ')
print(low_math)
high_math = df['maths'].max()
print('the high is')
print(high_math)

low_sci = df['sci'].min()
print('the low is')
print(low_sci)
high_sci = df['sci'].max()
print('the high is')
print(high_sci)

avg_math = df['maths'].mean()
above_avg = df[df['maths']>avg_math]
print('the above avg is')
print(above_avg [['name','maths']])
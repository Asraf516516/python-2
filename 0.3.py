Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
x=["Dog","Cat","Rat"]
y=["Dog","Cat","Rat"]
z=["Dog","Cat","Rat"]
print(x==y) True
SyntaxError: invalid syntax
print(x==y) True
SyntaxError: invalid syntax

==================================================================== RESTART: C:/Users/asrar/OneDrive/Desktop/0.1.py ===================================================================
True
True
False
False

==================================================================== RESTART: C:/Users/asrar/OneDrive/Desktop/0.2.py ===================================================================
[10, 20, 30, 40]
[]
n=[10,20,[30,40]]
print(n)
[10, 20, [30, 40]]
print(n[0])
10
print(n[2])
[30, 40]
print(n[2][0])
30
print(n[2][1])
40
v=[2**x for x in range(1,7)]
print(v)
[2, 4, 8, 16, 32, 64]
s=[x*x for x in range(1,20)]
print(s)
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361]
s=[x*x for y in range(1,20)]
print(s)
SyntaxError: multiple statements found while compiling a single statement
KeyboardInterrupt
KeyboardInterrupt
s=[x*x for x in range(1,20)]
print(s)
SyntaxError: multiple statements found while compiling a single statement



==================================================================== RESTART: C:/Users/asrar/OneDrive/Desktop/04.py ====================================================================
()
<class 'tuple'>

[30, 40]
[30, 40]









































t=()
print(t)
()


t=()
print(t)
()
print(type(t))
<class 'tuple'>



//by using index
SyntaxError: invalid syntax
//by using slice operator
SyntaxError: invalid syntax

==================================================================== RESTART: C:/Users/asrar/OneDrive/Desktop/0.5.py ===================================================================
[10, 20, 30, 40]
(40, 30, 10, 20)

============================================================= RESTART: C:/Users/asrar/OneDrive/Desktop/0.6 tuple packing.py ============================================================
(10, 20, 30, 40)

  
a=30
b=10
c=40
t=a,b,c
print(t)
(30, 10, 40)



t=(10,20,30,40)
a,b,c,d=t
print("A="a,"B="b,"C="c,"D="d)
SyntaxError: invalid syntax. Perhaps you forgot a comma?






s={10,20,30,40
   ]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{' on line 1
s={10,20,30,40}
print(s)
{40, 10, 20, 30}
print(type(s))
<class 'set'>








I=[10,20,30,40,10,20,10]
s=set(I)
print(s)
{40, 10, 20, 30}





s={}
print(s)
{}
print(type(s))
<class 'dict'>


s=set print(s)
SyntaxError: invalid syntax
s=set()
print(s)
set()
print(type(s))
<class 'set'>



s={10,20,30,40}
.add={50}
SyntaxError: invalid syntax
s.add{50}
SyntaxError: invalid syntax
s=[10,20,30,40,50]
s.add[60]
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    s.add[60]
AttributeError: 'list' object has no attribute 'add'



















>>> 

... 
... 
... 
>>> 

>>> 

... 
... 
... 
>>> 

>>> 

... 
... 
>>> 

>>> 

... 
... 
... 
>>> 

>>> 

... 
... 
... 
>>> s={40,30,20,10}
>>> s.remove(30)
>>> print(s)
{40, 10, 20}
>>> 
>>> 

>>> s={10,20,30}
>>> s.discard(10)
>>> print(s)===>{20,30}
SyntaxError: invalid syntax
>>> 
>>> 

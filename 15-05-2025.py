Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=10
b=20
print(a is not b)
True
b=257
a=257
print(a is b)
False
print(b is a)
False
#upto 256 it allows same memory location
#after 256 memory location is not same
# id() -- used to check the memory location of variable values
a=10
b=10
print(id(a), id(b))
140709025236168 140709025236168
a=10
b=11
print(id(a), id(b))
140709025236168 140709025236200
a=10
b=10
print(id(a), id(b))
140709025236168 140709025236168
print(1 in [1,2,3,4])
True
a=[1,2,3,4]
b=[1,2,3,4]
print (a is b)
False
print (id(a), id(b))
1938598811392 1938554271616
print(a==b)
True
>>> a=10
>>> b=2
>>> print(a<<2)
40
>>> a=95
>>> b=4
>>> print(a<<4)
1520
>>> a=15
>>> b=3
>>> print(a>>b)
1
>>> a=95
>>> b=3
>>> print(a>>3)
11
>>> a=1000
>>> b=2
>>> print(a>>2)
250
>>> print(a>>b)
250
>>> print(256>>8)
1
>>> #is operator checks the location

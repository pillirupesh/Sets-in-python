Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #------------------------------------------------------------------------SETS{} IN PYTHON-------------------------------------------------------------------------------------------------
>>> #sets{}
>>> a={1,2,3,4,5}
>>> b={3,4,5}
>>> b.issubset(a)
True
>>> a.issubset(b)
False
>>> a.issupset(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.issupset(a)
AttributeError: 'set' object has no attribute 'issupset'. Did you mean: 'issubset'?
>>> a.issuperset(b)
True
>>> b.issuperset(a)
False
>>> #--------------union----------------------
>>> a={1,2,3,4,5,6}
>>> b={5,6,7,8,9,0}
>>> a.union(b)
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> #---------------intersection---------------------
>>> a={1,2,3,4,5,6}
>>> b={4,5,6,7,8,9}
>>> a.intersection(b)
{4, 5, 6}
>>> #-------------------update-------------------------
>>> a={1,2,3,4,5}
>>> b={6,7,8,9,0}
>>> a.update(b)
>>> a
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> b
{0, 6, 7, 8, 9}
>>> a
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> b.update(a)
>>> a
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> b
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> #---------------difference-------------
>>> a={1,2,3,4,5}
b={3,4,5,6,7}
a.difference(b)
{1, 2}
b.difference(a)
{6, 7}
#-------------------symmertic_difference-------------
a={1,2,3,4,5,6,)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.symmetric_difference(b)
{1, 2, 3, 7, 8, 9}
b.symmetric_difference(a)
{1, 2, 3, 7, 8, 9}
a.index()
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a.index()
AttributeError: 'set' object has no attribute 'index'
#-------------------------update level up----------------------------
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.difference_update(b)
a
{1, 2, 3}
b.difference_update(a)
a
{1, 2, 3}
a.intersection_update(b)
a
set()
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.symmetric_difference(b)
{1, 2, 3, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6}
b.symetric_difference(a)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    b.symetric_difference(a)
AttributeError: 'set' object has no attribute 'symetric_difference'. Did you mean: 'symmetric_difference'?
b.symmetric_difference(a)
{1, 2, 3, 7, 8, 9}
a={1,2,3,4,5,6}
a.copy()
{1, 2, 3, 4, 5, 6}
a.clear()
a
set()
b=set()
b.add(70)
b
{70}
a={1,2,3,4,5,6}
a.discard(4)
a
{1, 2, 3, 5, 6}
a={1,2,3,4}
b={5,6,7,8}
a.isdisjoint(b)
True
a={1,2,3,4,5,6}
b={5,6,7,8,9}
a.isdisjoint(b)
False
b.isdisjoint(a)
False
a=[9,1,5,2,8,4,6,3,7,0]
a.reverse()
a
[0, 7, 3, 6, 4, 8, 2, 5, 1, 9]
a1=[0:5]
SyntaxError: invalid syntax
a1=a[0:5]
a1
[0, 7, 3, 6, 4]
a2=a[5:10]
a2
[8, 2, 5, 1, 9]
a1.sort()
a1
[0, 3, 4, 6, 7]
a2.sort()
a2
[1, 2, 5, 8, 9]
a2.reverse()
a2
[9, 8, 5, 2, 1]
a3=a1+a2
a3
[0, 3, 4, 6, 7, 9, 8, 5, 2, 1]

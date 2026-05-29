Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=9
b=6
a&b
0
a=5
b=7
a&b
5
bin(9)
'0b1001'
bin(6)
'0b110'
bin(5)
'0b101'
bin(7)
'0b111'
#bitwise or
a=5
b=2
1|1
1
a|b
7
a=16
b=11
a^b
27
a=6
b=3
a^b
5
a=5
b=9
a<<b
2560
a<<5
160
a>>b
0
a=5
a>>5
0
a=6
a<<b
3072
a=5
a>>3
0
a<<1
10
#indexing
a="prasanna"
a[3]
's'
a[-3]
'n'
a="cloud computing"
a=a[0],+[14]
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a=a[0],+[14]
TypeError: bad operand type for unary +: 'list'
a[0]+[14]
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a[0]+[14]
TypeError: can only concatenate str (not "list") to str
a[0]+a[14]
'cg'
>>> a="i am prasanna"
>>> a[0],+a[1],+a[2]
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a[0],+a[1],+a[2]
TypeError: bad operand type for unary +: 'str'
>>> a[0]+a[1]+a[2]+a[3]+a[4]
'i am '
>>> a[-0]+[-1]
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a[-0]+[-1]
TypeError: can only concatenate str (not "list") to str
>>> a[-0]+a[1]+a[2]+a[3]
'i am'
>>> a[-0]+a[-1]+a[-2]+a[-3]
'iann'
>>> #slicing
>>> a="kistavarapu lakshmi prasanna"
>>> a[0:16]
'kistavarapu laks'
>>> a[0:28]
'kistavarapu lakshmi prasanna'
>>> a="i am so sorry"
>>> a[9:13]
'orry'
>>> a[8:13]
'sorry'
>>> a[7:5]
''
>>> a[5:7]
'so'

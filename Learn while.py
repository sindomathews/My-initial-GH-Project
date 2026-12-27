a=1
import os,sys
while a<5:
    print (a)
    a=a+1
else:
    print(os.name)
    print(os.getcwd())
    print(sys.path)
list_chk = ['Abc','Bca','Cab']
list_chk[1] = "change"
#print(list_chk)
print(list_chk[3  ])
#list_chk[3] = "five"
print(len(list_chk))
tuple_chk = ('chek','ruke','horse')
typchg_list_chk = list(tuple_chk)
typchg_list_chk[1]='chg'
print(typchg_list_chk)
list_chk.append('new')
list_chk.append('Check Git')
list_chk.insert(1,'inserted')
print(list_chk)

#import hashlib
#h=hashlib.sha256()
#h.update(b'cat')
#print(h.hexdigest())

#k=0
#def f(a,b):
  #  return (a or b) and (not(a and b))
#for a in range(2):
#    for b in range(2):
#        if (a or b) and (not(a and b))==1:
#            k+=1
#            print(a,b)
#print(k)

#pr=1
#for i in range(2,20):
 #   dl=0
 #   for j in range(1,i+1):
 #       if i%j==0:
 #           dl+=1
 #   if dl==2:
 #       pr*=i
#print(pr)


#k=0
#from ipaddress import *
#net=ip_network('192.169.170.0/26')
#for ip in net.hosts():
#    print(ip)
 #   k+=1
#print(k)



#x=int('2025',8)-int('20',4)*int('25',16)
#print(oct(x))



#for x in range(2):
 #   for y in range(2):
  #      if ((x or y) and ((not x) or y))==0:
  #          print(x,y)



#s=[]
#s.append(1)
#s.append(2)
#s.append(3)

#print(s.pop(),end='')
#print(s.pop(),end='')
#print(s.pop(),end='')


#print(hex(int('1661',16) + (int('16',8)*int('61',8)))[2:])







#for x in range(2):
 #   for y in range(2):
 #       if (x==(not y))==1:
 #           print(x,y)


#k=0
#arr=[5,1,10,3,4]
#for i in range(len(arr)):
#    #for j in range(0,n-i-1):
#    for j in range(len(arr)-i-1):
#        k+=1
#        if arr[j]>arr[j+1]:
 #           arr[j],arr[j+1]=arr[j+1],arr[j]
#print(k)



b=[]
def tr(n):
    s=''
    while n>0:
        s=str(n%5)+s
        n//=5
    return s
for n in range(1000,10000):
    if tr(n)==tr(n)[::-1]:
        b.append(int(tr(n),5))
print(max(b)-min(b))

























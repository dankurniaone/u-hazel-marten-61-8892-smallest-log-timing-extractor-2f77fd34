import re,glob
f=glob.glob('/i*/*')[0]
print(sum(map(int,re.findall(r'=(\d+)ms',open(f).read()))),file=open('/output/'+f[7:],'w'))
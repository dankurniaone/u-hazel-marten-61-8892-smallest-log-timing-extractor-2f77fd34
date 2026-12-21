import re,glob
f=glob.glob('/i*/*')[0]
print(sum(map(int,re.findall('took=(\d+)ms',open(f).read()))),file=open(f.replace('in','out'),'w'))

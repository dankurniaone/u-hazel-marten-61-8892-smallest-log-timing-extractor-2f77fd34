import os,re
i,=os.listdir('/input')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+i).read()))),file=open('/output/'+i[:-2]+'out','w'))
import sys

from datetime import datetime
from dateutil.relativedelta import relativedelta

s1 = sys.argv[1]
s2 = sys.argv[2]

FMT = '%H:%M:%S'
t1 = datetime.strptime(s2, FMT)
t2 = datetime.strptime(s1, FMT)

d = relativedelta(t1, t2)
res = '%02d:%02d:%02d' % (d.hours, d.minutes, d.seconds)

print(res)
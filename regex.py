# P1
import re
data='''
Manan Rami -> mananrami23@icloud.com
Hansil Patel -> hansilpat23@gmail.com
Priyansh Patel -> pripa@yahoo.com
Dhruv Sukhadiya -> dhruv@sukhadiya23@gmail.com
'''
email=re.findall(r"\w+\@\w+\.\w+",data)
print(email)

# P2
import re

data='Jash234.567.678.1 Dhr78.890.12.2uv Manan674.23.1.1 Priyansh0.0.0.0 Jay23.A3.45.678'

ips=re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",data)
print(ips)

# P3

import re

data='''Dhruv Sukhadiya 9313878890 https://www.google.com/search?q=git+bash&oq=&gs_lcrp=EgZjaHJvbWUqCQgCEEUYOxjCAzIJCAAQRRg7GMIDMgkIARBFGDsYwgMyCQgCEEUYOxjCAzIJCAMQRRg7GMIDMgkIBBBFGDsYwgMyCQgFEEUYOxjCAzIJCAYQRRg7GMIDMgkIBxBFGDsYwgPSAQkxNjYzajBqMTWoAgiwAgHxBVZPrxarbUIU8QVWT68Wq21CFA&sourceid=chrome&ie=UTF-8
Jash Patel 1234567890 https://superuser.com/questions/1053633/what-is-git-bash-for-windows-anyway
Manan Rami 0001112223 https://stackoverflow.com/questions/17302977/how-to-launch-git-bash-from-windows-command-line
Priyansh Patel 3453456789 https://www.geeksforgeeks.org/git/working-on-git-bash/
Hansil Patel 1231234567 http://dev.to/axlblaze/git-bash-commonly-used-commands-22f7'''

phone_no=re.findall(r"\d{10,12}",data)
url=re.findall(r"https?:\/\/\S+",data)

print(phone_no)
print(url)

# P4

from collections import Counter
import re
data='''
Pass : 123.456.567.456
Pass : 1.1.1.1
Fail : 123.489.123.1
Pass : 555.444.333.222
Fail : 345.789.123.67
Fail : 123.489.123.1
Fail : 123.489.123.1
'''

ips=re.findall(r"Fail : (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})",data)

ips_count=Counter(ips)

for ips,count in ips_count.items():
    print(f"THe failed ip is {ips} which tried {count}")
    
# P5

import re

data='xyz'
name=re.findall(r'Name:(\s([A-Z][a,z]+\s[A-Z][a,z]+))',data)
email=re.findall(r'\w+\@\w+\.\w+',data)
ips=re.findall(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}',data)
mac=re.findall(r'\w{1,2}\:\w{1,2}\:\w{1,2}\:\w{1,2}\:\w{1,2}\:\w{1,2}',data)
url=re.findall(r'https?:\/\/\S+',data)

print(name)
print(email)
print(ips)
print(mac)
print(url)
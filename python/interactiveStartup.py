# -*- coding: cp1252 -*-
import os 
filename=os.environ.get('PYTHONSTARTUP')
if filename and os.path.isfile(filename):
    with open(filename) as fobj:
        startup_file=fobj.read()
    exec(startup_file)
    
print(r'C:\some\ame\thisisthird\nlessgo\i')# r is used for using raw strings ; can't end in an odd number of \ characters;

'''
Other ways 
1) use a regular string and double the backlashes
'''
print('C:\\this\\will\\work\\')
'''
2) concatenate a regular string containing an escaped backlash to the raw string
'''
print(r'C:\this\will\work''\\')
os.path.join(r'C:\this\will\eork','')

# \ prevents the end of line characters
print("""\  
    Usage: thingy
    -h 
    -H hostname
      
      """)

text=('this might be the longest string you\'ll ever see' 
      'oh god no this isn\'t' )
text

str(b'Zoot!')
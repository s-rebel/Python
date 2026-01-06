import os
from datetime import *
stats=os.stat('try.txt')
print('File size in Bytes:',stats.st_size)
print('Recent Access Time:',datetime.fromtimestamp(stats.st_atime))
print('Recent Modification Time:',datetime.fromtimestamp(stats.st_mtime))
print('Recent Meta Data Change Time:',datetime.fromtimestamp(stats.st_ctime))


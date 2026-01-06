import time
from imp import reload
import ns
time.sleep(30)
print("using ns again....")
reload(ns)
time.sleep(30)
print("using ns again....")
reload(ns)
print("End of test result")

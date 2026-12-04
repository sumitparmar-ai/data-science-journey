# import time
# start_time = time.time()
# for i in range(100):
#     print(i)
# print(time.time() - start_time)

# TIME COMPLEXITY

import ctypes

class Meralist:

    def __init__(self):
        self.size = 1
        self.n = 0
        # create a ctypes array with initial size = self.size
        self.A = self.__make__array(self.size)

    def __make__array(self, capacity):
        # creates a C type array (static,referencial) with size capacity
        return(ctypes.py_object * capacity)()


L = Meralist()

type(L)
print(L)
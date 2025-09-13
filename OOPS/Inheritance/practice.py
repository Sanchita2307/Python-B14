# Create a diamond inheritance scenario:

#         A
#        / \
#       B   C
#        \ /
#         D
# Implement a method process() in A.
# Override in B, C, D using super().
# Call D().process() and explain the order of execution.


###### THIS IS WHAT I DID ###########################################################33
class A:
    def process(self):
        print("processing-A")

class B(A):
    def process(self):
        super().process()
        print("processing-B")

class C(A):
     def process(self):
         super().process()
         print("processing-C")

class D(B,C):
     def process(self):
         print("Start processing.. ")
         super().process()
         print("processing-D")

D().process()

### o/p -
# processing-A
# processing-C
# processing-B
# processing-D

####################### --- CHATGPT's ########################################
class A:
    def process(self):
        print("A.process()")

class B(A):
    def process(self):
        print("B.process()")
        super().process()

class C(A):
    def process(self):
        print("C.process()")
        super().process()

class D(B, C):   # Diamond shape: D inherits from B and C
    def process(self):
        print("D.process()")
        super().process()

# Test
# obj = D()
# obj.process()

# D.process()
# B.process()
# C.process()
# A.process()

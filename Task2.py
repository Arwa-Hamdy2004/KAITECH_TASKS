#Task 2
#Please use the OOP with Python to solve the following  linear equation:

# 2x+3y+z=1
# 4x +y +2z = 2
# 3x +2y +3z = 3

import numpy as np

#Basic Class
class solve_equ:
    #Constructor
    def __init__(self, coeff, const):
        self._A = np.array(coeff)       #Private >>> Can't be updated or edited
        self._B = np.array(const)       #Private >>> Can't be updated or edited   > B is the three constant terms
        self._solution = None

    # function to solve
    def solve(self):
        self._solution = np.linalg.solve(self._A, self._B)
    
    # Display Results
    def get_solution(self):
        return self._solution

# inheritance
class solver(solve_equ):
    def display_solution(self):
        sol = self.get_solution()
        vars = ['X', 'Y', 'Z']
        print("THE SOLUTION IS : ")
        for I, J in zip(vars, sol):
            print(f"{I} = {J:.2f}")


coeff = [
    [2, 3, 1],
    [4, 1, 2],
    [3, 2, 3]
]
const = [1, 2, 3]

object = solver(coeff, const)
object.solve()
object.display_solution()





































# class Student:
#     id=903
#     name="arwa"
#     uni="banhe"

#     def __init__(self,id,name):
#         self.id=id
#         self.name=name

#     def greet(self):
#         print("hi",self.name)    


#     @classmethod
#     def univer(self):
#         print(self.uni)    


# s1=Student(123,"ppp")
# s1.greet()
# Student.univer()


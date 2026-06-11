import kiwisolver

from kiwisolver import Variable

x1 = Variable('x1')
x2 = Variable('x2')
xm = Variable('xm')

constraints = [x1 >= 0, x2 <= 100, x2 >= x1 + 10, xm == (x1 + x2) / 2]

from kiwisolver import Solver

solver = Solver()

for cn in constraints:
    solver.addConstraint(cn)

solver.addConstraint((x1 == 40) | "weak")

solver.addEditVariable(xm, 'strong')

solver.suggestValue(xm, 90)
solver.updateVariables()
print(xm.value(), x1.value(), x2.value())

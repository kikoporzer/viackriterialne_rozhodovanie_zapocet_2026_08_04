import numpy as np
from scipy.optimize import linprog

# Meno a priezvisko: Kristián Porzer


A_ub = np.array([[1,1,0,0,0],[-1,1,0,0,0],[-1,1,0,0,0]])

b_ub = np.array([4,2,1])

A_eq = np.array([[1,2,1,-1,0],[2,1,0,0,1]])

b_eq = np.array([8,5])
c = np.array([0,0,1,1,3])

res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0,
                                                                     None), method='highs')

C = np.array([[1,2],[2,1]])
y = C @ res.x[:2]
print('Optimal value:', round(res.fun, 2), '\nX:', res.x.round(2), "Y:", y.round(2))
print()

for k in np.arange(0, 9):
    c = np.array([0, 0, k/2, k/2, (3*k) / 2])
    print("vahy:", c[2:])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0,
                                                                         None), method='highs')
    C = np.array([[1,2],[2,1]])
    y = C @ res.x[:2]
    print('Optimal value:', round(res.fun, 2), '\nX:', res.x.round(2), "Y:", y.round(2))
    print()

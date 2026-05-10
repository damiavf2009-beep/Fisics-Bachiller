import math

m1 = 100
angle1 = 30
fregament1=0

m2 = 50
angle2 = 45
fregament2=0

g = 9.81

if not all(isinstance(x, (int, float)) for x in [m1, m2, angle1, angle2, fregament1, fregament2]):
    print('Valors incorrectes')
    quit()
elif not (0<=angle1<=90 and 0<=angle2<=90):
    print('Angle ha de ser entre [0,90]')
    quit()
elif m1 <= 0 or m2 <= 0:
    print('La massa ha de ser positiva')
    quit()
elif not (0 <= fregament1 <= 1 and 0 <= fregament2 <= 1):
    print('Fregament ha de ser entre [0,1)')
    quit()

P1=m1*g
P2=m2*g
print(f'\nPes1: {P1}N \nPes2: {P2}N')

rad1 = math.radians(angle1)
rad2 = math.radians(angle2)

Ffreg1 = fregament1 * P1 * math.cos(rad1)
Ffreg2 = fregament2 * P2 * math.cos(rad2)

F1 = P1 * math.sin(rad1) - Ffreg1
F2 = P2 * math.sin(rad2) - Ffreg2

if F1>F2:
    força_resultant=F1-F2
    a=força_resultant/(m1+m2)
    ten1=F1-m1*a
    ten2=F2+m2*a
    print(f'Sentit cos1:\nForça resultant: {força_resultant}N\nAcceleració del sistema: {a}m/s2\nTensió1: {ten1}N\nTensió2: {ten2}N\n')
elif F1==F2:
    força_resultant=F1-F2    
    print(f'Estatic:\nForça resultant: {força_resultant}\nAcceleració del sistema: 0.0m/s2\n')
    quit()
else:
    força_resultant=F2-F1
    a=força_resultant/(m1+m2)
    ten1=F1+m1*a
    ten2=F2-m2*a
    print(f'Sentit cos2:\nForça resultant: {força_resultant}N\nAcceleració del sistema: {a}m/s2\nTensió\nTensió1: {ten1}N\nTensió2: {ten2}N\n')
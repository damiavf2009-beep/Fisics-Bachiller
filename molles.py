import math

massa = 1.5
angle = 90
fregament = 0

k = 300
allargament = None
força = None

longitud_inicial = 0.20  # en metres
longitud_final = None

g = 9.81

valors = [massa, angle, fregament, k, allargament, força, longitud_inicial, longitud_final]

if not all(isinstance(x, (int, float)) or x is None for x in valors):
    print('Els valors han de ser nombres o None')
    quit()

elif angle is not None and not (0 <= angle <= 90):
    print('Angle ha de ser entre [0,90]')
    quit()

elif fregament is not None and not (0 <= fregament <= 1):
    print('Fregament ha de ser entre [0,1]')
    quit()

elif any(x is not None and x < 0 for x in [massa, k, allargament, força, longitud_inicial, longitud_final]):
    print('Massa, k, allargament, força i longituds han de ser positives')
    quit()


def P(g, massa):
    return g * massa


def Ffreg(fregament, P, angle):
    rad = math.radians(angle)
    return fregament * P * math.cos(rad)


def Fx(P, angle, fregament):
    rad = math.radians(angle)
    return P * math.sin(rad) - Ffreg(fregament, P, angle)


def hooke(k, allargament):
    return k * allargament


def allargament_molla(Fx, k):
    return Fx / k


def constant_molla(força, allargament):
    return força / allargament


if allargament is None:
    x =round(allargament_molla(Fx(P(g, massa), angle, fregament), k),2)
    print(f'\nLa molla s’allarga {x} m\n')

elif força is None and k is not None and allargament is not None:

    força = hooke(k, allargament)

    print(f'\nLa força és {força} N\n')

elif k is None and força is not None and allargament is not None:

    k = constant_molla(força, allargament)

    print(f'\nLa constant elàstica és {k} N/m\n')

elif longitud_final is None and longitud_inicial is not None and allargament is not None:

    longitud_final = longitud_final_molla(longitud_inicial, allargament)

    print(f'\nLa longitud final és {longitud_final} m\n')

elif massa is None and k is not None and allargament is not None:
    massa = (k * allargament) / g
    print(f'\nLa massa és {massa} kg\n')

else:
    print('\nDades insuficients o massa incògnites\n') 
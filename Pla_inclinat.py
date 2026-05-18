import math

massa=8
angle=0
quo_fregament=0.25

# posibles calculs adicionals (None=x):
distancia=12
temps=None

força_externa = 46.68
velocitat_inicial = 0

parametres_frenada=False
g=9.81

if not all(isinstance(x, (int, float)) for x in [massa, angle, g, força_externa]):
    print("\nHi ha valors incorrectes\n")
    quit()

# calcul Ffinal amb o sense fregament:
if angle==90:
    print('\nCaiguda lliure:')
elif 90>angle>0:
    print('\nPla inclinat:')
elif angle>90:
    print('\nAngle ha de estar entre [90,0]\n')
    quit()
else:
    print('\nPla horitzontal:')

def Fx(massa, g, angle):
    if angle > 0:
        rad = math.radians(angle)
        sinx = math.sin(rad)

        return massa * g * sinx
    if angle == 0:
        return 0

# fregament
if quo_fregament is None:
    Ffreg = 0
elif 0 <= quo_fregament <= 1:
    rad = math.radians(angle)
    normal = massa * g * math.cos(rad)
    Ffreg = quo_fregament * normal
else:
    print('El coeficient de fregament ha de ser entre [0,1]\n')
    quit()

# força resultant
if angle == 0:
    Ffinal = força_externa - Ffreg
else:
    Ffinal = round((Fx(massa, g, angle) + força_externa - Ffreg),2)
print(f'F.resultant = {Ffinal} N')

# acceleració
acceleracio = round((Ffinal / massa),2)
print(f'Acceleracio mitjana = {acceleracio} m/s2')

# velocitat final
if temps!= None:
    velocitat_final = round((velocitat_inicial + (acceleracio * temps)),2)
    print(f'Velocitat final = {velocitat_final} m/s')

# calculs adicionals
def calcul_extra(acceleracio, temps, distancia):
    if temps is None and distancia is None:
        print("Has de donar temps o distància")
        quit()
    if temps is not None and distancia is not None:
        print("Només una pot ser incògnita")
        quit()
    if temps is None:
        temps_baixada = math.sqrt((2 * distancia) / acceleracio)
        return round(temps_baixada,2)
    if distancia is None:
        dis = 0.5 * acceleracio * (temps ** 2)
        return round(dis,2)

if distancia is None:
    print(f'Distancia recorreguda = {calcul_extra(acceleracio, temps, distancia)} m')
if temps is None:
    print(f'Temps = {calcul_extra(acceleracio, temps, distancia)} s')


if parametres_frenada:
    a_frenada = round((-quo_fregament * g),2)
    temps_aturada = round((velocitat_final / (quo_fregament*g)),2)
    print(f'Acceleració de frenada = {a_frenada} m/s2')
    print(f'Temps fins aturar-se = {temps_aturada} s')
    distancia_frenada = round((velocitat_final * temps_aturada+ 0.5 * a_frenada * (temps_aturada ** 2)),2)
    print(f'Distancia de frenada = {distancia_frenada}')
    distancia_abans_frenar = calcul_extra(acceleracio, temps, distancia)
    distancia_total = round((distancia_abans_frenar + distancia_frenada),2)
    print(f'Distància total = {distancia_total} m\n')

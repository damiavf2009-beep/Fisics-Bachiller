import math

massa = 2        
angle_esquerra = 45   
angle_dreta = 60      
g = 9.81

P = massa * g

a1 = math.radians(angle_esquerra)
a2 = math.radians(angle_dreta)


# T1*cos(a1) = T2*cos(a2)
# T1*sin(a1) + T2*sin(a2) = P

T1 = P / (math.sin(a1) + math.cos(a1) * math.tan(a2)) #demanar a gpt
T2 = (T1 * math.cos(a1)) / math.cos(a2)

print("Pes:", round(P, 2), "N")
print("Tensió cable esquerra:", round(T1, 2), "N")
print("Tensió cable dreta:", round(T2, 2), "N")
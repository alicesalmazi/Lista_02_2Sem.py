# Lista de Exercícios – Funções com Fórmulas
import math as mt

# 1. Velocidade Média
# Enunciado: Crie uma função que receba a distância percorrida (em metros) e o tempo gasto (em segundos) e calcule a velocidade média usando a fórmula:
# v=td​
def calcular_velocidade(d, t):
    v = d * t
    return v

# 2. Área de um Círculo
# Enunciado: Crie uma função que receba o raio de um círculo e calcule sua área usando a fórmula:
# A=π⋅r2
def area_circulo(r):
    A = 3.14 * mt.pow(r, 2)
    return A

# 3. Perímetro de um Retângulo
# Enunciado: Crie uma função que receba o comprimento e a largura de um retângulo e calcule seu perímetro:
# P=2⋅(c+l)
def perimetro_retangulo(c, l):
    P = 2 * (c + l)
    return P

# 4. Área de um Triângulo
# Enunciado: Crie uma função que receba a base e a altura de um triângulo e calcule sua área:
# A=2b⋅h​
def area_triangulo(b, h):
    A = (b * h) / 2
    return A

# 5. Fórmula de Bhaskara
# Enunciado: Crie uma função que receba os coeficientes a, b e c de uma equação quadrática e calcule suas raízes usando:
# Δ=b2−4ac,x=2a−b±Δ​​
def bhaskara(a, b, c):
    delta = mt.pow(b, 2) - 4 * a * c
    x1 = ((-b) + mt.sqrt(delta))/ 2 * a
    x2 = ((-b) - mt.sqrt(delta))/ 2 * a
    return f"x1 = {x1} e x2 = {x2}"

# 6. IMC – Índice de Massa Corporal
# Enunciado: Crie uma função que receba peso (kg) e altura (m) e calcule o IMC:
# IMC=altura2peso​
def calcular_imc(peso, altura):
    IMC = peso / mt.pow(altura, 2)
    return IMC

# 7. Conversão Celsius → Fahrenheit
# Enunciado: Crie uma função que receba uma temperatura em Celsius e a converta para Fahrenheit:
# F=C⋅59​+32
def celsius_para_fahrenheit(c):
    F = c * (9/5) + 32
    return F

# 8. Conversão Fahrenheit → Celsius
# Enunciado: Crie uma função que receba uma temperatura em Fahrenheit e a converta para Celsius:
# C=(F−32)⋅95​
def fahrenheit_para_celsius(f):
    C = (f - 32) * (5/9)
    return C

# 9. Juros Simples
# Enunciado: Crie uma função que calcule os juros simples de um capital P com taxa i ao longo do tempo t:
# J=P⋅i⋅t
def calcular_juros_simples(P, i, t):
    J = P * i * t
    return J

# 10. Juros Compostos
# Enunciado: Crie uma função que calcule o montante de um capital com juros compostos:
# M=P⋅(1+i)t
def calcular_juros_compostos(P, i, t):
    M = P * mt.pow((1 + i), t)
    return M

# 11. Conversão de Metros para Centímetros
# Enunciado: Crie uma função que receba um valor em metros e retorne o valor em centímetros.
def metros_para_centimetros(m):
    C = m * 100
    return C

# 12. Conversão de Horas para Minutos
# Enunciado: Crie uma função que receba uma quantidade de horas e retorne o total em minutos.
def horas_para_minutos(h):
    M = h * 60
    return M

# 13. Energia Cinética (Física)
# Enunciado: Crie uma função que calcule a energia cinética de um corpo:
# Ec​=21​mv2
# onde m é a massa em kg e v a velocidade em m/s.
def energia_cinetica(m, v):
    Ec = (1/2) * m * mt.pow(v, 2)
    return Ec

# 14. Força (Segunda Lei de Newton)
# Enunciado: Crie uma função que receba massa (kg) e aceleração (m/s²) e calcule a força:
# F=m⋅a
def calcular_forca(m, a):
    F = m * a
    return F

# 15. Distância Percorrida (Movimento Uniforme)
# Enunciado: Crie uma função que receba velocidade (m/s) e tempo (s) e calcule a distância percorrida:
# d=v⋅t
def distancia_percorrida(v, t):
    d = v * t
    return d

# 16. Área de um Trapézio
# Enunciado: Crie uma função que receba as bases b1 e b2 e a altura h de um trapézio e calcule sua área:
# A=2(b1+b2)⋅h​
def area_trapezio(b1, b2, h):
    A = ((b1 + b2) * h) / 2
    return A

# 17. Conversão de km/h para m/s
# Enunciado: Crie uma função que converta velocidade de km/h para m/s:
# vm/s​=3.6vkm/h​​
def kmh_para_ms(v):
    Vms = v / 3.6
    return Vms

# 18. Conversão de m/s para km/h
# Enunciado: Crie uma função que converta velocidade de m/s para km/h:
# vkm/h​=vm/s​⋅3.6
def ms_para_kmh(v):
    Vkm = v * 3.6

# 19. Volume de uma Esfera
# Enunciado: Crie uma função que receba o raio de uma esfera e calcule seu volume:
# V=34​πr3
def volume_esfera(r):
    V = (4/3) * 3.14 * r
    return V

# 20. Conversão de Dias para Segundos
# Enunciado: Crie uma função que receba uma quantidade de dias e retorne o total de segundos.
def dias_para_segundos(d):
    s = d * 86400
    return s
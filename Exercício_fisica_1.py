Distancia_carga_pa = float(input('Digite a distância da carga em relação ao ponto A: '))
Carga = float(input('Digite o valor da carga em kg: '))
Distancia_pb_pa = float(input('Comprimento entre A e B: '))
momento_vb= (Distancia_carga_pa * Carga) / Distancia_pb_pa
momento_va = Carga - momento_vb
print(f'A carga exercida no ponto A é {momento_va} kg')
print(f'A carga exercida no ponto B é {momento_vb} kg')
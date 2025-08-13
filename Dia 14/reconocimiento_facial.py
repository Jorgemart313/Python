import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import cv2
import face_recognition_models
import face_recognition as fr



#cargar imagenes
foto_control = fr.load_image_file('FotoA.jpg')
foto_prueba = fr.load_image_file('FotoB.jpg')

#Pasar imagenes a rgb
foto_control = cv2.cvtColor(foto_control, cv2.COLOR_BGR2RGB)
foto_prueba = cv2.cvtColor(foto_prueba,cv2.COLOR_BGR2RGB)

#Localizar cara control
Lugar_cara_A = fr.face_locations(foto_control)[0]
cara_codificada_A = fr.face_encodings(foto_control)[0]

#Localizar cara control
Lugar_cara_B = fr.face_locations(foto_prueba)[0]
cara_codificada_B = fr.face_encodings(foto_prueba)[0]


#mostrar rectangulos
cv2.rectangle(foto_control,
              (Lugar_cara_A[3],Lugar_cara_A[0]),
              (Lugar_cara_A[1], Lugar_cara_A[2]),
              (0,255,0)
              ,2)
cv2.rectangle(foto_prueba,
              (Lugar_cara_B[3],Lugar_cara_B[0]),
              (Lugar_cara_B[1], Lugar_cara_B[2]),
              (0,255,0)
              ,2)

#realizar comparacion
resultado = fr.compare_faces([cara_codificada_A],cara_codificada_B,0.9)
print(resultado)
if resultado[0] == True:
    print('Son la misma persona')
else:
    print('no son la misma persona')




#Medida de la distancia
distancia = fr.face_distance([cara_codificada_A], cara_codificada_B)
print(distancia)

#mostrar resultado
cv2.putText(foto_prueba,
            f'{resultado}{distancia.round(2)}',
            (50,50),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            2)

#mostrar imagenes
cv2.imshow('foto control', foto_control )
cv2.imshow('foto Prueba', foto_prueba )

#mantener programa abierto
cv2.waitKey(0)
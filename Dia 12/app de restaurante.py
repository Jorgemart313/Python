from tkinter import *

#iniciar tkinter
app = Tk()

#tamaño de la ventana
app.geometry('1020x630+0+0')

#Evitar maximizar
app.resizable(0,0)

#titulo de la ventana
app.title('Restaurante - Sistema de facturacion')

#color de fondo
app.config(bg='RoyalBlue')

#Panel superior
panel_superior = Frame(app, bd= 0, relief=FLAT)
panel_superior.pack(side=TOP)

#Etiqueta del titulo
etiqueta_titulo = Label(panel_superior, text='Sistema de Facturacion', fg='White',
                        font=('Dosis',46), bg='Blue', width=27)
etiqueta_titulo.grid(row=0, column=0)

#panel izquierdo
panel_izquierdo = Frame(app, bd=1, relief=FLAT)
panel_izquierdo.pack(side=LEFT)

#panel costos
panel_costos = Frame(panel_izquierdo, bd= 1,relief=FLAT, bg='Blue', padx=100)
panel_costos.pack(side=BOTTOM,fill=X)

#Panel de comidas
panel_comidas = LabelFrame(panel_izquierdo, text='Comida', font=('Dosis',19,'bold'),
                                                                 bd=1, relief=FLAT,fg='Black')
panel_comidas.pack(side=LEFT)

#panel bebidas
panel_bebidas = LabelFrame(panel_izquierdo, text='Bebidas', font=('Dosis',19,'bold'),
                                                                 bd=1, relief=FLAT,fg='Black')
panel_bebidas.pack(side=LEFT)

#panel postres
panel_postres = LabelFrame(panel_izquierdo, text='Postres', font=('Dosis',19,'bold'),
                                                                 bd=1, relief=FLAT,fg='Black')
panel_postres.pack(side=LEFT)

#panel derecha
panel_derecha =Frame(app,bd=1, relief=FLAT)
panel_derecha.pack(side = RIGHT)

#panel calculadora
panel_calculadora = Frame(panel_derecha, bd=1, relief=FLAT, bg='NavyBlue')
panel_calculadora.pack()

#panel recibo
panel_recibo = Frame(panel_derecha, bd=1, relief=FLAT, bg='NavyBlue')
panel_recibo.pack()

#panel calculadora
panel_calculadora = Frame(panel_derecha, bd=1, relief=FLAT, bg='NavyBlue')
panel_calculadora.pack()

#panel botones
panel_botones = Frame(panel_derecha, bd=1, relief=FLAT, bg='NavyBlue')
panel_botones.pack()

#lista de productos
lista_comidas = ['Pollo','Cordero','Salmon','Pizza', 'Hamburguesa','Lomito','kebab1','Mbeju']
lista_bebidas = ['CocaCola','Agua','Jugo', 'Soda','Vino', 'Cerveza1','Cerveza2','Aperol']
lista_postres = ['Helado','Fruta','Brownies', 'Flan','Mousse', 'Pastel1','Pastel2','Pastafrola']

#generar item comida
variables_comida = []
cuadros_comida = []
texto_comida= []
contador = 0
for comida in lista_comidas:

    #Crear Checkbutton
    variables_comida.append('')
    variables_comida[contador] = IntVar()
    comida = Checkbutton(panel_comidas,
                         text=comida.title(),
                         font=('Dosis',19,'bold'),
                         onvalue=1,
                         offvalue=0,
                         variable=variables_comida[contador])

    comida.grid(row= contador,
                column=0,
                sticky=W)

    #cuadros de entrada
    cuadros_comida.append('')
    texto_comida.append('')
    texto_comida[contador] = StringVar()
    texto_comida[contador].set('0')
    cuadros_comida[contador] = Entry(panel_comidas,
                                     font=('Dosis',18,'bold'),
                                     bd=1,
                                     width=6,
                                     state=DISABLED,
                                     textvariable=texto_comida[contador])
    cuadros_comida[contador].grid(row=contador,
                                  column=1)


    contador += 1

#generar item bebida
variables_bebida = []
cuadros_bebida = []
texto_bebida= []
contador = 0
for bebida in lista_bebidas:
    variables_bebida.append('')
    variables_bebida[contador] = IntVar()
    bebida = Checkbutton(panel_bebidas, text=bebida.title(), font=('Dosis',19,'bold'),
    onvalue=1, offvalue=0, variable=variables_bebida[contador])

    bebida.grid(row= contador,
                column=0,
                sticky=W)

    # cuadros de entrada
    cuadros_bebida.append('')
    texto_bebida.append('')
    texto_bebida[contador] = StringVar()
    texto_bebida[contador].set('0')
    cuadros_bebida[contador] = Entry(panel_bebidas,
                                     font=('Dosis', 18, 'bold'),
                                     bd=1,
                                     width=6,
                                     state=DISABLED,
                                     textvariable=texto_bebida[contador])
    cuadros_bebida[contador].grid(row=contador,
                                  column=1)


    contador += 1

#generar item postre
variables_postre = []
cuadros_postre = []
texto_postre= []
contador = 0
for postre in lista_postres:
    variables_postre.append('')
    variables_postre[contador] = IntVar()
    postre = Checkbutton(panel_postres, text=postre.title(), font=('Dosis',19,'bold'),
    onvalue=1, offvalue=0, variable=variables_postre[contador])

    postre.grid(row= contador,
                column=0,
                sticky=W)

    # cuadros de entrada
    cuadros_postre.append('')
    texto_postre.append('')
    texto_postre[contador] = StringVar()
    texto_postre[contador].set('0')
    cuadros_postre[contador] = Entry(panel_postres,
                                     font=('Dosis', 18, 'bold'),
                                     bd=1,
                                     width=6,
                                     state=DISABLED,
                                     textvariable=texto_postre[contador])
    cuadros_postre[contador].grid(row=contador,
                                  column=1)


    contador += 1

#variables
var_costo_comida= StringVar()
var_costo_postre= StringVar()
var_costo_bebida= StringVar()
var_subtotal= StringVar()
var_iva= StringVar()
var_total= StringVar()

#etiquetas de costo y campos de entrada de comida
etiqueta_costo_comida =Label(panel_costos,
                             text='Costo Comida',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_comida.grid(row=1, column = 0)

texto_costo_comida = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_costo_comida)
texto_costo_comida.grid(row=1, column=1, padx=41)



#etiquetas de costo y campos de entrada de bebida
etiqueta_costo_bebida =Label(panel_costos,
                             text='Costo bebida',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_bebida.grid(row=2, column = 0)

texto_costo_bebida = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_costo_bebida)
texto_costo_bebida.grid(row=2, column=1, padx=41)



#etiquetas de costo y campos de entrada de postre
etiqueta_costo_postre =Label(panel_costos,
                             text='Costo postre',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_postre.grid(row=3, column = 0)

texto_costo_postre = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_costo_postre)
texto_costo_postre.grid(row=3, column=1, padx=41)

#------------------------------------------------------------------------

etiqueta_costo_subtotal = Label(panel_costos,
                             text='Costo subtotal',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_subtotal.grid(row=1, column = 2)

texto_subtotal = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_subtotal)
texto_subtotal.grid(row=1, column=3, padx=41)

#------------------------------------------------------------------------

etiqueta_costo_iva = Label(panel_costos,
                             text='Costo IVA',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_iva.grid(row=2, column = 2)

texto_iva = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_iva)
texto_iva.grid(row=2, column=3, padx=41)

#------------------------------------------------------------------------

etiqueta_costo_total = Label(panel_costos,
                             text='Costo total',
                             font=('Dosis',12,'bold'),
                             bg= 'Blue',
                             fg='White')
etiqueta_costo_total.grid(row=3, column = 2)

texto_total = Entry(panel_costos,
                           font=('Dosis',12,'bold'),
                           bd=1,
                           width=10,
                           state='readonly',
                           textvariable=var_total)
texto_total.grid(row=3, column=3, padx=41)







#evitar que se cierre la app
app.mainloop()
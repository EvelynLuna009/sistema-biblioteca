import tkinter as tk
from tkinter import messagebox

def info_libros():
    messagebox.showinfo('Información de Libros', 'Información de Libros')

def info_ejemplares():
    messagebox.showinfo('Información de ejemplares', 'Información de ejemplares')

def info_prestamistas():
    messagebox.showinfo('Información de Prestamistas', 'Información de Prestamistas')

def info_aparLibros():
    messagebox.showinfo('Informacion Apartar Libros', 'Informacion Apartar Libros')

def info_trabajadores():
    messagebox.showinfo('Información Trabajadores', 'Información Trabajadores')

ventana_principal = tk.Tk()

ventana_principal.title('BIBLIOTECA LUNA')
ventana_principal.geometry('600x400')

label_titulo = tk.Label(ventana_principal, text='BIBLIOTECA LUNA', font = ('Arial', 16), fg ="blue")
label_titulo.pack(pady=10)

button_libros = tk.Button(ventana_principal, text="Libros", command=info_libros)
button_libros.pack(pady=10)

button_ejemplares = tk.Button(ventana_principal, text="Ejemplares", command=info_ejemplares)
button_ejemplares.pack(pady=10)

button_prestamistas = tk.Button(ventana_principal, text="Prestamistas", command=info_prestamistas)
button_prestamistas.pack(pady=10)

button_aparLibros = tk.Button(ventana_principal, text= "Sistema de apartado de libros", command=info_aparLibros)
button_aparLibros.pack(pady=10)

button_trabajadores = tk.Button(ventana_principal, text='Trabajadores', command=info_trabajadores)
button_trabajadores.pack(pady=10)

ventana_principal.mainloop()
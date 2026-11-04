import tkinter as tk

def sumar():
    a = int(txtNumUno.get())
    b = int(txtNumDos.get())
    lblResultado.config(text=f"Resultado: {a + b}")

def restar():
    a = int(txtNumUno.get())
    b = int(txtNumDos.get())
    lblResultado.config(text=f"Resultado: {a - b}")

def multiplicacion():
    a = int(txtNumUno.get())
    b = int(txtNumDos.get())
    lblResultado.config(text=f"Resultado: {a * b}")

def division():
    a = int(txtNumUno.get())
    b = int(txtNumDos.get())

    if b == 0:
        lblResultado.config(text="TONTO NO SE PUEDE POR (0)")
    else:
        lblResultado.config(text=f"Resultado: {a / b}")


ventana = tk.Tk()
ventana.title("CALCULADORA POO")
ventana.geometry("400x300+500+100")
ventana.resizable(False, False)

lblNumUno = tk.Label(ventana, text= "Numero Uno", font=50)
lblNumDos = tk.Label(ventana, text= "Numero Dos", font=50)
lblResultado = tk.Label(ventana, text="Resultado:", font=200, background="purple", padx=20, pady=5, fg="white" )

txtNumUno = tk.Entry(ventana, width=25)
txtNumDos = tk.Entry(ventana, width=25)

btnSumar = tk.Button(ventana, text="SUMAR", width=10, command=sumar)
btnRestar = tk.Button(ventana, text="RESTAR", width=10, command= restar)
btnMultiplicacion = tk.Button(ventana, text="MULTIPLICACION", width=20, command= multiplicacion)
btnDivision = tk.Button(ventana, text="Division", width= 15, command=division )

lblNumUno.grid(row= 0, column=0, padx=5, pady=5)
txtNumUno.grid(row=0, column=1, padx=5, pady= 5)

lblNumDos.grid(row = 1, column=0, padx=5, pady=5)
txtNumDos.grid(row = 1, column=1, padx=5, pady=5)

btnSumar.grid(row=2, column=0, padx=5, pady=5,)
btnRestar.grid(row=2, column=1, padx=5, pady=5)
btnMultiplicacion.grid(row=3, column=0, padx= 5, pady=5)
btnDivision.grid(row=3, column=1, padx=5, pady=5)

lblResultado.grid(row=5, column=0, padx=5, pady=10, columnspan=2)

ventana.mainloop()
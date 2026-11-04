import tkinter as tk

mark = "O" #GLOBAL

def marcar(boton):
    global mark
    if mark =="X":
        mark = 0
    else:
        mark = "X"
    boton.config(text=mark)

ventana = tk.Tk()
ventana.title("Juego del Triqui")
ventana.geometry("260x300+500+100")
ventana.resizable(False, False)
b0 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b0))
b1 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b1))
b2 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b2))
b3 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b3))
b4 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b4))
b5 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b5))
b6 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b6))
b7 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b7))
b8 = tk.Button(ventana, width=6, height=3, bg="#3afcff", fg="white", font=500, command=lambda:marcar(b8))

b0.grid(row=0, column=0, padx=10, pady=10)
b1.grid(row=0, column=1, padx=10, pady=10)
b2.grid(row=0, column=2, padx=10, pady=10)
b3.grid(row=1, column=0, padx=10, pady=10)
b4.grid(row=1, column=1, padx=10, pady=10)
b5.grid(row=1, column=2, padx=10, pady=10)
b6.grid(row=2, column=0, padx=10, pady=10)
b7.grid(row=2, column=1, padx=10, pady=10)
b8.grid(row=2, column=2, padx=10, pady=10)

ventana.mainloop()

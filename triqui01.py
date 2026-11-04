import tkinter as tk

ventana = tk.Tk()
ventana.title("Triqui V.1.1")

for fila in range (3):
    for columnna in range (3):
        print(fila,columnna)

ventana.mainloop()
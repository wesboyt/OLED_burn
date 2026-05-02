import tkinter as tk

def close_window(event):
    root.destroy()

root = tk.Tk()
root.attributes('-fullscreen', True)
root.attributes('-topmost', True)

root.configure(bg='black')
root.config(cursor="none")

root.bind('<Any-KeyPress>', close_window)
root.bind('<Any-Button>', close_window)
root.bind('<Motion>', close_window)

root.mainloop()

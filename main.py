from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# ----------------------------
# Setting up Main Window
# ----------------------------
root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

# --- ADDED: Defining missing widgets ---
# These must be defined before they are used in the calculator function or .place()
entry = Entry(root) 
lbl = Label(root, text="Enter total amount", bg="light blue")
l1 = Label(root, text="2000", bg="light blue")
l2 = Label(root, text="500", bg="light blue")
l3 = Label(root, text="100", bg="light blue")

t1 = Entry(root)
t2 = Entry(root)
t3 = Entry(root)
# ---------------------------------------

# ----------------------------
# Adding Image and Labels in Main Window
# ----------------------------
# Ensure "app_img.jpg" exists in your folder
try:
    upload = Image.open("app_img.jpg")
    upload = upload.resize((50, 50))
    image = ImageTk.PhotoImage(upload)
    label = Label(root, image=image, bg="light blue")
    label.place(x=180, y=20)
except:
    label = Label(root, text="[Image Not Found]", bg="light blue")
    label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg="light blue"
)
label1.place(relx=0.5, y=340, anchor=CENTER)

# ----------------------------
# Function to open messagebox
# ----------------------------
def calculator():
    try:
        amount = int(entry.get())

        note2000 = amount // 2000
        amount %= 2000

        note500 = amount // 500
        amount %= 500

        note100 = amount // 100

        t1.delete(0, END)
        t2.delete(0, END)
        t3.delete(0, END)

        t1.insert(END, str(note2000))
        t2.insert(END, str(note500))
        t3.insert(END, str(note100))

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

btn = Button(
    root, 
    text="Calculate",
    command=calculator,
    bg="brown",
    fg="white"
)

# ----------------------------
# Placing Widgets
# ----------------------------
# This section matches the coordinates in your screenshot
label.place(x=230, y=50) 
entry.place(x=200, y=80) 
btn.place(x=240, y=120)

lbl.place(x=140, y=170)

l1.place(x=180, y=200)
l2.place(x=180, y=230)
l3.place(x=180, y=260)

t1.place(x=270, y=200)
t2.place(x=270, y=230)
t3.place(x=270, y=260)

# ----------------------------
# Start Main Loop
# ----------------------------
root.mainloop()
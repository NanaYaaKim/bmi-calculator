import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

root = Tk()
root.title("BMI Calculator")
root.geometry("470x620+300+100")
root.resizable(False, False)

# ---------------- Icon ----------------

image_icon = PhotoImage(file="bmi cal.png")
root.iconphoto(False, image_icon)

# ---------------- Top Image ----------------

top = PhotoImage(file="top.png")
Label(root, image=top, bg="lightblue").place(x=-10, y=-10)

# ---------------- Background ----------------

Label(root, width=72, height=22, bg="lightblue").pack(side=BOTTOM)

# ---------------- Boxes ----------------

box = PhotoImage(file="box.png")
Label(root, image=box).place(x=20, y=100)
Label(root, image=box).place(x=240, y=100)

# Rename your image to scale.png if possible
Scale_img = PhotoImage(file="scale.png")
Label(root, image=Scale_img, bg="lightblue").place(x=20, y=310)

# Variables 

current_value = tk.DoubleVar(value=170)
current_value2 = tk.DoubleVar(value=70)

Height = StringVar(value="170")
Weight = StringVar(value="70")

# ---------------- Height Slider ----------------

def get_current_value():
    return "{:.0f}".format(current_value.get())

def slider_change(event):
    Height.set(get_current_value())

    size = int(current_value.get())

    img = Image.open("man.png")
    resized = img.resize((50, 10 + size), Image.Resampling.LANCZOS)

    photo = ImageTk.PhotoImage(resized)

    secondimage.config(image=photo)
    secondimage.image = photo
    secondimage.place(x=70, y=550-size)

# ---------------- Weight Slider ----------------

def get_current_value2():
    return "{:.0f}".format(current_value2.get())

def slider_change2(event):
    Weight.set(get_current_value2())

# ---------------- Slider Style ----------------

style = ttk.Style()
style.configure("TScale", background="lightblue")

slider = ttk.Scale(
    root,
    from_=50,
    to=220,
    orient="horizontal",
    variable=current_value,
    command=slider_change
)
slider.place(x=80, y=250)

slider2 = ttk.Scale(
    root,
    from_=10,
    to=200,
    orient="horizontal",
    variable=current_value2,
    command=slider_change2
)
slider2.place(x=300, y=250)

# ---------------- Entry Boxes ----------------

height_entry = Entry(
    root,
    textvariable=Height,
    font=("Arial",20),
    width=5,
    justify="center"
)
height_entry.place(x=35,y=160)

weight_entry = Entry(
    root,
    textvariable=Weight,
    font=("Arial",20),
    width=5,
    justify="center"
)
weight_entry.place(x=255,y=160)

# ---------------- Man Image ----------------

secondimage = Label(root,bg="lightblue")
slider_change(None)

# ---------------- BMI Calculation ----------------

def calculate():

    try:

        height=float(Height.get())/100
        weight=float(Weight.get())

        if height<=0 or weight<=0:
            raise ValueError

        bmi=weight/(height**2)

        if bmi<18.5:

            result.config(
                text=f"BMI : {bmi:.2f}\nUnderweight",
                fg="blue"
            )

            advice.config(
                text="Eat a balanced diet and consult a healthcare professional."
            )

        elif bmi<25:

            result.config(
                text=f"BMI : {bmi:.2f}\nNormal Weight",
                fg="green"
            )

            advice.config(
                text="Excellent! Maintain your healthy lifestyle."
            )

        elif bmi<30:

            result.config(
                text=f"BMI : {bmi:.2f}\nOverweight",
                fg="goldenrod"
            )

            advice.config(
                text="Exercise regularly and eat healthy foods."
            )

        else:

            result.config(
                text=f"BMI : {bmi:.2f}\nObese",
                fg="red"
            )

            advice.config(
                text="Consult a healthcare professional for guidance."
            )

    except ValueError:

        result.config(
            text="Invalid Input!",
            fg="red"
        )

        advice.config(
            text="Please enter valid height and weight values."
        )

# ---------------- Reset ----------------

def reset():

    current_value.set(170)
    current_value2.set(70)

    Height.set("170")
    Weight.set("70")

    slider.set(170)
    slider2.set(70)

    slider_change(None)

    result.config(text="",fg="black")
    advice.config(text="")

# ---------------- Buttons ----------------

Button(
    root,
    text="Calculate BMI",
    font=("Arial",12,"bold"),
    bg="#4CAF50",
    fg="white",
    command=calculate
).place(x=145,y=400)

Button(
    root,
    text="Reset",
    font=("Arial",12,"bold"),
    bg="orange",
    fg="white",
    command=reset
).place(x=190,y=440)

# ---------------- Result ----------------

result=Label(
    root,
    text="",
    font=("Arial",16,"bold"),
    bg="lightblue"
)
result.place(x=120,y=480)

# ---------------- Advice ----------------

advice=Label(
    root,
    text="",
    font=("Arial",10),
    bg="lightblue",
    wraplength=420,
    justify="center"
)
advice.place(x=20,y=540)

root.mainloop()
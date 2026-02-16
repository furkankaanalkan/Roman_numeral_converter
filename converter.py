import tkinter


window = tkinter.Tk()
window.title("Roman Numeral Converter")
window.geometry("1000x680")


label_1 = tkinter.Label(window, text='', compound="top")
label_1.config(pady=10)
label_1.pack()


entry_1 = tkinter.Entry(window)
entry_1.pack()
num=entry_1.get()


def converter():
    num = int(entry_1.get())
    if num >= 5000:
        return "Error try smaller than 5000"

    romans = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    res = ""
    for value, symbol in romans:
        while num >= value:
            res += symbol
            num -= value

    return label_2.config(text=f"your roman number is    {res}   ", fg="red")





or_image = tkinter.PhotoImage(file='Ekran görüntüsü 2026-02-16 142930.png')
resized_or_image = or_image.zoom(1,1)
foto_label = tkinter.Label(window, image=resized_or_image, compound="top")
foto_label.pack(pady=10)
foto_label.pack()

button = tkinter.Button(window, text="Convert", command= converter)
button.pack()


label_2 = tkinter.Label(window, text='', compound="top")
label_2.config(pady=10)
label_2.pack()

















window.mainloop()
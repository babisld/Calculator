from tkinter import Tk, Button, END, Text




win = Tk()

# writing space
writingWindow = Text(height=5, width=58)
writingWindow.grid(row=0, column=0, columnspan=6)

strnum = [f"{num}" for num in range(0, 10)]


def insert_operator(op):
    already = writingWindow.get("1.0", "end").strip()
    new_already = ""
    for _ in already:
        if _ != " ":
            new_already += _
    if op in ["+", "-", "/", "*"]:
        if len(new_already) > 0:
            if new_already[-1] in strnum or new_already[-1] == ")":
                writingWindow.insert(END, " "+op+" ")
            elif new_already[-1] in ["*", "/"] and op == "-":
                writingWindow.insert(END, " (" + op)

    elif op == "(":
        if len(new_already) == 0 or new_already[-1] in ["+", "-", "*", "/"]:
            writingWindow.insert(END, op)
    elif op == ")":
        if len(new_already) > 0 and new_already[-1] in strnum or new_already[-1] == ")":
            writingWindow.insert(END, op)
    else:
        writingWindow.insert(END, op)





b1 = Button(width=12, height=6, text="1", command=lambda: insert_operator("1"))
b1.grid(row=1, column=0)
b2 = Button(width=12, height=6, text="2", command=lambda: insert_operator("2"))
b2.grid(row=1, column=1)
b3 = Button(width=12, height=6, text="3", command=lambda: insert_operator("3"))
b3.grid(row=1, column=2)
b4 = Button(width=12, height=6, text="4", command=lambda: insert_operator("4"))
b4.grid(row=2, column=0)
b5 = Button(width=12, height=6, text="5", command=lambda: insert_operator("5"))
b5.grid(row=2, column=1)
b6 = Button(width=12, height=6, text="6", command=lambda: insert_operator("6"))
b6.grid(row=2, column=2)
b7 = Button(width=12, height=6, text="7", command=lambda: insert_operator("7"))
b7.grid(row=3, column=0)
b8 = Button(width=12, height=6, text="8", command=lambda: insert_operator("8"))
b8.grid(row=3, column=1)
b9 = Button(width=12, height=6, text="9", command=lambda: insert_operator("9"))
b9.grid(row=3, column=2)
b0 = Button(width=12, height=6, text="0", command=lambda: insert_operator("0"))
b0.grid(row=4, column=0)



# Basic operations
bp = Button(width=12, height=6, text="+", command=lambda: insert_operator("+"))
bp.grid(row=1, column=3)
bm = Button(width=12, height=6, text="-", command=lambda: insert_operator("-"))
bm.grid(row=2, column=3)
bmul = Button(width=12, height=6, text="*", command=lambda: insert_operator("*"))
bmul.grid(row=3, column=3)
bdiv = Button(width=12, height=6, text="/", command=lambda: insert_operator("/"))
bdiv.grid(row=4, column=3)
# specials
bparop = Button(width=12, height=6, text="(", command=lambda: insert_operator("("))
bparop.grid(row=1, column=4)
bparcl = Button(width=12, height=6, text=")", command=lambda: insert_operator(")"))
bparcl.grid(row=2, column=4)
# bdiv = Button(width=12, height=6, text="/", command=lambda: insert_operator("/"))
# bdiv.grid(row=4, column=3)
# bdiv = Button(width=12, height=6, text="/", command=lambda: insert_operator("/"))
# bdiv.grid(row=4, column=3)

def evaluate():
    try:

        result = eval(writingWindow.get("1.0", "end"))
    except:
        writingWindow.delete("1.0", "end")
        writingWindow.config(fg="#f00")
        writingWindow.insert(END, "Err")
        # win.after(2000, writingWindow.delete("1.0", "end"))
        # writingWindow.config(fg="#000")



    else:
        writingWindow.delete("1.0", "end")
        writingWindow.insert(END, result)

beq = Button(width=12, height=6, text="=", command=evaluate)

beq.grid(row=4, column=2)
def clear():
    writingWindow.delete("1.0", "end")
    writingWindow.config(fg="#000")
bc = Button(width=12, height=6, text="clear", command=clear)
bc.grid(row=4, column=1)









win.mainloop()


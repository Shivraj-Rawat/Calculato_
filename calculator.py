import math
import tkinter as tk
# Create the main window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("325x360")

frame = tk.Frame(window, width=325, height=200-70)
frame.pack_propagate(False)  # Prevent the frame from resizing to fit the child widgets
frame.pack()

# Create StringVar variables to store values
result1 = tk.StringVar()
result2 = tk.StringVar()

# Create the first entry widget (25 pixels high)
entry1 = tk.Entry(
    frame,
    bg='lightgrey',
    textvariable=result1,
    font=('Arial', 18)
)
entry1.place(x=0, y=0, width=325, height=50)  # Place the first entry widget

# Create the second entry widget (75 pixels high)
entry2 = tk.Entry(
    frame,
    textvariable=result2,
    font=('Arial', 18)
)
entry2.place(x=0, y=50, width=325, height=80)  # Place the second entry widget below the first one

frame12 = tk.Frame(window,bg='red', width=325, height=300-70)
frame12.pack_propagate(False)  # Prevent the frame from resizing to fit the child widgets
frame12.pack()
def evaluate():
    global finresult , boolresult
    re=result2.get()
    if re[-1] in '+-*/':
        re=re[0:-1]
    if '√' in re or '(' in re:
        if re.count('(')==re.count(')'):
            re=re.replace('%','/100')
            re=re.replace('√','math.sqrt')
            finresult=eval(re)#############################################
            entry1.delete(0,tk.END)
            entry1.insert(tk.END,str(finresult))
    else :
        re=re.replace('%','/100')
        re=re.replace('√','math.sqrt')
        finresult=eval(re)#############################################
        entry1.delete(0,tk.END)
        entry1.insert(tk.END,str(finresult))
def button_function_1():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*1')
    else :
        entry2.insert(tk.END,str(1))
    evaluate()
button_1=tk.Button(frame12,text=str(1),command=button_function_1,font=('Arial',18),width=4)
button_1.place(x=0,y=300-46-46-70)

def button_function_2():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*2')
    else :
        entry2.insert(tk.END,str(2))
    evaluate()
button_2=tk.Button(frame12,text=str(2),command=button_function_2,font=('Arial',18),width=4)
button_2.place(x=65,y=300-46-46-70)

def button_function_3():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*3')
    else :
        entry2.insert(tk.END,str(3))
    evaluate()
button_3=tk.Button(frame12,text=str(3),command=button_function_3,font=('Arial',18),width=4)
button_3.place(x=65+65,y=300-46-46-70)


def button_function_4():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*4')
    else :
        entry2.insert(tk.END,str(4))
    evaluate()
button_4=tk.Button(frame12,text=str(4),command=button_function_4,font=('Arial',18),width=4)
button_4.place(x=0,y=300-46-46-46-70)

def button_function_5():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*5')
    else :
        entry2.insert(tk.END,str(5))
    evaluate()
button_5=tk.Button(frame12,text=str(5),command=button_function_5,font=('Arial',18),width=4)
button_5.place(x=65,y=300-46-46-46-70)

def button_function_6():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*6')
    else :
        entry2.insert(tk.END,str(6))
    evaluate()
button_6=tk.Button(frame12,text=str(6),command=button_function_6,font=('Arial',18),width=4)
button_6.place(x=65*2,y=300-46-46-46-70)

def button_function_7():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*7')
    else :
        entry2.insert(tk.END,str(7))
    evaluate()
button_7=tk.Button(frame12,text=str(7),command=button_function_7,font=('Arial',18),width=4)
button_7.place(x=0,y=300-46-46-46-46-70)

def button_function_8():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*8')
    else :
        entry2.insert(tk.END,str(8))
    evaluate()
button_8=tk.Button(frame12,text=str(8),command=button_function_8,font=('Arial',18),width=4)
button_8.place(x=65,y=300-46-46-46-46-70)

def button_function_9():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*9')
    else :
        entry2.insert(tk.END,str(9))
    evaluate()
button_9=tk.Button(frame12,text=str(9),command=button_function_9,font=('Arial',18),width=4)
button_9.place(x=65+65,y=300-46-46-46-46-70)
def button_function_0():
    re=result2.get()
    if re!='' and re[-1]==')' :
        entry2.insert(tk.END,'*0')
    elif re=='':
        entry2.insert(tk.END,'0.')
    else :
        entry2.insert(tk.END,str(0))
    evaluate()
button_0=tk.Button(frame12,text=str(0),command=button_function_0,font=('Arial',18),width=4)
button_0.place(x=65,y=300-46-70)

def button_function_point():
    re=result2.get()
    nompoin=0
    if re=='' or re[-1]=='.':
        pass
    elif re[-1] in '+-*/<>(':
        entry2.insert(tk.END,'0.')
        nompoin+=1
    elif re[-1].isdigit() :
        i=1
        while i<=len(re) and (re[-i].isdigit() or re[-i]=='.') :
            if re[-i].isdigit():
                pass
            elif re[-i]=='.':
                nompoin+=1
            i+=1
    if re!='' and  re[-1]!='.' and nompoin==0:
        entry2.insert(tk.END,'.')
button_point=tk.Button(frame12,text='.',command=button_function_point,font=('Arial',18),width=4)
button_point.place(x=65+65,y=300-46-70)


def button_function_equals():
    if result2.get()=='':
        pass
    else:
        evaluate()
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)
        entry2.insert(tk.END,str(finresult))
button_equals=tk.Button(frame12,text='=',bg='lightblue',command=button_function_equals,font=('Arial',18),width=4)
button_equals.place(x=0,y=300-46-70)

def button_function_add():
    re=str(result2.get())
    if re=='' :
        pass
    elif re[-1] in '+-*/':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
        entry2.insert(tk.END,'+')
    elif re!='':
        entry2.insert(tk.END,'+')
button_add=tk.Button(frame12,text='+',command=button_function_add,font=('Arial',18),width=4)
button_add.place(x=65+65+65,y=300-46-70)

def button_function_sub():
    re=str(result2.get())
    if re=='' :
        pass
    elif re[-1] in '+-*/':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
        entry2.insert(tk.END,'-')
    elif re!='':
        entry2.insert(tk.END,'-')
button_sub=tk.Button(frame12,text='-',command=button_function_sub,font=('Arial',18),width=4)
button_sub.place(x=65+65+65,y=300-46-46-70)

def button_function_mul():
    re=str(result2.get())
    if re=='' or re[-1] in '(' :
        pass
    elif re[-1] in '+-*/<>':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
        entry2.insert(tk.END,'*')
    elif re!='':
        entry2.insert(tk.END,'*')
button_mul=tk.Button(frame12,text='*',command=button_function_mul,font=('Arial',18),width=4)
button_mul.place(x=65*3,y=300-46-46-46-70)

def button_function_div():
    re=str(result2.get())
    if re=='' or re[-1] in '(':
        pass
    elif re[-1] in '+-*/<>':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
        entry2.insert(tk.END,'/')
    elif re!='':
        entry2.insert(tk.END,'/')
button_div=tk.Button(frame12,text='/',command=button_function_div,font=('Arial',18),width=4)
button_div.place(x=65+65+65,y=300-46-46-46-46-70)

def button_function_mod():
    re=str(result2.get())
    if re=='' or re[-1] in '(':
        pass
    elif re[-1] in '+-*/%<>':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
        entry2.insert(tk.END,'%')
    elif re!='':
        entry2.insert(tk.END,'%')
button_mod=tk.Button(frame12,text='%',command=button_function_mod,font=('Arial',18),width=4)
button_mod.place(x=0,y=300-46-46-46-46-46-70)

def button_function_CE():
    entry2.delete(0, tk.END)
button_CE=tk.Button(frame12,text='CE',command=button_function_CE,font=('Arial',18),width=4)
button_CE.place(x=65,y=300-46-46-46-46-46-70)

def button_function_C():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
button_C=tk.Button(frame12,text='C',command=button_function_C,font=('Arial',18),width=4)
button_C.place(x=65*2,y=300-46-46-46-46-46-70)

def button_function_cut():
    currenttext=entry2.get()
    entry2.delete(0, tk.END)
    entry2.insert(tk.END,str(currenttext[0:-1]))
    if entry2.get()!='':
        evaluate()
    elif entry2.get()=='':
        entry1.delete(0,tk.END)
button_cut=tk.Button(frame12,text='⌫',command=button_function_cut,font=('Arial',18),width=4)
button_cut.place(x=65*3,y=300-46-46-46-46-46-70)


def button_function_lbracket():
    re=result2.get()
    if re=='' or re[-1] in '+-*/<>' :
        entry2.insert(tk.END,'(')
    elif re[-1] in '1234567890':
        entry2.insert(tk.END,'*(')
button_lbracket=tk.Button(frame12,text='(',command=button_function_lbracket,font=('Arial',18),width=4)
button_lbracket.place(x=65*4,y=300-46-46-46-46-46-70)


def button_function_Rbracket():
    re=result2.get()
    if re.count('(')>re.count(')'):
        entry2.insert(tk.END,')')
button_rbracket=tk.Button(frame12,text=')',command=button_function_Rbracket,font=('Arial',18),width=4)
button_rbracket.place(x=65*4,y=300-46-46-46-46-70)


def button_function_greaterthan():
    re=result2.get()
    if re=='' or re[-1]=='(' or re[-1]=='.' :
        pass
    elif re[-1] in '+-*/<>':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
    if re!='' and re[-1]!='(' and re[-1]!='.':
        entry2.insert(tk.END,'>')
button_greaterthan=tk.Button(frame12,text='>',command=button_function_greaterthan,font=('Arial',18),width=4)
button_greaterthan.place(x=65*4,y=300-46-46-46-70)


def button_function_smallerthan():
    re=result2.get()
    if re=='' or re[-1]=='(' or re[-1]=='.':
        pass
    elif re[-1] in '+-*/><':
        t=re[0:-1]
        entry2.delete(0,tk.END)
        entry2.insert(tk.END,str(t))
    if re!='' and re[-1]!='(' and re[-1]!='.':
        entry2.insert(tk.END,'<')
button_smallerthan=tk.Button(frame12,text='<',command=button_function_smallerthan,font=('Arial',18),width=4)
button_smallerthan.place(x=65*4,y=300-46-46-70)


def button_function_root():
    re=result2.get()
    if re=='' or re[-1]!='.':
        entry2.insert(tk.END,'√(')
    elif re[-1]=='.':
        pass
    elif re[-1].isdigit():
        entry2.insert(tk.END,'*√(')
    else :
        entry2.insert(tk.END,'√(')
button_root=tk.Button(frame12,text='√',command=button_function_root,font=('Arial',18),width=4)
button_root.place(x=65+65+65+65,y=300-46-70)


tk.mainloop()

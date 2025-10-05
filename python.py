from tkinter import *
print("Hello Everyone!")

root=Tk()
root.geometry("1000x500")
root.title("Bill Mangement")
root.resizable(False,False)
def Reset():
    entry_pancakes.delete(0,END)
    entry_cookies.delete(0,END)
    entry_milk.delete(0,END)
    entry_coffee.delete(0,END)
    entry_juice.delete(0,END)
    entry_tea.delete(0,END)
    entry_eggs.delete(0,END)

def Total():
    try:a1=int(Pancakes.get())
    except: a1=0

    try:a2=int(Cookies.get())
    except: a2=0

    try:a3=int(Milk.get())
    except: a3=0

    try:a4=int(Coffee.get())
    except: a4=0

    try:a5=int(Juice.get())
    except: a5=0

    try:a6=int(Tea.get())
    except: a6=0

    try:a7=int(Eggs.get())
    except: a7=0

    #define cost of items
    c1=0.40*a1
    c2=0.30*a2
    c3=35.6*a3
    c4=0.70*a4
    c5=0.20*a5
    c6=0.10*a6
    c7=0.30*a7  

    lbl_total=Label(f2,font=('aria',20,'bold'),text="Total",width=16,fg="lightyellow",bg="black")
    lbl_total.place(x=0,y=50)

    entry_total=Entry(f2,font=('aria',20,'bold'),textvariable=Total_bill,bd=6,width=15,bg="lightgreen")
    entry_total.place(x=20,y=100)

    total_cost=c1+c2+c3+c4+c5+c6+c7
    string_bill="$",str('%.2f'%total_cost)
    Total_bill.set(string_bill)





Label(text="BILL MANNGEMENT",bg="black",fg="white",font=("calibri",33),width="300",height="2").pack()

#MENU CARD
f=Frame(root,bg="lightgreen",highlightbackground="black",highlightthickness=1,width=300,height=370)
f.place(x=10,y=118)

Label(f,text="Menu",font=("Gabriola",40,"bold"),fg="black",bg="lightgreen").place(x=80,y=0)

Label(f,font=("Lucida Calligraohy",15,'bold'),text="Pancakes........$0.40/Pack",fg="black",bg="lightgreen").place(x=10,y=80)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Cookies........$0.30/plate",fg="black",bg="lightgreen").place(x=10,y=110)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Milk........$35.6/pack of 6",fg="black",bg="lightgreen").place(x=10,y=140)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Coffee........$0.70/cup",fg="black",bg="lightgreen").place(x=10,y=170)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Juice........$0.20/glass",fg="black",bg="lightgreen").place(x=10,y=200)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Tea........$0.10/cup",fg="black",bg="lightgreen").place(x=10,y=230)
Label(f,font=("Lucida Calligraohy",15,'bold'),text="Eggs........$0.30/egg",fg="black",bg="lightgreen").place(x=10,y=260)
#Bill
f2=Frame(root,bg="lightyellow",highlightbackground="black",highlightthickness=1,width=300,height=370)
f2.place(x=690,y=118)

Bill=Label(f2,text="Bill",font=('calibri',20),bg="lightyellow")
Bill.place(x=120,y=10)
#ENTRY WORK
f1=Frame(root,bd=5,height=370,width=300,relief=RAISED)
f1.pack()

Pancakes=StringVar()
Cookies=StringVar()
Milk=StringVar()
Coffee=StringVar()
Juice=StringVar()
Tea=StringVar()
Eggs=StringVar()
Total_bill=StringVar()

#Label
lbl_pancakes=Label(f1,font=("aria",20,'bold'),text="Pancakes",width=12,fg="blue4")
lbl_cookies=Label(f1,font=("aria",20,'bold'),text="Cookies",width=12,fg="blue4")
lbl_milk=Label(f1,font=("aria",20,'bold'),text="Milk",width=12,fg="blue4")
lbl_coffee=Label(f1,font=("aria",20,'bold'),text="Coffee",width=12,fg="blue4")
lbl_juice=Label(f1,font=("aria",20,'bold'),text="Juice",width=12,fg="blue4")
lbl_tea=Label(f1,font=("aria",20,'bold'),text="Tea",width=12,fg="blue4")
lbl_eggs=Label(f1,font=("aria",20,'bold'),text="Eggs",width=12,fg="blue4")
lbl_pancakes.grid(row=1,column=0)
lbl_cookies.grid(row=2,column=0)
lbl_milk.grid(row=3,column=0)
lbl_coffee.grid(row=4,column=0)
lbl_juice.grid(row=5,column=0)
lbl_tea.grid(row=6,column=0)
lbl_eggs.grid(row=7,column=0)

#Entry
entry_pancakes=Entry(f1,font=("aria",20,'bold'),textvariable=Pancakes,bd=6,width=8,bg="lightgreen")
entry_cookies=Entry(f1,font=("aria",20,'bold'),textvariable=Cookies,bd=6,width=8,bg="lightgreen")
entry_milk=Entry(f1,font=("aria",20,'bold'),textvariable=Milk,bd=6,width=8,bg="lightgreen")
entry_coffee=Entry(f1,font=("aria",20,'bold'),textvariable=Coffee,bd=6,width=8,bg="lightgreen")
entry_juice=Entry(f1,font=("aria",20,'bold'),textvariable=Juice,bd=6,width=8,bg="lightgreen")
entry_tea=Entry(f1,font=("aria",20,'bold'),textvariable=Tea,bd=6,width=8,bg="lightgreen")
entry_eggs=Entry(f1,font=("aria",20,'bold'),textvariable=Eggs,bd=6,width=8,bg="lightgreen")

entry_pancakes.grid(row=1,column=1)
entry_cookies.grid(row=2,column=1)
entry_milk.grid(row=3,column=1)
entry_coffee.grid(row=4,column=1)
entry_juice.grid(row=5,column=1)
entry_tea.grid(row=6,column=1)
entry_eggs.grid(row=7,column=1)
#Buttons
btn_reset=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,'bold'),width=10,text="Reset",command=Reset)
btn_reset.grid(row=8,column=0)

btn_total=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,'bold'),width=10,text="Total",command=Total)
btn_total.grid(row=8,column=1)


root.mainloop()
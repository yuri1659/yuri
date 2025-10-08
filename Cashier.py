from tkinter import *
root=Tk()
root.geometry("1500x800")
root.title("Máy tính tiền")
root.resizable(False,False)
def Reset():
    entry_Bia.delete(0,END)
    entry_Đậu_tẩm_hành_rán_ròn.delete(0,END)
    entry_Dồi.delete(0,END)
    entry_Chả_cá_nhái.delete(0,END)
    entry_Chả_ốc.delete(0,END) 
    entry_Chân_gà.delete(0,END) 
    entry_Mì_xào.delete(0,END) 
    entry_Mực_nướng.delete(0,END) 
    entry_Cá_chỉ_vàng_bò.delete(0,END) 
    entry_Khoai_tây_chiên.delete(0,END) 
    entry_Nem_chua_rán.delete(0,END) 
    entry_Nem_phùng.delete(0,END) 
    entry_Nem_chua.delete(0,END) 
    entry_Rau_muống_cải_chíp_xào_tỏi.delete(0,END) 
    entry_Rau_muống_cải_chíp_xào_bò.delete(0,END) 
    entry_Lạp_sườn.delete(0,END)
    entry_Bia_cốc.delete(0,END)
    entry_Giò.delete(0,END)
    totalcost=0
    string_bill=str(totalcost),"VNĐ"
    Tổng.set(string_bill)
    

def Total():
    try:a1=int(Bia.get())
    except: a1 = 0

    try:a2=int(Đậu_tẩm_hành_rán_ròn.get())
    except: a2 = 0

    try:a3=int(Dồi.get())
    except: a3 = 0

    try:a4=int(Chả_cá_nhái.get())
    except: a4 = 0

    try:a5=int(Chả_ốc.get())
    except: a5 = 0

    try:a6=int(Chân_gà.get())
    except: a6 = 0

    try:a7=int(Mì_xào.get())
    except: a7 = 0

    try:a8=int(Mực_nướng.get())
    except: a8 = 0

    try:a9=int(Cá_chỉ_vàng_bò.get())
    except: a9 = 0

    try:a10=int(Khoai_tây_chiên.get())
    except: a10 = 0

    try:a11=int(Nem_chua_rán.get())
    except: a11 = 0

    try:a12=int(Nem_phùng.get())
    except: a12 = 0

    try:a13=int(Nem_chua.get())
    except: a13 = 0

    try:a14=int(Rau_muống_cải_chíp_xào_tỏi.get())
    except: a14 = 0

    try:a15=int(Rau_muống_cải_chíp_xào_bò.get())
    except: a15 = 0

    try:a16=int(Lạp_sườn.get())
    except: a16 = 0

    try:a17=int(Giò.get())
    except: a17 = 0

    try:a18=int(Bia_cốc.get())
    except: a18 = 0

    c1=60*a1
    c2=60*a2
    c3=100*a3
    c4=100*a4
    c5=120*a5
    c6=130*a6
    c7=100*a7
    c8=130*a8
    c9=7*a9
    c10=60*a10
    c11=6*a11
    c12=20*a12
    c13=5*a13
    c14=60*a14
    c15=100*a15
    c16=50*a16
    c17=10*a17
    c18=12*a18
    lbl_Tổng=Label(f2,font=('aria',20,'bold'),text="Tổng",width=16,fg="lightyellow",bg="black")
    lbl_Tổng.place(x=50,y=120)
    entry_Tổng=Entry(f2,font=('aria',20,'bold'),textvariable=Tổng,bd=6,width=15,bg="lightgreen")
    entry_Tổng.place(x=70,y=200)

    totalcost=c1+c2+c3+c4+c5+c6+c7+c8+c9+c10+c11+c12+c13+c14+c15+c16+c17+c18
    string_bill=str('%.3f' %totalcost),"VNĐ"
    Tổng.set(string_bill)

    
    
    
Label(text="BIA BÀ BÁT", bg="black",fg="yellow",font=("Times New Roman",33),width="300",height="2").pack()
#MENU CARD"
f=Frame(root,bg="yellow",highlightbackground="black",highlightthickness=1,width=380,height=660)
f.place(x=10,y=118)

Label(f,text="Menu",font=('Gabriola',40,"bold"), fg="black", bg="yellow").place(x=80)

Label(f,font=("Times New Roman",15,'bold'),text="Bia(1,5 lít).......60k/chai",fg="black",bg="yellow").place(x=10,y=80)
Label(f,font=("Times New Roman",15,'bold'),text="Đậu tẩm hành,Đậu rán giòn.....60k/đĩa",fg="black",bg="yellow").place(x=10,y=110)
Label(f,font=("Times New Roman",15,'bold'),text="Dồi sụn.....100k/đĩa",fg="black",bg="yellow").place(x=10,y=140)
Label(f,font=("Times New Roman",15,'bold'),text="Chả cá.....100k/đĩa",fg="black",bg="yellow").place(x=10,y=170)
Label(f,font=("Times New Roman",15,'bold'),text="Chả nhái.....100k/đĩa",fg="black",bg="yellow").place(x=10,y=200)
Label(f,font=("Times New Roman",15,'bold'),text="Chả ốc.....120k/đĩa",fg="black",bg="yellow").place(x=10,y=230)
Label(f,font=("Times New Roman",15,'bold'),text="Chân gà rút xương sốt thái....130k/đĩa",fg="black",bg="yellow").place(x=10,y=260)
Label(f,font=("Times New Roman",15,'bold'),text="Mì xào.....100k/đĩa",fg="black",bg="yellow").place(x=10,y=290)
Label(f,font=("Times New Roman",15,'bold'),text="Lạp sườn.......50k/đĩa",fg="black",bg="yellow").place(x=10,y=320)
Label(f,font=("Times New Roman",15,'bold'),text="Mực nướng.......130k/con",fg="black",bg="yellow").place(x=10,y=350)
Label(f,font=("Times New Roman",15,'bold'),text="Cá bò,cá chỉ vàng.......7k/con",fg="black",bg="yellow").place(x=10,y=380)
Label(f,font=("Times New Roman",15,'bold'),text="Nem chua rán.......6k/cái",fg="black",bg="yellow").place(x=10,y=410)
Label(f,font=("Times New Roman",15,'bold'),text="Khoai tây chiên.......60k/đĩa",fg="black",bg="yellow").place(x=10,y=440)
Label(f,font=("Times New Roman",15,'bold'),text="Rau(muống,cải chíp) xào tỏi.......60k/đĩa",fg="black",bg="yellow").place(x=10,y=470)
Label(f,font=("Times New Roman",15,'bold'),text="Rau(muống,cải chíp) xào bò.......100k/đĩa",fg="black",bg="yellow").place(x=10,y=500)
Label(f,font=("Times New Roman",15,'bold'),text="Nem phùng.......20k/cái",fg="black",bg="yellow").place(x=10,y=530)
Label(f,font=("Times New Roman",15,'bold'),text="Nem chua.......5k/cái",fg="black",bg="yellow").place(x=10,y=560)
Label(f,font=("Times New Roman",15,'bold'),text="Bia hơi.......12k/cốc",fg="black",bg="yellow").place(x=10,y=590)
Label(f,font=("Times New Roman",15,'bold'),text="Giò.......10k/cái",fg="black",bg="yellow").place(x=10,y=620)


#BILL
f2=Frame(root,bg="lightyellow",highlightbackground="black",highlightthickness=1,width=380,height=660)
f2.place(x=1100,y=120)
Bill=Label(f2,text="Hóa Đơn",font=('calibri',20),bg="lightyellow")
Bill.place(x=130,y=10)

#ENTRY WORK"
f1=Frame(root,bd=5,height=660,width=380,relief=RAISED)
f1.pack()
Bia=StringVar()
Đậu_tẩm_hành_rán_ròn=StringVar()
Dồi=StringVar()
Chả_cá_nhái =StringVar()
Chả_ốc = StringVar()
Chân_gà = StringVar()
Mì_xào = StringVar()
Mực_nướng = StringVar()
Cá_chỉ_vàng_bò = StringVar()
Khoai_tây_chiên = StringVar()
Nem_chua_rán = StringVar()
Nem_phùng = StringVar()
Nem_chua = StringVar()
Rau_muống_cải_chíp_xào_tỏi = StringVar()
Rau_muống_cải_chíp_xào_bò = StringVar()
Lạp_sườn = StringVar()
Bia_cốc = StringVar()
Giò = StringVar()
Tổng = StringVar()

#Label"
lbl_Bia=Label(f1,font=("Times New Roman",20,"bold"),text="Bia(1,5 lít)",width=12,fg="blue4")
lbl_Đậu_tẩm_hành_rán_ròn=Label(f1,font=("Times New Roman",20,"bold"),text="Đậu",width=12,fg="blue4")
lbl_Dồi=Label(f1,font=("Times New Roman",20,"bold"),text="Dồi sụn",width=12,fg="blue4")
lbl_Chả_cá_nhái=Label(f1,font=("Times New Roman",20,"bold"),text="Chả(cá,nhái)",width=12,fg="blue4")
lbl_Chả_ốc=Label(f1,font=("Times New Roman",20,"bold"),text="Chả ốc",width=12,fg="blue4")
lbl_Chân_gà=Label(f1,font=("Times New Roman",20,"bold"),text="Chân gà",width=12,fg="blue4")
lbl_Mì_xào=Label(f1,font=("Times New Roman",20,"bold"),text="Mì xào",width=12,fg="blue4")
lbl_Mực_nướng=Label(f1,font=("Times New Roman",20,"bold"),text="Mực",width=12,fg="blue4")
lbl_Cá_chỉ_vàng_bò=Label(f1,font=("Times New Roman",20,"bold"),text="Cá(chỉ vàng,bò)",width=12,fg="blue4")
lbl_Khoai_tây_chiên=Label(f1,font=("Times New Roman",20,"bold"),text="Khoai tây",width=12,fg="blue4")
lbl_Nem_chua_rán=Label(f1,font=("Times New Roman",20,"bold"),text="Nem chua rán",width=12,fg="blue4")
lbl_Nem_phùng=Label(f1,font=("Times New Roman",20,"bold"),text="Nem phùng",width=12,fg="blue4")
lbl_Nem_chua=Label(f1,font=("Times New Roman",20,"bold"),text="Nem chua",width=12,fg="blue4")
lbl_Rau_muống_cải_chíp_xào_tỏi=Label(f1,font=("Times New Roman",20,"bold"),text="Rau(xào tỏi)",width=12,fg="blue4")
lbl_Rau_muống_cải_chíp_xào_bò=Label(f1,font=("Times New Roman",20,"bold"),text="Rau(xào bò)",width=12,fg="blue4")
lbl_Lạp_sườn=Label(f1,font=("Times New Roman",20,"bold"),text="Lạp sườn",width=12,fg="blue4")
lbl_Bia_cốc=Label(f1,font=("Times New Roman",20,"bold"),text="Bia",width=12,fg="blue4")
lbl_Giò=Label(f1,font=("Times New Roman",20,"bold"),text="Giò",width=12,fg="blue4")

lbl_Bia.grid(row=1,column=0)
lbl_Đậu_tẩm_hành_rán_ròn.grid(row=2,column=0)
lbl_Dồi.grid(row=3,column=0)
lbl_Chả_cá_nhái.grid(row=4,column=0)
lbl_Chả_ốc.grid(row=5,column=0)
lbl_Chân_gà.grid(row=6,column=0)
lbl_Mì_xào.grid(row=7,column=0)
lbl_Mực_nướng.grid(row=8,column=0)
lbl_Bia_cốc.grid(row=9,column=0)
lbl_Cá_chỉ_vàng_bò.grid(row=1,column=4)
lbl_Khoai_tây_chiên.grid(row=2,column=4)
lbl_Nem_chua_rán.grid(row=3,column=4)
lbl_Nem_phùng.grid(row=4,column=4)
lbl_Nem_chua.grid(row=5,column=4)
lbl_Rau_muống_cải_chíp_xào_tỏi.grid(row=6,column=4)
lbl_Rau_muống_cải_chíp_xào_bò.grid(row=7,column=4)
lbl_Lạp_sườn.grid(row=8,column=4)
lbl_Giò.grid(row=9,column=4)

#Entry"

entry_Bia=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Bia,bd=6,width=8,bg="lightpink")
entry_Đậu_tẩm_hành_rán_ròn=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Đậu_tẩm_hành_rán_ròn,bd=6,width=8,bg="lightpink")
entry_Dồi=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Dồi,bd=6,width=8,bg="lightpink")
entry_Chả_cá_nhái=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Chả_cá_nhái,bd=6,width=8,bg="lightpink")
entry_Chả_ốc=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Chả_ốc,bd=6,width=8,bg="lightpink")
entry_Chân_gà=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Chân_gà,bd=6,width=8,bg="lightpink")
entry_Mì_xào=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Mì_xào,bd=6,width=8,bg="lightpink")
entry_Mực_nướng=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Mực_nướng,bd=6,width=8,bg="lightpink")
entry_Cá_chỉ_vàng_bò=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Cá_chỉ_vàng_bò,bd=6,width=8,bg="lightpink")
entry_Khoai_tây_chiên=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Khoai_tây_chiên,bd=6,width=8,bg="lightpink")
entry_Nem_chua_rán=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Nem_chua_rán,bd=6,width=8,bg="lightpink")
entry_Nem_phùng=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Nem_phùng,bd=6,width=8,bg="lightpink")
entry_Nem_chua=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Nem_chua,bd=6,width=8,bg="lightpink")
entry_Rau_muống_cải_chíp_xào_tỏi=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Rau_muống_cải_chíp_xào_tỏi,bd=6,width=8,bg="lightpink")
entry_Rau_muống_cải_chíp_xào_bò=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Rau_muống_cải_chíp_xào_bò,bd=6,width=8,bg="lightpink")
entry_Lạp_sườn=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Lạp_sườn,bd=6,width=8,bg="lightpink")
entry_Bia_cốc=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Bia_cốc,bd=6,width=8,bg="lightpink")
entry_Giò=Entry(f1,font=("Times New Roman",20,"bold"),textvariable=Giò,bd=6,width=8,bg="lightpink")

entry_Bia.grid(row=1, column=3)
entry_Đậu_tẩm_hành_rán_ròn.grid(row=2, column=3)
entry_Dồi.grid(row=3, column=3)
entry_Chả_cá_nhái.grid(row=4, column=3)
entry_Chả_ốc.grid(row=5, column=3)
entry_Chân_gà.grid(row=6, column=3)
entry_Mì_xào.grid(row=7, column=3)
entry_Mực_nướng.grid(row=8, column=3)
entry_Bia_cốc.grid(row=9,column=3)
entry_Cá_chỉ_vàng_bò.grid(row=1, column=7)
entry_Khoai_tây_chiên.grid(row=2, column=7)
entry_Nem_chua_rán.grid(row=3, column=7)
entry_Nem_phùng.grid(row=4, column=7)
entry_Nem_chua.grid(row=5, column=7)
entry_Rau_muống_cải_chíp_xào_tỏi.grid(row=6, column=7)
entry_Rau_muống_cải_chíp_xào_bò.grid(row=7, column=7)
entry_Lạp_sườn.grid(row=8, column=7)
entry_Giò.grid(row=9,column=7)


#Button
btn_reset=Button(f1,bd=5,fg="black",bg="lightblue",font=("ariel",16,'bold'),width=10,text="Reset",command=Reset)
btn_reset.grid(row=10,column=0)
btn_Tổng=Button(f1,bd=5,fg="black",bg="lightgreen",font=("ariel",16,'bold'),width=10,text="Tổng",command=Total)
btn_Tổng.grid(row=10,column=3)



root.mainloop()

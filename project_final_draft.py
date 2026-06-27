from tkinter import *
from tkinter import messagebox
import random, tempfile, smtplib
from random import randint
import os


total_cost_list = []
total_tax_list = []
bill_dict = {}

#MAIN BILL WINDOW
def main():
    global name_entry, phno_entry, email_entry
    bw = Tk()
    bw.geometry("1280x720")
    bw.title("BILLING WINDOW")
    h1 = Label(bw, text="---------- X-MART SELF BILLING COUNTER ----------", font=('arial black', 35, 'bold'), bd=15, relief=RIDGE,
               bg="pale violet red", fg="black")
    h1.pack(fill=X, pady=10)

    # CUSTOMER DETAILS ENTRY(H-2)
    h2cd = LabelFrame(bw, text='Customer Details', font=('arial black', 12, 'bold'), relief=GROOVE,
                      background='light pink', fg='black', bd=10, pady=5)
    name = Label(h2cd, text=
                 'Name', bg='pale violet red', fg='black', font=('verdana', 15, 'bold'))
    h2cd.pack(fill=X)
    name.grid(row=0, column=1, pady=10, padx=20)
    name_entry = Entry(h2cd, bd=3, font=('arial black', 13), width=15)
    name_entry.grid(row=0, column=2, padx=20)
    phno = Label(h2cd, text='Phone Number', bg='pale violet red', fg='black', font=('verdana', 15, 'bold'))
    phno.grid(row=0, column=3, padx=20)
    phno_entry = Entry(h2cd, bd=3, font=('arial black', 13), width=15)
    phno_entry.grid(row=0, column=4, padx=20)
    email_label = Label(h2cd, text="Email", bg='pale violet red', fg='black', font=('verdana', 15, 'bold'))
    email_label.grid(row=0, column=5, padx=20)
    email_entry = Entry(h2cd, bd=3, font=('arial black', 13), width=30)
    email_entry.grid(row=0, column=6, padx=20)

    # ITEM ENTRY DETAILS(H-3)
    h3id = LabelFrame(bw, text="Enter Items", font=('arial black', 12, 'bold'), relief=GROOVE, background='pink',
                      fg='black', bd=15, pady=5)
    h3id.pack(fill=X, pady=5)
    option_dict = {
    "SPRITE":20,
    "MAAZA":10,
    "MAGGI":15,
    "APPLE":110,
    "OATS":45,
    "COCUNUT OIL":60,
    "SUNFLOWER OIL":180,
    "SHAMPOO":65,
    "SOAP":15,
    "TOOTHPASTE":35,
    "LAYS":10,
    "TOMATO":80,
    "POTATO":40,
    "SPINACH":10,
    "WATERMELON":50,
    "EGGS(DOZEN)":60,
    "DIARY MILK":25,
    "KINDER JOY":30,
    "WATER BOTTLE":10,

    }
    options = StringVar(h3id)
    options.set("SELECT")

    #TO SHOW SELECTED ITEM COST
    def show_item_cost(*args): 
        for i, j in option_dict.items():
            if i == options.get():
                item_cost_label.configure(text=str(j)+" Rs")

    #TO SHOW 
    def show_tot(*args):  
        for i, j in option_dict.items():
            if i == options.get():
                t = item_quantity_entry.get()
                c = int(t) * int(j)
                total_cost_disp_label.configure(text=f'{c} Rs')
                totx = int(j) * (6 / 100) * int(t)
                total_tax_disp_label.config(text="%0.3f Rs" % totx)

    def add_item(*args):

        for i, j in option_dict.items():
            if i == options.get():
                t = item_quantity_entry.get()
                tc = int(t) * int(j)
                tt = int(j) * (6 / 100) * int(t)
                total_cost_list.append(tc)
                total_tax_list.append(tt)
                bill_dict[i] = {"quantity": int(t), "total cost": tc}
                options.set("SELECT")
                item_cost_label.config(text="      ")
                item_quantity_entry.config(text="      ")
                total_cost_disp_label.config(text="      ")
                total_tax_disp_label.config(text="      ")

    def disp_tot():
        amt_to_be_paid = sum(total_cost_list) + sum(total_tax_list)
        total_disp_label.config(text=f"{amt_to_be_paid} Rs")

    options.trace('w', show_item_cost)
    item_name_label = Label(h3id, text="Select Item", bg='pale violet red', fg='black',
                            font=('arial black', 13, 'bold'))
    item_name_label.grid(row=0, column=1, padx=20)
    item_name = OptionMenu(h3id, options, *option_dict)
    item_name.config(font=('arial black', 10, 'bold'), relief=GROOVE, width=12)
    item_name.grid(row=0, column=2, padx=20)
    item_cost = Label(h3id, text="Cost Per Litre/Kg/Piece", bg='pale violet red', fg='black',
                      font=('arial black', 13, 'bold'), width=20)
    item_cost.grid(row=0, column=3, padx=12, pady=8)
    item_cost_label = Label(h3id, bd=5, font=('algerian', 13), width=13)
    item_cost_label.grid(row=0, column=4, padx=20)
    item_quantity = Label(h3id, text='Quantity', bg='pale violet red', fg='black', font=('arial black', 13, 'bold'))
    item_quantity.grid(row=0, column=5, padx=15)
    item_quantity_entry = Spinbox(h3id, bd=3, from_=0, to=100, width=7, font=('verdana', 13, 'bold'))
    item_quantity_entry.grid(row=0, column=6, padx=15)
    crs_ref_label = Label(h3id, text="\n\tTO ADD THE ITEM TO CART PRESS 'OK'", bg='pink', fg='maroon3',
                          font=('arial black', 10, 'bold'))
    crs_ref_label.grid(row=1, column=3)
    b1 = Button(h3id, text="OK", bg='VioletRed4', fg='white', font=('comic sans', 15, 'bold'), relief=GROOVE,
                command=show_tot, height=1)
    b1.grid(row=1, column=4, padx=10, pady=15)
    total_cost_label = Label(h3id, text="TOTAL COST", bg='pink', fg='black', font=('arial black', 14, 'bold'), width=10)
    total_cost_label.grid(row=2, column=2, padx=5, pady=28)
    total_cost_disp_label = Label(h3id, bd=3, font=('algerian', 13), width=17)
    total_cost_disp_label.grid(row=2, column=3, padx=5)
    total_tax_label = Label(h3id, text="TOTAL TAX", bg='pink', fg='black', font=('arial black', 14, 'bold'), width=9)
    total_tax_disp_label = Label(h3id, bd=3, font=('algerian', 13), width=10)
    total_tax_label.grid(row=2, column=4, padx=5)
    total_tax_disp_label.grid(row=2, column=5, padx=5)

    # ADD ITEM BUTTON
    additem = Button(h3id, text="ADD ITEM\nTO BILL", bg='VioletRed4', fg='white', font=('arial black', 10, 'bold'),
                     relief=GROOVE, width=12, command=add_item)
    additem.grid(row=3, column=3)
    finish_entry = Button(h3id, text="PROCEED TO\nBILLING", bg='VioletRed4', fg='white',
                          font=('arial black', 10, 'bold'), relief=GROOVE, width=12, command=disp_tot)
    finish_entry.grid(row=3, column=4)

    # TOTAL-DISPLAY
    tot = LabelFrame(bw, text="Billing Options", relief=GROOVE, background='pink', fg='black', bd=18, pady=5,
                     font=('arial black', 12, 'bold'))
    tot.pack(fill=X, pady=5)
    total = Label(tot, text="TOTAL AMOUNT TO BE PAID(IN RUPEES)", bg='pale violet red', fg='black',
                  font=('arial back', 14, 'bold'), relief=GROOVE)
    total.pack(pady=5)
    total_disp_label = Label(tot, text="0 Rs", fg="black", font=('comic sans', 15, 'bold'), relief=GROOVE)
    total_disp_label.pack(pady=5)

    # BILLING OPTIONS FRAME
    bof = Frame(tot,bg='pink')
    bof.pack(fill=X, pady=2)
    search = Button(bof, text="SEARCH BILL", bg='VioletRed4', fg='white', font=('comic sans', 10, 'bold'),
                    width=12, command=bill_search_win)
    generate_bill = Button(bof, text="GENERATE BILL\nAND DISPLAY", bg='VioletRed4', fg='white',
                           font=('comic sans', 10, 'bold'), relief=GROOVE, width=15, command=bill_window)
    send_to_email = Button(bof, text="GENERATE BILL\nAND SEND TO EMAIL", bg='VioletRed4', fg='white',
                           font=('comic sans', 10, 'bold'), relief=GROOVE, width=20, command=send_email)
    exit_ = Button(bof, text="EXIT", bg='VioletRed4', fg='white', font=('comic sans', 17, 'bold'), relief=GROOVE, width=8,
                   command=bw.destroy)
    search.grid(row=0, column=3, padx=80)
    generate_bill.grid(row=0, column=4, padx=80)
    send_to_email.grid(row=0, column=5, padx=80)
    exit_.grid(row=0, column=6, padx=80)

    bw.mainloop()

#TO GENERATE RANDOM NUMBER
billnum = random.randint(1000, 10000)


def bill_window():
    if name_entry.get() == "" or phno_entry.get() == "":
        messagebox.showerror("ERROR", "FILL CUSTOMER DETAILS")
    elif sum(total_cost_list) == 0:
        messagebox.showerror("INVALID BILLING", "NO PRODECT PURCHASED")
    else:
        def save():
            res = messagebox.askyesno("CONFIRM", "WOULD YOU LIKE TO SAVE THE FILE")
            if res:
                bill_cont = text.get(1.0, END)
                fp = open(f"bills/{billnum}.txt", "w")
                fp.write(bill_cont)
                fp.close()
                messagebox.showinfo("SAVED", f"Bill with bill number {billnum} is saved")
                

        def print():
                file = tempfile.mktemp(".txt")
                open(file, "w").write(text.get(0.0, END))
                if os.startfile(file, "print"):
                    messagebox.showinfo("SUCCESS", f"bill with bill number {billnum} has been printed")
                else:   
                    messagebox.showerror("ABORTED","PRINTING CANCELLED")
            

        bill = Tk()
        bill.geometry("510x550")
        bill_frame = Frame(bill)
        bill_frame.pack()
        scrollbar = Scrollbar(bill_frame, orient=VERTICAL)
        scrollbar.pack(side=RIGHT, fill=Y)
        bill_label = Label(bill_frame, text="BILL", font=("times new roman", 8, "bold"), bd=8, relief=GROOVE)
        text = Text(bill_frame, height=30, width=60, yscrollcommand=scrollbar.set, bg="grey82")
        bill_label.pack(fill=X)
        text.pack()
        scrollbar.config(command=text.yview)
        text.insert(END, '\t\t      X-MART WELCOMES YOU\n\n')
        text.insert(END, f"   Bill number: {billnum}\n")
        text.insert(END, f"   Customer name: {name_entry.get()}\n")
        text.insert(END, f"   Phone Number: {phno_entry.get()}\n")
        text.insert(END, '============================================================\n')
        text.insert(END, 'ITEM NAME\t\t\tQUANTITY\t\t\tTOTAL COST\n')
        text.insert(END, '============================================================\n')
        for i in bill_dict.keys():
            item_name = i
            Quntity = bill_dict[i]["quantity"]
            Tot_cst = bill_dict[i]["total cost"]
            text.insert(END, f"   {item_name}\t\t\t{Quntity}\t\t\t{Tot_cst} Rs\n")
        text.insert(END, '============================================================\n\n')
        text.insert(END, f'TOTAL COST OF ITEMS\t\t\t\t\t\t{sum(total_cost_list)} Rs\n')
        text.insert(END, 'TOTAL TAX OF ITEMS\t\t\t\t\t\t%0.2f Rs\n\n' % (sum(total_tax_list)))
        text.insert(END, '**----------------------------------------------**\n\n')
        text.insert(END, f"TOTAL COST OF PRODUCTS\t\t\t\t\t\t{sum(total_cost_list) + sum(total_tax_list)} Rs\n\n")
        text.insert(END, '\t\t    THANK YOU FOR USING\n\t\t       OUR SERVICES')
        btn = Frame(bill, bg="grey82")
        btn.pack(fill=X)
        b1 = Button(btn, text="SAVE", font=("times new roman", 12, "bold"), bg="blue", fg="white", command=save)
        b1.grid(row=0, column=1, padx=110)
        b2 = Button(btn, text="PRINT", font=("times new roman", 12, "bold"), bg="blue", fg="white", command=print)
        b2.grid(row=0, column=2, padx=40)
        mainloop()


def bill_search_win():
    def search():
        for i in os.listdir('bills/'):
            if i.split(".")[0] == bill_srch_entry.get():
                f = open(f'bills/{i}', "r")
                for data in f:
                    text2.insert(END, data)
                f.close()
                break
        else:
            messagebox.showerror("ERROR", "INVALID BILL NUMBER")

    bill_srch = Tk()
    bill_srch.geometry("510x550")
    bill_srch_frame = Frame(bill_srch, bg="grey20")
    bill_srch_frame.pack(fill=X)
    scrollbar = Scrollbar(bill_srch, orient=VERTICAL)
    scrollbar.pack(side=RIGHT, fill=Y)
    bill_srch_label = Label(bill_srch_frame, text="ENTER THE BILL NO.", font=("times new roman", 10, "bold"), bd=8,
                            relief=GROOVE, bg="sky blue")
    bill_srch_entry = Entry(bill_srch_frame, font=("times new roman", 10, "bold"), bd=8, relief=GROOVE)
    bill_srch_btn = Button(bill_srch_frame, text="search", font=("times new roman", 10, "bold"), bd=8, relief=GROOVE,
                           bg="sky blue", command=search)
    text2 = Text(bill_srch, height=30, width=60, yscrollcommand=scrollbar.set, bg="grey82")
    bill_srch_label.grid(row=0, column=1, padx=30)
    bill_srch_entry.grid(row=0, column=2, padx=20)
    bill_srch_btn.grid(row=0, column=3, padx=20)
    text2.pack()

    bill_srch.mainloop()


def send_email():
    if name_entry.get() == "" or phno_entry.get() == "":
        messagebox.showerror("ERROR", "FILL CUSTOMER DETAILS")
    elif sum(total_cost_list) == 0:
        messagebox.showerror("INVALID BILLING", "NO PRODECT PURCHASED")
    else:

        def save():
            res = messagebox.askyesno("CONFIRM", "WOULD YOU LIKE TO SAVE THE FILE")
            if res:
                bill_cont = text.get(1.0, END)
                fp = open(f"bills/{billnum}.txt", "w")
                fp.write(bill_cont)
                fp.close()
                messagebox.showinfo("SAVED", f"Bill with bill number {billnum} is saved")
                bill.destroy

        def send():
            try:
                ob = smtplib.SMTP("smtp.gmail.com", 587)
                ob.starttls()
                ob.login("billing.xmart@gmail.com", "yqrovwzvbmxlwblg")
                message = text.get(1.0, END)
                x = email_entry.get()
                ob.sendmail("sandyarun154@gmail.com", x, message)
                ob.quit()
                messagebox.showinfo("Success", "Email sent successfully")
                bill.destroy
            except:
                messagebox.showerror("ERROR", "CANNOT SEND EMAIL")
                bill.destroy
        global bill
        bill = Tk()
        bill.geometry("510x550")
        bill_frame = Frame(bill)
        bill_frame.pack()
        scrollbar = Scrollbar(bill_frame, orient=VERTICAL)
        scrollbar.pack(side=RIGHT, fill=Y)
        bill_label = Label(bill_frame, text="BILL", font=("times new roman", 8, "bold"), bd=8, relief=GROOVE)
        text = Text(bill_frame, height=30, width=60, yscrollcommand=scrollbar.set, bg="grey82")
        bill_label.pack(fill=X)
        text.pack()
        scrollbar.config(command=text.yview)
        text.insert(END, '\t\t      X-MART WELCOMES YOU\n\n')
        text.insert(END, f"   Bill number: {billnum}\n")
        text.insert(END, f"   Customer name: {name_entry.get()}\n")
        text.insert(END, f"   Phone Number: {phno_entry.get()}\n")
        text.insert(END, '============================================================\n')
        text.insert(END, 'ITEM NAME\t\t\tQUANTITY\t\t\tTOTAL COST\n')
        text.insert(END, '============================================================\n')
        for i in bill_dict.keys():
            item_name = i
            Quntity = bill_dict[i]["quantity"]
            Tot_cst = bill_dict[i]["total cost"]
            text.insert(END, f"   {item_name}\t\t\t{Quntity}\t\t\t{Tot_cst} Rs\n")
        text.insert(END, '============================================================\n\n')
        text.insert(END, f'TOTAL COST OF ITEMS\t\t\t\t\t\t{sum(total_cost_list)} Rs\n')
        text.insert(END, 'TOTAL TAX OF ITEMS\t\t\t\t\t\t%0.2f Rs\n\n' % (sum(total_tax_list)))
        text.insert(END, '**----------------------------------------------**\n\n')
        text.insert(END, f"TOTAL COST OF PRODUCTS\t\t\t\t\t\t{sum(total_cost_list) + sum(total_tax_list)} Rs\n\n")
        text.insert(END, '\t\t    THANK YOU FOR USING\n\t\t       OUR SERVICES')
        btn = Frame(bill, bg="grey82")
        btn.pack(fill=X)
        b1 = Button(btn, text="SAVE", font=("times new roman", 12, "bold"), bg="blue", fg="white", command=save)
        b1.grid(row=0, column=1, padx=110)
        b2 = Button(btn, text="SEND TO EMAIL", font=("times new roman", 12, "bold"), bg="blue", fg="white",
                    command=send)
        b2.grid(row=0, column=2, padx=40)
        mainloop()


def wel_win():
    def admin_log():
        ad_win=Tk()
        ad_win.title("ADMIN LOGIN PAGE")
        ad_win.geometry("500x500")
        ad_win.configure(bg="grey20")
        f1=Frame(ad_win,bg="grey20")
        user_id=Label(f1,text="USER ID",bg="green yellow",fg="black", font=('arial black', 13))
        user_id.grid(row=0,column=0,padx=20,pady=10)
        user_id_entry=Entry(f1,bd=3, font=('arial black', 13), width=15)
        user_id_entry.grid(row=0,column=1,padx=20)
        f1.pack()
        mainloop()
    def admin_regis():
        otp=random.randint(100001,999999)
        def send_otp():
            try:
                ob = smtplib.SMTP("smtp.gmail.com", 587)
                ob.starttls()
                ob.login("billing.xmart@gmail.com", "yqrovwzvbmxlwblg")
                message = f"Dear employee,\nYour OTP for your registration is {otp}.\nPlease do not share this OTP with anyone."
                x = employee_email_entry.get()
                ob.sendmail("snadyarun154@gmail.com", x, message)
                ob.quit()
                otp=random.randint(100001,999999)
                messagebox.showinfo("Success", "OTP sent successfully")
            except:
                messagebox.showerror("ERROR", "CANNOT SEND OTP!!!!")
        def verify():
            try:
                if otp==int(otp_entry.get()):
                    emp_cred={}
                    emp_cred["name"]=employee_email_entry.get()
                    emp_cred["ID"]=employee_id_entry.get()
                    emp_cred["email"]=employee_email_entry.get()
                    messagebox.showinfo("SUCCESS","YOUR OTP HAS BEEN VERIFIED")
                    em_reg.destroy()
                else:
                    messagebox.showerror("ERROR","INVALID OTP.\nENTER VALID OTP")
            except:
                messagebox.showerror("ERROR","SOMETHING WENT WRONG\nTRY AGAIN")

        em_reg=Tk()
        em_reg.title("EMPLOYEE REGISTRATION PAGE")
        em_reg.geometry("500x500")
        em_reg.configure(bg="grey20")
        f1=Frame(em_reg,bg="grey20")
        employee_name=Label(f1,text="ENTER NAME",bg="green yellow",fg="black", font=('arial black', 13))
        employee_name.grid(row=0,column=0,padx=20,pady=10)
        employee_name_entry=Entry(f1,bd=3, font=('arial black', 13), width=15)
        employee_name_entry.grid(row=0,column=1,padx=20)
        employee_id=Label(f1,text="ENTER ID No.",bg="green yellow",fg="black", font=('arial black', 13))
        employee_id.grid(row=1,column=0,padx=20,pady=10)
        employee_id_entry=Entry(f1,bd=3, font=('arial black', 13), width=15)
        employee_id_entry.grid(row=1,column=1,padx=20)
        employee_email=Label(f1,text="ENTER EMAIL-ID",bg="green yellow",fg="black", font=('arial black', 11))
        employee_email.grid(row=2,column=0,padx=20,pady=8)
        employee_email_entry=Entry(f1,bd=3, font=('arial black', 11), width=29)
        employee_email_entry.grid(row=2,column=1,padx=7)
        otp_label=Label(em_reg,text="CLICK 'OK' TO SEND OTP TO EMAIL",bg="green yellow",fg="black", font=('arial black', 16))
        b1=Button(em_reg, text="OK", bg='red', fg='black', font=('comic sans', 15, 'bold'), relief=GROOVE, height=1,command=send_otp)
        f1.pack()
        otp_label.pack(pady=30)
        b1.pack()
        f2=Frame(em_reg,bg="grey20")
        otp_label_2=Label(f2,text="ENTER OTP",bg="green yellow",fg="black", font=('arial black', 16))
        otp_label_2.grid(row=0,column=0,pady=30)
        otp_entry=Entry(f2,bd=3, font=('arial black', 13), width=15)
        otp_entry.grid(row=0,column=1,padx=20)
        f2.pack()   
        b2=Button(em_reg,text="VERIFY", bg='red', fg='black', font=('comic sans', 15, 'bold'), relief=GROOVE, height=1,command=verify)
        b2.pack()
        mainloop()
    root = Tk()
    root.geometry("630x500")
    root.title("WELCOME")
    root.configure(bg='black')
    l1 = Label(root, text="X-Mart", font=("copperplate gothic bold", 40, "bold"), bg='black', fg='red', bd=10,
               relief=RIDGE, pady=20, width=8)
    l1.pack(pady=10)
    l = Label(root, text="Welcome to X-Mart", font=("copperplate gothic bold", 40, "bold"), bg='black', fg='red',
              pady=20)
    l.pack()
    l2 = Label(root, text="WOULD YOU LIKE TO START BILLING?", font=("copperplate gothic bold", 20, "bold"), bg='black',
               fg='red', pady=20)
    l2.pack()
    l3 = Label(root, text="TO START BILLING PRESS PROCEED", font=("copperplate gothic bold", 20, "bold"), bg='black',
               fg='red', pady=20)
    l3.pack()
    bf=Frame(root,bg="black")
    bf.pack()
    b1 = Button(bf, text="PROCEED", font=("comic sans", 10, "bold"), fg='white', bg='black', bd=5, relief=RIDGE,
                command=main)
    b1.grid(row=0,column=0,padx=20)
    b2=Button(bf,text="ADMIN LOGIN", font=("comic sans", 10, "bold"), fg='white', bg='black', bd=5, relief=RIDGE,command=admin_log)
    b2.grid(row=0,column=1,padx=20)
    b3=Button(bf,text="EMPLOYEE\nREGESTRATION", font=("comic sans", 10, "bold"), fg='white', bg='black', bd=5, relief=RIDGE,command=admin_regis)
    b2.grid(row=0,column=1,padx=20,pady=20)
    b3.grid(row=0,column=2,padx=20)
    mainloop()


wel_win()


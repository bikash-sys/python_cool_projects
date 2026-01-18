import itertools,time,tkinter as tk
from threading import Thread
from tkinter import messagebox

spd=8_000_000
lim=180
r=100_000
a='abcdefghijklmnopqrstuvwxyz'
d='0123456789'
m=a+d

def est(t):
    return t/spd

def start():
    p=pe.get()
    if not p:return
    n=len(p)
    o=ov.get()
    k=0
    s=time.time()

    if o=="Only letters":
        t=26**n
    elif o=="Only numbers":
        t=10**n
    elif o=="Letters followed by numbers":
        la=sum(i.isalpha() for i in p)
        t=(26**la)*(10**(n-la))
    elif o=="Numbers followed by letters":
        nu=sum(i.isdigit() for i in p)
        t=(10**nu)*(26**(n-nu))
    else:
        t=36**n

    te=est(t)
    if te>lim:
        if not messagebox.askyesno(
            "Warning",
            f"Estimated time ~{int(te)} sec.\nContinue and cook CPU?"
        ):
            return

    lbl.config(text="Cracking...")
    btn.config(state="disabled")

    def show():
        e=time.time()-s
        if e>0:
            lbl.config(text=f"Checked {k:,} | {int(k/e):,}/sec")
            root.update_idletasks()

    def run():
        nonlocal k
        if o=="Only letters":
            for g in itertools.product(a,repeat=n):
                k+=1
                if k%r==0:show()
                if ''.join(g)==p:break

        elif o=="Only numbers":
            for g in itertools.product(d,repeat=n):
                k+=1
                if k%r==0:show()
                if ''.join(g)==p:break

        elif o=="Letters followed by numbers":
            la=sum(i.isalpha() for i in p)
            nu=n-la
            for x in itertools.product(a,repeat=la):
                for y in itertools.product(d,repeat=nu):
                    k+=1
                    if k%r==0:show()
                    if ''.join(x)+''.join(y)==p:break
                else:continue
                break

        elif o=="Numbers followed by letters":
            nu=sum(i.isdigit() for i in p)
            la=n-nu
            for x in itertools.product(d,repeat=nu):
                for y in itertools.product(a,repeat=la):
                    k+=1
                    if k%r==0:show()
                    if ''.join(x)+''.join(y)==p:break
                else:continue
                break

        else:
            for g in itertools.product(m,repeat=n):
                k+=1
                if k%r==0:show()
                if ''.join(g)==p:break

        e=time.time()
        lbl.config(
            text=f"Found: {p}\nAttempts: {k:,}\nTime: {round(e-s,2)} sec\nSpeed: {int(k/(e-s)):,}/sec"
        )
        btn.config(state="normal")

    Thread(target=run,daemon=True).start()


root=tk.Tk()
root.title("Password Cracker")
root.geometry("520x320")

tk.Label(root,text="Enter Password:").pack(pady=5)
pe=tk.Entry(root)              # NOT masked
pe.pack(pady=5)

tk.Label(root,text="Choose Pattern:").pack(pady=5)
ov=tk.StringVar(value="Only letters")
opts=[
    "Only letters",
    "Only numbers",
    "Letters followed by numbers",
    "Numbers followed by letters",
    "Mixed letters and numbers"
]
tk.OptionMenu(root,ov,*opts).pack(pady=5)

btn=tk.Button(root,text="Start Cracking",command=start)
btn.pack(pady=10)

lbl=tk.Label(root,text="Waiting...",justify="left")
lbl.pack(pady=10)

root.mainloop()

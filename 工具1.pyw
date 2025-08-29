from tkinter import *
 
def go():
    txt = '窗口的左上角坐标为：（%s,%s）\n窗口的高度为：%s窗口的宽度为：%s' \
          % (root.winfo_x(),root.winfo_y(),root.winfo_width(),root.winfo_height())
    label1.configure(text=txt)
    root.after(1,go)
 
root = Tk()
root.geometry("300x200+100+50")
label1 = Label(root)
label1.pack(expand=YES)
go()
root.mainloop()

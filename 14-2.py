import tkinter as tk

root = tk.Tk()
root.title("按钮事件测试")
root.geometry("320x200")

def show_message():
    print("按钮被点击了")

button = tk.Button(root, text="点击我", command=show_message)
button.pack(pady=20)

root.mainloop()

import tkinter as tk

root = tk.Tk()
root.title("输入框测试")
root.geometry("320x200")

entry = tk.Entry(root)
entry.pack(pady=10)

result_label = tk.Label(root, text="结果：")
result_label.pack(pady=10)

def read_input():
    text = entry.get()
    result_label.config(text=f"你输入的是：{text}")

button = tk.Button(root, text="显示内容", command=read_input)
button.pack(pady=10)

root.mainloop()

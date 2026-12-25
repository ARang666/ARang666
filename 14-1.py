import tkinter as tk

root = tk.Tk()
root.title("窗口组件测试")
root.geometry("320x200")

label = tk.Label(root, text="这是一个标签")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="按钮")
button.pack(pady=10)

root.mainloop()

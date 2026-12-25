import tkinter as tk

root = tk.Tk()
root.title("温度转换器")
root.geometry("320x220")

entry = tk.Entry(root)
entry.pack(pady=10)

result_label = tk.Label(root, text="结果：")
result_label.pack(pady=10)

def convert_temperature():
    try:
        celsius = float(entry.get())
        fahrenheit = celsius * 9 / 5 + 32
        result_label.config(text=f"{celsius}℃ = {fahrenheit:.2f}℉")
    except ValueError:
        result_label.config(text="请输入有效数字")

button = tk.Button(root, text="转换", command=convert_temperature)
button.pack(pady=10)

root.mainloop()

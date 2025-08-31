import tkinter as tk
import subprocess
import sys

# GUI setup
root = tk.Tk()
root.title("Finger Counter App")
root.geometry("350x200")
root.configure(bg="#1e1e1e")

# Heading
label = tk.Label(root, text="✋ Finger Counter with Voice", font=("Helvetica", 16), fg="white", bg="#1e1e1e")
label.pack(pady=20)

# Start button
def start_counter():
    print("Start button clicked")
    subprocess.Popen([sys.executable, "finger_counter.py"])

start_btn = tk.Button(root, text="Start Finger Counter", font=("Arial", 14), bg="#00c853", fg="white", command=start_counter)
start_btn.pack(pady=10)

# Exit button
exit_btn = tk.Button(root, text="Exit", font=("Arial", 12), bg="#ff1744", fg="white", command=root.destroy)
exit_btn.pack(pady=5)

root.mainloop()

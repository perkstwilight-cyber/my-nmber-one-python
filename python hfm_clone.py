import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Mini Social Buttons")
root.geometry("300x200")

# Function to turn Like button green
def like_clicked():
    like_button.config(bg="green", fg="white")
    print("You clicked Like!")

# Function to turn Share button blue
def share_clicked():
    share_button.config(bg="blue", fg="white")
    print("You clicked Share!")

# Create Like button
like_button = tk.Button(root, text="Like", width=12, height=2, command=like_clicked)
like_button.pack(pady=20)

# Create Share button
share_button = tk.Button(root, text="Share", width=12, height=2, command=share_clicked)
share_button.pack(pady=10)

# Run the app
root.mainloop()


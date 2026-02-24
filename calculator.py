from tkinter import *

# Create window
window = Tk()
window.title("Interest Calculator")
window.geometry("400x350")
window.config(bg="lightblue")

# Function to calculate interest
def calculate():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        # Simple Interest
        si = (p * r * t) / 100

        # Compound Interest
        ci = p * ((1 + r/100) ** t) - p

        label_result.config(text=f"Simple Interest = {si:.2f}\nCompound Interest = {ci:.2f}")

    except:
        label_result.config(text="Please enter valid numbers!")

# Labels
Label(window, text="Principal Amount", bg="lightblue", font=("Arial", 12)).pack(pady=5)
entry_principal = Entry(window, font=("Arial", 12))
entry_principal.pack(pady=5)

Label(window, text="Time Period (Years)", bg="lightblue", font=("Arial", 12)).pack(pady=5)
entry_time = Entry(window, font=("Arial", 12))
entry_time.pack(pady=5)

Label(window, text="Rate of Interest (%)", bg="lightblue", font=("Arial", 12)).pack(pady=5)
entry_rate = Entry(window, font=("Arial", 12))
entry_rate.pack(pady=5)

# Button
Button(window, text="Calculate", command=calculate, bg="green", fg="white", font=("Arial", 12)).pack(pady=15)

# Result Label
label_result = Label(window, text="", bg="lightblue", font=("Arial", 12))
label_result.pack(pady=10)

# Run application
window.mainloop()
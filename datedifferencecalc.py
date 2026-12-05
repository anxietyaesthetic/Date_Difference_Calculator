import tkinter as tk
from tkinter import ttk
import datetime
from dateutil.relativedelta import relativedelta

def calculate_date_difference():
    """Calculates and displays the date difference."""
    try:
        date1_str = date1_entry.get()
        date2_str = date2_entry.get()

        date1 = datetime.datetime.strptime(date1_str, "%Y-%m-%d")
        date2 = datetime.datetime.strptime(date2_str, "%Y-%m-%d")

        delta = date2 - date1

        rdelta = relativedelta(date2, date1)

        years = rdelta.years
        months = rdelta.months
        days = rdelta.days

        result_label.config(text=f"The difference is: {years} years, {months} months, and {days} days.")

    except ValueError:
        result_label.config(text="Invalid date format. Use YYYY-MM-DD.")
    except Exception as e:
        result_label.config(text=f"An error occurred: {e}")



# Create the main window
root = tk.Tk()
root.title("Date Difference Calculator")
root.geometry("350x250")  # Adjust window size as needed
root.resizable(False, False) # Prevent resizing

# Style (optional - enhances appearance)
style = ttk.Style()
style.theme_use('clam')  # or 'alt', 'default', 'classic'

# Date 1 Label and Entry
date1_label = ttk.Label(root, text="Enter first date (YYYY-MM-DD):")
date1_label.pack(pady=5)
date1_entry = ttk.Entry(root, width=20)
date1_entry.pack(pady=5)

# Date 2 Label and Entry
date2_label = ttk.Label(root, text="Enter second date (YYYY-MM-DD):")
date2_label.pack(pady=5)
date2_entry = ttk.Entry(root, width=20)
date2_entry.pack(pady=5)

# Calculate Button
calculate_button = ttk.Button(root, text="Calculate", command=calculate_date_difference)
calculate_button.pack(pady=10)

# Result Label
result_label = ttk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()

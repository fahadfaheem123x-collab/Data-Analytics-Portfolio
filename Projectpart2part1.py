from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# -------------------------
# Window setup
# -------------------------
root = Tk()
root.title("CCSU Mobile App")
root.geometry("900x650")
root.resizable(False, False)
root.configure(bg="#6fa8dc")   # blue shade

# -------------------------
# Load logo
# -------------------------
img = Image.open("logo1.png")   # or logo2.png

try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data_img = img.getdata()
newData = []

for item in data_img:
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent_logo.png")

logo = ImageTk.PhotoImage(Image.open("transparent_logo.png"))
logoLabel = Label(root, image=logo, bg="#6fa8dc")
logoLabel.place(x=20, y=10)

# -------------------------
# Title
# -------------------------
titleLabel = Label(root, text="CCSU Mobile App", font=("Arial", 20, "bold"),
                   bg="#6fa8dc", fg="white")
titleLabel.place(x=300, y=30)

# -------------------------
# Read CSV file
# -------------------------
data = pd.read_csv("examfile.csv")

# -------------------------
# Output label
# -------------------------
outputLabel = Label(root, text="", justify="left", anchor="nw",
                    font=("Arial", 11), bg="white", relief="solid",
                    width=65, height=22)
outputLabel.place(x=160, y=210)

# -------------------------
# Functions
# -------------------------
def calendar():
    df = pd.DataFrame(data, columns=["CalendarDate"])
    selected_rows = df[~df["CalendarDate"].isnull()]
    outputLabel.config(text=selected_rows.to_string(index=False))

def buildings():
    df = pd.DataFrame(data, columns=["Buildings"])
    selected_rows = df[~df["Buildings"].isnull()]
    outputLabel.config(text=selected_rows.to_string(index=False))

def faculty():
    df = pd.DataFrame(data, columns=["FacultyName"])
    selected_rows = df[~df["FacultyName"].isnull()]
    outputLabel.config(text=selected_rows.to_string(index=False))

def school_business():
    business_list = [
        "School of Business",
        "",
        "Accounting",
        "Finance",
        "Management & Organization",
        "Marketing",
        "Management Information Systems (MIS)",
        "Business Analytics"
    ]
    outputLabel.config(text="\n".join(business_list))

def mis_department():
    mis_list = [
        "MIS Department",
        "",
        "Intro to MIS",
        "Databases Management",
        "Systems Analysis & Design",
        "Business Analytics / Data Visualization",
        "Network and Information Security",
        "Project Management"
    ]
    outputLabel.config(text="\n".join(mis_list))

# -------------------------
# Buttons
# -------------------------
button1 = Button(root, text="Calendar", command=calendar, bg="light green", width=14)
button1.place(x=80, y=130)

button2 = Button(root, text="Buildings", command=buildings, bg="light green", width=14)
button2.place(x=240, y=130)

button3 = Button(root, text="Faculty", command=faculty, bg="light green", width=14)
button3.place(x=400, y=130)

button4 = Button(root, text="School of Business", command=school_business, bg="light green", width=16)
button4.place(x=560, y=130)

button5 = Button(root, text="MIS Department", command=mis_department, bg="light green", width=16)
button5.place(x=730, y=130)

root.mainloop()
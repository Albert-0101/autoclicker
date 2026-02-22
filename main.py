from pyautogui import click, press, keyDown, keyUp, mouseDown, mouseUp
from customtkinter import *
import keyboard
# If autoclick button or autokey button pressed
clicking = False
pressing = False

def autoclick():
    global clicking
    if clicking:
        if clickMode.get() == "auto":
            click()
        elif clickMode.get() == "hold":
            mouseDown()
    app.after(200, autoclick)

def startAutoclick():
    global clicking
    if clickMode.get() == "auto":
        clicking = True
    elif clickMode.get() == "hold":
        mouseDown()

def stopAutoclick():
    global clicking
    if clickMode.get() == "auto":
        clicking = False
    elif clickMode.get() == "hold":
        mouseUp()

def autokey():
    global pressing
    if pressing:
        if keyMode.get() == "auto":
            press()
        elif keyMode.get() == "hold":
            keyDown()
    app.after(200, autokey)

def startAutokey():
    global pressing
    if keyMode.get() == "auto":
        pressing = True
    elif keyMode.get() == "hold":
        keyDown()

def stopAutokey():
    global pressing
    if keyMode.get() == "auto":
        pressing = False
    elif keyMode.get() == "hold":
        keyUp()


app = CTk()
app.title = "Autoclicker V0.1"
app.geometry("500x300")

clickMode = StringVar(value="auto")
keyMode = StringVar(value="auto")

# Frame for click components.
clickFrame = CTkFrame(app, width=500);clickFrame.grid(pady=5)
# Title for 1st frame
clickLabel = CTkLabel(clickFrame, text="Click");clickLabel.grid(column=2, row=1)
# Radio selection
clickRadio = CTkRadioButton(clickFrame, text="Auto", variable=clickMode, value="auto");clickRadio.grid(column=1, row=2)
clickHoldRadio = CTkRadioButton(clickFrame, text="Hold", variable=clickMode, value="hold");clickHoldRadio.grid(column=3, row=2)
# Start button
clickStart = CTkButton(clickFrame, width=10, text="Start", command=startAutoclick);clickStart.grid(padx=10, pady=10, column=1, row=3)
# Stop button
clickStop = CTkButton(clickFrame, width=10, text="Stop", command=stopAutoclick);clickStop.grid(padx=10, pady=10, column=2, row=3)
# Interval entry
clickInterval = CTkEntry(clickFrame);clickInterval.grid(padx=10, pady=10, column=3, row=3)


# Frame for key press components
keyFrame = CTkFrame(app, width=500);keyFrame.grid(pady=5)
# Title for 2nd frame
keyLabel = CTkLabel(keyFrame, text="Key");keyLabel.grid(column=2, row=1)
# Radio selection
keyRadio = CTkRadioButton(keyFrame, text="Auto", variable=keyMode, value="auto");keyRadio.grid(column=1, row=2)
keyHoldRadio = CTkRadioButton(keyFrame, text="Hold", variable=keyMode, value="hold");keyHoldRadio.grid(column=3, row=2)
# Start button
keyStart = CTkButton(keyFrame, width=10, text="Start", command=startAutokey);keyStart.grid(padx=10, pady=10, column=1, row=3)
# Stop button
keyStop = CTkButton(keyFrame, width=10, text="Stop", command=stopAutokey);keyStop.grid(padx=10, pady=10, column=2, row=3)
# Key entry
keyEntry = CTkEntry(keyFrame);keyEntry.grid(padx=10, pady=10, column=3, row=3)

app.after(200, autoclick)
app.after(200, autokey)
app.mainloop()
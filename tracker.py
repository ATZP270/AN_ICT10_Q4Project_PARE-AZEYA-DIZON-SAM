import numpy as np
import matplotlib.pyplot as plt
from pyscript import display, document

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
data = [0, 0, 0, 0, 0]


def draw_graph():
    plt.clf()

    fig, ax = plt.subplots()

    ax.plot(days, data, marker="o")

    ax.set_title("Attendance Tracker")
    ax.set_xlabel("Days")
    ax.set_ylabel("Absences")
    ax.grid(True)

    output = document.getElementById("output")
    output.innerHTML = ""

    display(fig, target="output")


def update_graph(event):

    day = document.getElementById("day").value.strip()
    value = document.getElementById("value").value.strip()

    if day in days:

        index = days.index(day)

        if value.isdigit():
            data[index] = int(value)
        else:
            data[index] = 0

        draw_graph()


draw_graph()
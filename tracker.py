from pyscript import document
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO
import base64

days = []
absences = [] 


def update_graph():
#makes the graph with no results yet; base the x and y based on the days and absences given 
    y = np.array(absences)
    x = np.arange(len(days))
#clears the graph
    plt.clf()

    plt.figure(figsize=(7, 4.5))

    plt.plot(x, y, marker='o', linewidth=3)
#puts the label shown on the x-axis 
    plt.xticks(x, days)
#label for the x, y, and title
    plt.xlabel("Day")
    plt.ylabel("Number of Absences")
    plt.title("Attendance Record")
#memory space for the image
    buffer = BytesIO()
#saves the graph image in the buffer
    plt.savefig(buffer, format='png')
#start of the buffer
    buffer.seek(0)
#converts image to base 64
    image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
#displays the graph image 
    document.getElementById("graph").innerHTML = f"""
        <img src="data:image/png;base64,{image_base64}">
    """
#closes the graph
    plt.close()


def submit_data(event):
#where the data of the day and absences are stored and will be seen in the graph
    day = document.getElementById("day").value

    absence_input = document.getElementById("absence").value

    if absence_input == "":
        document.getElementById("result").innerHTML = "Please enter a number!"
        return

    absence = int(absence_input)
#
    days.append(day)
    absences.append(absence)
#displays the success message 
    document.getElementById("result").innerHTML = "Attendance recorded successfully!"
#updates the graph with the given data by the user
    update_graph()
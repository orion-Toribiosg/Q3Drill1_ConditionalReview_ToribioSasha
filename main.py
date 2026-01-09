from pyscript import document, display

#variables to be used
# "def compute_average" is a function that is tied to the pyclick button in index.html
# this function relates all the bottom variables and etc together as a unit of some kind?? hard to explain but it ensures that--
# -- once the button it is tied to is clicked, the following below is executed
def compute_average(event):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    answer = (num1 + num2)/2 #variable that finds average of above

#start of code where conditional statements appear
    message = f"Average: Your score of {answer:.2f} means you passed!" #variable to display passing
    message2 = f"Average: Your score of {answer:.2f} means you failed." #variable to display failing

    if answer > 75: #passing conditional
        display(message, target="output1")
    elif answer <= 75: #failing conditional
        display(message2, target="output1")
    else: #else conditional if value inputted is somehow improperly typed
        display("Incorrect inputting of grades. Please try again.", target="output1")
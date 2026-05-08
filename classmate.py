from pyscript import document, display, window

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject
#format of the introduction
    def introduce(self):
        return f"Hello, I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."


#the current list with their name, section, and favorite subject
classmates = [
    Classmate("Sheena", "Ruby", "English"),
    Classmate("Thea", "Ruby", "Social Studies"),
    Classmate("Lara", "Ruby", "PE"),
    Classmate("Sharlette", "Ruby", "Math"),
    Classmate("Alex", "Ruby", "ICT")
]

#adds the classmate that the user will give
def Add(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    favesub = document.getElementById("favesub").value

    new_classmate = Classmate(name, section, favesub)
    classmates.append(new_classmate)

    display("Added! Please click Show List to see the updated list.", target="result", append=False)


def ShowList(event):
    display("", target="result", append=False)
#displays the updated list with the new classmate provided by user
    for c in classmates:
        display(c.introduce(), target="result")


window.Add = Add #uses the python add function 
window.ShowList = ShowList #uses the python show list 
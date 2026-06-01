#this is a gui test for understading the fundamentals!!
# set up for the gui test

import tkinter as tk

root = tk.Tk()

# window configuration
#title of the window of ur app
root.title("Test")
#the size of the window, you can change it to whatever you want, just make sure to keep the format "widthxheight"
root.geometry("600x500")
#background color!!
root.configure(bg="lightblue")

# Text area
#labels:- they are just a type of hedings, they are used to display text on the screen, you can customize the font, size, color, and background color of the labels by editing the code below :-
#label 1
label = tk.Label(root, text="This is a test for GUI development", font=("Arial", 24), bg = "lightblue", fg = "white")
label.pack(padx=20, pady=20)

#label 2
label2 = tk.Label(root, text="Works quite well, I like it", font=("Arial", 18), bg = "lightblue", fg = "white")
label2.pack(padx=20, pady=20)

#label 3
label3 = tk.Label(root, text = "I will use this same system for my new project, it is very easy to use and customize", font = ("Arial", 14), bg = "lightblue", fg = "white")
label3.pack(padx=20, pady=20)

#text box 1, pretty self explanatory, this is a text box, you can type in it and it will display the text you typed, you can also customize the font, size, color, and background color of the text box by editing the code below :-
textbox = tk.Text(root, font=("Times New Roman", 14), width=130, height=10, bg = "skyblue", fg = "white")
textbox.pack(pady = 20)

#entry box 1, enteries are the single line version of text boxes, they are used for short inputs, like a name or a password, while text boxes are used for longer inputs, like a paragraph or a essay.
myentery = tk.Entry(root, font=("Times New Roman", 14), width=50, bg = "skyblue", fg = "white") 
myentery.pack(pady = 10)

#button 1 is a test button that will print "Button works!!" in the terminal when clicked!
button = tk.Button(root, text="this will return 'button works' in the terminal !!", font=("Arial", 14), bg = "navyblue", fg = "white", command=lambda: print("Button works!!"))
button.pack(pady = 10)

#ANNIHALATOR or just a button to end the app
button2 = tk.Button(root, text="END", font=("Wildy", 14), bg = "red", fg = "white", command=root.destroy,)
button2.pack(pady = 10)

# dont touch this part cuz this is what is keeping ur app runnin' so dont change ts

root.mainloop()
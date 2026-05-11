# Kartei-Karten
import os
import tkinter as tk
import random

#Creating the file index_cards.txt if it doesn't exist
print('Erschaffung der Datei index_cards.txt')
if not os.path.exists("index_cards.txt"):
    with open("index_cards.txt", "x") as datei:
        pass
else:
    print("Die Datei index_cards.txt existiert bereits")
'''''''''
#Leeren der Datei index_cards.txt
with open("index_cards.txt", "w") as datei:
    pass
'''''''''    

# Create a main window
screen = tk.Tk()
screen.geometry("1000x500")
screen.title("Karteikarten")

# Frames and packing
add = tk.Frame(screen)
add.pack(side="top")


#line counter for index_cards.txt to read the next card
line_reader = tk.StringVar()
card_index = 1


# Create a Enty widget for the card content
card_content = tk.StringVar()

name = tk.Entry(add,width=50)
name.grid(row=1, column=2)
value = tk.Entry(add,width=50)
value.grid(row=2, column=2)
desvcription = tk.Label(add, text="Gib den Namen und den Wert der Karteikarte ein").grid(row=1, column=1)
desvcriptionInfo2 = tk.Label(add, text="Gib die Informationen der Karteikarte ein").grid(row=2, column=1)



#clearing the content of solution
def clear_solution():
    solution_textbox.config(state="normal")
    solution_textbox.delete("1.0", tk.END)
    solution_textbox.config(state="disabled")



# Create a button to save the card

def save_card():
    global card_index
    with open("index_cards.txt", "a") as datei:
        card_index += 1
        datei.write(f"Card: {name.get()}:\n {value.get()}\n")
    name.delete(0, 'end') # Delete the content of the name entry after saving
    value.delete(0, 'end')

save_button = tk.Button(add, text="Karte speichern", command=save_card).grid(row=3, column=2)



# Function to show the current card


def show_card():
    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()

    total_cards = len(lines) // 2

    if total_cards == 0:
        line_reader.set("Keine Karten vorhanden.")
        solution_textbox.config(state="normal")
        solution_textbox.delete("1.0", tk.END)
        solution_textbox.config(state="disabled")

        
        return

    if 0 <= card_index < total_cards:
        start_line = card_index * 2
        line_reader.set(lines[start_line])
    else:
        line_reader.set("Keine Karte verfügbar.")
        solution_textbox.config(state="normal")
        solution_textbox.delete("1.0", tk.END)
        solution_textbox.config(state="disabled")






#choose next card
def next_card():
    global card_index

    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()

    total_cards = len(lines) // 2


    if card_index < total_cards :
        card_index += 1
        show_card()
        print(f"Card Index: {card_index}, Total Cards: {total_cards}")
    

    else:
        line_reader.set("Keine weiteren Karten.")
        print(f"Card Index: {card_index}, Total Cards: {total_cards}")

    clear_solution()



#choose last card
def last_card():
    global card_index

    if card_index >= 0:
        card_index -= 1
        show_card()
        print(f"Card Index: {card_index}")
    else:
        line_reader.set("Keine vorherigen Karten.")
        print(f"Card Index: {card_index}")

    clear_solution()




#Show Solution
def card_solution():
    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()

    total_cards = len(lines) // 2

    if 0 <= card_index < total_cards:
        start_line = card_index * 2

        solution_textbox.config(state="normal")
        solution_textbox.delete("1.0", tk.END)
        solution_textbox.insert(tk.END, lines[start_line + 1])
        solution_textbox.config(state="disabled")
        print(f"Card Index: {card_index}, Total Cards: {total_cards}")
    else:
        solution_textbox.config(state="normal")
        solution_textbox.delete("1.0", tk.END)
        solution_textbox.insert(tk.END, "Keine Lösung verfügbar.")
        solution_textbox.config(state="disabled")
        print(f"Card Index: {card_index}, Total Cards: {total_cards}")

solution_button = tk.Button(add,text="Zeige Lösung",command= card_solution)
solution_button.grid(row=5, column=10, columnspan=2, pady=20)

#Buttons next and last card
next_button = tk.Button(add, text="Nächste Karte", command=next_card).grid(row=4, column=1)
last_button = tk.Button(add, text="Vorherige Karte", command=last_card).grid(row=4, column=2)


# Create a Label to display the cards title
showcard = tk.Label(
    add,
    textvariable=line_reader,
    font=("Arial", 18, "bold"),   
    fg="white",                   
    bg="darkblue",                
    width=40,                     
    height=4,                     
    relief="ridge",               
    bd=5                          
)
showcard.grid(row=5, column=1, columnspan=2, pady=20)



#Label to show the solution of the card
# Frame creation with scrollbar for the solution text
solution_frame = tk.Frame(add)
solution_frame.grid(row=6, column=1, columnspan=2, pady=20)

# Textfield
solution_textbox = tk.Text(
    solution_frame,
    font=("Arial", 16, "bold"),
    fg="white",
    bg="red",
    width=60,
    height=6,
    wrap="word"   
)
solution_textbox.pack(side="left")

# Scrollbar
scrollbar = tk.Scrollbar(solution_frame, command=solution_textbox.yview)
scrollbar.pack(side="right", fill="y")

solution_textbox.config(yscrollcommand=scrollbar.set)
solution_textbox.config(state="disabled")



# Delete Cards
def delete_card():
    global card_index

    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()

    # calculate the starting index of the current card (2 lines per card)
    current_start = card_index * 2

    if 0 <= current_start < len(lines):
        del lines[current_start:current_start + 2]

        with open("index_cards.txt", "w") as datei:
            datei.writelines(lines)

        card_index = current_start // 2  # corect the card index to point to the previous card after deletion
        line_reader.set("Karte gelöscht.")
        
    else:
        line_reader.set("Keine Karte zum Löschen.")
    
    
delete_button = tk.Button(add, text="Karte löschen", command=delete_card).grid(row=7, column=1)



#Open random card

def random_card():
    global card_index
    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()
    total_cards = len(lines) // 2
    random_index = random.randint(0, total_cards - 1)
    card_index = random_index
    show_card()
    clear_solution()

random_button = tk.Button(add, text="Zufällige Karte", command=random_card).grid(row=7, column=2)



#Keybuttons (delete,entry,nest, last,show solution,random)
screen.bind('<Return>', lambda event: save_card())  # Enter key to save card
screen.bind('<Right>', lambda event: next_card())   # Right arrow key to go to  next card
screen.bind('<Left>', lambda event: last_card())    # Left arrow key to go to previous card
screen.bind('<Delete>', lambda event: delete_card()) # Delete key to delete card
screen.bind('<Down>', lambda event: card_solution()) # Show solution key
screen.bind('<Up>',lambda event: random_card()) # shows a random card
#Label for description of the keybuttons
key_description = tk.Label(add, text="Tastenkombinationen: Enter = Karte speichern, Rechts = Nächste Karte, Links = Vorherige Karte, ENTF = Karte löschen, Runter = Lösung anzeigen, Hoch = Zufallskarte").grid(row=8, column=1, columnspan=2)

# Starting the whole UI
def show_card_start():
    global card_index
    card_index = 0
    with open("index_cards.txt", "r") as datei:
        lines = datei.readlines()

    total_cards = len(lines) // 2

    if 0 <= card_index < total_cards:
         start_line = card_index * 2
         line_reader.set(lines[start_line]) 
    
add.pack()
show_card_start()  # Show the first card when the application starts
screen.mainloop()
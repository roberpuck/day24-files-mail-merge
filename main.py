#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("./Input/Names/invited_names.txt", "r") as guests:
    guests_lists = guests.readlines()

with open("./Input/Letters/starting_letter.txt","r") as draft:
    draft_text = draft.read()


for g in guests_lists:
    name = g.strip()
    new_text = draft_text.replace("[name]", name)
    file_name = f"./Output/ReadyToSend/{name}.txt"

    with open(f"./Output/ReadyToSend/{name}.txt", "wt") as letter:
        letter.write(new_text)


# for g in guests_lists:
#     new_g = g.replace("\n","")
#     print(new_g)
#     with open(f"./Output/ReadyToSend/{new_g}.txt","wt") as invite:
#         draft_text_letter = draft.read()
#         new_text = draft_text_letter.replace("[name]", g)
#         invite.write(new_text)
#         print(new_text)



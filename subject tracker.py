#set creation
subject = {"Maths", "Physics", "Chemistry"}
#add new subject
new_subject = input("enter new subject").strip().capitalize()
subject.add(new_subject)
#remove subject
remove_subject = input("enter subject to remove").strip().capitalize()
subject.remove(remove_subject)
#print details
print("Total subject:", len(subject))
print(subject)
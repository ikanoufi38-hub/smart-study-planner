print("------ Smart Study Planner ------")

number_of_subjects = int(input("How many subjects do you want to study? "))

subjects = input("Enter the subject names (separated by spaces): ")

study_time = int(input("How many minutes do you want to study? "))

hardest_subject = input("What is the hardest subject? (Type 'nothing' if there isn't one): ")

subjects_list = subjects.split()

time_per_subject = study_time / number_of_subjects

if hardest_subject.lower() == "nothing":

    for subject in subjects_list[1:]:
        print("Study", subject, "for", int(time_per_subject), "minutes")

    print("Study",subjects_list[0],"for",(study_time % number_of_subjects) + int(time_per_subject),"minutes",)

else:

    time_per_subject2 = study_time / (number_of_subjects + 1)

    subjects_list.remove(hardest_subject)

    for subject in subjects_list:
        print("Study", subject, "for", int(time_per_subject2), "minutes")

    print("Study",hardest_subject,"for",(study_time % (number_of_subjects + 1)) + int(time_per_subject2) * 2,"minutes",)

print("Good luck with your studies! 📚")

'''
AUTHOR: BELLO SHAMSUDEEN
PROJECT: student_score_setter.py
'''

import os
import csv

# List to store all student records processed from the CSV file
all_Records = []


class Student:
    # Class variable to track number of Student objects created
    student_counter = 0

    def __init__(self, firstname, lastname, math_score, eng_score, history_score, science_score, art_score):
        # Store basic student identity information
        self.firstname = firstname
        self.lastname = lastname

        # Convert all subject scores to integers for calculations
        self.math_score = int(math_score)
        self.eng_score = int(eng_score)
        self.history_score = int(history_score)
        self.science_score = int(science_score)
        self.art_score = int(art_score)

        # Increment total student count each time a new student is created
        Student.student_counter += 1

    def calculate_score(self):
        # Calculate total score across all subjects
        self.total = (
            self.math_score +
            self.eng_score +
            self.history_score +
            self.science_score +
            self.art_score
        )

        # Compute average based on total possible score (500)
        self.average = self.total / 500

        # Convert average to percentage format
        self.passpercent = int(self.average * 100)

        # Assign grade based on percentage
        if self.passpercent >= 75:
            passgrade = 'A'
        elif self.passpercent >= 65:
            passgrade = 'B'
        elif self.passpercent >= 55:
            passgrade = 'C'
        elif self.passpercent >= 40:
            passgrade = 'D'
        elif self.passpercent >= 35:
            passgrade = 'E'
        else:
            passgrade = 'F'

        # Return formatted student performance report
        return (
            f"===>> Student {Student.student_counter} <<===\n"
            f"=> First Name: '{self.firstname}'\n"
            f"=> Last Name: '{self.lastname}'\n"
            f"=> Average Percentage: {self.passpercent}%\n"
            f"=> Performance Grade: {passgrade}\n"
        )


# ===================== INPUT FILE VALIDATION LOOP =====================
while True:
    # Ask user for CSV filename
    input_filename = input("Enter CSV filename containing student records e.g FileName.csv: ").strip()

    # Ensure file is actually a CSV file
    if not input_filename.lower().endswith(".csv"):
        print("File must be a CSV (.csv) file.")
        continue

    # Convert filename to absolute path
    input_path = os.path.abspath(input_filename)

    # Check if file exists
    if os.path.isfile(input_path):
        break
    else:
        print("Input file does not exist.")


# ===================== OUTPUT FILE VALIDATION LOOP =====================
while True:
    # Ask user for output TXT filename
    output_filename = input("Enter TXT filename to store the processed records e.g FileName.txt: ").strip()

    # Ensure file is a TXT file
    if not output_filename.lower().endswith(".txt"):
        print("File must be a TXT (.txt) file.")
        continue

    # Convert to absolute path
    output_path = os.path.abspath(output_filename)
    break


# Create/overwrite output file immediately
open(output_path, "w").close()

# Dictionary to store structured student data for ranking
all_students_dict = {}

# Counter for assigning student IDs
student_id = 1

# Display header in terminal
print("============================================== STUDENT PERFORMANCE SHEET ======================\n")


# ===================== READ CSV FILE =====================
with open(input_path, "r", newline="") as csv_file:

    # Use CSV reader for proper structured reading
    reader = csv.reader(csv_file)

    # Skip header row
    next(reader)

    print("")

    # ===================== WRITE OUTPUT FILE =====================
    with open(output_path, "w") as output_file:

        # Write header to output file
        output_file.write(
            (" "*30)+"============================================== STUDENT PERFORMANCE SHEET ==============================================\n\n"
        )

        # Process each row (student record) from CSV
        for row in reader:

            # Map CSV columns to variables
            par_fname = row[0]
            par_lname = row[1]
            par_mth_scr = row[2]
            par_eng_scr = row[3]
            par_hist_scr = row[4]
            par_sci_scr = row[5]
            par_art_scr = row[6]

            # Create Student object
            instance = Student(
                par_fname,
                par_lname,
                par_mth_scr,
                par_eng_scr,
                par_hist_scr,
                par_sci_scr,
                par_art_scr
            )

            # Generate formatted performance output
            result = instance.calculate_score()

            # Print to console
            print(result)

            # Write to output file
            output_file.write(result + "\n")

            # Calculate average score for ranking purposes
            average = (
                int(par_mth_scr) +
                int(par_eng_scr) +
                int(par_hist_scr) +
                int(par_sci_scr) +
                int(par_art_scr)
            ) / 5

            # Store student data for ranking and sorting
            student_data = {
                "First Name": par_fname,
                "Last Name": par_lname,
                "Math Score": int(par_mth_scr),
                "English Score": int(par_eng_scr),
                "History Score": int(par_hist_scr),
                "Science Score": int(par_sci_scr),
                "Art Score": int(par_art_scr),
                "Average Percentage": average
            }

            # Add student to dictionary with unique ID
            all_students_dict[f"Student_{student_id}"] = student_data
            student_id += 1

        # ===================== CLASS RANKING SECTION =====================
        output_file.write(
            "\n\n"+(" "*30)+"============================================== CLASS RANKING ==============================================\n\n"
        )

        x = 0

        print("============ CLASS RANKING ============\n")

        # Sort students by average percentage (descending)
        for student in sorted(
            all_students_dict.items(),
            key=lambda x: x[1]["Average Percentage"],
            reverse=True
        ):
            x += 1

            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["Average Percentage"]

            # Display ranking in console and file
            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}%')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}%\n')

        print("\n\n")

        # ===================== SUBJECT RANKING HEADER =====================
        output_file.write("\n\n"+(" "*30)+"============================================== SUBJECT RANKINGS ==============================================\n\n")

        print(" =================== SUBJECT RANKING ===================\n")

        # ===================== MATH RANKING =====================
        output_file.write("\n\n============ MATH RANKING ============\n\n")
        x = 0
        print("============ MATH RANKING ============\n")

        for student in sorted(all_students_dict.items(), key=lambda x: x[1]["Math Score"], reverse=True):
            x += 1
            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["Math Score"]

            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}\n')

        print("\n\n")

        # ===================== ENGLISH RANKING =====================
        output_file.write("\n\n============ ENGLISH RANKING ============\n\n")
        x = 0

        print("============ ENGLISH RANKING ============\n")

        for student in sorted(all_students_dict.items(), key=lambda x: x[1]["English Score"], reverse=True):
            x += 1
            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["English Score"]

            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}\n')

        print("\n\n")

        # ===================== HISTORY RANKING =====================
        output_file.write("\n\n============ HISTORY RANKING ============\n\n")
        x = 0

        print("============ HISTORY RANKING ============\n")

        for student in sorted(all_students_dict.items(), key=lambda x: x[1]["History Score"], reverse=True):
            x += 1
            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["History Score"]

            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}\n')

        print("\n\n")

        # ===================== SCIENCE RANKING =====================
        output_file.write("\n\n============ SCIENCE RANKING ============\n\n")
        x = 0

        print("============ SCIENCE RANKING ============\n")

        for student in sorted(all_students_dict.items(), key=lambda x: x[1]["Science Score"], reverse=True):
            x += 1
            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["Science Score"]

            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}\n')

        print("\n\n")

        # ===================== ART RANKING =====================
        output_file.write("\n\n============ ART RANKING ============\n\n")
        x = 0

        print("============ ART RANKING ============\n")

        for student in sorted(all_students_dict.items(), key=lambda x: x[1]["Art Score"], reverse=True):
            x += 1
            present_first_name = student[1]["First Name"]
            present_last_name = student[1]["Last Name"]
            present_score = student[1]["Art Score"]

            print(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}')
            output_file.write(f'=> Position {x} === {present_first_name} {present_last_name}: {present_score}\n')
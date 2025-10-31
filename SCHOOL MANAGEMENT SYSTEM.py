import mysql.connector


conn = mysql.connector.connect(
    host="localhost",
    user="root",        
    password="",        
    database="Project"
)

cursor = conn.cursor()

def create_students(NAME, ID, CLASS, ROLL_NO, ADDRESS, PHONE_NO):
    query = "INSERT INTO STUDENTS (NAME, ID, CLASS, ROLL_NO, ADDRESS, PHONE_NO) VALUES (%s, %s, %s, %s, %s, %s)"
    cursor.execute(query, (NAME, ID, CLASS, ROLL_NO, ADDRESS, PHONE_NO))
    conn.commit()
    print("✅ Student created successfully.")

def read_students():
    cursor.execute("SELECT * FROM STUDENTS")
    results = cursor.fetchall()
    if results:
        for (NAME, ID, CLASS, ROLL_NO, ADDRESS, PHONE_NO) in results:
            print(f"NAME: {NAME}, ID: {ID}, CLASS: {CLASS}, ROLL: {ROLL_NO}, ADDRESS: {ADDRESS}, PHONE_NO: {PHONE_NO}")
    else:
        print("No users found.")

def update_students(ID):
    print("1. UPDATE STUDENT NAME")
    print("2. UPDATE STUDENT CLASS")
    print("3. UPDATE STUDENT ROLL")
    print("4. UPDATE STUDENT ADDRESS")
    print("5. UPDATE STUDENT PHONE NUMBER")
    print("6. EXIT")
    choice=int(input("Enter your choice: "))
    while True:
        if choice == 1:
            NAME = input("Enter New Name: ")
            query = "UPDATE STUDENTS SET NAME=%s WHERE ID=%s"
            cursor.execute(query,(NAME, ID))
            conn.commit()
            break;
        elif choice == 2:
            CLASS = input("Enter New Class: ")
            query = "UPDATE STUDENTS SET CLASS=%s WHERE ID=%s"
            cursor.execute(query,(CLASS, ID))
            conn.commit()
            break;
        elif choice == 3:
            ROLL_NO = int(input("Enter New Roll: "))
            query = "UPDATE STUDENTS SET ROLL_NO=%s WHERE ID=%s"
            cursor.execute(query,(ROLL_NO, ID))
            conn.commit()
            break;
        elif choice == 4:
            ADDRESS = input("Enter New Address: ")
            query = "UPDATE STUDENTS SET ADDRESS=%s WHERE ID=%s"
            cursor.execute(query,(ADDRESS, ID))
            conn.commit()
            break;
        elif choice == 5:
            PHONE_NO = input("Enter New Phone Number: ")
            query = "UPDATE STUDENTS SET PHONE_NO=%s WHERE ID=%s"
            cursor.execute(query,(PHONE_NO, ID))
            conn.commit()
            break;
        elif choice == 6:
            print("Exiting from Student's Update Section")
            break;
        else:
            print("Enter a valid choice")
    if cursor.rowcount > 0:
        print("✅ Student updated successfully.")
    else:
        print("⚠️ No student found with that ID.")
        
    

def delete_students(ID):
    query = "DELETE FROM STUDENTS WHERE ID=%s"
    cursor.execute(query, (ID,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Student deleted successfully.")
    else:
        print("⚠️ No student found with that Class and Roll.")

def create_teachers(NAME, ID, SUBJECT, ADDRESS, PHONE_NO):
    query = "INSERT INTO TEACHERS (NAME, ID, SUBJECT, ADDRESS, PHONE_NO) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (NAME, ID, SUBJECT, ADDRESS, PHONE_NO))
    conn.commit()
    print("✅ Teacher created successfully.")

def read_teachers():
    cursor.execute("SELECT * FROM TEACHERS")
    results = cursor.fetchall()
    if results:
        for (NAME, ID, SUBJECT, ADDRESS, PHONE_NO) in results:
            print(f"NAME: {NAME}, ID: {ID}, SUBJECT: {SUBJECT}, ADDRESS: {ADDRESS}, PHONE_NO: {PHONE_NO}")
    else:
        print("No users found.")

def update_teachers(ID):
    print("1. UPDATE TEACHER NAME")
    print("2. UPDATE TEACHER SUBJECT")
    print("3. UPDATE TEACHER ADDRESS")
    print("4. UPDATE TEACHER PHONE NUMBER")
    print("5. EXIT")
    choice=int(input("Enter your choice: "))
    while True:
        if choice == 1:
            NAME = input("Enter New Name: ")
            query = "UPDATE TEACHERS SET NAME=%s WHERE ID=%s"
            cursor.execute(query,(NAME, ID))
            conn.commit()
            break;
        elif choice == 2:
            SUBJECT = input("Enter New Subject: ")
            query = "UPDATE TEACHERS SET SUBJECT=%s WHERE ID=%s"
            cursor.execute(query,(SUBJECT, ID))
            conn.commit()
            break;
        elif choice == 3:
            ADDRESS = input("Enter New Address: ")
            query = "UPDATE TEACHERS SET ADDRESS=%s WHERE ID=%s"
            cursor.execute(query,(ADDRESS, ID))
            conn.commit()
            break;
        elif choice == 4:
            PHONE_NO = input("Enter New Phone Number: ")
            query = "UPDATE TEACHERS SET PHONE_NO=%s WHERE ID=%s"
            cursor.execute(query,(PHONE_NO, ID))
            conn.commit()
            break;
        elif choice == 5:
            print("Exiting from Teacher's Update Section")
            break;
        else:
            print("Enter a valid choice")
    if cursor.rowcount > 0:
        print("✅ Teacher updated successfully.")
    else:
        print("⚠️ No Teacher found with that ID.")

def delete_teachers(ID):
    query = "DELETE FROM TEACHERS WHERE ID=%s"
    cursor.execute(query, (ID,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Teacher deleted successfully.")
    else:
        print("⚠️ No Teacher found with that ID.")

def create_subject_teachers(SUBJECT,TEACHER_ID):
    query = "INSERT INTO SUBJECTS (SUBJECT, TEACHER_ID) VALUES (%s, %s)"
    cursor.execute(query, (SUBJECT, TEACHER_ID))
    conn.commit()
    print("✅ Data added successfully.")

def read_subject_teachers():
    cursor.execute("SELECT * FROM SUBJECTS")
    results = cursor.fetchall()
    if results:
        for (SUBJECT, TEACHER_ID) in results:
            print(f"SUBJECT: {SUBJECT}, TEACHER_ID:{TEACHER_ID}")
    else:
        print("No users found.")

def update_subject_teachers(TEACHER_ID):
    SUBJECT = input("Enter new Subject: ")
    query = "UPDATE SUBJECTS SET SUBJECT=%s WHERE TEACHER_ID=%s"
    cursor.execute(query,(SUBJECT, TEACHER_ID))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Record updated successfully.")
    else:
        print("⚠️ No record found with that ID.")

def delete_subject_teachers(TEACHER_ID):
    query = "DELETE FROM SUBJECTS WHERE TEACHER_ID=%s"
    cursor.execute(query, (ID,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Record deleted successfully.")
    else:
        print("⚠️ No records found with that ID.")

def create_grades(STUDENT_ID, BENGALI, ENGLISH, MATHEMATICS, PHYSICS, CHEMISTRY, BIOLOGY, HISTORY, GEOGRAPHY):
    query = "INSERT INTO GRADES (STUDENT_ID, BENGALI, ENGLISH, MATHEMATICS, PHYSICS, CHEMISTRY, BIOLOGY, HISTORY, GEOGRAPHY) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
    cursor.execute(query, (STUDENT_ID, BENGALI, ENGLISH, MATHEMATICS, PHYSICS, CHEMISTRY, BIOLOGY, HISTORY, GEOGRAPHY))
    conn.commit()
    print("✅ Data added successfully.")

def read_grades():
    cursor.execute("SELECT * FROM GRADES")
    results = cursor.fetchall()
    if results:
        for (STUDENT_ID, BENGALI, ENGLISH, MATHEMATICS, PHYSICS, CHEMISTRY, BIOLOGY, HISTORY, GEOGRAPHY) in results:
            print(f" STUDENT ID: {STUDENT_ID}, BENGALI: {BENGALI}, ENGLISH: {ENGLISH}, MATHEMATICS: {MATHEMATICS}, PHYSICS: {PHYSICS}, CHEMISTRY: {CHEMISTRY}, BIOLOGY: {BIOLOGY}, HISTORY: {HISTORY}, GEOGRAPHY: {GEOGRAPHY}")
    else:
        print("No data found.")

def update_grades(STUDENT_ID):
    print("1. UPDATE GRADES FOR BENGALI")
    print("2. UPDATE GRADES FOR ENGLISH")
    print("3. UPDATE GRADES FOR MATHEMATICS")
    print("4. UPDATE GRADES FOR PHYSICS")
    print("5. UPDATE GRADES FOR CHEMISTRY")
    print("6. UPDATE GRADES FOR BIOLOGY")
    print("7. UPDATE GRADES FOR HISTORY")
    print("8. UPDATE GRADES FOR GEOGRAPHY")
    print("9. EXIT")
    choice = int(input("Enter your choice: "))
    while True:
        if choice == 1:
            BENGALI = input("Enter new Bengali Grade: ")
            query = "UPDATE GRADES SET BENGALI=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(BENGALI, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 2:
            ENGLISH = input("Enter new English Grade: ")
            query = "UPDATE GRADES SET ENGLISH=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(ENGLISH, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 3:
            MATHEMATICS = input("Enter new Mathematics Grade: ")
            query = "UPDATE GRADES SET MATHEMATICS=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(MATHEMATICS, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 4:
            PHYSICS = input("Enter new Physics Grade: ")
            query = "UPDATE GRADES SET PHYSICS=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(PHYSICS, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 5:
            CHEMISTRY = input("Enter new Chemistry Grade: ")
            query = "UPDATE GRADES SET CHEMISTRY=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(CHEMISTRY, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 6:
            BIOLOGY = input("Enter new Biology Grade: ")
            query = "UPDATE GRADES SET BIOLOGY=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(BIOLOGY, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 7:
            HISTORY = input("Enter new History Grade: ")
            query = "UPDATE GRADES SET HISTOTY=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(HISTORY, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 8:
            GEOGRAPHY = input("Enter new Geography Grade: ")
            query = "UPDATE GRADES SET GEOGRAPHY=%s WHERE STUDENT_ID=%s"
            cursor.execute(query,(GEOGRAPHY, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 9:
            print("Exiting from Student's Grade Update Section")
            break;
        else:
            print("Enter a valid choice")
    if cursor.rowcount > 0:
        print("✅ Student's Grades updated successfully.")
    else:
        print("⚠️ No student found with that ID.")        

def delete_grades(STUDENT_ID):
    query = "DELETE FROM GRADES WHERE STUDENT_ID=%s"
    cursor.execute(query, (STUDENT_ID,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Record deleted successfully.")
    else:
        print("⚠️ No records found with that ID.")

def create_fees(STUDENT_ID, TOTAL, RECEIVED):
    query = "INSERT INTO FEES (STUDENT_ID, TOTAL, RECEIVED) VALUES (%s, %s, %s)"
    cursor.execute(query, (STUDENT_ID, TOTAL, RECEIVED))
    conn.commit()
    print("✅ Data added successfully.")

def read_fees():
    cursor.execute("SELECT * FROM FEES")
    results = cursor.fetchall()
    if results:
        for (STUDENT_ID, TOTAL, RECEIVED, DUE)in results:
            print(f" STUDENT NAME: {STUDENT_ID}, TOTAL: {TOTAL}, RECEIVED: {RECEIVED}, DUE: {DUE}")
    else:
        print("No data found.")

def update_fees(STUDENT_ID):
    print("1. UPDATE TOTAL FEES")
    print("2. UPDATE RECEIVED FEES")
    print("3. EXIT")
    choice = int(input("Enter your choice:"))
    while True:
        if choice == 1:
            TOTAL = int(input("Enter New Total Fees: "))
            query = "UPDATE FEES SET TOTAL=%s WHERE STUDENT_ID=%s"
            cursor.execute(query, (TOTAL, STUDENT_ID))
            conn.commit()
            break;
        if choice == 2:
            RECEIVED = int(input("Enter New Received Fees: "))
            query = "UPDATE FEES SET RECEIVED=%s WHERE STUDENT_ID=%s"
            cursor.execute(query, (RECEIVED, STUDENT_ID))
            conn.commit()
            break;
        elif choice == 3:
            print("Exiting from Student's Fees Update Section")
            break;
        else:
            print("Enter a valid choice")
    if cursor.rowcount > 0:
        print("✅ Record updated successfully.")
    else:
        print("⚠️ No record found with that Class and Roll.")

def delete_fees(STUDENT_ID):
    query = "DELETE FROM FEES WHERE STUDENT_ID=%s"
    cursor.execute(query, (STUDENT_ID,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Record deleted successfully.")
    else:
        print("⚠️ No records found with that ID.")

def main():
    while True:
        print("\n--- STUDENT MANAGEMENT SYSTEM ---")
        print("1. STUDENT RELATED DATA")
        print("2. TEACHER RELATED DATA")
        print("3. SUBJECT WISE TEACHER ALLOTMENT RELATED DATA")
        print("4. STUDENT GRADES RELATED DATA")
        print("5. STUDENT FEES RELATED DATA")
        print("6. EXIT")

        choice = input("Enter choice: ")

        if choice == '1':
            while True:
                print("1. ADD NEW STUDENT")
                print("2. DISPLAY STUDENTS")
                print("3. UPDATE STUDENT")
                print("4. DELETE STUDENT")
                print("5. EXIT FROM STUDENT RELATED DATA")

                press= input("Enter Choice:")

                if press == '1':
                    NAME = input("Enter Name: ")
                    ID = input("Enter ID: ")
                    CLASS = input("Enter Class: ")
                    ROLL_NO = int(input("Enter Roll: "))
                    ADDRESS = input("Enter Address: ");
                    PHONE_NO = input("Enter Phone Number: ")
                    create_students(NAME, ID, CLASS, ROLL_NO, ADDRESS, PHONE_NO)

                elif press == '2':
                    read_students()
                    
                elif press == '3':
                    ID = input("Enter Student's ID to update: ")
                    update_students(ID)

                elif press == '4':
                    ID = input("Enter Student's ID to delete: ")
                    delete_students(ID)
                elif press == '5' :
                    print("Exit from Student Related Data")
                    break;

                else:
                    print("Invalid Choice, Try Again.")
                    
        elif choice == '2':
            while True:
                print("1. ADD NEW TEACHER")
                print("2. DISPLAY TEACHERS")
                print("3. UPDATE TEACHER")
                print("4. DELETE TEACHER")
                print("5. EXIT FROM TEACHER RELATED DATA")

                press= input("Enter Choice:")

                if press == '1':
                    NAME = input("Enter Name: ")
                    ID = input("Enter ID: ")
                    SUBJECT = input("Enter Subject: ")
                    ADDRESS = input("Enter Address: ");
                    PHONE_NO = input("Enter Phone Number: ")
                    create_teachers(NAME, ID, SUBJECT, ADDRESS, PHONE_NO)

                elif press == '2':
                    read_teachers()
                    
                elif press == '3':
                    ID = input("Enter eacher's ID to update: ")
                    update_teachers(ID)

                elif press == '4':
                    ID = input("Enter Teacher's ID to delete: ")
                    delete_teachers(ID)
                    
                elif press == '5' :
                    print("Exit from Teacher Related Data")
                    break;

                else:
                    print("Invalid Choice, Try Again.")
                    
        elif choice == '3':
            while True:
                print("1. ADD NEW SUBJECT-TEACHER DATA")
                print("2. DISPLAY SUBJECT-TEACHER DATA")
                print("3. UPDATE SUBJECT-TEACHER DATA")
                print("4. DELETE SUBJECT-TEACHER DATA")
                print("5. EXIT FROM SUBJECT-TEACHER DATA RELATED DATA")

                press= input("Enter Choice:")

                if press == '1':
                    SUBJECT = input("Enter Subject: ")
                    TEACHER_ID = input("Enter Teacher's ID: ")
                    create_subject_teachers(SUBJECT, TEACHER_ID)

                elif press == '2':
                    read_subject_teachers()
                    
                elif press == '3':
                    TEACHER_ID = input("Enter Teacher's ID to update: ")
                    update_subject_teachers(TEACHER_ID)

                elif press == '4':
                    ID = input("Enter Teacher's ID to delete: ")
                    delete_teachers(ID)
                    
                elif press == '5' :
                    print("Exit from Subject-Teacher Related Data")
                    break;

                else:
                    print("Invalid Choice, Try Again.")
                    
        elif choice == '4':
            while True:
                print("1. ADD NEW GRADES RELATED DATA")
                print("2. DISPLAY GRADES RELATED DATA")
                print("3. UPDATE GRADES RELATED DATA")
                print("4. DELETE GRADES RELATED DATA")
                print("5. EXIT FROM GRADES RELATED DATA")

                press= input("Enter Choice:")

                if press == '1':
                    STUDENT_ID = input("Enter Student ID: ")
                    BENGALI = input("Enter Grades for Bengali: ")
                    ENGLISH = input("Enter Grades for English: ")
                    MATHEMATICS = input("Enter Grades for Mathematics: ")
                    PHYSICS = input("Enter Grades for Physics: ")
                    CHEMISTRY = input("Enter Grades for Chemistry: ")
                    BIOLOGY = input("Enter Grades for Biology: ")
                    HISTORY = input("Enter Grades for History: ")
                    GEOGRAPHY = input("Enter Grades for Geography: ")
                    create_grades(STUDENT_ID, BENGALI, ENGLISH, MATHEMATICS, PHYSICS, CHEMISTRY, BIOLOGY, HISTORY, GEOGRAPHY)

                elif press == '2':
                    read_grades()
                    
                elif press == '3':
                    STUDENT_ID = input("Enter Student's ID whose grades to update: ")
                    update_grades(STUDENT_ID)

                elif press == '4':
                    STUDENT_ID = input("Enter Student's ID whose grades to delete: ")
                    delete_grades(STUDENT_ID)
                    
                elif press == '5' :
                    print("Exit from Grades Related Data")
                    break;

                else:
                    print("Invalid Choice, Try Again.")

            
        elif choice == '5':
            while True:
                print("1. ADD NEW FEES RELATED DATA")
                print("2. DISPLAY FEES RELATED DATA")
                print("3. UPDATE FEES RELATED DATA")
                print("4. DELETE FEES RELATED DATA")
                print("5. EXIT FROM FEES RELATED DATA")

                press= input("Enter Choice:")

                if press == '1':
                    STUDENT_ID = input("Enter Student ID: ")
                    TOTAL = int(input("Enter Total Fees: "))
                    RECEIVED = int(input("Enter Received Fees: "))
                    create_fees(STUDENT_ID, TOTAL, RECEIVED)

                elif press == '2':
                    read_fees()
                    
                elif press == '3':
                    STUDENT_ID = input("Enter Student ID to update fees: ")
                    update_fees(STUDENT_ID)

                elif press == '4':
                    STUDENT_ID = input("Enter Student ID to delete fees: ")
                    delete_fees(STUDENT_ID)
                elif press == '5' :
                    print("Exit from Fees Related Data")
                    break;

                else:
                    print("Invalid Choice, Try Again.")
     
        elif choice == '6':
            print("EXITING FROM STUDENT MANAGEMENT SYSTEM....")
            break
        else:
            print("Invalid choice. Try again.")


    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()

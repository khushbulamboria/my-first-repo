# Insurance Advisor System

The Insurance Advisor System is a simple Python-based command-line application designed to manage clients and their insurance policies effectively. It enables an admin user to add, view, update, search, and delete client records, as well as generate summary reports of all policies.

---

## Features

- **Authentication**  
  Secure login for admin access using a fixed username and password.

- **Add Client**  
  Add new clients with their ID, name, date of birth, contact details, and multiple policies.

- **View Clients**  
  Display all registered clients along with their associated policy details.

- **Modify Client**  
  Edit existing client information such as name or contact number.

- **Delete Client**  
  Remove a specific client record from the database.

- **Search Client**  
  Find clients either by name or by policy type.

- **Generate Reports**  
  View total number of clients and total sum assured across all policies.

- **Main Menu System**  
  An interactive, text-based navigation menu for easy access to all features.

---

## Technologies Used

- Programming Language: Python 3  
- Data Structures: List and Dictionary  
- Input/Output: Terminal (Console)

---

## How to Run the Program

1. Install Python 3 on your computer.
2. Save the code in a file named `insurance_advisor.py`.
3. Open your terminal or command prompt.
4. Navigate to the folder where the file is located:
5. 5. Run the program:
      6. Log in using the admin credentials:
- Username: admin  
- Password: password

7. After login, use the main menu options to manage clients or view reports.

---

## Example Program Flow

1. **Login:** Enter username and password.  
2. **Add Client:** Input client details and add one or more policies.  
3. **View Clients:** Show all client information in a structured format.  
4. **Modify/Delete:** Update or remove existing records.  
5. **Search Client:** Search by client name or policy type.  
6. **Generate Reports:** Display total clients and sum assured.  
7. **Exit:** Safely close the program.

---

## Error Handling

- Prevents invalid inputs with try-except blocks.  
- Ensures numeric values (IDs, amounts) are entered correctly.  
- Displays user-friendly messages for incorrect options.  

---

## Future Enhancements

- Add permanent data storage using files or a database.  
- Implement multiple user logins with role-based access.  
- Integrate policy premium calculation features.  
- Add a graphical user interface (GUI) using Tkinter.

---

## Author

Developed by [Your Name]  
Python Project: Insurance Advisor System  
Date: November 2025



# Insurance Advisor System

clients = []
def authenticate():
    username = input("Username: ")
    password = input("Password: ")
    if username == "admin" and password == "password":
        print("Login successful.\n")
        return True
    else:
        print("Invalid credentials.\n")
        return False
print(authenticate())

def add_client():
    try:
        cid = int(input("Enter Client ID: "))
    except ValueError:
        print("Invalid ID format.")
        return

    name = input("Enter Name: ")
    dob = input("Enter Date of Birth (YYYY-MM-DD): ")
    contact = input("Enter Contact Info: ")

    policies = []
    while True:
        add_pol = input("Add a policy? (y/n): ").lower()
        if add_pol == 'y':
            pid = input("Enter Policy ID: ")
            ptype = input("Enter Policy Type: ")
            try:
                sum_assured = float(input("Enter Sum Assured: "))
            except ValueError:
                print("Invalid amount.")
                continue
            policies.append((pid, ptype, sum_assured))
        elif add_pol == 'n':
            break
        else:
            print("Please enter 'y' or 'n'.")

    client = {
        'id': id,
        'name': name,
        'dob': dob,
        'contact': contact,
        'policies': policies
    }
    clients.append(client)
    print("Client added successfully.\n")
print(add_client())

def view_clients():
    if not clients:
        print("No clients found.\n")
        return
    for client in clients:
        print(f"ID: {client['id']}, Name: {client['name']}, DOB: {client['dob']}, Contact: {client['contact']}")
        print("Policies:")
        for pol in client['policies']:
            print(f" - ID: {pol[0]}, Type: {pol[1]}, Sum Assured: {pol[2]}")
        print()
print(view_clients())

def modify_client():
    try:
        cid = int(input("Enter Client ID to modify: "))
    except ValueError:
        print("Invalid ID.")
        return

    for client in clients:
        if client['id'] == cid:
            new_name = input("New Name (leave blank to keep current): ")
            new_contact = input("New Contact (leave blank to keep current): ")
            if new_name:
                client['name'] = new_name
            if new_contact:
                client['contact'] = new_contact
            print("Client updated successfully.\n")
            return
    print("Client not found.\n")
print(modify_client())

def delete_client():
    try:
        cid = int(input("Enter Client ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    for client in clients:
        if client['id'] == cid:
            clients.remove(client)
            print("Client deleted successfully.\n")
            return
    print("Client not found.\n")
print(delete_client())

def search_client():
    choice = input("Search by [name/policy]: ").lower()

    if choice == "name":
        query = input("Enter name to search: ")
        found = False
        for client in clients:
            if client['name'].lower() == query.lower():
                print(f"Found: ID: {client['id']}, Name: {client['name']}, Contact: {client['contact']}")
                found = True
        if not found:
            print("No client found with that name.\n")

    elif choice == "policy":
        ptype = input("Enter policy type to search: ")
        found = False
        for client in clients:
            for pol in client['policies']:
                if pol[1].lower() == ptype.lower():
                    print(f"Client: {client['name']}, Policy: ID={pol[0]}, Type={pol[1]}, Sum Assured={pol[2]}")
                    found = True
        if not found:
            print("No client found with that policy type.\n")
    else:
        print("Invalid search criterion.\n")
print(search_client())

def generate_reports():
    print(f"Total clients: {len(clients)}")
    total_sum = 0
    for client in clients:
        for pol in client['policies']:
            total_sum += pol[2]
    print(f"Total Sum Assured of all policies: {total_sum}\n")
print(generate_reports())

def main_menu():
    while True:
        print('''\nInsurance Advisor Main Menu:
        1. Add Client
        2. View Clients
        3. Modify Client
        4. Delete Client
        5. Search Client
        6. Reports
        7. Exit
        ''')
        choice = input("Enter choice (1-7): ")

        if choice == '1':
            add_client()
        elif choice == '2':
            view_clients()
        elif choice == '3':
            modify_client()
        elif choice == '4':
            delete_client()
        elif choice == '5':
            search_client()
        elif choice == '6':
            generate_reports()
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.\n")
print(main_menu())
if __name__ == "__main__":
    if authenticate():
        main_menu()


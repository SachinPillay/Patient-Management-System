import queue

class PatientData:
    #Enters patient details
    def __init__(self, first_name, last_name, id_code, priority_level):
        self.first_name = first_name
        self.last_name = last_name
        self.id_code = id_code
        self.priority_level = priority_level

    def __str__(self):
        return f"Patient [Name: {self.first_name} {self.last_name}, ID: {self.id_code}, Priority: {self.priority_level}]"

def load_history(file_name="history.txt"):
 #Loads the patients records from the saved file
    try:
        with open(file_name, "r") as file:
            records = file.readlines()
            print("Consultation History:")
            for record in records:
                print(record.strip())
    except FileNotFoundError:
        print(f"No file found: {file_name}")

class QueueManager:
    def __init__(self):
        self.priority_queue = queue.PriorityQueue()

    def add_entry(self, entry):
        self.priority_queue.put((entry.priority_level, entry))
        print(f"Added: {entry}")

    def get_next_entry(self):
    # Retrieve and return the next patient based on their priority

        if self.priority_queue.empty():
            print("No entries in queue.")
            return None
        _, entry = self.priority_queue.get()
        print(f"Next entry: {entry}")
        return entry

    def show_queue(self):
      # Show all the current entries in the queue
        if self.priority_queue.empty():
            print("No entries in queue.")
            return
        temp_queue = []
        while not self.priority_queue.empty():
            priority, entry = self.priority_queue.get()
            temp_queue.append((priority, entry))
            print(entry)
        for item in temp_queue:
            self.priority_queue.put(item)

    def save_history(self, file_name="history.txt"):
    # Save the current entries from the queue to a specified file

        with open(file_name, "w") as file:
            temp_queue = []
            while not self.priority_queue.empty():
                priority, entry = self.priority_queue.get()
                temp_queue.append((priority, entry))
                file.write(str(entry) + "\n")
            for item in temp_queue:
                self.priority_queue.put(item)
        print(f"History saved to {file_name}")

def main_menu():
    #Display the main menu
    manager = QueueManager()
    while True:
        print("\n--- ER Queue Menu ---")
        print("1. Add Patient")
        print("2. Get Next Patient")
        print("3. Show Queue")
        print("4. Save History")
        print("5. Load History")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            # Collect information for a new patient
            first_name = input("Enter first name: ")
            last_name = input("Enter last name: ")
            id_code = input("Enter ID code: ")
            priority_level = int(input("Enter priority level (1 - highest, 10 - lowest): "))
            entry = PatientData(first_name, last_name, id_code, priority_level)
            manager.add_entry(entry)
        elif choice == "2":
         # Get the next patient from the queue
            manager.get_next_entry()
        elif choice == "3":
         # Show all patients currently in the queue
            manager.show_queue()
        elif choice == "4":
            #Save the patients records
            manager.save_history()
        elif choice == "5":
            #Loads the patient history
            load_history()
        elif choice == "6":
            #Exits the menu
            print("Closing the application.")
            break
        else:
            print("The choice you have entered is invalid, please try again!")

if __name__ == "__main__":
    main_menu()

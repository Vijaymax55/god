import csv
import json
import datetime

def csv_acc_update(git_name,accu,data):
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    with open("conf/variables.json", "r") as j_file:
        loaded_data = json.load(j_file)
    v_no = loaded_data.get("v_no")
    # CSV file path
    csv_file = f'{data}/mods/accuracy.csv'
    # Define the row and column indices to modify
    if git_name == "sleep_cycle":
        row_index = 2
    column_index = v_no  # 0-based index for columns

    # New value to set
    new_value = f' {current_date} :: accuracy:-{accu} '

    # Read the CSV data into a list
    data = []
    with open(csv_file, mode='r', newline='') as csvfile:
        csv_reader = csv.reader(csvfile)
        for row in csv_reader:
            data.append(row)

    # Modify the cell value
    data[row_index][column_index] = data[row_index][column_index]+"<-->"+new_value

    # Write the modified data back to the CSV file
    with open(csv_file, mode='w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerows(data)

    print("Value added to the cell successfully.")

csv_acc_update("sleep_cycle",5,r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\data")
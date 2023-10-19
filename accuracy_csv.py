import csv
import json
import datetime

def add_accuracy(repo,accu,data):
    csv_file = f'{data}/mods/accuracy.csv'
    # Function to write a value to a specific row and column index in a CSV file
    def write_value(csv_file, row_index, col_index, value_to_write):
        # Read the existing data from the CSV file
        with open(csv_file, mode='r') as csvfile:
            data = [row for row in csv.reader(csvfile)]
            print(data)

        # Modify the data at the specified row and column index
        if 0 <= row_index < len(data) and 0 <= col_index < len(data[row_index]):
            data[row_index][col_index] = value_to_write

        # Write the modified data back to the CSV file
        with open(csv_file, mode='w', newline='') as csvfile:
            csv_writer = csv.writer(csvfile)
            csv_writer.writerows(data)

    def add_new_column(csv_file, column_name):
        # Read the existing data from the CSV file
        with open(csv_file, mode='r') as csvfile:
            data = [row for row in csv.reader(csvfile)]

        # Add a new column header to the first row
        data[0].append(column_name)

        # Add a comma to all rows
        for row in data[1:]:
            row.append('')

        # Write the modified data back to the CSV file
        with open(csv_file, mode='w', newline='') as csvfile:
            csv_writer = csv.writer(csvfile)
            csv_writer.writerows(data)
    v=0
    global v_sp_no, v_sc_no, v_pr_no, v_no 
    current_date = datetime.datetime.now().strftime("%Y%m%d")
    
    with open("conf/variables.json", "r") as j_file:
        loaded_data = json.load(j_file)
    
    v_no = loaded_data.get("v_no")
    v_sp_no = loaded_data.get("v_sp_no")
    v_sc_no = loaded_data.get("v_sc_no")
    v_pr_no = loaded_data.get("v_pr_no")
    v=v_no
    if repo=="sleep_pose":
        loaded_data["v_sp_no"] = v_sp_no+1
        if v_sp_no > v_no:
            v=v_no+1
            v_no = f'v{v_no + 1}'
            loaded_data["v_no"]=v
            add_new_column(csv_file, v_no)
        value=f'{current_date}  {accu}'
        write_value(csv_file, 1, v, value)

    elif repo == "sleep_cycle":
        loaded_data["v_sc_no"] = v_sc_no + 1
        if v_sc_no > v_no:
            v=v_no+1
            v_no = f'v{v_no + 1}'
            loaded_data["v_no"]=v
            add_new_column(csv_file, v_no)
        value=f'{current_date}  {accu}'
        write_value(csv_file, 2, v, value)

    elif repo == "presence":
        v_pr = v_pr_no + 1
        loaded_data["v_pr_no"] = v_pr
        print(v_pr_no)
        if v_pr > v_no:
            v=v_no+1
            v_no = f'v{v_no + 1}'
            loaded_data["v_no"]=v
            add_new_column(csv_file, v_no)
            print(v_no)
            print(v)
        value=f'{current_date}  {accu}'
        write_value(csv_file, 3, v, value)
        
        with open("conf/variables.json", "w") as file:
            json.dump(loaded_data, file, indent=4)


repo = "sleep_pose"
add_accuracy(repo,5)


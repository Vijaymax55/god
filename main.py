#pyright: reportMissingImports=warning
import sys
import os
import datetime
from conf.paths import data_path,video_path
from dashboard_script import app
import glob
import accuracy_csv as ac_csv
import csv_update as cu
import shutil
sys.path.append(rf'{data_path}\sleep_pose')
sys.path.append(rf'{data_path}\sleep_cycle')
sys.path.append(rf'{data_path}\pr')

repository_paths = [rf"{data_path}\pr", 
                    rf"{data_path}\sleep_pose", 
                    rf"{data_path}\sleep_cycle"]

video_root = rf"{video_path}"
data = rf"{data_path}\data"
current_date = datetime.datetime.now().strftime("%Y%m%d")
folder_path = os.path.join(data, current_date)
# For creating folder in the root path
def create_date_folder(base_path):
    current_date = datetime.datetime.now().strftime("%Y%m%d")
    current_folder = os.path.join(base_path, current_date)
    folder_path = os.path.join(current_folder, "para_csv")
    
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    return current_folder

#Runs the code for updating the local git file 
#Also it checks and add new accuracy for everyday for each version
from files_git import git_files
import SC_preprocessing as scp
import SC_model as scm
def git_name_fil(repository_paths):
    global folder_path
    changes = git_files(repository_paths)
    for change in changes:
        if change.endswith("sleep_pose"):
            repo="sleep_pose"
            print("Changes detected in the 'sleep_pose' repository.")
        elif change.endswith("sleep_cycle"):
            repo="sleep_cycle"
            sc_mat = os.path.join(folder_path, "sc_mat")
            if not os.path.exists(sc_mat):
                os.makedirs(sc_mat)
            scp.pre_process_sleep_data(fr'{folder_path}\sleep_ring',fr'{folder_path}\mat_csv',sc_mat)
            csv_files = glob.glob(os.path.join(sc_mat, '*.csv'))
            if not csv_files:
                print("No CSV files found in the directory.")
            else:
                # Sort the CSV files by modification time (most recent first)
                csv_files.sort(key=os.path.getmtime, reverse=True)
                # Get the path of the latest CSV file
                latest_csv_file = csv_files[0]
            ac_sc = scm.sleep_model(latest_csv_file)
            ac_csv.add_accuracy(repo,ac_sc,data)
            print("Changes detected in the 'sleep_cycle' repository.")
        elif change.endswith("pr"):
            repo="presence"
            print("Changes detected in the 'pr' repository.")
import sleep_poses as sp
import presence_decision_tree as pd
def accuracy_cal(folder_path):
    for git_name in ["sleep_pose","sleep_cycle","pr"]:
        if git_name == "sleep_cycle":
            sc_mat = os.path.join(folder_path, "sc_mat")
            if not os.path.exists(sc_mat):
                os.makedirs(sc_mat)
            scp.pre_process_sleep_data(f'{folder_path}\sleep_ring',f'{folder_path}\mat_csv',sc_mat)
            csv_files = glob.glob(os.path.join(sc_mat, '*.csv'))            
            if not csv_files:
                print("No CSV files found in the directory.")
            else:
                # Sort the CSV files by modification time (most recent first)
                csv_files.sort(key=os.path.getmtime, reverse=True)
                # Get the path of the latest CSV file
                latest_csv_file = csv_files[0]
                ac_sc = scm.sleep_model(latest_csv_file)
                cu.csv_acc_update(git_name,ac_sc,data)                
                #For runing the sleep pose camera code
        if git_name == "sleep_pose":
            ac_sp=sp.sleep_model(f'{folder_path}\sleep_cam',f'{folder_path}\mat_csv')
            cu.csv_acc_update(git_name,ac_sp,data)
        if git_name == "pr":
            ac_pr=pd.train(f'{folder_path}\sleep_cam',f'{folder_path}\mat_csv')
            cu.csv_acc_update(git_name,ac_pr,data)

import sleep_pose_cam as spc
def cam(data):
    global folder_path
    video_csv = create_date_folder(data)
    #folder_path = video_csv
    video_csv = os.path.join(video_csv, "sleep_cam")
    if not os.path.exists(video_csv):
        os.makedirs(video_csv)
    print(video_csv)
    cam=spc.process_videos_in_directory(video_root,video_csv)
    print(cam)

#for using the sleep ring conversion to csv
import SC_to_csv as scc
def s_cycle(data):
    def get_latest_file_in_folder(path):
        sc_path = os.path.join(path, 'sc')
        if not os.path.exists(sc_path) or not os.path.isdir(sc_path):
            return None  # The 'sc' subfolder does not exist or is not a directory

        current_date = datetime.datetime.now().strftime("%Y%m%d")

        # Filter files to find the one with a matching date in the filename
        matching_files = [
            os.path.join(sc_path, file) for file in os.listdir(sc_path)
            if file.endswith('.png') and current_date in file
        
        ]
        if not matching_files:
            return None  # No PNG files with a matching date in the 'sc' subfolder

        # Sort the matching files by modification time (most recent first)
        matching_files.sort(key=os.path.getmtime, reverse=True)

        # Get the path of the latest matching file
        latest_file = matching_files[0]
        return latest_file

    latest_file = get_latest_file_in_folder(data)

    if latest_file:
        print("Latest file:", latest_file)
        def cycle(data):
            global folder_path
            csv_path = create_date_folder(data)
            #folder_path=csv_path
            csv_path = os.path.join(csv_path, "sleep_ring")
            if not os.path.exists(csv_path):
                os.makedirs(csv_path)
            return csv_path
        scc.process_sleep_data(latest_file, cycle(data))
    else:
        print("No PNG files found in the 'sc' subfolder.")


import mat_data_get as mdg
def mat_data(data):
    global folder_path
    mat_csv = create_date_folder(data)
    folder_path = mat_csv
    mat_csv = os.path.join(mat_csv, "mat_csv")
    if not os.path.exists(mat_csv):
        os.makedirs(mat_csv)
    print(mat_csv)
    mat=mdg.download_data(mat_csv)
    print(mat)

def move_file_to_date_folder(source_folder, destination_folder):
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    filename_pattern = f"para_monitor_{current_date}.csv"
    
    # List files in the source folder
    files = os.listdir(source_folder)
    
    # Find the file with the specified pattern
    for file in files:
        if file == filename_pattern:
            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)
            
            # Move the file to the destination folder
            shutil.move(source_path, destination_path)
            print(f"Moved {file} to {destination_folder}")
            return

    print(f"No file matching pattern '{filename_pattern}' found in {source_folder}")
execution = True
if __name__ == '__main__':
    if execution:
        #calling the function for creating the cam csv file
        cam(data)
        move_file_to_date_folder(rf'{data}\mods',rf'{folder_path}\para_csv')
        #calling function for creating sleep ring data
        s_cycle(data)
        #calling function for downloading mat data from aws
        mat_data(data)
        #running the dashboard
        git_name_fil(repository_paths)
        accuracy_cal(folder_path)
        execution = False
    app.run_server(debug=False)
    print("hello")
    

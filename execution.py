#System imports
import os
import datetime
from dashboard_script import app
import glob
import accuracy_csv as ac_csv
import csv_update as cu
import shutil
import json
#import from files
from conf.paths import data_path,video_path,repo_path

#import for repo codes
import sys
sys.path.append(rf'{repo_path}\sleep_pose')
sys.path.append(rf'{repo_path}\sleep_cycle')
sys.path.append(rf'{repo_path}\pr')
import sleep_pose_cam as spc

with open("conf/variables.json", "r") as j_file:
    values = json.load(j_file)

def create_date_folder(date):
    folder_path = os.path.join(data_path, date)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        for i in ['mat_csv','vitals_csv','sc_mat','sleep_cam','sleep_ring']:
            data_folder = os.path.join(folder_path,i)
            os.makedirs(data_folder)

def exe(date):
    if "-" in date:
        date = date.replace("-", "")
    if os.path.exists(data_path) and os.path.isdir(data_path):
        date_folder_path = os.path.join(data_path, date)
        if os.path.exists(date_folder_path) and os.path.isdir(date_folder_path):
            print(f"Folder '{date}' exists in '{data_path}'.")
            for i in ['mat_csv','vitals_csv','sc_mat','sleep_cam','sleep_ring']:
                data_folder_path = os.path.join(date_folder_path,i)
                if not os.path.exists(data_folder_path):
                    os.makedirs(data_folder_path)
        else:
            create_date_folder(date)

        #calling Functions
        cam(date)
        
def cam(date):
    # Iterate through subfolders in video_paths
    for folder_name in os.listdir(video_path):
        folder_path = os.path.join(video_path, folder_name)

        # Check if the subfolder name starts with the specified date
        if folder_name.startswith(date) and os.path.isdir(folder_path):
            cam = spc.process_videos_in_directory(folder_path, video_csv)     
            

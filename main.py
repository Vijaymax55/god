#pyright: reportMissingImports=warning
import sys
import os
import datetime
from dashboard_script import run_dashboard
sys.path.append(r'C:\Users\Amarjith CK\Documents\Blusim\Git-repos\sleep_pose')
sys.path.append(r'C:\Users\Amarjith CK\Documents\Blusim\Git-repos\sleep_cycle')
sys.path.append(r'C:\Users\Amarjith CK\Documents\Blusim\Git-repos\pr')

repository_paths = [r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\pr", 
                    r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\sleep_pose", 
                    r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\sleep_cycle"]

video_root = r"C:\Users\Amarjith CK\Videos\Mi_footage\xiaomi_camera_videos\607ea4ceec56"
data = r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\data"
date=''
# For creating folder in the root path
def create_date_folder(base_path):
    current_date = datetime.datetime.now().strftime("%Y%m%d")
    
    folder_path = os.path.join(base_path, current_date)
    
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    return folder_path

#Runs the code for updating the local gits 
'''from files_git import check_and_update_repository
print(check_and_update_repository)'''

#For runing the sleep pose camera code
import sleep_pose_cam as spc
def cam(data):
    video_csv = create_date_folder(data)
    video_csv = os.path.join(video_csv, "sleep_cam")
    if not os.path.exists(video_csv):
        os.makedirs(video_csv)
    print(video_csv)
    cam=spc.process_videos_in_directory(video_root,video_csv)
    print(cam)



#for using the sleep ring conversion to csv
import SC_to_csv as scc
def s_cycle(data):
    def get_latest_file_in_folder(folder_path):
        sc_path = os.path.join(folder_path, 'sc')
        if not os.path.exists(sc_path) or not os.path.isdir(sc_path):
            return None  # The 'sc' subfolder does not exist or is not a directory
        files = [os.path.join(sc_path, file) for file in os.listdir(sc_path) if file.endswith('.png')]
        if not files:
            return None  # No PNG files in the 'sc' subfolder
        # Sort the files by modification time (most recent first)
        files.sort(key=os.path.getmtime, reverse=True)
        # Get the path of the latest file
        latest_file = files[0]
        return latest_file

    latest_file = get_latest_file_in_folder(data)

    if latest_file:
        print("Latest file:", latest_file)
        def cycle(data):
            csv_path = create_date_folder(data)
            csv_path = os.path.join(csv_path, "sleep_ring")
            if not os.path.exists(csv_path):
                os.makedirs(csv_path)
            return csv_path
        scc.process_sleep_data(latest_file, cycle(data))
    else:
        print("No PNG files found in the 'sc' subfolder.")


import mat_data_get as mdg
def mat_data(data):
    mat_csv = create_date_folder(data)
    mat_csv = os.path.join(mat_csv, "mat_csv")
    if not os.path.exists(mat_csv):
        os.makedirs(mat_csv)
    print(mat_csv)
    mat=mdg.download_data(mat_csv)
    print(mat)


if __name__ == '__main__':
    #calling the function for creating the cam csv file
    #cam(data)
    #calling function for creating sleep ring data
    #s_cycle(data)
    #calling function for downloading mat data from aws
    #mat_data(data)
    #running the dashboard
    selected_date = run_dashboard(data)
    print(f"Selected Date: {selected_date}") 
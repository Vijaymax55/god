# god
Grow Own Data is a dashboard that is used to view the data acquired and the accuracy of each new model.
# For Running 
Paste the conf folder in the repository in that there is a file called paths.py
Update the path in that file according to your system for each data storing
After adding the file, execute dashboard_script.py
# Folder Structure
.../Documents/Blusim/God
                    |
---------------------
|
|---->/data
      |
      |---->/Folders based
      |      on the date
      |     |
      |     |---->/mat_csv
      |     |      |
      |     |      |---->sleep_data_{date}.csv  
      |     |---->/vitals_csv
      |     |      |
      |     |      |---->vitals_{date}.csv
      |     |---->/sleep_cam
      |     |      |
      |     |      |---->sleep_pose_{date}.csv
      |     |---->/accuracy_csv
      |     |      |
      |     |      |---->accuracy_{date}.csv
      |     |---->/sleep_cycle
      |            |
      |            |---->sleep_cycle_{date}.csv
      |
      |---->/god
      |     (holds the codes for god)
      |
      |---->/repo_code
            (holds the repository
            pr,sC,sp)
            |
            |---->/sleep_pose
            |---->/sleep_cam
            |---->/pr
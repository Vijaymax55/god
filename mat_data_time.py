import boto3
import os
import datetime
from conf.config import app_cfg, sid
data = r"C:\Users\Amarjith CK\Documents\Blusim\Git-repos\data"

def download_data(data):
    
    # Set your AWS credentials
    os.environ['AWS_DEFAULT_REGION'] = app_cfg["aws_config_region"]
    os.environ['AWS_ACCESS_KEY_ID'] = app_cfg["aws_config_key"]
    os.environ['AWS_SECRET_ACCESS_KEY'] = app_cfg["aws_config_pass"]

    # Define your S3 bucket and local download directory
    s3_bucket_name = "data-blusim-care"

    # Calculate the date and time for the files you want to download
    current_datetime = datetime.date(2023, 10, 28)
    hours_to_subtract = 15  # Number of hours to go back
    
    # Create a Boto3 S3 client
    s3 = boto3.client('s3')

    for i in range(hours_to_subtract + 1):
        target_datetime = current_datetime - datetime.timedelta(hours=i)
        date_prefix = target_datetime.strftime("%Y-%m-%d")
        
        # Loop through hours from "00" to "08"
        for hour_prefix in [str(hour).zfill(2) for hour in range(9)]:
            # List objects in the S3 bucket that match your criteria
            objects = s3.list_objects(Bucket=s3_bucket_name, Prefix=f"{sid}")
        
            for obj in objects.get("Contents", []):
                key = obj["Key"]
                if os.path.basename(key).startswith(f"sleep_data_{date_prefix}_{hour_prefix}.csv"):
                    file_name = key.split("/")[-1]
                    local_file_path = os.path.join(data, file_name)
                
                    # Download the file to the local directory
                    s3.download_file(s3_bucket_name, key, local_file_path)
                    print(f"Downloaded file: {file_name}")

    print("Download completed.")

if __name__ == '__main__':
    download_data(data)

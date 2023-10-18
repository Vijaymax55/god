import boto3
import datetime
import time
import os
from botocore.exceptions import NoCredentialsError
import sys
sys.path.append("conf")
from config import app_cfg, sid

# Set your AWS credentials
os.environ['AWS_ACCESS_KEY_ID'] = app_cfg["aws_config_pass"]
os.environ['AWS_SECRET_ACCESS_KEY'] = app_cfg["aws_config_key"]
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'  # Change to your desired region

# Set the S3 bucket name and the prefix for the files
bucket_name = 'data-blusim-care'
s3_prefix = sid  # Replace with your desired prefix

# Define the time interval (in hours) to fetch files from the last 15 hours
hours_back = 15

# Get the current date and time
current_time = datetime.datetime.now()
end_time = current_time.strftime("%Y-%m-%d_%H")

# Calculate the start time by subtracting hours_back from the current time
start_time = (current_time - datetime.timedelta(hours=hours_back)).strftime("%Y-%m-%d_%H")

# Initialize the S3 client
s3 = boto3.client('s3')

# List objects in the S3 bucket
try:
    response = s3.list_objects_v2(Bucket=bucket_name, Prefix=s3_prefix)
    files = response.get('Contents', [])
    
    # Filter files based on their filenames
    filtered_files = [f['Key'] for f in files if start_time <= f['Key'].split('_')[1] <= end_time]

    # Download the filtered files
    for file_key in filtered_files:
        local_filename = os.path.basename(file_key)
        s3.download_file(bucket_name, file_key, local_filename)
        print(f"Downloaded {file_key} to {local_filename}")

except NoCredentialsError:
    print("AWS credentials not found. Make sure you have set your AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
except Exception as e:
    print(f"An error occurred: {e}")

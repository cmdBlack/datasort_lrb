import pandas as pd
import os
import re

import numpy as np
from tqdm import tqdm
import pathlib
from datetime import datetime
import glob

def list_csv_files(folder_path):
    """
    Lists all CSV files in a given folder path.

    Args:
    folder_path (str): The path to the folder.

    Returns:
    list: A list of strings, each string is a path to a CSV file.
    """
    csv_files = glob.glob(os.path.join(folder_path, "*.csv"))
    return csv_files

def clean_filename(name):
    # Keep only alphanumeric, spaces, underscores, and dashes
    return re.sub(r'[^\w\s\-]', '', name).strip().replace(' ', '_')

def process_df(frame):
        frame["timestamp"] = pd.to_datetime(frame["DateTime"], format="mixed")
        frame["timestamp"] = frame["timestamp"] - pd.to_timedelta(8, unit='h')
        
        # 3.If timestamp falls exactly on (00:00:00), shift it back 1 second
        # so it is recognized as the final moment (23:59:59) of the PREVIOUS day.
        is_midnight = frame["timestamp"].dt.time == pd.Timestamp('00:00:00').time()
        frame.loc[is_midnight, "timestamp"] = frame.loc[is_midnight, "timestamp"] - pd.to_timedelta(1, unit='s')
        
        # 4. Extract date, time, and month keys from the properly adjusted timestamp
        frame["date"] = frame["timestamp"].dt.strftime("%Y-%m-%d")
        frame["time"] = frame["timestamp"].dt.strftime("%H:%M:%S")
        frame["timestamp1"] = frame["timestamp"].dt.strftime("%Y-%m")

        frame.set_index('timestamp', inplace=True)
        frame2 = frame.copy()
        
        frame['datetime'] = [item.strftime("%Y-%m-%d %H:%M:%S") for item in frame.index]
        frame["date"] = frame["datetime"].str.split(pat=" ", n=1, expand=True)[0]
        frame["time"] = frame["datetime"].str.split(pat=" ", n=1, expand=True)[1]
        del frame['datetime']

        frame['time'] = pd.to_datetime(frame["time"], format='%H:%M:%S')
        frame['time'] = [item.time() for item in frame['time']]
        frame['time'] = [item.strftime("%H:%M:%S") for item in frame['time']]
        
        frame['time'] = [
            item.replace('23:59:59', '24:00:00').replace('00:00:00', '24:00:00').replace(':', '')[:4] + 'Z'
            for item in frame['time']
        ]
        
        frame3 = frame.pivot_table(index='time', columns='date', values='Value', aggfunc='first')
        
        frame4 = frame3.copy()
        
        sum_lst = []
        mean_lst = []
        max_lst = []
        min_lst = []
        for date in frame4.columns:
            sum_lst.append(frame4[date].sum())
            mean_lst.append(frame4[date].mean())
            max_lst.append(frame4[date].max())
            min_lst.append(frame4[date].min())
        frame4.loc['SUM'] = sum_lst
        frame4.loc['MEAN'] = mean_lst
        frame4.loc['MAX'] = max_lst
        frame4.loc['MIN'] = min_lst
        
        
        return frame4


def split_csv_by_column(input_file, output_dir='outputs'):
    # Read the main CSV
    df = pd.read_csv(input_file)
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # Check if DateTime column exists
    if 'DateTime' not in df.columns:
        raise ValueError("The input CSV must contain a 'DateTime' column.")
        
    # Extract the base name of the input file without its extension
    input_base_name = os.path.splitext(os.path.basename(input_file))[0]
    
    # Determine specific subfolder based on the source CSV filename keyword
    if 'RF' in input_base_name:
        subfolder = os.path.join(output_dir, 'rainfall')
    elif 'WL' in input_base_name:
        subfolder = os.path.join(output_dir, 'waterlevel')
    else:
        subfolder = os.path.join(output_dir, 'Others')
        
    # Ensure the targeted subfolder exists
    if not os.path.exists(subfolder):
        os.makedirs(subfolder)
    
    
    # Iterate through all columns other than DateTime
    for col in df.columns:
        if col == 'DateTime':
            continue
            
        # Create a new DataFrame with DateTime and the current column
        new_df = df[['DateTime', col]].copy()
        
        # Replace the original column name with a standardized one (e.g., 'Value')
        new_df.columns = ['DateTime', 'Value']
        
        dframe = process_df(new_df)
        
        # Generate a safe filename
        safe_col_name = clean_filename(col)
        output_filename = os.path.join(subfolder, f"{safe_col_name}_{input_base_name}.csv")
        # Save to CSV
        dframe.to_csv(output_filename, index_label='time(utc)')
        print(f"Created: {output_filename}")

if __name__ == '__main__':

    folder_path = "data/"
    csv_file_list = list_csv_files(folder_path)
    now = datetime.now()

    for csv_orig in csv_file_list:
        
        input_csv = csv_orig
        
        if os.path.exists(input_csv):
            split_csv_by_column(input_csv)
        else:
            print(f"Error: Standard input file '{input_csv}' not found.")
            print("Please ensure your CSV file is in the same directory and named correctly.")

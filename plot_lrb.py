import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#import matplotlib.ticker as ticker
import matplotlib.patches as mpatches
from tqdm import tqdm
import os
import glob
import shutil

# month dictionary
month_dict = {
    "JANUARY": "01",
    "FEBRUARY": "02",
    "MARCH": "03",
    "APRIL": "04",
    "MAY": "05",
    "JUNE": "06",
    "JULY": "07",
    "AUGUST": "08",
    "SEPTEMBER": "09",
    "OCTOBER": "10",
    "NOVEMBER": "11",
    "DECEMBER": "12"
}

def find_key_by_value(dictionary, target_value):
    """
    Finds the key in a dictionary associated with a given value.

    Args:
        dictionary: The dictionary to search.
        target_value: The value to find.

    Returns:
        The key if found, otherwise None.
    """
    for key, value in dictionary.items():
        if value == target_value:
            return key
    return None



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
    
    
def create_dir(dir):
    # Create output directory if it doesn't exist
    if not os.path.exists(dir):
        os.makedir(dir)


# color code for rainfall category
global colors
def find_color(v):
    global colors
    if v > 30:
        colors = "purple"   # torrential
    elif 15 < v < 31:
        colors = "red"      # intense
    elif 7.5 < v < 16:
        colors = "orange"   # heavy
    elif 2.4 < v < 7.6:
        colors = "green"    # moderate
    elif v < 2.5:
        colors = "blue"     # light
    else:
        colors = "blue"

    return colors

folder_path_wl = "outputs/waterlevel"
folder_path_rr = "outputs/rainfall"
wl_file_list = list_csv_files(folder_path_wl)
rr_file_list = list_csv_files(folder_path_rr)
print(wl_file_list)
print(rr_file_list)


create_dir("outputs/waterlevel/png")
create_dir("outputs/waterlevel/svg")


create_dir("outputs/rainfall/png")
create_dir("outputs/rainfall/svg")

##copy datalogs.csv to monthly-table
#destination_path = "outputs/monthly-table/"
#target_loc = "datalogs.csv"
##shutil.copy(target_loc, destination_path)
#
#
#try:
#    if not os.path.exists(destination_path):
#        os.makedirs(destination_path)
#    shutil.copy2(target_loc, destination_path)
#    print("File copied successfully.")
#except FileNotFoundError:
#    print("Source file not found.")
#except OSError as e:
#    print(f"Error copying file: {e}")


for csv in tqdm(wl_file_list):
    data = pd.read_csv(csv)
    df = pd.DataFrame(data)
    df.set_index('time(utc)', inplace=True)
    df.drop(labels='SUM', inplace=True)
    df.drop(labels='MEAN', inplace=True)
    df.drop(labels='MAX', inplace=True)
    df.drop(labels='MIN', inplace=True)
    time_utc = list(df.index)
    alert = np.zeros(len(df))
    alarm = np.zeros(len(df))
    critical = np.zeros(len(df))
    #year_month = df.columns[0][:8].replace('/', '-')
    year_month = df.columns[0][:8]
    year_month_title = find_key_by_value(month_dict, year_month[5:7]) + " " + year_month[:4]

    title = ''
    if 'Gilbert' in csv:
        #alert += 6.5
        #alarm += 7.5
        #critical += 9.5
        alert += 6.24
        alarm += 7.88
        critical += 9.31
        title = 'GILBERT (LAOAG CITY) WATERLEVEL'
        #title = 'BANTAY WATERLEVEL' if 'wl' in csv else 'BANTAY RAINFALL'
    elif 'Sarrat' in csv:
        alert += 14.11
        alarm += 15.18
        critical += 16.21
        title = 'SARRAT WATERLEVEL'
        # title = 'DOLORES WATERLEVEL' if 'wl' in csv else 'DOLORES RAINFALL'

    elif 'Callusa' in csv:
        alert += 27.86
        alarm += 29.35
        critical += 30.72
        title = 'CALLUSA (PIDDIG) WATERLEVEL'
        # title = 'LAPAZ WATERLEVEL' if 'wl' in csv else 'LAPAZ RAINFALL'

    elif 'Bagbag' in csv:
        alert += 39.56
        alarm += 40.42
        critical += 41.28
        title = 'BAGBAG (SOLSONA) WATERLEVEL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'
    
    elif 'Darasdas' in csv:
        alert += 34.83
        alarm += 36.06
        critical += 37.25
        title = 'DARASDAS (MARCOS) WATERLEVEL'
        
    elif 'Gasgas' in csv:
        alert += 44.95
        alarm += 45.88
        critical += 46.78
        title = 'GASGAS (SOLSONA) WATERLEVEL'
        # title = 'DOLORES WATERLEVEL' if 'wl' in csv else 'DOLORES RAINFALL'

    elif 'Madongan' in csv:
        alert += 128.54
        alarm += 129.64
        critical += 130.73
        title = 'MADONGAN (DINGRAS) WATERLEVEL'
        # title = 'LAPAZ WATERLEVEL' if 'wl' in csv else 'LAPAZ RAINFALL'

    elif 'Bonggo' in csv:
        alert += 106.93
        alarm += 108.58
        critical += 110.08
        title = 'BONGGO (NUEVA ERA) WATERLEVEL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'
    
    elif 'Tabtabgan' in csv:
        alert += 46.21
        alarm += 47.07
        critical += 47.93
        title = 'TABTABAGAN (BANNA) WATERLEVEL'
        
    elif 'Mangato' in csv:
        alert += 5.34
        alarm += 6.85
        critical += 8.27
        title = 'MANGATO (LAOAG CITY) WATERLEVEL'
        # title = 'LAPAZ WATERLEVEL' if 'wl' in csv else 'LAPAZ RAINFALL'

    elif 'Araniw' in csv:
        alert += 1.62
        alarm += 2.85
        critical += 3.90
        title = 'ARANIW (LAOAG CITY) WATERLEVEL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'
    
    elif 'Manalpac' in csv:
        alert += 114.84
        alarm += 116.00
        critical += 117.10
        title = 'MANALPAC (SOLSONA) WATERLEVEL'
        
    else:
        pass
        #alert += 0
        #alarm += 0
        #critical += 0
        #title = 'SAN JULIAN WATERLEVEL'

    # create the figure and axes
    fig, axes = plt.subplots(6, int(np.ceil(len(df.columns) / 6)), figsize=(18, 18), sharex=True, sharey=True)

    # unpack all the axes subplots
    axe = axes.ravel()

    # plt.title("BANTAY WATERLEVEL")
    # plt.ylabel("Calorie Burnage")

    # assign the plot to each subplot in axe
    for i, c in enumerate(df.columns):
        #if 'wl' in csv:
        #axe[i].plot(time_utc, alert, label=c)
        axe[i].plot(alert, color="yellow", linestyle="dashed")
        axe[i].plot(alarm, color="orange", linestyle="dashed")
        axe[i].plot(critical, color="red", linestyle="dashed")
        df[c].plot(ax=axe[i], color="blue")
        # axe[i].legend(fontsize='small', loc='upper right')
        axe[i].legend(loc='upper center', bbox_to_anchor=(0.5, 1.15))
        #else:
        #   pass
            # rr use bargraph

    plt.suptitle(title + " " +  year_month_title, y=0.92, fontsize='xx-large', fontweight='extra bold')
    plt.annotate('KM', xy=(1, -0.2), xycoords='axes fraction')
    # plt.show()
    fig.savefig('outputs/waterlevel/svg/' + year_month + title + '.svg')
    fig.savefig('outputs/waterlevel/png/' + year_month + title + '.png', dpi=400, bbox_inches='tight')
    plt.close()





for csv in tqdm(rr_file_list):
    data = pd.read_csv(csv)
    df = pd.DataFrame(data)
    df.set_index('time(utc)', inplace=True)
    df.drop(labels='SUM', inplace=True)
    df.drop(labels='MEAN', inplace=True)
    df.drop(labels='MAX', inplace=True)
    df.drop(labels='MIN', inplace=True)
    time_utc = list(df.index)

    # create a list of time with interval of 10mins
    list_10min = [f'{i:02d}:{j:02d}:00' for i in range(24) for j in range(0, 60, 10)]
    list_10min = pd.to_datetime(list_10min, format='%H:%M:%S')
    df['time_10mins'] = list_10min
    df = df.resample('1h', on='time_10mins').sum()
    # create a list of time with interval of 1hour
    list_1H = [f'{i + 1:02d}:00' for i in range(24)]
    list_1H = [item.replace('00:00:00', '24:00:00').replace(':', '')[:4] + 'Z' for item in list_1H]

    df['time_utc'] = list_1H
    df.set_index('time_utc', inplace=True)

    year_month = df.columns[0][:8]
    year_month_title = find_key_by_value(month_dict, year_month[5:7]) + " " + year_month[:4]


    title=''
    if 'Piddig' in csv:
        title = 'PIDDIG RAINFALL'
        # title = 'BANTAY WATERLEVEL' if 'wl' in csv else 'BANTAY RAINFALL'
    elif 'Solsona' in csv:
        title = 'SOLSONA RAINFALL'
        # title = 'DOLORES WATERLEVEL' if 'wl' in csv else 'DOLORES RAINFALL'

    elif 'Marcos' in csv:
        title = 'MARCOS RAINFALL'
        # title = 'LAPAZ WATERLEVEL' if 'wl' in csv else 'LAPAZ RAINFALL'

    elif 'Nueva' in csv:
        title = 'NUEVA ERA RAINFALL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'
        
    elif 'Banna' in csv:
        title = 'BANNA RAINFALL'
        
    elif 'Carasi' in csv:
        title = 'CARASI RAINFALL'
        # title = 'DOLORES WATERLEVEL' if 'wl' in csv else 'DOLORES RAINFALL'

    elif 'Madongan' in csv:
        title = 'MADONGAN RAINFALL'
        # title = 'LAPAZ WATERLEVEL' if 'wl' in csv else 'LAPAZ RAINFALL'

    elif 'Laoag' in csv:
        title = 'PAGASA LAOAG RAINFALL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'

    elif 'Sta_Rosa' in csv:
        title = 'STA. ROSA RAINFALL'
        
    elif 'Papa_Dam' in csv:
        title = 'PAPA DAM RAINFALL'
        # title = 'SAN JULIAN WATERLEVEL' if 'wl' in csv else 'SAN JULIAN RAINFALL'

    elif 'Gilbert' in csv:
        title = 'GILBERT BRIDGE RAINFALL'

    else:
        title = 'RAINFALL'

    blue_patch = mpatches.Rectangle((0, 0), 1, 1, fc="blue", label="Light Rains (<2.5mm/hr)")
    green_patch = mpatches.Rectangle((0, 0), 1, 1, fc="green", label="Moderate Rains (2.5-7.5 mm/hr)")
    orange_patch = mpatches.Rectangle((0, 0), 1, 1, fc="orange", label="Heavy Rains (7.6-15 mm/hr)")
    red_patch = mpatches.Rectangle((0, 0), 1, 1, fc="red", label="Intense Rains (15.1-30 mm/hr)")
    purple_patch = mpatches.Rectangle((0, 0), 1, 1, fc="purple", label="Torrential Rains (> 30 mm/hr)")


    # create the figure and axes
    #fig1, axes1 = plt.subplots(6, int(np.ceil(len(df.columns) / 6)), figsize=(18, 18), sharex=True, sharey=True)
    fig1, axes1 = plt.subplots(6, int(np.ceil(len(df.columns) / 6)), figsize=(18, 18), sharex=False)

    # unpack all the axes subplots
    axe1 = axes1.ravel()


    # assign the plot to each subplot in axe
    for i, c in enumerate(df.columns):

        colors = [find_color(v) for v in df[c]]
        df[c].plot(ax=axe1[i], kind='bar', color=colors, rot=0, xlabel="")
        axe1[i].locator_params(axis='x', tight=True, nbins=3)

        axe1[i].legend(loc='upper center', bbox_to_anchor=(0.5, 1.15))
        plt.legend(handles=[blue_patch, green_patch, orange_patch, red_patch, purple_patch],
                   bbox_to_anchor=(1, 8.2), loc='upper right', borderaxespad=0)
        plt.subplots_adjust(wspace=0.3, hspace=0.3)



    plt.suptitle(title + " " +  year_month_title, y=0.92, fontsize='xx-large', fontweight='extra bold')
    plt.annotate('KM', xy=(1, -0.2), xycoords='axes fraction')
    # plt.locator_params(axis='x', tight=True, nbins=10)
    fig1.savefig('outputs/rainfall/svg/' + year_month + title + '.svg')
    fig1.savefig('outputs/rainfall/png/' + year_month + title + '.png', dpi=400, bbox_inches='tight')
    plt.close()


print("DONE")

import numpy as np
import pandas as pd
import glob

def load_data(path):
    total_files = glob.glob(path)
    sorted_files = sorted(total_files, reverse=True)
    raw_data = pd.read_csv(sorted_files[0],header=2)
    filter_data = raw_data.iloc[:, np.r_[0, 59:70]]    
    return filter_data


if __name__ == '__main__':
    print(type(load_data('./Data/*.csv')))

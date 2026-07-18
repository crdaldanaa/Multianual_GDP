from load_data import *

def clean_nan_countries(df):
    df = df.dropna(subset=['Country Name'])
    return df

if __name__=='__main__':
    print(clean_nan_countries(load_data('./Data/*.csv')))
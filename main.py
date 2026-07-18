from clean_data import *
from load_data import *
from visualization import *

def run():
    return chloroleptic_map(clean_nan_countries(load_data('./Data/*.csv')))
    

if __name__=='__main__':
    fig=run()
    fig.show()
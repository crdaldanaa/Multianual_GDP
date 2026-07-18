from clean_data import *
from load_data import *
from visualization import *

def run():
    data = clean_nan_countries(load_data('./Data/Historic_PIB_*.csv'))
    metadata = load_country_metadata('./Data/Metadata_Country_*.csv')
    data = filter_aggregates(data, metadata)
    return chloroleptic_map(data)


if __name__=='__main__':
    fig=run()
    fig.show()
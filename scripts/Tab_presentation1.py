import pandas as pd

def new_column(df):

    country_name = "India"
    df_country = df[df['Country Name'].str.strip().str.lower() == country_name.lower()]
    resolution_by_year = df_country.groupby('Year')['Incident Resolution Time (in Hours)'].mean().reset_index()
    df_merged = df.merge(resolution_by_year, on='Year', how='left', suffixes=('', '_avg'))
    df_merged['Resolution_by_year'] = df_merged['Incident Resolution Time (in Hours)_avg'].round().astype('Int64')
    return df_merged

def get_output_schema():
    return pd.DataFrame({   
        'Country Name': prep_string(), 
        'Year': prep_int(),
        'Defense Mechanism Used': prep_string(),
        'Incident Resolution Time (in Hours)': prep_decimal(),
        'Target Industry':prep_string(),
        'Attack Source': prep_string(),
        'Security Vulnerability Type': prep_string(),  
        'Threat Level':prep_string(),                
        'Country': prep_string(),   
        'Financial Losses(in millions $)':prep_decimal(),
        'Number of Affected Users': prep_int(),
        'Attack Type': prep_string(),
        'Resolution_by_year': prep_int(),
    })

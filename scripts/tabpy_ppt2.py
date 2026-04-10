def add_resolution_category(df):
    df.columns = df.columns.str.strip()
    def categorize(hours):
        if hours <= 18:
            return "Short"
        elif hours <= 24:
            return "Medium"
        else:
            return "Long"
    df["Resolution_Category"] = df["Incident Resolution Time (in Hours)"].apply(categorize)
    return df

def get_output_schema():
    return pd.DataFrame({
        'Year': prep_int(),
        'Resolution_Category': prep_string(),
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
        
    })
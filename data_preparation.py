"""
Phase 1: Data Preparation
This script cleans and filters the world cities dataset to extract only Pakistani cities
with necessary columns: City Name, Latitude, and Longitude.
"""

import pandas as pd
import os

def load_world_cities(csv_path):
    """Load the world cities CSV file"""
    print(f"Loading cities from {csv_path}...")
    df = pd.read_csv(csv_path)
    print(f"Total cities in dataset: {len(df)}")
    print(f"Columns available: {list(df.columns)}")
    return df

def filter_pakistan_cities(df):
    """Filter to keep only Pakistani cities"""
    print("\nFiltering for Pakistan cities...")
    # Filter by country
    pakistan_df = df[df['country'].str.lower() == 'pakistan'].copy()
    print(f"Cities in Pakistan: {len(pakistan_df)}")
    return pakistan_df

def extract_required_columns(df):
    """Extract only required columns: city name, latitude, longitude"""
    print("\nExtracting required columns...")
    # Rename columns for clarity
    required_df = df[['city', 'lat', 'lng']].copy()
    required_df.columns = ['City', 'Latitude', 'Longitude']
    print(f"Columns extracted: {list(required_df.columns)}")
    return required_df

def validate_data(df):
    """Validate the cleaned data"""
    print("\n--- Data Validation ---")
    print(f"Total records: {len(df)}")
    print(f"Missing values:")
    print(df.isnull().sum())
    
    # Check latitude range
    print(f"\nLatitude range: {df['Latitude'].min():.2f} to {df['Latitude'].max():.2f}")
    
    # Check longitude range
    print(f"Longitude range: {df['Longitude'].min():.2f} to {df['Longitude'].max():.2f}")
    
    # Pakistan approximate bounds:
    # Latitude: 24°N to 37°N, Longitude: 61°E to 77°E
    lat_valid = (df['Latitude'] >= 23) & (df['Latitude'] <= 38)
    lon_valid = (df['Longitude'] >= 60) & (df['Longitude'] <= 78)
    
    valid_coords = lat_valid & lon_valid
    print(f"\nRecords with valid Pakistan coordinates: {valid_coords.sum()}")
    
    return df

def remove_duplicates(df):
    """Remove duplicate entries"""
    print("\nRemoving duplicates...")
    initial_count = len(df)
    df = df.drop_duplicates(subset=['City'], keep='first')
    removed = initial_count - len(df)
    print(f"Duplicates removed: {removed}")
    print(f"Remaining records: {len(df)}")
    return df

def sort_data(df):
    """Sort cities alphabetically"""
    print("\nSorting cities alphabetically...")
    df = df.sort_values('City').reset_index(drop=True)
    return df

def save_cleaned_data(df, output_path):
    """Save cleaned data to new CSV"""
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"\n✓ Cleaned data saved to: {output_path}")
    print(f"File size: {os.path.getsize(output_path)} bytes")

def display_sample(df):
    """Display sample of cleaned data"""
    print("\n--- Sample of Cleaned Data (First 10 cities) ---")
    print(df.head(10).to_string(index=False))
    print("\n--- Sample of Cleaned Data (Last 10 cities) ---")
    print(df.tail(10).to_string(index=False))

def main():
    """Main execution"""
    print("=" * 60)
    print("PHASE 1: DATA PREPARATION")
    print("=" * 60)
    
    # File paths
    input_file = "simplemaps_worldcities_basicv1.901/worldcities.csv"
    output_file = "pakistan_cities_cleaned.csv"
    
    try:
        # Step 1: Load data
        df = load_world_cities(input_file)
        
        # Step 2: Filter for Pakistan
        df = filter_pakistan_cities(df)
        
        # Step 3: Extract required columns
        df = extract_required_columns(df)
        
        # Step 4: Remove duplicates
        df = remove_duplicates(df)
        
        # Step 5: Sort alphabetically
        df = sort_data(df)
        
        # Step 6: Validate data
        df = validate_data(df)
        
        # Step 7: Save cleaned data
        save_cleaned_data(df, output_file)
        
        # Step 8: Display sample
        display_sample(df)
        
        print("\n" + "=" * 60)
        print("✓ PHASE 1 COMPLETE: Data Preparation Successful!")
        print("=" * 60)
        
        return output_file
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("Make sure the worldcities.csv file is in the correct location")
        return None
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return None

if __name__ == "__main__":
    main()

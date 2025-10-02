# Step 1: Import necessary libraries for analysis and visualization
# As recommended in the project guidelines 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load the dataset from the CSV file
# Download the dataset from: https://www.kaggle.com/datasets/bhadramohit/climate-change-dataset 
file_path = 'climate_change_dataset.csv' # Make sure the CSV file is in the same directory

try:
    climate_df = pd.read_csv(file_path)
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
    print("Please download the dataset from the link and place it in the correct directory.")
    climate_df = None

# Proceed only if the dataframe was loaded successfully
if climate_df is not None:

    # Step 3: Perform Initial Data Understanding 
    # This is the first step of the analysis framework outlined in the problem statement.

    # a) Display the first few rows to get an overview of the data
    print("\n--- First 5 Rows of the Dataset ---")
    print(climate_df.head())

    # b) Get a concise summary of the dataframe, including data types and non-null values
    print("\n--- Dataset Info ---")
    climate_df.info()

    # c) Check for the number of missing values in each column
    print("\n--- Missing Values Count ---")
    print(climate_df.isnull().sum())

    # d) Generate descriptive statistics for the numerical columns
    print("\n--- Statistical Summary ---")
    print(climate_df.describe())


    # --- Example Visualization (Univariate Analysis) ---
    # This is a starting point for your exploration 

    print("\nGenerating example plot...")
    plt.figure(figsize=(12, 6))
    sns.histplot(data=climate_df, x='Average Temperature (°C)', kde=True, bins=30)
    plt.title('Distribution of Average Annual Temperatures Worldwide')
    plt.xlabel('Average Temperature (°C)')
    plt.ylabel('Frequency (Number of Records)')
    plt.grid(axis='y', alpha=0.75)
    plt.show()
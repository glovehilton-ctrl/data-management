import pandas as pd

def split_names(input_file, output_file):
    # Read the Excel file
    df = pd.read_excel(input_file)
    
    # Ensure 'Name' column exists
    if 'Name' not in df.columns:
        raise ValueError("Input Excel file must have a 'Name' column.")
    
    # Split names into first and last name
    df[['First Name', 'Last Name']] = df['Name'].str.strip().str.split(' ', n=1, expand=True)
    
    # Save to new Excel file
    df.to_excel(output_file, index=False)

if __name__ == "__main__":
    input_path = "input.xlsx"   # Change to your input file name
    output_path = "output.xlsx" # Change to your desired output file name
    split_names(input_path, output_path)
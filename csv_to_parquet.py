# convert_csv_to_parquet.py


from pathlib import Path
import pandas as pd
import tkinter as tk
from tkinter import filedialog


def main():
    # Select the folder
    root = tk.Tk()
    root.withdraw()

    folder = filedialog.askdirectory(
        title="Select folder containing CSV files"
    )   
    root.destroy()

    if not folder:
        print("No folder selected. Exiting.")
        return

    folder = Path(folder)

    # Find CSV files containing the specified text in their names
    csv_files = [
        file for file in folder.iterdir()
        if file.is_file()
        and file.suffix.lower() == ".xlsx"
        and "TO MSALEH" in file.name.upper()
    ]

    if not csv_files:
        print("No matching CSV files found.")
        return

    print(f"Found {len(csv_files)} matching CSV files.\n")

    for csv_file in csv_files:
        parquet_file = csv_file.with_suffix(".parquet")

        try:
            print(f"Converting: {csv_file.name}")

            # Read CSV and convert to Parquet
            df = pd.read_excel(
                csv_file
            )

            df.to_parquet(
                parquet_file,
                index=False,
                engine="pyarrow"
            )

            # Delete the CSV only after successful conversion
            # csv_file.unlink()

            print(f"Success: {parquet_file.name}")
            # print(f"Deleted: {csv_file.name}\n")

        except Exception as e:
            print(f"ERROR processing {csv_file.name}: {e}")
            print("Original CSV retained if deletion was not reached.\n")

    print("Processing completed.")


if __name__ == "__main__":
    main()
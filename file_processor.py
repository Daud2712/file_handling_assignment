# file_processor.py

def process_file(input_filename, output_filename):
    """
    Reads content from an input file, modifies it, and writes to an output file.
    Includes error handling for common file-related issues.
    """
    try:
        # --- File Read & Write Challenge ---
        
        # 'with open' handles closing the file automatically
        print(f"Attempting to read from '{input_filename}'...")
        with open(input_filename, 'r') as source_file:
            # Read all lines from the source file into a list
            lines = source_file.readlines()
        
        print("File read successfully. Processing content...")
        
        # Open the new file in 'write' mode ('w')
        # This will create the file if it doesn't exist
        with open(output_filename, 'w') as destination_file:
            # Loop through each line with its index
            for i, line in enumerate(lines):
                # Modify the line: make it uppercase and add a line number
                modified_line = f"Line {i+1}: {line.strip().upper()}\n"
                # Write the modified line to the new file
                destination_file.write(modified_line)
        
        print(f"✅ Success! Modified content saved to '{output_filename}'.")

    # --- Error Handling Lab ---
    
    except FileNotFoundError:
        # This block runs if the file specified by the user does not exist
        print(f"❌ Error: The file '{input_filename}' was not found. Please check the filename and path.")
        
    except PermissionError:
        # This block runs if the script doesn't have permission to read the file
        print(f"❌ Error: You do not have permission to read '{input_filename}'.")

    except Exception as e:
        # A general catch-all for any other unexpected errors
        print(f"An unexpected error occurred: {e}")


# --- Main part of the program ---

if __name__ == "__main__":
    # Ask the user for the filename
    user_filename = input("Please enter the filename to process (e.g., source.txt): ")
    
    # Define the name for the new output file
    processed_filename = "modified_content.txt"
    
    # Call our main function
    process_file(user_filename, processed_filename)
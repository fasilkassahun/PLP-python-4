def modify_file_content(content):
    """Modify the content of the file (example: convert to uppercase)"""
    return content.upper()

def main():
    input_filename = input("Enter the name of the file to read: ").strip()
    output_filename = "modified_" + input_filename
    try:
        with open(input_filename, 'r', encoding='utf-8') as infile:
            content = infile.read()
            print(f"✅ Successfully read from '{input_filename}'.")
        modified_content = modify_file_content(content)
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write(modified_content)
            print(f"✅ Modified content written to '{output_filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()
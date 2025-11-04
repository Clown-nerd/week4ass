import os

def read_and_modify_file(input_filename, output_filename, modification_type):
    """
    Read a file and write a modified version to a new file.
    
    Parameters:
    input_filename (str): Name of the file to read
    output_filename (str): Name of the file to write
    modification_type (str): Type of modification to apply
    
    Returns:
    bool: True if successful, False otherwise
    """
    try:
        # Attempt to open and read the file
        with open(input_filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        print(f"✓ Successfully read file: {input_filename}")
        print(f"  File size: {len(content)} characters")
        
        # Apply modification based on user choice
        if modification_type == '1':
            modified_content = content.upper()
            modification_name = "UPPERCASE"
        elif modification_type == '2':
            modified_content = content.lower()
            modification_name = "lowercase"
        elif modification_type == '3':
            lines = content.split('\n')
            numbered_lines = [f"{i+1}. {line}" for i, line in enumerate(lines)]
            modified_content = '\n'.join(numbered_lines)
            modification_name = "numbered lines"
        elif modification_type == '4':
            modified_content = content[::-1]
            modification_name = "reversed text"
        elif modification_type == '5':
            words = content.split()
            modified_content = f"Word Count: {len(words)}\n\n{content}"
            modification_name = "word count added"
        else:
            modified_content = content
            modification_name = "no modification"
        
        # Write modified content to new file
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        
        print(f"✓ Successfully wrote modified file: {output_filename}")
        print(f"  Modification applied: {modification_name}")
        return True
        
    except FileNotFoundError:
        print(f"\n❌ Error: The file '{input_filename}' does not exist.")
        print("   Please check the filename and try again.")
        return False
    
    except PermissionError:
        print(f"\n❌ Error: Permission denied to read '{input_filename}'.")
        print("   You may not have the necessary permissions.")
        return False
    
    except IOError as e:
        print(f"\n❌ Error: Unable to read the file '{input_filename}'.")
        print(f"   Details: {e}")
        return False
    
    except UnicodeDecodeError:
        print(f"\n❌ Error: Unable to decode '{input_filename}'.")
        print("   The file may be a binary file or use an unsupported encoding.")
        return False
    
    except Exception as e:
        print(f"\n❌ Unexpected error occurred: {e}")
        return False


def display_menu():
    """Display modification options menu."""
    print("\n" + "="*50)
    print("FILE MODIFICATION OPTIONS")
    print("="*50)
    print("1. Convert to UPPERCASE")
    print("2. Convert to lowercase")
    print("3. Add line numbers")
    print("4. Reverse entire text")
    print("5. Add word count at the beginning")
    print("="*50)


def main():
    """Main program function."""
    print("╔" + "="*48 + "╗")
    print("║  FILE READ & WRITE CHALLENGE WITH ERROR LAB  ║")
    print("╚" + "="*48 + "╝")
    
    while True:
        # Get input filename from user
        print("\n📁 Enter the name of the file to read:")
        input_filename = input("   >> ").strip()
        
        if not input_filename:
            print("❌ Filename cannot be empty. Please try again.")
            continue
        
        # Check if file exists before proceeding
        if not os.path.exists(input_filename):
            print(f"\n❌ File '{input_filename}' not found in current directory.")
            print(f"   Current directory: {os.getcwd()}")
            
            # Ask if user wants to try again
            retry = input("\nWould you like to try another filename? (y/n): ").lower()
            if retry != 'y':
                print("Exiting program. Goodbye!")
                return
            continue
        
        # Display modification menu
        display_menu()
        modification_choice = input("\nSelect modification type (1-5): ").strip()
        
        if modification_choice not in ['1', '2', '3', '4', '5']:
            print("❌ Invalid choice. Please select a number between 1 and 5.")
            continue
        
        # Get output filename
        print("\n💾 Enter the name for the output file:")
        output_filename = input("   >> ").strip()
        
        if not output_filename:
            print("❌ Output filename cannot be empty.")
            continue
        
        # Warn if output file already exists
        if os.path.exists(output_filename):
            overwrite = input(f"\n⚠️  File '{output_filename}' already exists. Overwrite? (y/n): ").lower()
            if overwrite != 'y':
                print("Operation cancelled.")
                continue
        
        # Process the file
        print("\n" + "-"*50)
        print("PROCESSING...")
        print("-"*50)
        
        success = read_and_modify_file(input_filename, output_filename, modification_choice)
        
        if success:
            print("\n✅ File processing completed successfully!")
        else:
            print("\n⚠️  File processing failed.")
        
        # Ask if user wants to process another file
        another = input("\n\nProcess another file? (y/n): ").lower()
        if another != 'y':
            print("\n" + "="*50)
            print("Thank you for using the File Processor!")
            print("="*50)
            break


if __name__ == "__main__":
    main()

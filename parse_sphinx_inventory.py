import zlib
import os
import sys

def display_sphinx_inventory(filepath):
    """
    Parses and displays the contents of a Sphinx objects.inv file.
    """
    print(f"--- Displaying Sphinx Inventory: {filepath} ---")

    try:
        with open(filepath, 'rb') as f:
            header_lines = []
            compressed_data_marker_found = False

            # Read header lines until the zlib marker
            while True:
                line = f.readline()
                if not line:
                    print("Error: End of file reached before zlib marker.")
                    return

                decoded_line = line.decode('utf-8').strip()
                header_lines.append(decoded_line)

                if "# The remainder of this file is compressed using zlib." in decoded_line:
                    compressed_data_marker_found = True
                    break

            if not compressed_data_marker_found:
                print("Error: Zlib compressed data marker not found in header.")
                return

            print("\n--- Header Information ---")
            for h_line in header_lines:
                print(f"  {h_line}")
            print("-" * 30)

            # Read the rest of the file (which is the zlib compressed data)
            compressed_data = f.read()

            # Decompress the data
            decompressed_data = zlib.decompress(compressed_data)
            decoded_content = decompressed_data.decode('utf-8')

            # Parse the decompressed content line by line
            inventory_items = []
            for line in decoded_content.strip().split('\n'):
                # Each line is expected to be: domain:role:name type priority uri dispname
                # We use split(None, 4) to split by any whitespace, at most 4 times,
                # ensuring that uri and dispname parts are kept together even if they contain spaces.
                parts = line.split(None, 4)

                if len(parts) == 5:
                    full_name, obj_type, priority_str, uri, dispname = parts

                    # Extract the simple name from the full_name (e.g., 'os' from 'py:module:os')
                    simple_name = full_name.split(':')[-1]

                    # Substitute $name in URI if present
                    if '$' in uri:
                        uri = uri.replace('$name', simple_name)

                    # Handle display name if it's '-'
                    if dispname == '-':
                        dispname = simple_name

                    try:
                        priority = int(priority_str)
                    except ValueError:
                        priority = -1 # Indicate parse error

                    inventory_items.append({
                        'full_name': full_name,
                        'type': obj_type,
                        'priority': priority,
                        'uri': uri,
                        'dispname': dispname
                    })
                else:
                    print(f"Warning: Skipping malformed line in inventory data: '{line}' (parts: {len(parts)})")

            print(f"\n--- Parsed Inventory Items ({len(inventory_items)} total) ---")
            # Print a few example items
            for i, item in enumerate(inventory_items[:25]): # Display first 25 items
                print(f"\n  Item {i+1}:")
                print(f"    Full Name: {item['full_name']}")
                print(f"    Type:      {item['type']}")
                print(f"    URI:       {item['uri']}")
                print(f"    Display:   {item['dispname']}")
                print(f"    Priority:  {item['priority']}")
            if len(inventory_items) > 25:
                print(f"\n... and {len(inventory_items) - 25} more items.")
            print("-" * 30)

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
    except zlib.error as e:
        print(f"Error decompressing zlib data: {e}")
    except UnicodeDecodeError as e:
        print(f"Error decoding file content (expected UTF-8): {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # --- Example Usage ---
    # 1. You can pass the path to your objects.inv file as a command-line argument:
    #    python your_script_name.py path/to/your/docs/_build/html/objects.inv

    # 2. Or, if no argument is given, it will create a dummy objects.inv for demonstration.

    if len(sys.argv) > 1:
        inventory_file_path = sys.argv[1]
        display_sphinx_inventory(inventory_file_path)
    else:
        print("No file path provided. Creating a dummy 'objects.inv' for demonstration.")
        print("To parse a real file, run: python script.py /path/to/objects.inv\n")

        dummy_filepath = "dummy_objects.inv"

        # Content for the header (plain text)
        dummy_header = """# Sphinx inventory version 2
# Project: Demo Project
# Version: 0.1
# The remainder of this file is compressed using zlib.
"""

        # Content for the inventory data (to be compressed)
        # Each line represents an inventory item:
        # domain:role:name type priority uri dispname
        dummy_inventory_data = """py:module:my_project.module module 1 ../module.html my_project.module
py:function:my_project.module.hello function 1 ../module.html#hello hello
py:class:my_project.MyClass class 1 ../module.html#MyClass MyClass
py:method:my_project.MyClass.do_something method 1 ../module.html#my_project.MyClass.do_something do_something
std:doc:introduction doc 1 ../introduction.html -
std:label:welcome_label label 1 ../index.html#welcome_label Welcome!
py:exception:MyError exception 1 ../api.html#MyError MyError
std:term:important_term term 0 ../glossary.html#important_term important term
"""

        try:
            # Write the dummy file
            with open(dummy_filepath, 'wb') as f:
                f.write(dummy_header.encode('utf-8'))
                f.write(zlib.compress(dummy_inventory_data.encode('utf-8')))
            
            print(f"Dummy file '{dummy_filepath}' created.")
            display_sphinx_inventory(dummy_filepath)
        except Exception as e:
            print(f"Failed to create or process dummy file: {e}")
        finally:
            # Clean up the dummy file
            if os.path.exists(dummy_filepath):
                # os.remove(dummy_filepath) # Uncomment to remove the dummy file after execution
                print(f"Dummy file '{dummy_filepath}' not removed. You can inspect it manually.")


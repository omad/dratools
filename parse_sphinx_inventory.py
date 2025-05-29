import zlib
import os
import sys
from collections import defaultdict

def display_sphinx_inventory(filepath):
    """
    Parses and displays the contents of a Sphinx objects.inv file,
    providing a comprehensive summary of item types, counts, and examples.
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
            inventory_by_type = defaultdict(list) # Stores items grouped by their type
            total_items = 0

            for line in decoded_content.strip().split('\n'):
                parts = line.split(None, 4) # Split by whitespace, max 4 times

                if len(parts) == 5:
                    full_name, obj_type, priority_str, uri, dispname = parts

                    simple_name = full_name.split(':')[-1]

                    if '$' in uri:
                        uri = uri.replace('$name', simple_name)

                    if dispname == '-':
                        dispname = simple_name

                    try:
                        priority = int(priority_str)
                    except ValueError:
                        priority = -1 # Indicate parse error

                    item = {
                        'full_name': full_name,
                        'type': obj_type,
                        'priority': priority,
                        'uri': uri,
                        'dispname': dispname
                    }
                    inventory_by_type[obj_type].append(item)
                    total_items += 1
                else:
                    print(f"Warning: Skipping malformed line in inventory data: '{line}' (parts: {len(parts)})")

            print(f"\n--- Inventory Summary ({total_items} total items) ---")

            if not inventory_by_type:
                print("No inventory items found.")
                return

            # Sort types alphabetically for consistent output
            sorted_types = sorted(inventory_by_type.keys())

            for obj_type in sorted_types:
                items_of_type = inventory_by_type[obj_type]
                count = len(items_of_type)
                print(f"\n--- Type: '{obj_type}' ({count} items) ---")
                
                # Display up to 3 examples for each type
                examples_to_show = 3
                for i, item in enumerate(items_of_type[:examples_to_show]):
                    print(f"  Example {i+1}:")
                    print(f"    Full Name: {item['full_name']}")
                    print(f"    URI:       {item['uri']}")
                    print(f"    Display:   {item['dispname']}")
                
                if count > examples_to_show:
                    print(f"  ... and {count - examples_to_show} more of this type.")
                print("-" * (len(obj_type) + 12)) # Dynamic separator length

            print("\n--- End of Summary ---")

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
    except zlib.error as e:
        print(f"Error decompressing zlib data: {e}")
    except UnicodeDecodeError as e:
        print(f"Error decoding file content (expected UTF-8): {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        inventory_file_path = sys.argv[1]
        display_sphinx_inventory(inventory_file_path)
    else:
        print("No file path provided. Creating a dummy 'objects.inv' for demonstration.")
        print("To parse a real file, run: python script.py /path/to/objects.inv\n")

        dummy_filepath = "dummy_objects.inv"

        dummy_header = """# Sphinx inventory version 2
# Project: Demo Project
# Version: 0.1
# The remainder of this file is compressed using zlib.
"""

        dummy_inventory_data = """py:module:my_project.module module 1 ../module.html my_project.module
py:function:my_project.module.hello function 1 ../module.html#hello hello
py:class:my_project.MyClass class 1 ../module.html#MyClass MyClass
py:method:my_project.MyClass.do_something method 1 ../module.html#my_project.MyClass.do_something do_something
std:doc:introduction doc 1 ../introduction.html -
std:doc:getting_started doc 1 ../getting_started.html Getting Started
std:doc:advanced_topics doc 1 ../advanced.html Advanced Topics
std:label:welcome_label label 1 ../index.html#welcome_label Welcome!
std:label:setup_guide label 1 ../installation.html#setup_guide Setup Guide
py:exception:MyError exception 1 ../api.html#MyError MyError
py:data:VERSION data 1 ../config.html#VERSION VERSION
std:term:important_term term 0 ../glossary.html#important_term important term
std:term:another_term term 0 ../glossary.html#another_term another term
"""

        try:
            with open(dummy_filepath, 'wb') as f:
                f.write(dummy_header.encode('utf-8'))
                f.write(zlib.compress(dummy_inventory_data.encode('utf-8')))
            
            print(f"Dummy file '{dummy_filepath}' created.")
            display_sphinx_inventory(dummy_filepath)
        except Exception as e:
            print(f"Failed to create or process dummy file: {e}")
        finally:
            # os.remove(dummy_filepath) # Uncomment to remove the dummy file after execution
            if os.path.exists(dummy_filepath):
                print(f"Dummy file '{dummy_filepath}' not removed. You can inspect it manually.")


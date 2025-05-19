import zipfile
import argparse
import fnmatch
import sys

def compare_zip_contents(zip1_path, zip2_path, ignore_patterns=None, chunk_size=4096):
    """
    Compares the contents of two ZIP archives (like .whl files).

    Args:
        zip1_path (str): Path to the first ZIP file.
        zip2_path (str): Path to the second ZIP file.
        ignore_patterns (list, optional): A list of glob patterns (e.g., '*.dist-info/RECORD')
            for files where content differences should be noted but not flagged as errors.
            Defaults to ignoring '*.dist-info/RECORD' and '*.dist-info/METADATA'.
        chunk_size (int): Size of chunks to read when comparing file contents.

    Returns:
        bool: True if the comparison finds only identical files or differences
              only in ignored files; False if non-ignored files differ or
              file lists don't match. Prints detailed results.
    """
    if ignore_patterns is None:
        ignore_patterns = ['*.dist-info/RECORD', '*.dist-info/METADATA']

    print(f"Comparing '{zip1_path}' and '{zip2_path}'")
    if ignore_patterns:
        print(f"Ignoring content differences for patterns: {ignore_patterns}")
    print("-" * 30)

    try:
        with zipfile.ZipFile(zip1_path, 'r') as zip1, \
             zipfile.ZipFile(zip2_path, 'r') as zip2:

            names1 = set(zip1.namelist())
            names2 = set(zip2.namelist())

            # 1. Check file listings
            old_only = list(names1 - names2)
            new_only = list(names2 - names1)
            common_files = list(names1.intersection(names2))

            old_only.sort()
            new_only.sort()
            common_files.sort()

            all_good = True # Flag to track if only ignorable differences found

            if old_only:
                print("\nFiles only in the old archive:")
                for name in old_only:
                    print(f"  - {name}")
                all_good = False

            if new_only:
                print("\nFiles only in the new archive:")
                for name in new_only:
                    print(f"  - {name}")
                all_good = False

            if common_files:
                print("\nComparing content of files in both archives:")
                identical_files = []
                different_files_checked = [] # Different and not ignored
                different_files_ignored = [] # Different but ignored

                for name in common_files:
                    # Check if the file matches an ignore pattern
                    is_ignored = any(fnmatch.fnmatch(name, pattern) for pattern in ignore_patterns)

                    try:
                        with zip1.open(name, 'r') as file1, \
                             zip2.open(name, 'r') as file2:

                            contents_match = True
                            while True:
                                chunk1 = file1.read(chunk_size)
                                chunk2 = file2.read(chunk_size)

                                if chunk1 != chunk2:
                                    contents_match = False
                                    break

                                if not chunk1: # Both must be empty if loop continues
                                    break

                            if contents_match:
                                identical_files.append(name)
                            else:
                                if is_ignored:
                                    different_files_ignored.append(name)
                                else:
                                    different_files_checked.append(name)
                                    all_good = False # Found non-ignored difference

                    except Exception as e:
                        print(f"  ! Error comparing '{name}': {e}")
                        # Consider this a difference or error? Flag as different.
                        if is_ignored:
                            different_files_ignored.append(f"{name} (Error: {e})")
                        else:
                            different_files_checked.append(f"{name} (Error: {e})")
                            all_good = False


                print(f"\nIdentical files ({len(identical_files)}):")
                # Optionally print identical files if the list isn't too long
                # for name in identical_files:
                #     print(f"  = {name}")
                print("    (List omitted for brevity)")


                if different_files_checked:
                    print(f"\nFiles with DIFFERENT content (NOT ignored, {len(different_files_checked)}):")
                    for name in different_files_checked:
                        print(f"  ≠ {name}")
                    print("    -> These differences indicate potential issues.")

                if different_files_ignored:
                    print(f"\nFiles with DIFFERENT content (content IGNORED, {len(different_files_ignored)}):")
                    for name in different_files_ignored:
                        print(f"  ≠ {name}")
                    print("    -> These differences were expected or explicitly ignored.")

            print("-" * 30)
            if all_good and not old_only and not new_only and not different_files_checked:
                 print("Comparison successful: Archives are identical or only differ in ignored files.")
            else:
                 print("Comparison found differences.")

            return all_good

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    except zipfile.BadZipFile as e:
        print(f"Error: Bad ZIP file - {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compare the contents of two Python wheel (.whl) files."
                    "Lists files present in one but not the other, and files"
                    "present in both with different content."
    )
    parser.add_argument(
        "old_wheel",
        help="Path to the old wheel file (.whl)"
    )
    parser.add_argument(
        "new_wheel",
        help="Path to the new wheel file (.whl)"
    )
    parser.add_argument(
        "-i", "--ignore",
        action="append",
        help="Glob pattern(s) for file paths whose content differences should "
             "be ignored (e.g., '*.dist-info/RECORD'). Can be used multiple "
             "times. Defaults to ignoring '*.dist-info/RECORD' and "
             "'*.dist-info/METADATA'."
    )
    parser.add_argument(
        "-c", "--chunk-size",
        type=int,
        default=4096,
        help="Chunk size for reading and comparing file contents (default: 4096 bytes)."
    )

    args = parser.parse_args()

    # If --ignore was not provided, use the default patterns
    ignore_patterns = args.ignore if args.ignore is not None else ['*.dist-info/RECORD', '*.dist-info/METADATA']

    success = compare_zip_contents(
        args.old_wheel,
        args.new_wheel,
        ignore_patterns=ignore_patterns,
        chunk_size=args.chunk_size
    )

    if not success:
        sys.exit(1) # Indicate failure via exit code

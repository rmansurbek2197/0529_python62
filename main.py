import os
import hashlib

def calculate_checksum(filename):
    sha256_hash = hashlib.sha256()
    with open(filename, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def find_duplicates(root_dir):
    checksums = {}
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            file_path = os.path.join(root, file)
            checksum = calculate_checksum(file_path)
            if checksum in checksums:
                checksums[checksum].append(file_path)
            else:
                checksums[checksum] = [file_path]
    return {checksum: paths for checksum, paths in checksums.items() if len(paths) > 1}

def main():
    root_dir = input("Enter the directory path to search for duplicates: ")
    duplicates = find_duplicates(root_dir)
    if duplicates:
        print("Duplicates found:")
        for checksum, paths in duplicates.items():
            print(f"Checksum: {checksum}")
            for path in paths:
                print(f"- {path}")
    else:
        print("No duplicates found")

if __name__ == "__main__":
    main()

def delete_duplicates():
    root_dir = input("Enter the directory path to delete duplicates: ")
    duplicates = find_duplicates(root_dir)
    if duplicates:
        for checksum, paths in duplicates.items():
            print(f"Checksum: {checksum}")
            for i, path in enumerate(paths):
                print(f"{i+1}. {path}")
            choice = input("Enter the number of the file to keep, or 'a' to keep all: ")
            if choice.lower() == 'a':
                continue
            try:
                choice = int(choice)
                if choice < 1 or choice > len(paths):
                    print("Invalid choice")
                    continue
                keep_path = paths[choice - 1]
                for path in paths:
                    if path != keep_path:
                        os.remove(path)
                        print(f"Deleted {path}")
            except ValueError:
                print("Invalid choice")
    else:
        print("No duplicates found")

def compare_files():
    file1 = input("Enter the path to the first file: ")
    file2 = input("Enter the path to the second file: ")
    if calculate_checksum(file1) == calculate_checksum(file2):
        print("The files are identical")
    else:
        print("The files are different")

def menu():
    while True:
        print("1. Find duplicates")
        print("2. Delete duplicates")
        print("3. Compare files")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            main()
        elif choice == '2':
            delete_duplicates()
        elif choice == '3':
            compare_files()
        elif choice == '4':
            break
        else:
            print("Invalid choice")

menu()
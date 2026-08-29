import os

def list_directory(path='.'):
    try:
        entries = os.listdir(path)
        print(f"Contents of '{path}':")
        for entry in entries:
            print(entry)
    except FileNotFoundError:
        print(f"Error: Directory '{path}' not found.")
    except PermissionError:
        print(f"Error: Permission denied for '{path}'.")
    except OSError as e:
        print(f"OS error: {e}")

if __name__ == "__main__":
    # You can pass a specific path here
    list_directory('/')
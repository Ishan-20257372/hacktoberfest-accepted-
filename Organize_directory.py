import os
import shutil
from collections import defaultdict

def organize_directory(directory_path):
    """
    Scans a directory and moves files into type-specific folders.
    """
    if not os.path.isdir(directory_path):
        print(f"Error: Directory not found at {directory_path}")
        return

    # Dictionary to map extension to target folder name
    # Use defaultdict to simplify appending to lists later if needed
    category_map = {
        'images': ['.jpg', '.jpeg', '.png', '.gif'],
        'documents': ['.pdf', '.docx', '.txt', '.xlsx'],
        'archives': ['.zip', '.tar', '.gz'],
        'code': ['.py', '.js', '.html', '.css'],
        # Add more categories as needed
    }
    
    # Reverse the map for easier lookup: ext -> folder_name
    ext_to_folder = {}
    for folder_name, extensions in category_map.items():
        for ext in extensions:
            ext_to_folder[ext.lower()] = folder_name.capitalize()

    print(f"Starting organization in: {directory_path}")

    # Iterate through all items in the directory
    for filename in os.listdir(directory_path):
        # Skip directories and the script itself
        if os.path.isdir(os.path.join(directory_path, filename)) or filename == os.path.basename(__file__):
            continue
        
        # Get the file extension
        name, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Determine the target folder name
        target_folder_name = ext_to_folder.get(extension, 'Others')
        target_folder_path = os.path.join(directory_path, target_folder_name)

        # Create the target folder if it doesn't exist
        if not os.path.exists(target_folder_path):
            os.makedirs(target_folder_path)

        # Move the file
        source_path = os.path.join(directory_path, filename)
        destination_path = os.path.join(target_folder_path, filename)
        
        try:
            shutil.move(source_path, destination_path)
            print(f"  Moved: {filename} -> {target_folder_name}/")
        except Exception as e:
            print(f"  Failed to move {filename}: {e}")

# Example Usage (replace '/path/to/your/test_folder' with a real, safe test path)
# organize_directory('./Test_Files_To_Organize')

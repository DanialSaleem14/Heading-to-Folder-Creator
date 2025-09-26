import os
import re

def create_folders_from_file():
    """Read a text file from dokumente folder and create folders based on headings"""
    
    # Check if dokumente folder exists
    if not os.path.exists("dokumente"):
        print("❌ 'dokumente' folder not found")
        return
    
    # Find text files in dokumente folder
    text_files = [f for f in os.listdir("dokumente") if f.endswith('.txt')]
    
    if not text_files:
        print("❌ No .txt files found in dokumente folder")
        return
    
    # Use the first text file found
    file_path = os.path.join("dokumente", text_files[0])
    print(f"📄 Reading file: {text_files[0]}")
    
    try:
        # Read the file
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract headings (lines that look like titles/headings)
        headings = []
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            # Skip empty lines
            if not line:
                continue
            
            # Check if line looks like a heading
            # - All caps
            # - Starts with capital letter and has no periods
            # - Contains keywords like "KAPITEL", "ABSCHNITT", etc.
            if (line.isupper() and len(line) > 3) or \
               (line[0].isupper() and '.' not in line and len(line) > 5) or \
               any(keyword in line.upper() for keyword in ['KAPITEL', 'ABSCHNITT', 'TEIL', 'BEREICH', 'KATEGORIE']):
                headings.append(line)
        
        # If no clear headings found, use all non-empty lines as potential headings
        if not headings:
            print("⚠️ No clear headings found, using all non-empty lines")
            headings = [line.strip() for line in lines if line.strip()]
        
        # Clean up headings for folder names
        folder_names = []
        for heading in headings:
            # Remove special characters and limit length
            clean_name = re.sub(r'[<>:"/\\|?*]', '', heading)
            clean_name = clean_name.strip()
            if len(clean_name) > 50:
                clean_name = clean_name[:50]
            
            if clean_name:
                folder_names.append(clean_name)
        
        # Create sortiert folder if it doesn't exist
        if not os.path.exists("sortiert"):
            os.makedirs("sortiert")
            print("✅ Created 'sortiert' folder")
        
        # Create folders inside sortiert
        created_folders = []
        for folder_name in folder_names:
            folder_path = os.path.join("sortiert", folder_name)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
                created_folders.append(folder_name)
                print(f"✅ Created folder: sortiert/{folder_name}")
            else:
                print(f"📁 Folder already exists: sortiert/{folder_name}")
        
        print(f"\n📊 Summary:")
        print(f"   📄 File read: {text_files[0]}")
        print(f"   📝 Headings found: {len(headings)}")
        print(f"   📁 Folders created: {len(created_folders)}")
        
        if created_folders:
            print(f"\n📂 Created folders in 'sortiert':")
            for folder in created_folders:
                print(f"   - sortiert/{folder}")
        
    except Exception as e:
        print(f"❌ Error reading file: {e}")

if __name__ == "__main__":
    create_folders_from_file()

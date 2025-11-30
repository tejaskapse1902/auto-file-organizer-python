# 🗂 File Organizer Automation Script (Python)

A simple and powerful **Python automation tool** that automatically organizes files inside a selected folder based on their file types.  
This script categorizes files such as **Images, Documents, Videos, Audio, Applications, Compressed files** into respective sub-folders and keeps directories clean and manageable.

---

## 🚀 Features
- Automatically scans a folder and detects file types
- Moves files into category-based subfolders
- Avoids moving other directories
- Supports uppercase and lowercase extensions
- Removes manual file organization effort
- Clean and interactive CLI program

---

## 🧠 Concepts Covered
| Concept | Description |
|---------|-------------|
File Handling | Working with files & directories using `os` |
Automation | Automating repetitive tasks |
Dictionary Mapping | File type grouping |
`os.path` & `shutil` | System-level operations |
Error Handling | Managing invalid folder input |
Loops & Conditions | File filtering & processing |

---

## 📁 Supported File Types
| Category | Extensions |
|----------|------------|
Images | `.jpg, .jpeg, .png, .gif` |
Documents | `.pdf, .docx, .txt, .pptx, .xlsx` |
Videos | `.mp4, .mkv, .mov` |
Audio | `.mp3, .wav` |
Compressed | `.zip, .rar, .7z` |
Applications | `.exe, .msi` |

---

## 📂 Folder Structure
```bash
📁 file-organizer-python
├── main.py
├── README.md
```

---

## ▶ How to Run
```bash
python main.py
```

---

## 📸 Sample Output
```bash
==== File Organizer ====
Enter Folder Path : C:\Users\HP\Downloads
Moved: resume.pdf --> Documents
Moved: music.mp3 --> Audio
Moved: photo.png --> Images
Moved: game.exe --> Applications

=== Organized Folder === 
Applications
Documents
Images
Audio
```

---

## 🌱 Future Enhancements
- Delete empty folders after organizing
- Support custom folder categories
- Sort by date-created / date-modified
- GUI version using Tkinter
- Background auto-sorting script (watch directory)

---

## 🤝 Contributing
- Pull requests are welcome!
- If you want improvements or want to collaborate on automation scripts, feel free to reach out.

---

## 📧 Contact
- Tejas Kapse
- 🔗 GitHub: https://github.com/tejaskapse1902
- 📩 Email: tejaskapse19@gmail.com
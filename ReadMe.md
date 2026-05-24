# 🛠️ Wallpaper Engine Scene Extractor

This folder is your workspace for converting Wallpaper Engine files into usable images (.png).

---

## 📂 Folder Contents

* **RePKG.exe**: The conversion engine (Version 0.3.x recommended).
* **extract.py**: The script that automates the entire process and cleans up technical files. **(⚠️ You must rename the `extract.py` file to `extract.bat` before using it)**.

---

## 🚀 Quick Extraction Procedure

### 1. Open the Wallpaper Folder

To avoid searching through Steam folders manually:

1. Open **Wallpaper Engine**.
2. **Right-click** on the wallpaper you want to extract.
3. Choose **"Open in Explorer"**.
4. A Windows folder will open: this is where your **`scene.pkg`** file is located.

### 2. Prepare the Extraction

1. **Copy** the `scene.pkg` file you just found.
2. **Paste** it here, into this folder (right next to `RePKG.exe` and `extract.py`).

### 3. Run the Tool

1. **IMPORTANT:** First, rename the **`extract.py`** file to **`extract.bat`**. (If you don't see file extensions in Windows, enable them in the View tab of your File Explorer).
2. Double-click **`extract.bat`**.
3. Wait for the command window to display **"DONE"**.

### 4. Collect Your Images

1. A new folder named **`Extraction`** has been created.
2. Your images are inside! All technical files (JSON, Shaders, etc.) have been automatically removed by the script.

---

## ⚠️ Important Notes

* **Compatibility**: This tool only works for **"Scene"** type wallpapers. If the wallpaper is a simple video (`.mp4`), the `.pkg` file will be missing or unreadable.
* **Ethics**: This tool is for personal use. **Do not forget to cite the original artist** if you share or use these images elsewhere. Many people fail to give credit—don't be one of them!

---

## 👨‍💻 Credits

* **Batch Script Creator**: SheBrackets - *Feel free to credit me if you reuse or modify this script!*
* **Extraction Tool**: This script utilizes the third-party tool `RePKG`.
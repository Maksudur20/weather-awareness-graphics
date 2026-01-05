# Quick Setup Guide - Weather Graphics Project

## Requirements
- Python 3.8+ installed with PATH enabled
- Internet connection

---

## Installation (3 Steps)

### 1. Install Packages
```bash
pip install pygame pillow
```

### 2. Download Bengali Font
- Download **Noto Sans Bengali** from: https://fonts.google.com/noto/specimen/Noto+Sans+Bengali
- Create `fonts` folder in project directory
- Place `NotoSansBengali-Regular.ttf` in the `fonts` folder

### 3. Run the Application
```bash
python weather_learning.py
```

---

## Controls
- **Keys 1-4**: Switch weather modes (Sunny/Rainy/Cloudy/Stormy)
- **ESC**: Exit

---

## Troubleshooting

**Bengali text shows boxes (□□□)**:
- Ensure `NotoSansBengali-Regular.ttf` is in `fonts` folder
- Download from: https://fonts.google.com/noto/specimen/Noto+Sans+Bengali

**"python not recognized"**:
- Reinstall Python with "Add to PATH" checked

**"No module named pygame"**:
```bash
pip install pygame pillow
```

---

**Ready to run when**: No errors, Bengali text displays correctly, all 4 weather modes work.

Create a test file `test_bengali.py`:

```python
from PIL import features
print("RAQM Support:", features.check('raqm'))
```

Run it:
```cmd
python test_bengali.py
```

**Expected output**: `RAQM Support: True`

If False, follow troubleshooting steps below.

---

### 🍎 macOS Setup for Bengali

#### Step 1: Install FriBidi

```bash
brew install fribidi
```

#### Step 2: Reinstall Pillow with RAQM

```bash
pip uninstall pillow
pip install --no-cache-dir pillow
```

#### Step 3: Verify

```bash
python3 -c "from PIL import features; print('RAQM:', features.check('raqm'))"
```

Should print: `RAQM: True`

---

### 🐧 Linux Setup for Bengali

#### Ubuntu/Debian

```bash
# Install FriBidi
sudo apt-get update
sudo apt-get install libfribidi-dev

# Install Bengali fonts (optional but recommended)
sudo apt-get install fonts-noto-bengali

# Reinstall Pillow with RAQM
pip3 uninstall pillow
pip3 install --no-cache-dir pillow
```

#### Fedora/RHEL

```bash
sudo dnf install fribidi-devel
pip3 uninstall pillow
pip3 install pillow
```

#### Verify

```bash
python3 -c "from PIL import features; print('RAQM:', features.check('raqm'))"
```

---

## ▶️ Running the Application

### Method 1: Command Line (Recommended)

```bash
# Navigate to project folder
cd path/to/graphics26

# Run the application
python weather_learning.py
```

### Method 2: Double-Click (Windows Only)

1. Right-click `weather_learning.py`
2. Select **"Open with"** → **"Python"**

**Note**: If application closes immediately, use Method 1 to see any error messages.

---

## 🎮 Application Controls

Once running:

### Keyboard Controls
- **1** → Sunny Weather ☀️
- **2** → Rainy Weather 🌧️
- **3** → Cloudy Weather ☁️
- **4** → Stormy Weather ⛈️
- **ESC** → Exit Application

### Mouse Controls
- Click weather buttons at the bottom to switch modes

---

## 🔧 Troubleshooting

### Problem 1: "python is not recognized"

**Solution**:
1. Reinstall Python with "Add to PATH" checked
2. OR manually add Python to PATH:
   - Windows: Search "Environment Variables" → Edit PATH → Add Python folder
   - Mac/Linux: Add to `~/.bashrc` or `~/.zshrc`:
     ```bash
     export PATH="/usr/local/bin/python3:$PATH"
     ```

---

### Problem 2: Bengali Text Shows as Boxes (□□□)

**Causes & Solutions**:

1. **RAQM Not Enabled**
   ```bash
   # Check RAQM status
   python -c "from PIL import features; print(features.check('raqm'))"
   ```
   If False:
   - Windows: Reinstall Pillow, install FriBidi DLL
   - Mac: `brew install fribidi` then reinstall Pillow
   - Linux: Install `libfribidi-dev` then reinstall Pillow

2. **Font File Missing**
   - Ensure `NotoSansBengali-Regular.ttf` is in the same folder as `weather_learning.py`
   - Check file name spelling (case-sensitive on Mac/Linux)

3. **Language Pack Not Installed**
   - Windows: Install "Bangla" language pack from Settings
   - Restart computer after installation

---

### Problem 3: "No module named 'pygame'"

**Solution**:
```bash
pip install pygame
```

If pip fails:
```bash
python -m pip install --upgrade pip
pip install pygame
```

---

### Problem 4: Application Crashes on Startup

**Check these**:

1. **Python version too old**:
   ```bash
   python --version  # Must be 3.9 or higher
   ```

2. **Missing dependencies**:
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```

3. **Font file issue**:
   - Verify `NotoSansBengali-Regular.ttf` exists
   - Try downloading a fresh copy from Google Fonts

4. **Graphics driver issue**:
   - Update your graphics card drivers
   - Try running on integrated graphics

---

### Problem 5: "Pygame parachute" or "SDL Error"

**Solutions**:

**Windows**:
```cmd
pip uninstall pygame
pip cache purge
pip install pygame
```

**Mac**:
```bash
brew install sdl2 sdl2_image sdl2_ttf
pip3 install pygame
```

**Linux**:
```bash
sudo apt-get install python3-pygame
```

---

### Problem 6: Low Performance / Laggy Animation

**Solutions**:
1. Close other applications
2. Update graphics drivers
3. Reduce screen resolution
4. Run on dedicated graphics (if available)

---

## 🧪 Testing Bengali Support

Create this test file to verify everything works:

**test_bengali_complete.py**:
```python
import sys
from PIL import Image, ImageDraw, ImageFont, features

print("=" * 50)
print("BENGALI SUPPORT TEST")
print("=" * 50)

# Test 1: Python version
print(f"\n1. Python Version: {sys.version}")
if sys.version_info < (3, 9):
    print("   ⚠️  WARNING: Python 3.9+ recommended")
else:
    print("   ✅ Python version OK")

# Test 2: Pillow version
print(f"\n2. Pillow Version: {Image.__version__}")

# Test 3: RAQM support
raqm_enabled = features.check('raqm')
print(f"\n3. RAQM Support: {raqm_enabled}")
if raqm_enabled:
    print("   ✅ Bengali text rendering enabled")
else:
    print("   ❌ Bengali text may not display correctly")
    print("   → Install FriBidi and reinstall Pillow")

# Test 4: Font file
import os
font_path = "NotoSansBengali-Regular.ttf"
if os.path.exists(font_path):
    print(f"\n4. Font File: Found")
    print("   ✅ Bengali font available")
else:
    print(f"\n4. Font File: NOT FOUND")
    print("   ❌ Place NotoSansBengali-Regular.ttf in current folder")

# Test 5: pygame
try:
    import pygame
    print(f"\n5. Pygame: {pygame.version.ver}")
    print("   ✅ Pygame installed")
except ImportError:
    print("\n5. Pygame: NOT INSTALLED")
    print("   ❌ Run: pip install pygame")

print("\n" + "=" * 50)
if raqm_enabled and os.path.exists(font_path):
    print("✅ ALL CHECKS PASSED - Ready to run!")
else:
    print("⚠️  SETUP INCOMPLETE - Fix issues above")
print("=" * 50)
```

Run it:
```bash
python test_bengali_complete.py
```

---

## 📁 Project Files Explained

### Essential Files (DO NOT DELETE)

1. **weather_learning.py**
   - Main application code
   - Contains all graphics and animation logic

2. **NotoSansBengali-Regular.ttf**
   - Bengali font file
   - Required for proper text rendering

3. **requirements.txt**
   - Lists all Python dependencies
   - Used by `pip install -r requirements.txt`

### Documentation Files

4. **README.md**
   - Project overview and features
   - Course information

5. **SETUP_GUIDE.md**
   - This file - complete installation guide

---

## 🌐 Additional Resources

### Bengali Font Information
- **Font Name**: Noto Sans Bengali
- **Source**: Google Fonts
- **License**: SIL Open Font License (Free to use)
- **Download**: https://fonts.google.com/noto/specimen/Noto+Sans+Bengali

### Python & Libraries
- **Python Official**: https://www.python.org/
- **Pygame Documentation**: https://www.pygame.org/docs/
- **Pillow (PIL) Docs**: https://pillow.readthedocs.io/

### RAQM Support
- **FriBidi Library**: https://github.com/fribidi/fribidi
- **Pillow RAQM Guide**: https://pillow.readthedocs.io/en/stable/handbook/text-anchors.html

---

## ✅ Pre-Submission Checklist

Before submitting or sharing your project:

- [ ] Python 3.9+ installed and verified
- [ ] All dependencies installed (`pip list` shows pygame and Pillow)
- [ ] RAQM support enabled (tested with verification script)
- [ ] Bengali language pack installed on Windows
- [ ] Font file (`NotoSansBengali-Regular.ttf`) present
- [ ] Application runs without errors
- [ ] Bengali text displays correctly (not boxes)
- [ ] All weather modes work (press 1, 2, 3, 4)
- [ ] Animations are smooth
- [ ] README.md updated with your information

---

## 🆘 Getting Help

If you encounter issues not covered here:

1. **Check error messages carefully** - They usually indicate the problem
2. **Verify all installation steps** - Don't skip any
3. **Test on another computer** - Hardware/software conflicts may exist
4. **Google the exact error message** - Often has solutions
5. **Check pygame community forums** - https://www.pygame.org/community.html

---

## 📝 Notes for Different Laptops

### Transferring to Another Computer

1. **Copy entire folder** (not just .py file)
2. **Install Python first** on new computer
3. **Follow Bengali setup** for that OS
4. **Install dependencies** from requirements.txt
5. **Test with verification script** before running main app

### Common Laptop-Specific Issues

**Dell/HP Laptops**:
- May need to enable dedicated graphics in BIOS
- Update Intel/AMD graphics drivers

**Mac with M1/M2 Chip**:
- Use `python3` command instead of `python`
- May need Rosetta 2 for some packages

**Linux Laptops**:
- Ensure `python3-tk` is installed: `sudo apt install python3-tk`
- May need to install `python3-dev`

---

## 🎯 Success Indicators

You know everything is working when:

✅ Command `python weather_learning.py` runs without errors  
✅ Window opens with 1000x700 size  
✅ Bengali text (বাংলা) displays properly in top-left  
✅ English descriptions show below Bengali text  
✅ Animated characters walk smoothly  
✅ All 4 weather modes work (1, 2, 3, 4 keys)  
✅ No error messages in console  
✅ Application closes cleanly with ESC key  

---

**Created**: January 5, 2026  
**Course**: CSC 455 - Computer Graphics  
**Due**: January 6, 2026  

# Stepper-Driver Current Calculator

This desktop application calculates the reference voltage for different stepper drivers to limit their maximum output current to a desired value. Safety margins can also be included directly.

## Supported Drivers

- A4988  
- DRV8825  
- TMC2208  
- TMC2209  

---

## Installation

No manual installation of dependencies is required. The build script automatically installs `pyinstaller` if needed.  

It is still recommended to use a Python virtual environment to isolate the build:

```bash
# Windows
python -m venv .venv        
.venv\Scripts\activate

# Linux
python3 -m venv .venv
source .venv/bin/activate
```

---

## Building Executables

Use the included build script to create executables for Windows and Linux.

### Windows

1. Activate your virtual environment if you’re using one.
2. Run the build script:

```bash
python build.py
```

3. The Windows executable will be created in the `dist/` folder as `Stepper Driver Calculator.exe`.

### Linux

1. Activate your virtual environment if you’re using one.
2. Run the build script:

```bash
python build.py
```

3. The Linux executable will be created in the `dist/` folder as `Stepper Driver Calculator`.
4. Make the file executable if needed:

```bash
chmod +x "dist/Stepper Driver Calculator"
```

---

## Release Section

TODO create release:

* `dist/Stepper Driver Calculator.exe` → Windows executable
* `dist/Stepper Driver Calculator` → Linux executable
* `data/icon.ico` (for the program window icon)

### Usage for Users

#### Windows

1. Download `Stepper Driver Calculator.exe` from the release assets.
2. Double-click the executable to run the program.
3. The application window will appear with the icon set in the title bar.

#### Linux

1. Download `Stepper Driver Calculator` from the release assets.
2. Make the file executable:

```bash
chmod +x "Stepper Driver Calculator"
```

3. Run the program:

```bash
./Stepper\ Driver\ Calculator
```

---

## License

[Add your license information here]
# 🌈 ColorTube

**A screen-reactive RGB lighting system that brings your display's colors beyond the screen.**

ColorTube is a project aimed at developing an affordable, customizable RGB tube light that synchronizes its lighting with the colors displayed on a computer screen.

The goal is to capture screen colors, process them into representative RGB values, and eventually transmit those values to an LED controller for real-time lighting synchronization.

## 🚀 Project Vision

Imagine watching a movie, playing a game, or working on your laptop while your RGB tube light dynamically reflects the colors on your screen.

ColorTube aims to make that experience possible through:

- Real-time screen capture.
- Screen color extraction and processing.
- RGB color mapping.
- Wireless communication with an LED controller.
- Customizable lighting behavior.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| MSS | Screen capturing |
| NumPy | Image and pixel processing |
| Pillow | Image processing (planned use) |
| ESP32 | Hardware controller (planned) |
| C++ | ESP32 firmware (planned) |
| UDP | Wireless communication (planned) |

## 📁 Project Structure

```text
ColorTube/
│
├── backend/
│   └── screen_capture.py
│
├── main.py
├── .gitignore
└── README.md
```

## ⚙️ Current Progress

- [x] Python development environment setup.
- [x] Screen capture using MSS.
- [x] Convert captured screen data into RGB format.
- [x] Read individual pixel RGB values.
- [ ] Divide screen into multiple color regions.
- [ ] Extract representative colors from each region.
- [ ] Implement color smoothing.
- [ ] Implement UDP communication.
- [ ] Develop ESP32 firmware.
- [ ] Integrate RGB LED hardware.
- [ ] Complete real-time screen synchronization.

## 💻 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Kavya8989-core/ColorTube.git
```

### 2. Navigate into the project

```bash
cd ColorTube
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install mss numpy pillow
```

### 6. Run the project

```bash
python main.py
```

## 🧠 How It Will Work

The planned system architecture:

```text
Computer Screen
      |
      v
Screen Capture (MSS)
      |
      v
Image Processing (NumPy)
      |
      v
Color Extraction
      |
      v
Color Smoothing
      |
      v
UDP Communication
      |
      v
ESP32 Controller
      |
      v
RGB LED Tube
```

## 🎯 Long-Term Goal

Build a low-cost ambient lighting system that makes gaming, movies, and everyday computer usage more immersive.

The focus is on creating a lightweight, responsive, and customizable solution.

## 📌 Project Status

**Currently in development.**

The initial focus is on building and testing the Python backend before moving towards hardware integration.

---

*Built with curiosity, code, and a little bit of RGB magic. 🌈*

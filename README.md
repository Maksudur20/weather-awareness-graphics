# Weather Awareness Learning Tool

**A Mini Project on Digital Learning for Weather Awareness**

## Course Information
- **Course Name:** Computer Graphics
- **Course Code:** CSC 455
- **Section:** A
- **Semester:** Fall 2025
- **Instructor:** Mohammad Sakif Alam, Lecturer, CSE Dept. IUBAT
- **Due Date:** 6th January 2026

---

## Project Overview

An interactive, animated computer graphics application designed to teach basic weather concepts to children and general users in Bangladesh. The application uses colorful visualizations and engaging animations to demonstrate different weather conditions commonly experienced in Bangladesh.

## Motivation

Weather is an important part of daily life in Bangladesh, affecting transportation, agriculture, education, and safety. This interactive tool uses computer graphics and animations to help learners—especially children—understand different weather conditions in a simple and intuitive manner.

## Features

### Interactive Weather Modes
1. **☀ Sunny Weather** - Clear sky with animated sunshine and sun rays
2. **🌧 Rainy Weather** - Animated raindrops falling from gray clouds
3. **☁ Cloudy Weather** - Moving clouds with partially visible sun
4. **⛈ Stormy Weather** - Heavy rain with lightning bolts and dark clouds

### Educational Elements
- Clear weather descriptions in English
- Bengali translations (বাংলা নাম)
- Real-life weather information relevant to Bangladesh
- Visual feedback and engaging animations

### Interactive Controls
- **Mouse Controls:** Click buttons to switch between weather modes
- **Keyboard Controls:** Press 1-4 keys to change weather
  - Press `1` for Sunny
  - Press `2` for Rainy
  - Press `3` for Cloudy
  - Press `4` for Stormy
  - Press `ESC` to exit

## Technical Details

### Technologies Used
- **Language:** Python 3.x
- **Graphics Library:** Pygame 2.5.0+
- **Programming Paradigm:** Object-Oriented Programming (OOP)

### Key Components

#### Classes
- `Particle` - Base class for animated elements
- `RainDrop` - Animated raindrop particles
- `Cloud` - Moving cloud objects
- `Lightning` - Random lightning bolt effects
- `Button` - Interactive UI buttons
- `WeatherLearningApp` - Main application controller

#### Animation Features
- 60 FPS smooth animations
- Particle systems for rain effects
- Procedural lightning generation
- Rotating sun rays
- Floating clouds with parallax effect

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project:**
   ```bash
   cd e:\graphics26
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install pygame directly:
   ```bash
   pip install pygame
   ```

3. **Run the application:**
   ```bash
   python weather_learning.py
   ```

## Usage Guide

1. **Launch the application** - Run the Python script
2. **Explore weather modes** - Click buttons or use number keys (1-4)
3. **Read descriptions** - Learn about each weather condition
4. **Observe animations** - Watch how different weather looks
5. **Exit the program** - Press ESC or close the window

## Project Requirements Met

✅ **Interactive Design** - Responds to mouse clicks and keyboard input  
✅ **Weather Education** - Teaches sunny, rainy, cloudy, and stormy conditions  
✅ **Visual Appeal** - Colorful, vibrant graphics with smooth animations  
✅ **User-Friendly** - Simple interface with clear instructions  
✅ **Alternative Learning Tool** - Suitable for children and general users  
✅ **Structured Programming** - Clean OOP architecture  
✅ **Real-Life Context** - Focused on Bangladesh weather patterns  

## Code Structure

```
graphics26/
├── weather_learning.py    # Main application file
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation (this file)
```

## Key Concepts Demonstrated

### Computer Graphics Techniques
- 2D rendering and drawing primitives
- Color theory and gradients
- Animation loops and frame timing
- Particle systems
- User interface design

### Programming Concepts
- Object-Oriented Programming (OOP)
- Event handling
- Game loop architecture
- State management
- Collision detection (button clicks)

## Customization

You can easily customize the application:

- **Colors:** Modify color constants at the top of `weather_learning.py`
- **Animation Speed:** Adjust FPS or particle speeds
- **Weather Info:** Edit the `weather_info` dictionary
- **Screen Size:** Change WIDTH and HEIGHT constants
- **Add More Weather:** Extend with fog, snow, or heatwave modes

## Future Enhancements

Potential improvements for the project:
- Add sound effects for each weather type
- Include temperature displays
- Add day/night cycle
- Incorporate weather safety tips
- Add quiz mode for learning assessment
- Support for more regional languages

## Learning Outcomes

Students completing this project will understand:
- Interactive computer graphics development
- Animation principles and particle systems
- Event-driven programming
- User interface design
- Python programming with Pygame
- Creating educational software

## Screenshots Description

The application features:
- Large, clear weather visualizations
- Interactive buttons at the bottom
- Informative text panels
- Smooth, engaging animations
- Educational content in multiple languages

## Troubleshooting

**Issue:** Pygame not installed  
**Solution:** Run `pip install pygame`

**Issue:** Window doesn't appear  
**Solution:** Ensure your graphics drivers are up to date

**Issue:** Slow performance  
**Solution:** Reduce the number of particles or lower FPS

## Credits

**Developed by:** Maksudur Rahman Sium 
**Student ID:** 22303207  
**Instructor:** Mohammad Sakif Alam  
**Institution:** IUBAT - CSE Department

## License

This project is submitted as coursework for CSC 455 - Computer Graphics.

---

## Report Summary

### Design Artifacts
- Object-oriented class hierarchy
- Particle system for weather effects
- State machine for weather modes
- Event-driven user interface

### Code Logic
- Main game loop with 60 FPS
- Particle update and rendering
- Interactive button system
- Weather state management
- Animation timing system

### Visual Output
- Four distinct weather modes with unique animations
- Colorful, engaging graphics optimized for learning
- Clear text information with bilingual support
- Smooth transitions and continuous animations

**Project Status:** ✅ Complete and ready for submission

# Frontend Quiz App

A sleek, interactive quiz application to test your knowledge of HTML, CSS, JavaScript, and Web Accessibility.

![Frontend Quiz App Preview](./preview.jpg)

## 🔗 Live Demo

[**View Live Demo →**](https://ringlochid.me/frontend-quiz/)

## ✨ Features

- **Four Quiz Topics**: HTML, CSS, JavaScript, and Accessibility
- **10 Questions per Quiz**: Each topic contains 10 carefully crafted multiple-choice questions
- **Light/Dark Theme Toggle**: Switch between themes with a smooth animated toggle
- **Progress Tracking**: Visual progress bar shows your advancement through the quiz
- **Instant Feedback**: See correct/incorrect answers immediately after submission
- **Score Summary**: View your final score with the option to play again
- **Fully Responsive**: Optimized for mobile, tablet, and desktop devices

## 🛠️ Built With

- **HTML5** - Semantic markup structure
- **CSS3** - Custom properties, Flexbox, Grid, animations, and transitions
- **JavaScript (ES6+)** - Async/await, Fetch API, DOM manipulation
- **JSON** - Quiz data storage
- **Google Fonts** - Rubik font family

## 📁 Project Structure

```
frontend-quiz/
├── assets/
│   ├── fonts/          # Rubik font files
│   └── images/         # Icons and background patterns
├── data.json           # Quiz questions and answers
├── index.html          # Main HTML structure
├── script.js           # Quiz logic and interactivity
├── style.css           # Styling and responsive design
└── preview.jpg         # Project preview image
```

## 🎯 Key Learnings

This project was a valuable learning experience covering:

1. **Figma to Code Workflow** - Translating design specifications into pixel-perfect implementations
2. **CSS Animations & Transitions** - Creating smooth theme toggles and button animations
3. **Theme Switching** - Implementing light/dark mode with CSS custom properties
4. **Data Structures in JS** - Building a quiz engine using a custom Queue class for question management
5. **Responsive Web Design** - Adapting layouts across mobile, tablet, and desktop breakpoints

## 🚀 Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/ringlochid/frontend-quiz.git
   ```

2. Navigate to the project directory:
   ```bash
   cd frontend-quiz
   ```

3. Open `index.html` in your browser, or use a local server:
   ```bash
   # Using Python
   python -m http.server 8000
   
   # Using Node.js (npx)
   npx serve
   ```

4. Visit `http://localhost:8000` in your browser

## 📱 Screenshots

### Start Menu
Select from four quiz topics: HTML, CSS, JavaScript, or Accessibility.

### Quiz Interface
- Question counter and progress bar
- Four answer options with interactive selection states
- Submit and Next Question buttons

### Results Screen
- Final score display
- Play Again option to restart

## 🎨 Design Features

- **Color-coded Topics**: Each subject has its own distinctive icon color
  - HTML: Orange (#FFF5ED)
  - CSS: Green (#E0FDEF)
  - JavaScript: Blue (#EBF0FF)
  - Accessibility: Purple (#F6E7FF)

- **Smooth Animations**: 
  - Theme toggle with opacity transitions
  - Button press animations
  - Answer selection feedback with border highlights

- **Elevated Cards**: Shadow effects create depth and visual hierarchy

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

*Built as a practice project for frontend development skills.*

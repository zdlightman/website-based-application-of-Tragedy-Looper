# Tragedy Looper

A time-loop mystery web game built with Python Flask where players must investigate characters and prevent tragedies through strategic thinking and deduction.

## Features

- **Interactive Game Interface**: Beautiful, modern web interface with character selection and action buttons
- **Time Loop Mechanics**: Players can restart loops to learn from previous attempts
- **Character Investigation**: Interact with different characters to uncover motives and relationships
- **Location-based Actions**: Perform different actions at various locations
- **Real-time Game Log**: Track your progress and discoveries
- **Responsive Design**: Works on desktop and mobile devices

## Game Concept

In Tragedy Looper, you play as a detective who must prevent tragedies from occurring in a small town. When a tragedy happens, time loops back to the beginning, but you retain your knowledge from previous loops. Use this information to investigate characters, discover motives, and prevent the tragedy before it occurs.

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd "D:\pythonproject\Tragedy Looper"
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask development server**:
   ```bash
   python run.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Start playing** by entering your name and clicking "Start Game"

## Project Structure

```
Tragedy Looper/
├── app/                    # Application package
│   ├── __init__.py        # Flask app factory
│   └── routes.py          # Route definitions
├── static/                # Static files (CSS, JS, images)
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   └── game.html          # Game interface
├── tests/                 # Test files
├── requirements.txt       # Python dependencies
├── run.py                # Application entry point
└── README.md             # This file
```

## How to Play

1. **Enter your name** on the home page
2. **Select a character** (Alice, Bob, or Carol)
3. **Choose a location** (School, Park, or Library)
4. **Perform actions**:
   - **Investigate**: Gather clues about characters and locations
   - **Prevent**: Try to stop tragedies from occurring
   - **Move**: Change character locations
   - **Talk**: Interact with characters

5. **Use the game log** to track your progress and discoveries
6. **When tragedy strikes**, the loop begins again with your retained knowledge

## Development

### Adding New Features

1. **New Routes**: Add to `app/routes.py`
2. **New Templates**: Create in `templates/` directory
3. **Static Files**: Add to `static/` directory
4. **Game Logic**: Extend the API endpoints in `app/routes.py`

### Testing

Run tests with pytest:
```bash
pytest tests/
```

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5, Font Awesome
- **Forms**: Flask-WTF
- **Testing**: pytest

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Future Enhancements

- [ ] Multiple scenarios and storylines
- [ ] Character relationship mapping
- [ ] Advanced investigation mechanics
- [ ] Multiplayer support
- [ ] Save/load game states
- [ ] Achievement system
- [ ] Sound effects and music

---

**Enjoy playing Tragedy Looper!** 🕵️‍♂️⏰ 
# PyQt5 Browser with Tabs and History

A full-featured web browser built with Python and PyQt5, featuring tabbed browsing and comprehensive history management.

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

### 🌐 Core Browser Features
- **Tabbed Browsing**: Multiple tabs with easy tab management
- **Navigation Controls**: Back, forward, and refresh buttons
- **Address Bar**: Direct URL navigation with auto-completion of protocols
- **Page Title Updates**: Dynamic tab titles based on page content

### 📚 History Management
- **Individual Tab History**: Each tab maintains its own navigation history
- **Global History Sidebar**: View all visited URLs across all tabs
- **History Navigation**: Double-click any URL in history to navigate
- **Clear History**: Remove all history entries with one click

### 🎨 User Interface
- **Resizable Layout**: Adjustable splitter between browser and history
- **Clean Design**: Intuitive navigation with modern button icons
- **Tab Management**: Closable tabs with automatic new tab creation
- **Responsive Controls**: Navigation buttons update based on history availability

## Installation

### Prerequisites
- Python 3.6 or higher
- PyQt5
- PyQtWebEngine

### Install Dependencies

```bash
# Using pip
pip install PyQt5 PyQtWebEngine

# Using conda
conda install pyqt PyQtWebEngine
```

### Clone and Run

```bash
git clone https://github.com/azario0/pyqt5-browser.git
cd pyqt5-browser
python app4.py
```

## Usage

### Basic Navigation
1. **Open URL**: Type any URL in the address bar and press Enter
2. **Navigate**: Use the back (←) and forward (→) buttons
3. **Refresh**: Click the refresh button (⟳) to reload the current page

### Tab Management
1. **New Tab**: Click the "+ New Tab" button
2. **Close Tab**: Click the X button on any tab (at least one tab always remains)
3. **Switch Tabs**: Click on any tab to switch to it

### History Features
1. **View History**: All visited URLs appear in the right sidebar
2. **Navigate from History**: Double-click any URL in the history list
3. **Clear History**: Click "Clear History" to remove all entries

## Code Structure

```
pyqt5-browser/
│
├── app4.py                 # Main application file
├── README.md              # This file
└── requirements.txt       # Python dependencies
```

### Main Components

- **`BrowserTab`**: Individual tab widget with navigation controls
- **`HistoryWidget`**: History sidebar management
- **`Browser`**: Main window coordinating tabs and history

## Configuration

### Default Homepage
Change the default homepage by modifying the URL parameter in the `add_new_tab` method:

```python
def add_new_tab(self, checked=False, url=None):
    if url is None:
        url = "https://your-preferred-homepage.com"  # Change this
```

### Window Size
Adjust the default window size in the `Browser.__init__` method:

```python
self.setGeometry(100, 100, 1200, 800)  # x, y, width, height
```

## Development

### Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Known Issues
- Large history lists may impact performance
- Some modern web features may not be fully supported
- Memory usage increases with multiple tabs

### Future Enhancements
- [ ] Bookmarks management
- [ ] Download manager
- [ ] Search functionality
- [ ] Theme customization
- [ ] Keyboard shortcuts
- [ ] Session management
- [ ] Private browsing mode

## Technical Details

### Dependencies
- **PyQt5**: GUI framework
- **PyQtWebEngine**: Web browsing engine based on Chromium
- **sys**: System-specific parameters and functions

### Architecture
- **MVC Pattern**: Separation of browser logic, UI, and data management
- **Signal-Slot Mechanism**: PyQt5's event handling system
- **Widget Composition**: Modular design with reusable components

## Troubleshooting

### Common Issues

**"No module named 'PyQt5'"**
```bash
pip install PyQt5 PyQtWebEngine
```

**"TypeError: arguments did not match any overloaded call"**
- Ensure you're using the correct PyQt5 version
- Check that QUrl parameters are properly formatted

**Browser doesn't load pages**
- Verify internet connection
- Check if PyQtWebEngine is properly installed
- Try running with administrator privileges if needed

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [PyQt5](https://www.riverbankcomputing.com/software/pyqt/)
- Web engine powered by [Chromium](https://www.chromium.org/)
- Inspired by modern web browser designs

## Author

**azario0**
- GitHub: [@azario0](https://github.com/azario0)

## Tutorial

https://softwarejournal.blog/blog/building-desktop-web-browser-python-pyqt5/

---

⭐ Star this repository if you find it helpful!

## Support

If you encounter any issues or have questions, please [open an issue](https://github.com/azario0/pyqt5-browser/issues) on GitHub.

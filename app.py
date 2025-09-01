import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTabWidget, 
                             QVBoxLayout, QHBoxLayout, QWidget, QPushButton, 
                             QLineEdit, QListWidget, QSplitter, QLabel)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, pyqtSignal
from PyQt5.QtGui import QIcon

class BrowserTab(QWidget):
    """Individual browser tab widget"""
    
    def __init__(self, url="https://www.google.com"):
        super().__init__()
        self.history = []
        self.history_index = -1
        self.setup_ui(url)
        
    def setup_ui(self, url):
        layout = QVBoxLayout()
        
        # Navigation bar
        nav_layout = QHBoxLayout()
        
        # Back and Forward buttons
        self.back_btn = QPushButton("←")
        self.back_btn.clicked.connect(self.go_back)
        self.back_btn.setEnabled(False)
        
        self.forward_btn = QPushButton("→")
        self.forward_btn.clicked.connect(self.go_forward)
        self.forward_btn.setEnabled(False)
        
        # Refresh button
        self.refresh_btn = QPushButton("⟳")
        self.refresh_btn.clicked.connect(self.refresh_page)
        
        # Address bar
        self.address_bar = QLineEdit()
        self.address_bar.returnPressed.connect(self.navigate_to_url)
        
        # Add to navigation layout
        nav_layout.addWidget(self.back_btn)
        nav_layout.addWidget(self.forward_btn)
        nav_layout.addWidget(self.refresh_btn)
        nav_layout.addWidget(self.address_bar)
        
        # Web view
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl(url))
        self.browser.urlChanged.connect(self.update_address_bar)
        self.browser.loadFinished.connect(self.on_load_finished)
        
        # Add to main layout
        layout.addLayout(nav_layout)
        layout.addWidget(self.browser)
        
        self.setLayout(layout)
        
        # Add initial URL to history
        self.add_to_history(url)
        
    def navigate_to_url(self):
        url = self.address_bar.text()
        if not url.startswith('http'):
            url = 'http://' + url
        self.browser.setUrl(QUrl(url))
        
    def update_address_bar(self, url):
        self.address_bar.setText(url.toString())
        
    def on_load_finished(self):
        current_url = self.browser.url().toString()
        self.add_to_history(current_url)
        
    def add_to_history(self, url):
        # Remove any forward history when adding new URL
        if self.history_index < len(self.history) - 1:
            self.history = self.history[:self.history_index + 1]
        
        # Add new URL if it's different from current
        if not self.history or self.history[-1] != url:
            self.history.append(url)
            self.history_index = len(self.history) - 1
            
        self.update_nav_buttons()
        
    def update_nav_buttons(self):
        self.back_btn.setEnabled(self.history_index > 0)
        self.forward_btn.setEnabled(self.history_index < len(self.history) - 1)
        
    def go_back(self):
        if self.history_index > 0:
            self.history_index -= 1
            url = self.history[self.history_index]
            self.browser.setUrl(QUrl(url))
            self.update_nav_buttons()
            
    def go_forward(self):
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            url = self.history[self.history_index]
            self.browser.setUrl(QUrl(url))
            self.update_nav_buttons()
            
    def refresh_page(self):
        self.browser.reload()
        
    def get_title(self):
        return self.browser.page().title()

class HistoryWidget(QWidget):
    """History sidebar widget"""
    
    url_selected = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # History label
        label = QLabel("History")
        label.setStyleSheet("font-weight: bold; padding: 5px;")
        
        # History list
        self.history_list = QListWidget()
        self.history_list.itemDoubleClicked.connect(self.on_history_clicked)
        
        # Clear history button
        self.clear_btn = QPushButton("Clear History")
        self.clear_btn.clicked.connect(self.clear_history)
        
        layout.addWidget(label)
        layout.addWidget(self.history_list)
        layout.addWidget(self.clear_btn)
        
        self.setLayout(layout)
        
    def add_url(self, url):
        # Avoid duplicates
        items = [self.history_list.item(i).text() for i in range(self.history_list.count())]
        if url not in items:
            self.history_list.addItem(url)
            
    def on_history_clicked(self, item):
        self.url_selected.emit(item.text())
        
    def clear_history(self):
        self.history_list.clear()

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.setWindowTitle("Python Browser with Tabs and History")
        self.setGeometry(100, 100, 1200, 800)
        
    def setup_ui(self):
        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Create splitter for main content and history
        splitter = QSplitter()
        
        # Create tab widget
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.on_tab_changed)
        
        # Create history widget
        self.history_widget = HistoryWidget()
        self.history_widget.url_selected.connect(self.navigate_from_history)
        
        # Add tab controls
        tab_controls = QHBoxLayout()
        self.new_tab_btn = QPushButton("+ New Tab")
        self.new_tab_btn.clicked.connect(self.add_new_tab)
        
        tab_controls.addWidget(self.new_tab_btn)
        tab_controls.addStretch()
        
        # Create left panel (tabs + controls)
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_layout.addLayout(tab_controls)
        left_layout.addWidget(self.tabs)
        left_panel.setLayout(left_layout)
        
        # Add to splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(self.history_widget)
        splitter.setSizes([900, 300])  # Set initial sizes
        
        # Create main layout
        main_layout = QVBoxLayout()
        main_layout.addWidget(splitter)
        main_widget.setLayout(main_layout)
        
        # Add first tab
        self.add_new_tab()
        
    def add_new_tab(self, checked=False, url=None):
        if url is None:
            url = "https://www.google.com"
        tab = BrowserTab(url)
        index = self.tabs.addTab(tab, "New Tab")
        self.tabs.setCurrentIndex(index)
        
        # Connect to update history
        tab.browser.urlChanged.connect(lambda url: self.history_widget.add_url(url.toString()))
        tab.browser.titleChanged.connect(lambda title: self.update_tab_title(tab, title))
        
        return tab
        
    def close_tab(self, index):
        if self.tabs.count() > 1:  # Keep at least one tab
            self.tabs.removeTab(index)
        else:
            # If it's the last tab, create a new one
            self.tabs.removeTab(index)
            self.add_new_tab()
            
    def on_tab_changed(self, index):
        # Update window title with current tab's title
        if index >= 0:
            current_tab = self.tabs.widget(index)
            if current_tab:
                title = current_tab.get_title()
                self.setWindowTitle(f"{title} - Python Browser")
                
    def update_tab_title(self, tab, title):
        index = self.tabs.indexOf(tab)
        if index >= 0:
            # Truncate long titles
            short_title = title[:20] + "..." if len(title) > 20 else title
            self.tabs.setTabText(index, short_title)
            
            # Update window title if it's the current tab
            if self.tabs.currentWidget() == tab:
                self.setWindowTitle(f"{title} - Python Browser")
                
    def navigate_from_history(self, url):
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.browser.setUrl(QUrl(url))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    QApplication.setApplicationName("Python Browser with Tabs and History")
    window = Browser()
    window.show()
    app.exec_()
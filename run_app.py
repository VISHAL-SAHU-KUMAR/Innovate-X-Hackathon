"""
Script to run the UrbanShield AI application
"""

import subprocess
import sys
import os
import webbrowser
import time

def run_application():
    print("Starting UrbanShield AI application...")
    print("Loading models and initializing server...")
    
    # Import and run the Flask app directly
    try:
        from app import app
        print("Application initialized successfully!")
        print("Opening browser at http://127.0.0.1:5000")
        
        # Open the browser after a short delay
        def open_browser():
            time.sleep(2)  # Wait for server to start
            webbrowser.open('http://127.0.0.1:5000')
        
        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()
        
        # Run the Flask app
        app.run(host='127.0.0.1', port=5000, debug=False)
        
    except ImportError as e:
        print(f"Error importing app: {e}")
        print("Make sure all dependencies are installed and models are trained.")
        print("Run 'python train_models.py' to train the models if needed.")
    except Exception as e:
        print(f"Error running application: {e}")

if __name__ == "__main__":
    run_application()
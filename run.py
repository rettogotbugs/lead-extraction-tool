#!/usr/bin/env python3
"""
Lead Extraction Tool - Easy Launcher
Run this file to start the Streamlit application
"""

import subprocess
import sys
import os

def main():
    """Main function to run the Streamlit app"""
    try:
        # Change to the directory containing this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)

        print("🔍 Starting Lead Extraction Tool...")
        print("📝 The application will open in your default web browser")
        print("🌐 Access URL: http://localhost:8501")
        print("⏹️  Press Ctrl+C to stop the application")
        print("-" * 50)

        # Run Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])

    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")
        print("\n💡 Make sure you have installed all dependencies:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()

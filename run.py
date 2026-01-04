#!/usr/bin/env python3
"""
Entry point for the In-Memory Todo Console Application.

This script properly configures the Python path and runs the main application.
"""

import sys
import os

# Add the src directory to the Python path so modules can be imported
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

# Now import and run the main application
from main import main

if __name__ == "__main__":
    main()
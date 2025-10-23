"""
Pytest configuration and fixtures.
"""

import sys
import os

# Add parent directory to path to allow imports without installation
# This is a standard pytest pattern for development
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


"""
build_80page_report.py
======================
Wrapper script maintaining backward compatibility.
Invokes the master 126-page project report compiler for:
"MACHINE LEARNING BASED ONLINE FRAUD DETECTION"
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_126page_report import generate_report

if __name__ == "__main__":
    generate_report()

#!/usr/bin/env python3
"""
Quick Start Script for PPT Agent Orchestrator

Simple wrapper to help users get started quickly.
"""

import sys
import os

# Add orchestrator to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'orchestrator'))

from orchestrator.main import main

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║         PPT AGENT ORCHESTRATOR                             ║
║         Powered by Claude Sub-Agents & Skills              ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
""")
    main()

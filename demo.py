"""Backward-compatible demo entry point: python demo.py"""
import os, runpy, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
if __name__ == "__main__":
    runpy.run_path(os.path.join(os.path.dirname(__file__), "examples", "demo.py"), run_name="__main__")

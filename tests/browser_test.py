"""Compatibility entrypoint: v3 uses the privacy-aware regression suite."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name('privacy_browser_test.py')), run_name='__main__')

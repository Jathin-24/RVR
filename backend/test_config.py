#!/usr/bin/env python
"""Test script to verify config loading"""

try:
    from config import settings
    print("✓ Config loaded successfully!")
    print(f"ALLOWED_EXTENSIONS: {settings.ALLOWED_EXTENSIONS}")
    print(f"Type: {type(settings.ALLOWED_EXTENSIONS)}")
except Exception as e:
    print(f"✗ Error loading config: {e}")
    import traceback
    traceback.print_exc()

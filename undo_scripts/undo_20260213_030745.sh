#!/bin/bash
# Auto-generated Undo Script
sed -i "/self.theme_manager = theme_manager if theme_manager is not None else ThemeManager()/d" src/ui/app.py
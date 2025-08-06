@echo off
:: Runs Python script with admin access

set script_path="C:\Users\HomePC\Desktop\python_project\block_test.py"

:: Launches with elevated permissions
powershell -Command "Start-Process python -ArgumentList '%script_path%' -Verb RunAs"

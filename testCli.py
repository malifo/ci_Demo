import subprocess
import sys

def test_add_from_command_line():
    # Run the command line script with the 'add' command and two numbers
    result = subprocess.run([sys.executable, 'calculator.py', 'add', '2', '3'], 
    capture_output=True, text=True)
    
    # Check that the output is as expected
    assert result.stdout.strip() == '5'
    assert result.returncode == 0 
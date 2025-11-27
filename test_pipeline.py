import os
import subprocess
import sys

def run_script(script_args):
    script_name = script_args[0]
    print(f"----------------------------------------------------------------")
    print(f"Running {script_name} with args: {script_args[1:]}...")
    print(f"----------------------------------------------------------------")
    try:
        # Run the script using the current python interpreter
        # script_args is a list: ["script.py", "arg1", "arg2"...]
        cmd = [sys.executable] + script_args
        result = subprocess.run(cmd, check=True)
        print(f"Successfully ran {script_name}")
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}: {e}")
        sys.exit(1)

def main():
    # Define the sequence of scripts to run
    # Format: [script_name, arg1, arg2, ...]
    scripts = [
        ["sampling.py", "20", "361"],  # Run with 20 samples and 361 step (1 rotation)
        ["gaussianBlur.py"],
        ["vignetting.py"],
        ["reducesize.py"],
        ["RGB_to_Gray.py"]
    ]

    print("Starting SEM Dataset Generation TEST Pipeline (20 samples)...")
    
    for script_args in scripts:
        script_name = script_args[0]
        if os.path.exists(script_name):
            run_script(script_args)
        else:
            print(f"Script not found: {script_name}")
            sys.exit(1)

    print("----------------------------------------------------------------")
    print("Test Pipeline completed successfully!")
    print("----------------------------------------------------------------")

if __name__ == "__main__":
    main()

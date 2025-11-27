import os
import subprocess
import sys

def run_script(script_name):
    print(f"----------------------------------------------------------------")
    print(f"Running {script_name}...")
    print(f"----------------------------------------------------------------")
    try:
        # Run the script using the current python interpreter
        result = subprocess.run([sys.executable, script_name], check=True)
        print(f"Successfully ran {script_name}")
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}: {e}")
        sys.exit(1)

def main():
    # Define the sequence of scripts to run
    scripts = [
        "sampling.py",
        "gaussianBlur.py",
        "vignetting.py",
        "reducesize.py",
        "RGB_to_Gray.py"
    ]

    print("Starting SEM Dataset Generation Pipeline...")
    
    for script in scripts:
        if os.path.exists(script):
            run_script(script)
        else:
            print(f"Script not found: {script}")
            sys.exit(1)

    print("----------------------------------------------------------------")
    print("Pipeline completed successfully!")
    print("----------------------------------------------------------------")

if __name__ == "__main__":
    main()

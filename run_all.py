import subprocess
import glob
import os
import sys

def run_command(command, description):
    print(f"\n=============================================")
    print(f"🔄 RUNNING: {description}")
    print(f"=============================================")
    
    # We set PYTHONIOENCODING to handle any special characters in output
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    
    try:
        subprocess.check_call(command, shell=True, env=env)
        print(f"✅ SUCCESS: {description}\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ FAILED: {description} (Exit code: {e.returncode})")
        print("Stopping execution.")
        sys.exit(1)

def main():
    print("\n🚀 Starting AQI-Predictor Full Pipeline Runner 🚀")
    
    # Get the Python executable running this script (so it uses the venv correctly)
    python_exe = sys.executable 
    
    # 1. Run Data Extraction (Combines HTML data into Real_Combine.csv)
    run_command(f'"{python_exe}" Extract_combine.py', "Data Extraction & Combination (Extract_combine.py)")
    
    # 2. Find all Jupyter Notebooks
    notebooks = glob.glob("*.ipynb")
    
    # Execute each notebook
    for nb in notebooks:
        # Skip output notebooks from earlier debugging if they still exist
        if nb.startswith("executed_"):
            continue 
            
        # We use a 30-minute timeout (1800s) because RandomForest and XGBoost GridSearchCV takes a while
        cmd = f'"{python_exe}" -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 "{nb}"'
        run_command(cmd, f"Training Model inside Notebook: {nb}")
        
    print("\n🎉 ALL FILES EXECUTED SUCCESSFULLY! 🎉")
    print("Check your folder for the updated .pkl model files.")

if __name__ == "__main__":
    main()

SE Experiment-4 / Experiment-2 combined project
Files included:
  - waterfall_quadratic.py
  - iteration1.py
  - iteration2.py
  - iteration3.py
  - final_iteration.py
  - sprint1_mvp_temperature.py
  - sprint2_temp_humidity_pressure.py
  - sprint3_dashboard.py
  - sprint4_dashboard.py

Quick start (Windows + Git Bash):
  1. Extract this archive to a folder (e.g. C:/Users/You/Downloads/SE_EXP4_Project)
  2. Open Git Bash and cd into that folder:
     $ cd /c/Users/You/Downloads/SE_EXP4_Project
  3. (Optional) check Python & Git versions:
     $ python --version
     $ git --version
  4. (Recommended) ensure CRLF handling to avoid warnings:
     $ git config --global core.autocrlf true
  5. Run examples:
     $ python waterfall_quadratic.py
     $ python iteration1.py
     $ python iteration2.py
     $ python iteration3.py
     $ python final_iteration.py
     $ python sprint1_mvp_temperature.py
     $ python sprint2_temp_humidity_pressure.py
     $ python sprint3_dashboard.py  # requires matplotlib
     $ python sprint4_dashboard.py

To install dependencies (matplotlib for plotting):
  $ python -m pip install --upgrade pip
  $ python -m pip install matplotlib

Example Git workflow (create a new local repo and push to GitHub):
  $ git init
  $ git add .
  $ git commit -m "Add Experiment 4 scripts"
  $ git branch -M main
  $ git remote add origin https://github.com/<your-username>/<repo-name>.git
  $ git push -u origin main

Notes:
  - If you use 'py' instead of 'python' on Windows, substitute 'py' in the commands above.
  - If plotting windows don't appear when running sprint3_dashboard.py from Git Bash, try running the script from a regular Command Prompt or PowerShell.

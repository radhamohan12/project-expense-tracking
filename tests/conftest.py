import os
import sys

project_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
print("Project Root: ", project_root)
sys.path.append(project_root)
print(sys.path)
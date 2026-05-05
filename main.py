import os
import sys
import subprocess

def create_virtual_environment(env_name):
    subprocess.run([sys.executable, "-m", "venv", env_name])

def delete_virtual_environment(env_name):
    subprocess.run(["rm", "-rf", env_name])

def list_virtual_environments():
    return os.listdir()

def activate_virtual_environment(env_name):
    if sys.platform == "win32":
        subprocess.run([f"{env_name}\\Scripts\\activate"])
    else:
        subprocess.run([f"source {env_name}/bin/activate"])

def deactivate_virtual_environment():
    subprocess.run(["deactivate"])

def install_package(package_name, env_name):
    subprocess.run([sys.executable, "-m", "pip", "install", package_name])

def uninstall_package(package_name, env_name):
    subprocess.run([sys.executable, "-m", "pip", "uninstall", package_name])

def main():
    print("1. Create virtual environment")
    print("2. Delete virtual environment")
    print("3. List virtual environments")
    print("4. Activate virtual environment")
    print("5. Deactivate virtual environment")
    print("6. Install package")
    print("7. Uninstall package")
    choice = input("Enter your choice: ")
    if choice == "1":
        env_name = input("Enter environment name: ")
        create_virtual_environment(env_name)
    elif choice == "2":
        env_name = input("Enter environment name: ")
        delete_virtual_environment(env_name)
    elif choice == "3":
        print(list_virtual_environments())
    elif choice == "4":
        env_name = input("Enter environment name: ")
        activate_virtual_environment(env_name)
    elif choice == "5":
        deactivate_virtual_environment()
    elif choice == "6":
        package_name = input("Enter package name: ")
        env_name = input("Enter environment name: ")
        install_package(package_name, env_name)
    elif choice == "7":
        package_name = input("Enter package name: ")
        env_name = input("Enter environment name: ")
        uninstall_package(package_name, env_name)
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
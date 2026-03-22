
import os, psutil

def check_security():
    is_safe = True
    my_pid = os.getpid()

    if os.path.exists("keylog.txt"):
        os.remove("keylog.txt")
        print("[!] ALERT: Keylogger File Deleted!")
        is_safe = False

    for proc in psutil.process_iter(['pid', 'name']):
        if "python" in proc.info['name'].lower() and proc.info['pid'] != my_pid:
            psutil.Process(proc.info['pid']).terminate()
            print(f"[!] ALERT: Hacker Process {proc.info['pid']} Terminated!")
            is_safe = False

    if is_safe:
        print("[✅] Laptop is safe.")
    else:
        print("[⚠️] System was Unsafe. Threats Cleaned!")

if __name__ == "__main__":
    check_security()


import subprocess, sys, time, urllib.request

def test_app_starts():
    p = subprocess.Popen([sys.executable, "app.py"])
    try:
        time.sleep(1)
        with urllib.request.urlopen("http://127.0.0.1:8088/", timeout=5) as r:
            assert r.status == 200
            assert b"Hello from Jenkins" in r.read()
    finally:
        p.terminate()
        p.wait(timeout=5)

if __name__ == "__main__":
    test_app_starts()
    print("TEST OK")

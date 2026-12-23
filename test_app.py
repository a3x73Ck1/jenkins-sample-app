import subprocess, sys, time, urllib.request

def test_app_starts():
    p = subprocess.Popen([sys.executable, "app.py"])
    try:
        time.sleep(1)
        with urllib.request.urlopen("http://192.168.0.105:8000/", timeout=5) as r:
            assert r.status == 200
            assert b"Hello Your Jenkins CI/CD! Build deployed OK" in r.read()
    finally:
        p.terminate()
        p.wait(timeout=5)

if __name__ == "__main__":
    test_app_starts()
    print("TEST OK")

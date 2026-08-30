import sys

def check_modules():
    modules = ['rembg', 'cv2', 'numpy', 'scipy', 'sklearn', 'torch']
    for m in modules:
        try:
            __import__(m)
            print(f"Module {m}: available")
        except ImportError as e:
            print(f"Module {m}: NOT available ({e})")

if __name__ == '__main__':
    check_modules()

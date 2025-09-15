# minimal smoke test script
import sys
def main():
    print("Python:", sys.version)
    try:
        import torch
        print("torch:", torch.__version__)
        print("cuda available:", torch.cuda.is_available())
        print("torch cuda version:", torch.version.cuda)
    except Exception as e:
        print("torch not installed or failed to import:", e)

if __name__ == "__main__":
    main()

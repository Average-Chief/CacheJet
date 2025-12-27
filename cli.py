import argparse
import sys
from server import app
import config
import cache

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port",type=int)
    parser.add_argument("--origin", type=str)
    parser.add_argument("--clear-cache", action="store_true")

    args = parser.parse_args()
    print(args)

    if args.clear_cache:
        cache.clear()
        print("🧹 Cache cleared")
        sys.exit(0)

    if not args.port or not args.origin:
        print("❌ --port and --origin required")
        sys.exit(1)

    config.ORIGIN = args.origin.rstrip("/")
    app.run(port=args.port)

if __name__ == "__main__":
    main()
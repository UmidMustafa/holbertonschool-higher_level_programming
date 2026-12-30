#!/usr/bin/python3
import sys

if __name__ == "__main__":
    args = sys.argv[1:]
    count = len(args)
    if count == 0:
        print("0 arguments.")
    elif count == 1:
        print("1 argument:")
        print("1:", args[0])
    else:
        print("{} arguments:".format(count))
        for k, v in enumerate(args):
            print("{}: {}".format(k + 1, v))

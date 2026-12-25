"""Generate one simulated two-channel capture."""
import argparse


def scene(bounces):
    if not 0 <= bounces <= 1000:
        raise ValueError("choose 0 to 1000 bounces")
    # Forward with repeated contact reversals, missed phase, then reverse.
    return [0]+[1,0]*bounces+[1,3,2,0,1,2,3,1,0,2]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--bounces', type=int, default=2)
    args = parser.parse_args()
    for ab in scene(args.bounces):
        print(f'{ab:02b}')

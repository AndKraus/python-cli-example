"""Small example command for inspecting block devices."""

from blkpy.util import run_lsblk as inspect_block_device


def run_lsblk(device):
    """Run lsblk and return the matching block device."""
    return inspect_block_device(device)


def main(device):
    """Print information for the selected block device."""
    print(f"         '{run_lsblk(device)}'")

if __name__ == '__main__':
    import sys
    main(sys.argv[-1])

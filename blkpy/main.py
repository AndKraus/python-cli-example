"""Command-line interface for inspecting block devices."""

import os

import click

from blkpy.util import run_lsblk


def list_files(path):
    """Return the files and directories in the given path."""
    return os.listdir(path)


@click.command()
@click.option('--verbose', '-v', is_flag=True)
@click.argument('device')
def main(device, verbose):
    """Print information about a block device."""
    print(f"Device: {device}")
    print(f"Verbose: {verbose}")
    print(f"{run_lsblk(device)}")

    print(f"Files in current directory: {list_files('.')}")

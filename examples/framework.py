"""Example functions for running commands and inspecting block devices."""

import click

from blkpy.util import run_lsblk


@click.command()
@click.option('--verbose', '-v', is_flag=True)
@click.argument('device')
def main(device, verbose):
    """Print information about a block device."""
    print(f"Device: {device}")
    print(f"Verbose: {verbose}")
    print(f"{run_lsblk(device)}")

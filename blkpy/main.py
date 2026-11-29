import click
from blkpy.util import run_lsblk
import os

def list_files(path):
    return os.listdir(path)

@click.command()
@click.option('--verbose', '-v', is_flag=True)
@click.argument('device')
def main(device, verbose):
    print(f"Device: {device}")
    print(f"Verbose: {verbose}")
    print(f"{run_lsblk(device)}")
    
    print(f"Files in current directory: {list_files('.')}")

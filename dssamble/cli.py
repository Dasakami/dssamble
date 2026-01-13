import click
@click.group()
@click.version_option()
def cli():
    pass

from .commands.create import create
from .commands.info import info
cli.add_command(create)
cli.add_command(info)

if __name__ == '__main__':
    cli()
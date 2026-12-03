import click


@click.group()
def cli():
    """A minimal `wc` clone: count lines, words and bytes in a file.

    Each subcommand takes a file path and reports one
    count, as `wc -l`, `wc -w` and `wc -c` do.
    """

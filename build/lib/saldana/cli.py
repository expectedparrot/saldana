"""Saldana CLI — transcripts-to-AgentList pipeline."""
from __future__ import annotations

import sys

import typer

from saldana.packaged_docs import load_agent, load_readme

app = typer.Typer(
    name="saldana",
    help="Convert interview transcripts into a taxonomy-labeled EDSL AgentList.",
    add_completion=False,
)


@app.command()
def agent() -> None:
    typer.echo(load_agent())


@app.command()
def readme() -> None:
    typer.echo(load_readme())


@app.command(
    name="run",
    context_settings={"allow_extra_args": True, "ignore_unknown_options": True},
)
def run(ctx: typer.Context) -> None:
    """Run the transcripts-to-personas pipeline. Flags forwarded.

    Run `saldana run --help` for the full set of arguments.
    """
    from saldana import core

    saved_argv = sys.argv
    sys.argv = ["saldana-run", *ctx.args]
    try:
        core.main()
    except SystemExit as e:
        raise typer.Exit(code=int(e.code) if e.code is not None else 0)
    finally:
        sys.argv = saved_argv


def main() -> None:
    app()


if __name__ == "__main__":
    main()

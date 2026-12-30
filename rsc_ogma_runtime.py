import sys


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "__rsc_ogma_gui__":
        sys.argv = [sys.argv[0], *sys.argv[2:]]

        from rscogma.gui.main import main as gui_main

        gui_main()
        return

    from rscogma.cli.main import app

    app()


if __name__ == "__main__":
    main()

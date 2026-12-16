# === Stage 45: Подкоманды argparse ===
# Project: CropRotation
import argparse

def add_parser(subparsers):
    """Register the 'gрядка' subcommand parsers (add, list, show)."""
    parent = subparsers.add_parser(
        "gрядка", help="Manage garden beds: add, list, and show."
    )
    sub = parent.add_subparsers(dest="action", required=True)

    add_cmd = sub.add_parser("add", help="Create a new bed entry.")
    add_cmd.add_argument("--name", required=True, help="Bed name.")
    add_cmd.add_argument("--area", type=float, required=True,
                          help="Bed area in square meters.")
    add_cmd.add_argument("--crop", required=True, help="Crop name.")
    add_cmd.add_argument("--season", required=True,
                          help="Season: spring, summer, autumn, or winter.")

    list_cmd = sub.add_parser("list", help="List all beds.")
    list_cmd.add_argument("--json", action="store_true",
                          help="Output as JSON instead of text.")

    show_cmd = sub.add_parser("show", help="Show details of a bed.")
    show_cmd.add_argument("--id", required=True, type=int,
                           help="Bed identifier.")

def build_arg_parser():
    """Assemble the top-level argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="CropRotation: garden bed management and harvest tracking."
    )
    parser.add_argument("--version", action="version",
                        version="CropRotation 1.0")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser(subparsers)
    return parser

def parse_args(argv=None):
    """Parse command-line arguments into a namespace."""
    parser = build_arg_parser()
    return parser.parse_args(argv)

if __name__ == "__main__":
    args = parse_args()
    if args.command == "gрядка":
        gрядка_action = args.action
        if gрядка_action == "add":
            print(f"Added bed: {args.name} ({args.area} m^2)")
        elif gрядка_action == "list":
            print("Listing beds...")
        elif gрядка_action == "show":
            print(f"Showing bed {args.id}...")

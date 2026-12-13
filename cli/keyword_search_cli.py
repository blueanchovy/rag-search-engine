import argparse

from lib.search_utils import search_movies_by_keywords

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using keywords")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            QUERY = args.query
            print(f"Searching for: {QUERY}")
            # Call the search function here
            search_results = search_movies_by_keywords(QUERY)
            for i, movie in enumerate(search_results):
                print(f"{i+1}- {movie['title']}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
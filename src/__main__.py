import sys

from .parser import parse_args
from .loader import read_data, write_output


def main():
    try:
        paths = parse_args()
        functions, prompts = read_data(paths.functions_definition, paths.input)

        print(functions,"\n\n", prompts)
        # write_output()
    except Exception as e:
        print(e)
        sys.exit()


if __name__ == "__main__":
    main()

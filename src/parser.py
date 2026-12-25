import argparse
from pathlib import Path

from pydantic import BaseModel


class Cli(BaseModel):
    functions_definition: Path
    input: Path
    output: Path


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--functions_definition",
                        default="data/input/functions_definition.json")
    parser.add_argument("-i", "--input",
                        default="data/input/function_calling_tests.json")
    parser.add_argument("-o", "--output",
                        default="data/output/function_calls.json")
    args = parser.parse_args()
    cli = Cli(**vars(args))
    return cli

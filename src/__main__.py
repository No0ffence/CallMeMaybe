import sys
from operator import index
from pathlib import Path

import llm_sdk
from .parser import parse_args
from .loader import read_data, write_output
from .vocab import Vocab


def main():
    try:
        paths = parse_args()
        functions, prompts = read_data(paths.functions_definition, paths.input)

        llm = llm_sdk.Small_LLM_Model()
        vocabulary = Vocab(Path(llm.get_path_to_vocab_file()))

        # list_of_ids = llm.encode("The capital of France is")[0].tolist()
        # for i in range(15):
        #     logits = llm.get_logits_from_input_ids(list_of_ids)
        #     next_token_id = logits.index(max(logits))
        #     list_of_ids.append(next_token_id)
        # print(llm.decode(list_of_ids))
        # write_output()
    except Exception as e:
        print(e)
        sys.exit()


if __name__ == "__main__":
    main()

from collections import defaultdict
import re


def normalize_name(name: str) -> str:
    """
    Normalize module/submodule names to reduce duplicates.
    Example:
    - 'FAQs' -> 'faq'
    - 'Technical Guides' -> 'technical guides'
    """
    name = name.lower().strip()
    name = re.sub(r"[^a-z0-9\s]", "", name)
    return name


def consolidate_structures(structure_list):
    """
    Merges multiple page-level structures into one consolidated structure.

    Input:
    [
      {module: {submodule: text}},
      {module: {submodule: text}}
    ]

    Output:
    {module: {submodule: merged_text}}
    """

    consolidated = defaultdict(lambda: defaultdict(str))
    module_name_map = {}

    for structure in structure_list:
        for module, submodules in structure.items():

            normalized_module = normalize_name(module)

            # Preserve original readable module name
            if normalized_module not in module_name_map:
                module_name_map[normalized_module] = module

            final_module = module_name_map[normalized_module]

            for submodule, text in submodules.items():
                normalized_sub = normalize_name(submodule)

                consolidated[final_module][normalized_sub] += text + " "

    return consolidated

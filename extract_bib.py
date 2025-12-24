import re
import os


def extract_citation_keys(tex_file):
    keys = set()
    pattern = re.compile(r"\\(?:cite|Ref|Refs)\{([^}]+)\}")
    if not os.path.exists(tex_file):
        return keys
    with open(tex_file, "r", encoding="utf-8") as f:
        content = f.read()
        matches = pattern.findall(content)
        for match in matches:
            for key in match.split(","):
                keys.add(key.strip())
    return keys


def extract_bib_entries(bib_source, keys, output_file):
    if not os.path.exists(bib_source):
        return
    with open(bib_source, "r", encoding="utf-8") as f:
        content = f.read()
    extracted_entries = []
    entry_pattern = re.compile(r"@\w+\s*\{\s*([^,]+),", re.IGNORECASE)
    pos = 0
    while True:
        match = entry_pattern.search(content, pos)
        if not match:
            break
        entry_key = match.group(1).strip()
        start_index = match.start()
        brace_count, end_index = 0, -1
        for i in range(start_index, len(content)):
            if content[i] == "{":
                brace_count += 1
            elif content[i] == "}":
                brace_count -= 1
                if brace_count == 0:
                    end_index = i + 1
                    break
        if end_index != -1:
            if entry_key in keys:
                extracted_entries.append(content[start_index:end_index])
            pos = end_index
        else:
            pos = match.end()
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n\n".join(extracted_entries))


if __name__ == "__main__":
    keys = extract_citation_keys("muon_veto.tex")
    extract_bib_entries("C:/Users/Administrator/Documents/mylib.bib", keys, "references.bib")
    print(f"Done! Extracted {len(keys)} keys to references.bib")

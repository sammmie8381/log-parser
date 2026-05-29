#!/usr/bin/env python3

import re
import argparse

pattern = {
    'date': re.compile(r'[a-zA-Z]{3}([\s\-/Re._])[0-9]{1,2}\1[0-9]{2,4}'),
    'time': re.compile(r'[0-9]{1,2}(-:.)[0-9]{2}(-:.)[0-9]{2}'),
    'ip': re.compile(r'[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}'),
    'method': re.compile(r'\"(GET|POST|PUT|DELETE|HEAD|OPTIONS|PATCH)'),
    'site' : re.compile(r'(https?:\/\/)?(www\.)?([a-zA-Z0-9]+)(\.[a-zA-Z]+)+(\/[a-zA-Z0-9#]+\/?)*'),
}

parser = argparse.ArgumentParser()
parser.add_argument("file")
args = parser.parse_args()

with open(args.file, 'r') as f:
    content = f.read()

# Collect all matches for each pattern
matches_dict = {}
for key, value in pattern.items():
    matches_dict[key] = [match.group() for match in value.finditer(content)]

# Print headers
headers = [key.upper() for key in pattern.keys()]
print('\t'.join(headers))

# Print matches side by side
max_matches = max(len(matches) for matches in matches_dict.values()) if matches_dict else 0
for i in range(max_matches):
    row = []
    for key in pattern.keys():
        match = matches_dict[key][i] if i < len(matches_dict[key]) else ''
        row.append(match)
    print('\t'.join(row))


"""Write the JSON cleanup Node.js program to /output/entry.txt."""

import os

PROGRAM = """// Read a JSON array from stdin, keep the first record for each
// id, and write the survivors to stdout sorted by ascending id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep the first whole record per id (all fields
// preserved); later duplicates are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare with < and > so negative and large safe-integer ids
// sort numerically and exactly, never as strings.
function compareById(a, b) {
  return a.id < b.id ? -1 : a.id > b.id ? 1 : 0;
}

const survivors = [...firstById.values()].sort(compareById);
process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()

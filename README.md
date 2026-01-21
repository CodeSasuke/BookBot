# 📚 BookBot

A simple text analyzer that counts words and character frequencies in any book. Built as my first [Boot.dev](https://www.boot.dev) project!

## Usage

```bash
python3 main.py <path_to_book>
```

**Example:**
```bash
python3 main.py books/frankenstein.txt
```

## Output

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
...
```

Characters are sorted by frequency and displayed in descending order.

## What I Learned

Through building BookBot, I gained hands-on experience with:

- **File I/O**: Reading and processing text files in Python
- **String manipulation**: Converting text to lowercase and iterating through characters
- **Dictionaries**: Using dictionaries to count character frequencies
- **Sorting**: Converting dictionaries to lists and implementing custom sort functions
- **Command-line arguments**: Using `sys.argv` to accept file paths as input
- **Code organization**: Separating logic into modules (`main.py` and `stats.py`)
- **Functions**: Writing reusable functions for specific tasks

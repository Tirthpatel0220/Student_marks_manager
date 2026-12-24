# 🎓 Student Marks Manager

A menu-based Python program to add, search and rank students. I built it to practise searching and sorting algorithms.

## Features

- Add a student (duplicate roll numbers are rejected)
- Search by name (not case-sensitive)
- Search by roll number
- Show a rank list, highest marks first

## Algorithms used

| Task | Algorithm | Time (worst case) |
|---|---|---|
| Search by name, duplicate check | Linear search | O(n) |
| Order by roll number | Selection sort | O(n²) |
| Search by roll number (after sorting) | Binary search | O(log n) |
| Rank list | Bubble sort | O(n²) |

## How to run

You need Python 3.

```bash
python student_manager.py
```

## Example

```
1.Add  2.Search name  3.Search roll  4.Rank list  5.Exit
Enter choice: 4
1 Tirth 90
2 Abhi 89
3 Aaditya 88
4 Veer 86
```

## Limitations

- Data is lost when the program closes.
- Typing letters for roll number or marks stops the program.

## Future improvements

- Handle invalid input with `try`/`except`
- Save students to a file
- Update and delete students

## Author

**Tirthkumar Patel**, Computer Engineering student at GCET

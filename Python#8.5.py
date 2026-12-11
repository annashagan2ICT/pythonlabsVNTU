def create_sample_file(filename):
    items = ["Python", "Ruby", "C++", "C", "Java", "GO"]
    with open(filename, "w", encoding="utf-8") as file:
        for item in items:
            file.write(item + "\n")


def read_lines_without_newline(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


create_sample_file("input.txt")
lines = read_lines_without_newline("input.txt")
print(lines)
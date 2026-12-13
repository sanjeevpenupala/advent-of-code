import re
from collections import defaultdict

dir_info = defaultdict(lambda: {"files": [], "dirs": []})
cwd = []
dirs_under_100000 = []
dir_sizes = []

CD = re.compile(r"\$ cd (.+)")
FILE = re.compile(r"(\d+) (.+)")
DIR = re.compile(r"dir (\w+)")


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def part1(data: list[str]) -> int:  # noqa: C901
    def get_dir_size(curr_dir: str) -> int:
        dir_size = 0

        if dir_info[curr_dir]["files"]:
            for file in dir_info[curr_dir]["files"]:
                dir_size += int(file[0])

        if dir_info[curr_dir]["dirs"]:
            for nested_dir in dir_info[curr_dir]["dirs"]:
                dir_size += get_dir_size(nested_dir)

        if dir_size < 100000:
            dirs_under_100000.append(dir_size)

        return dir_size

    for line in data:
        stripped = line.strip()
        cwd_str = "/".join(cwd)

        if match := CD.match(stripped):
            dir_name = match[1]
            if dir_name == "..":
                cwd.pop()
            else:
                cwd.append(dir_name)
        elif match := FILE.match(stripped):
            file_size, file_name = match.group(1, 2)
            dir_info[cwd_str]["files"].append((file_size, file_name))
        elif match := DIR.match(stripped):
            nested_dir_path = "/".join([*cwd, match[1]])
            dir_info[cwd_str]["dirs"].append(nested_dir_path)
    get_dir_size("/")
    return sum(dirs_under_100000)


def part2(data: list[str]) -> int | None:  # noqa: C901
    def get_dir_size(curr_dir: str) -> int:
        dir_size = 0

        if dir_info[curr_dir]["files"]:
            for file in dir_info[curr_dir]["files"]:
                dir_size += int(file[0])
        if dir_info[curr_dir]["dirs"]:
            for nested_dir in dir_info[curr_dir]["dirs"]:
                dir_size += get_dir_size(nested_dir)

        dir_sizes.append(dir_size)
        return dir_size

    cwd = []
    for line in data:
        stripped = line.strip()
        cwd_str = "/".join(cwd)

        if match := CD.match(stripped):
            dir_name = match[1]
            if dir_name == "..":
                cwd.pop()
            else:
                cwd.append(dir_name)
        elif match := FILE.match(stripped):
            file_size, file_name = match.group(1, 2)
            dir_info[cwd_str]["files"].append((file_size, file_name))
        elif match := DIR.match(stripped):
            nested_dir_path = "/".join([*cwd, match[1]])
            dir_info[cwd_str]["dirs"].append(nested_dir_path)

    total_space = 70_000_000
    used_space = get_dir_size("/")
    unused_space = total_space - used_space
    needed_space = 30_000_000 - unused_space

    for dir_size in sorted(dir_sizes):
        if needed_space <= dir_size:
            return dir_size
    return None

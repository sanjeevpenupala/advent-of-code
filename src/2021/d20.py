def parse(data: str) -> dict[int, tuple]:
    sections = data.split("\n\n")
    algorithm = sections[0].strip()
    input_image = sections[1].splitlines()
    print(algorithm)

    return {1: (algorithm, input_image), 2: (algorithm, input_image)}


def print_image(image: list[str]) -> None:
    for row in image:
        for pixel in row:
            print(pixel, end="")
        print()


def trim_image(image: list[str], remove_padding: int) -> list[str]:
    image = image[remove_padding:]
    image = image[:-remove_padding]
    image = [row[remove_padding:-remove_padding] for row in image]
    return image  # noqa: RET504


def pixel_enhancement(image: list[str], row_idx: int, col_idx: int, algo: str) -> str:
    nine_pixels: list[str] | str = []
    nine_pixels.append(image[row_idx - 1][col_idx - 1 : col_idx + 2])
    nine_pixels.append(image[row_idx][col_idx - 1 : col_idx + 2])
    nine_pixels.append(image[row_idx + 1][col_idx - 1 : col_idx + 2])
    nine_pixels = "".join(nine_pixels)

    binary_num = "".join("1" if pixel == "#" else "0" for pixel in nine_pixels)
    output_pixel_idx = int(binary_num, 2)

    return algo[output_pixel_idx]


def image_enhancement(input_image: list[str], algorithm: str) -> list[str]:
    output_image = [str("." * len(input_image[0])) for _ in range(len(input_image))]

    start = 1
    for row_idx in range(start, len(output_image) - start):
        new_pixel_row: list[str] = []
        for col_idx in range(start, len(output_image) - start):
            output_pixel = pixel_enhancement(input_image, row_idx, col_idx, algorithm)
            new_pixel_row.append(output_pixel)
        output_image[row_idx] = ("." * start) + "".join(new_pixel_row) + ("." * start)

    return output_image


def add_image_padding(image: list[str], padding: int) -> list[str]:
    top_padding = ["." * (len(image[0]) + padding * 2) for _ in range(padding)]
    side_padding = ["".join(["." * padding, row, "." * padding]) for row in image]
    bottom_padding = ["." * (len(image[0]) + padding * 2) for _ in range(padding)]
    return top_padding + side_padding + bottom_padding


def enhance(input_image: list[str], algorithm: str, steps: int) -> int:
    padding = len(input_image)
    input_image = add_image_padding(input_image, padding)

    for _ in range(steps):
        input_image = image_enhancement(input_image, algorithm)

    output_image = input_image
    remove_padding = padding - steps
    output_image = trim_image(output_image, remove_padding)
    return sum(1 for row in output_image for pixel in row if pixel == "#")


def part1(input_image: list[str], algorithm: str) -> int:
    return enhance(input_image, algorithm, 2)


def part2(input_image: list[str], algorithm: str) -> int:
    return enhance(input_image, algorithm, 50)

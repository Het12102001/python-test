def maximalRectangle(matrix):
    if not matrix:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])
    heights = [0] * cols   # histogram heights
    max_area = 0

    for i in range(rows):
        # Step 1: update heights for this row
        for j in range(cols):
            if matrix[i][j] == '1':
                heights[j] += 1
            else:
                heights[j] = 0

        # Step 2: calculate max rectangle in this histogram row (brute-force)
        for start in range(cols):
            if heights[start] == 0:
                continue
            min_height = heights[start]
            for end in range(start, cols):
                if heights[end] == 0:
                    break
                min_height = min(min_height, heights[end])
                width = end - start + 1
                area = min_height * width
                max_area = max(max_area, area)

    return max_area


# Example usage
matrix = [
    ['1','0','1','0','0'],
    ['1','0','1','1','1'],
    ['1','1','1','1','1'],
    ['1','0','0','1','0']
]

print("Maximal Rectangle Area:", maximalRectangle(matrix))  # Output: 6

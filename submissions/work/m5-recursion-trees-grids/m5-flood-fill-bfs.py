from collections import deque


def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]

    if old == color:
        return image

    queue = deque()

    # Paint the start cell and add it to the queue
    image[sr][sc] = color
    queue.append((sr, sc))

    # Process cells while the queue is not empty
    while queue:
        r, c = queue.popleft()

        # Four directions: down, up, right, left
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            # Check boundaries and original colour
            if (0 <= nr < len(image) and
                0 <= nc < len(image[0]) and
                image[nr][nc] == old):

                image[nr][nc] = color
                queue.append((nr, nc))

    return image


print(flood_fill_bfs([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))
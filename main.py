import os

entry = next(os.scandir('/input'))
data = open(entry.path).read().split()[1:]
output = open('/output/' + entry.name.replace('.in', '.out'), 'w')
while data:
    rows, cols = map(int, data[:2])
    width = cols + 1
    grid = '#' * width + '#'.join(data[2:rows + 2]) + '#' * width
    data = data[rows + 2:]
    dist = [-1] * len(grid)
    start = grid.find('E')
    dist[start] = 0
    queue = [start]
    for pos in queue:
        for nxt in (pos - 1, pos + 1, pos - width, pos + width):
            if grid[nxt] != '#' and dist[nxt] < 0:
                dist[nxt] = dist[pos] + 1
                queue.append(nxt)
    print(dist[grid.find('S')], file=output)

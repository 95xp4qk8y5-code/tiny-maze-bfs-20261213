import os
file, = os.listdir('/input')
for line in open('/input/' + file).read().split(' ')[1:]:
        d = int(line.split()[0]) + 1
        dist = [-(line in '.S') for line in line + d * '\n']
        queue = [line.find('E')]
        for node in queue:
            for nxt in node + d, node - d, node - 1, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('S')], file=open('/output/' + file[:-2] + 'out', 'a'))
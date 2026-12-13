import os

# Values are written in canonical decimal (no '+', no leading zeros, no '-0'),
# so two values are equal exactly when their text is equal.
name = os.listdir("/input")[0]
fd = os.open("/input/" + name, os.O_RDONLY)
# One read sized from the file: no chunk loop, no concatenation copy.
data = os.read(fd, os.fstat(fd).st_size + 1)
os.close(fd)
# Drop the first line (N), then count distinct tokens.
count = len(set(data[data.index(b"\n"):].split()))
fd = os.open("/output/" + name[:-3] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(fd, b"%d\n" % count)
os.close(fd)
# Skip interpreter teardown (freeing every token); the answer is already written.
os._exit(0)

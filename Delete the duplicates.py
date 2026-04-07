outputFile = open('UpdatedFile.text', "w")

inputFile = open('Repeated.txt', "r")

lines_seen_so_far = set()
print("Eliminating duplicates from the file...")
for line in inputFile:

    if line not in lines_seen_so_far:

        outputFile.write(line)

        lines_seen_so_far.add(line)

inputFile.close()
outputFile.close()
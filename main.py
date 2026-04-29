import sys

FILE = ""

def run_length_encoding(string):
    if len(string) < 1:
        return 0

    count = 1
    rle_string = []
    for i in range(len(string) - 1):
        if string[i] == string[i + 1] and count < 9:
            count = count + 1
        else:
            rle_string.append(str(count) + string[i])
            count = 1
    rle_string.append(str(count) + string[-1])
    return ''.join(rle_string)



def main(args):
    if args[1] == "--file" or args[1] == "-f":
        FILE = args[2]
    if args[1] == "--string" or args[1] == '-s':
        print(run_length_encoding(args[2]))
        return 1

    if len(FILE) > 0:
        with open(FILE) as file:
            file_as_string = ''.join(file.readlines())
            print(run_length_encoding(file_as_string)) 
            return 1
    return 0

if __name__ == "__main__":
    args = sys.argv
    if len(args) < 2:
        print("Requires arguments")
    else:
        main(args)

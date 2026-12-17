import math

def part1():
    seed = 'tgvndjps'
    pass_start = 1404
    pass_len = 16
    pass_str = seed
    x = 1
    while len(pass_str) < pass_start + pass_len -1:
        letters = pass_str[x-1:x-1+x]
        x = x + 1
        
        pass_str = pass_str + letters[::-1]
        
    print(pass_str[pass_start-1:pass_start-1+pass_len])

 

def part2():
    seed = 'tgvndjps'
    pass_start = 100000000000000 + 1404
    #pass_start = 1404
    pass_len = 16
    pass_str = ""
    for i in range(pass_start, pass_start + pass_len):
        char = i

        while char > len(seed):
            x = math.ceil((math.sqrt(1 + 8 * (char - len(seed))) - 1) / 2)

            length = len(seed) + x * (x + 1) // 2
            original_char = x + length - char
            char = original_char
            #print(original_char)
        pass_str = pass_str + seed[char-1]
    print (pass_str)
part2()
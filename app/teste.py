seq = 'abcaaabcdddad'

# a, 1 - b, 1 - c, 1 - a, 3 ...

# ([value, occurences], [value, occurences],...)

def main():
    run = []
    group = []
    last_i = ''
    for i in seq:
        if i == last_i:
           group = [i, group[1] + 1]
        else:
            if group:
                run.append(group)
            group = [i, 1]
        last_i = i
    run.append(group)
    return run
        


if __name__ == '__main__':
    x = main()
    print(x)
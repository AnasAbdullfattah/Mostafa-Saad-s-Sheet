def main():
    input_1= input()
    the_list1 = list(map(int, input_1.split()))
    input_2= input()
    the_list2 = list(map(int, input_2.split()))
    sum = 0
    for num in the_list2:
        if num <= the_list1[1]:
            sum+=1
        else:
            sum+=2
    print(sum)
    
main()

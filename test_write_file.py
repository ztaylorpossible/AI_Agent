from functions.write_file import write_file

def main():
    test_data = [("lorem.txt", "wait, this isn't lorem ipsum"),
                 ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
                 ("/tmp/temp.txt", "this should not be allowed")]

    for data in test_data:
        print(f"Result for {data[0]}:")
        print(write_file("calculator", data[0], data[1]))

main()

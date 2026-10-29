def  get_array():
  print("Enter the array elements ")
  array=list(map(int,input().split()))
  return array

def display_array(my_array):
  print("Display the array ")
  print(my_array)


def main():
  print("Iam main function")
  array=get_array()
  display_array(array)

main()  
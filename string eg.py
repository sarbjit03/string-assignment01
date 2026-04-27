# 1 function to convert string into lower case :

# name="SARBJIT"
# print(name.lower())

# 2 function to convert string into upper case :

# name="hello world"
# print(name.upper())

# 3 function to convert the string into first character to upper case

# name="first of all"
# print(name.capitalize())

# 4 function to convert the first character of each word to upper case 

# name="today is a very beautiful day"
# print(name.title())

# 5 function to convert the lower case to upper case and upper case to lower case 

# name="hOW tHE wORLD iS sEEN fROM dIFFRENT eYES"
# print(name.swapcase())

# 6 function to return true if string is in lower case 

# name="there are some toys in the store "
# print(name.islower())

# 7 function to return true if string is in upper case

# name="THERE ARE SOME TOYS IN THE STORE"
# print(name.isupper())

# 8 function to return true if string follows all rule to title

# name="Today You Have To Go The Super Market"
# print(name.istitle())

# 9 function to return true if all character in the string are in character  
# name="wewill"
# print(name.isalpha())

# 10 function to return true if all character in the string is in alphanumeric

# name="whatarethenumberwewrote12345"
# print(name.isalnum())

# 11 function to return true if all chracter in the string are in digit

# name="123444"
# print(name.isdigit())

# 12 function to return true if all character in the string are whitespaces

# name=" "
# b='sarb singh sarb'

# print( name.isspace() )

# 13 function to return true if string ends with  specified value

# name="hello world"
# print(name.endswith("world"))

# 14 function to return true if string start with specified value 

# name="today is a good day "
# print(name.startswith("today"))

# 15 function to return no of times specfied value occurs in string 

# name="where are you going today and where is the boy"
# print(name.count("where"))

# 16 function searches the string for a specified value and return the position of where it was found

# name="you have to be true in your life  "
# print(name.find("have"))

# 17 function returns a trimmed version of string 

# name="today is a good day"
# print(name.strip("today"))

# 18 fucntion to return a left trim version of string 

# name="today is a good day"
# print(name.lstrip("today"))

# 19 fucntion to return a right trim version of string 

# name="today is a good day"
# print(name.rstrip("day"))

# 20 function to split the string at the specified seprator,and returns a list 

# name="you have to be true in your life "
# print(name.split("to"))

# 21 function to return left  justified version of string

# name="hello python!"
# print(name.ljust (39,"1"))

# 22 function to return the right justified version of string
# name="hello how are you"
# print(name.rjust(25,"s"))

# 23 function to fill the string with specified number of 0 values at the beginning 

# name="hello python"
# print(name.zfill(7*2))

# 24 function to return a string where a specfied  value is replaced with a specified value 

# name="hello python"
# print(name.replace("python","c"))

# 25 function to join the elements of an iterable to the end of the string  

# name="hello python"
# print(name.join("f"))


name=(1,2,3,4,5,5)

print(name.count(5))
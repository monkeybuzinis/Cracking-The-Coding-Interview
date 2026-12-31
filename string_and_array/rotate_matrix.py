''' Given an image represented by an N x N matrix, where each pixel in the image is represented by an integer, write a method to rotate the image by 90 degress
clockwise?

Can you do this in place? '''

def rotate(matrix):
    n = len(matrix)
    
    for i in range (n//2):
        for j in range (i,n-1-i):
            c = j
            r = i
            count = 0
            while count < 3:
                
                matrix[r][c], matrix[n-1-c][r] = matrix[n-1-c][r], matrix[r][c]
                r,c = n-1-c,
                count+=1
    return matrix

matrix1 = [
    ["a00", "a01", "a02", "a03", "a04"],
    ["a10", "a11", "a12", "a13", "a14"],
    ["a20", "a21", "a22", "a23", "a24"],
    ["a30", "a31", "a32", "a33", "a34"],
    ["a40", "a41", "a42", "a43", "a44"],
]
def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{str(val):<4}" for val in row))
    print()

print_matrix(rotate(matrix1))

# Result: 
#   a40  a30  a20  a10  a00 
#   a41  a31  a21  a11  a01 
#   a42  a32  a22  a12  a02 
#   a43  a33  a23  a13  a03 
#   a44  a34  a24  a14  a04 
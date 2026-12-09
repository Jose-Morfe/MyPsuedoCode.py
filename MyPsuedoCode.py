# import the turtle
from turtle import*
speed(0)

# Colors I want in the background

bgcolor("black")

shape("turtle")
pensize(3)

#square
color("white")
penup()
goto(-250, 350)
pendown()
write("Jose's Movies", font=("Courier", 24, "bold"))

# The top line
pensize(50)
penup()
goto(-350, 275)
pendown()
forward(675)

penup()
color("grey")
pensize(5)
goto(320, 250)
begin_fill()
pendown()
right(90)
forward(575)

color("white")
right(90)
pensize(50)
forward(675)

penup()
color("grey")
pensize(5)
goto(-350, -300)
pendown()
right(90)
forward(550)
end_fill()


# Make a dictionary

myMovies= {
"Spider-Man NWH": "by Jon Watts",
"Avengers Endgame Encore": "by Anthony Russo and Joe Russo",
"The Hunger games": "by Suzanne Collins",
"Batman:Court of owls": "by Scott Snyder",
"Game Dev Using python": "by James R. Parker",
"Batman/Zero Year ": "by Scott Snyder",
"The Great Gatsby": "by F. Scott Fitzgerald"
}


# Make the squares
# the turtle is facing up after drawing the shelf, so turn it to face right
penup()
setheading(0)
pensize(5)

# where the first square goes
x = -310
y = 150
count = 0

# Repeat this for every movie in the dictionary
for movies, director in myMovies.items():

    # draw the black square
    color("black")
    penup()
    goto(x, y)
    pendown()
    begin_fill()
    for i in range(4):
        forward(100)
        right(90)
    end_fill()
    penup()

    # write the movie name cut into 3 pieces so it fits
    color("white")
    goto(x + 6, y - 20)
    write(movies[0:12], font=("Courier", 8, "bold"))
    goto(x + 6, y - 32)
    write(movies[12:24], font=("Courier", 8, "bold"))
    goto(x + 6, y - 44)
    write(movies[24:36], font=("Courier", 8, "bold"))

    # write the director cut into 3 pieces too
    goto(x + 6, y - 62)
    write(director[0:12], font=("Courier", 8, "normal"))
    goto(x + 6, y - 74)
    write(director[12:24], font=("Courier", 8, "normal"))
    goto(x + 6, y - 86)
    write(director[24:36], font=("Courier", 8, "normal"))

    # move onto the next box
    x = x + 150
    count = count + 1

    # after 4 boxes go down to the second row
    if count == 4:
        x = -310
        y = -50

done()

# penup()
# right(90)
# forward(50)
# setx(xcor() +50)
# setx(xcor() +60)
# left(90)

# begin_fill()
# color("black")
# for i in range(4):
#     pensize(5)
#     forward(50)
#     right(90)
#     forward(50)
# end_fill()


# penup()
# right(90)
# forward(50)

# setx(xcor() +60)
   
    




    




# for i in range(7):
#         pensize(20)
# backward(60)
# forward(60)
# right(90)
# backward(10)
# left(90)
# backward(60)

    
    






# # Write the books/movies to the book shelf 
# for movies, director in myMovies.items():
#     write(movies + " - "+ director, font=("Courier", 12, "normal"))
    # print(pos())
#     penup()
#     sety(ycor() -75)
#     pendown()
    
done()




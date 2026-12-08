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
"Avengers Endgame Encore": "by Anthony Russo and Jose Russo ",
"The Hunger games": "by Suzanne Collins",
"Batman:Court of owls": "by Scott Snyder",
"Game Dev Using python": "by James R. Parker",
"Batman/Zero Year ": "by Scott Snyder",
"The Great Gatsby": "by F. Scott Fitzgerald"
}



# Print the title
write("Jose's Bookshelf", font=("Courirer", 24, "bold"))




# Make a stamp
penup()
color("black")
goto(-310,150)
pendown()
# First square
pensize(5)
color("black")
#Repeats the next for loop to make the other squares
for i in range(3):
    set
    for i in range(4):
        begin_fill()
        #Makes the square
        for i in range(4):
            forward(100)
            right(90)
        penup()
        print(pos())
        setx(xcor() +150)   
        end_fill()

goto(-310,-50)
pendown()
x = -320
y = 150

for i in range (3):
    begin_fill()
    for i in range(4):
        forward(100)
        right(90)
    print(pos())
    penup()
    setx(xcor() +150)   
    end_fill()
    penup()
color("white")   
goto(-310,200)
penup()
goto(x + 6, y - 22)




#     # write the movie name cut into 3 pieces so it fits 
# write([0:12], font=("Courier", 5, "bold"))
# goto(x + 6, y - 36)
# write(myMovies[12:24], font=("Courier", 5, "bold"))
# goto(x + 6, y - 50)
# write(myMovies[24:36], font=("Courier", 5, "bold"))

#     # write the director
# goto(x + 6, y - 78)
# write("director:", font=("Courier", 8, "bold"))
# goto(x + 6, y - 92)
# write("director:"[0:12], font=("Courier", 8, "bold"))
# goto(x + 6, y - 106)
# write("director:"[12:24], font=("Courier", 8, "bold"))
# goto(x + 6, y - 120)
# write("director:"[24:36], font=("Courier", 8, "bold"))

    # move onto the next box
x = x + 158

for movies, director in myMovies.items():
    write(movies, font=("Courier", 12, "normal"))
    setx(xcor () +100)
    
    

    
    # move to the top of the box
penup()

    # write the movie name cut into 3 pieces so it fits 
color("white")
    


    
    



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




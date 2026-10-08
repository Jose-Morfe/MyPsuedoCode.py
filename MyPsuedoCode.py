# import the turtle
from turtle import*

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
hideturtle()
color("black")
goto(-325,200)
pendown()





# Write the books/movies to the book shelf 
for movies, director in myMovies.items():
    write(movies + " - "+ director, font=("Courier", 12, "normal"))
    print(pos())
    penup()
    sety(ycor() -75)
    pendown()
    
done()

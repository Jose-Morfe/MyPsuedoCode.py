from turtle import*
#Demagorgon
bgcolor("black")
#setup
goto(-30, 0)
pensize(6)

# leaves
for i in range(5):
    # leaf - right side
    color("DimGray")
    begin_fill()
    forward(55)
    left(90)
    forward(30)
    right(20)
    circle(70, 70)
    circle(-30, 45)
    #leaf - left side.
    #keep indented!!
    right(190)
    circle(-30, 45)
    circle (70, 70)
    right(20)
    forward(30)
    left(90)
    forward(5)
    color("DarkRed")
    end_fill()

    # move to next leaf
    forward(60)
    right(72)

       # mouth
goto(-1, -85)
color("DimGray")
begin_fill()
circle(44) 
end_fill()

# teeth in mouth
goto(0, -75)
for i in range (18):
    pendown()
    pensize(5)
    color("Linen")
    left(90)
    forward(3)
    pensize(3)
    forward(3)

    backward(6)
    right(90)
    penup()
    # move to next tootj
    circle(35, 20)
done()


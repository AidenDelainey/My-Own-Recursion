##-_-_-_-_-_-_-_-_-_-_-##
## Spiral              ##
## Aiden Delainey      ##
## nov 4/2025          ##
##_-_-_-_-_-_-_-_-_-_-_##


### imports ###
import turtle,random

## functions ##


def spin(line):
    if line > 0: #end statment
        turtle.forward(line) #moves forward 'line' length
        turtle.right(70) #rotates 89 degrees
        spin(line) #calls function again at 'line - 1' lenfth

## Main Code ##
spin(50)
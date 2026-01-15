// Yusuf Ahmedjeelani
// CS341 Spring 2025
// Professor Kidane
// Project 5: Geometry Using Go Interfaces
// Using Go interfaces, draw various shapes with colors and size and same them to .ppm files
package main

import (
	"fmt"
)

var display Display

func main() {
	// Print intro message
	fmt.Println("Project 5: Geometry Using Go Interfaces")
	fmt.Println("CS 341, Spring 2025")
	fmt.Println("")
	fmt.Println("This application allows you to draw various shapes")
	fmt.Println("of different colors via interfaces in Go.")
	fmt.Println("")

	// Get dimensions of the display
	var rows, cols int
	fmt.Print("Enter the number of rows (x) that you would like the display to have: ")
	fmt.Scanln(&rows)
	fmt.Print("Enter the number of columns (y) that you would like the display to have: ")
	fmt.Scanln(&cols)

	// Initialize display
	display.initialize(rows, cols)

	//Main loop for input
	for {
		fmt.Println()
		fmt.Println("Select a shape to draw: ")
		fmt.Println("	 R for a rectangle")
		fmt.Println("	 T for a triangle")
		fmt.Println("	 C for a circle")
		fmt.Println(" or X to stop drawing shapes.")
		fmt.Print("Your choice --> ")

		// Read user input
		var input string
		fmt.Scanln(&input)
		
		// Handle user input
		switch input {
		case "R", "r":
			//Rectangle case
			handleRectangle()
		case "T", "t":
			// Triangle case
			handleTriangle()
		case "C", "c":
			// Circle case
			handleCircle()
		case "X", "x":
			// Exit case
			fmt.Print("Enter the name of the .ppm file in which the results should be saved: ")
			var filename string
			fmt.Scanln(&filename) 
			// Save display to a .ppm file
			if err := display.screenShot(filename); err != nil {
				fmt.Println(err)
			}
			fmt.Println("Done. Exiting program...")
			return
		default:
			// Invalid input case
			fmt.Println("**Error, unknown command. Try again.")
		}	
	}

}

// Function to handle rectangle
func handleRectangle() {
	var x1, y1, x2, y2 int
	// Get ll and ur coordinates and color from user
	var colorName string
	fmt.Print("Enter the X and Y values of the lower left corner of the rectangle: ")
	fmt.Scanln(&x1, &y1)
	fmt.Print("Enter the X and Y values of the upper right corner of the rectangle: ")
	fmt.Scanln(&x2, &y2)
	fmt.Print("Enter the color of the rectangle: ")
	fmt.Scanln(&colorName)

	// Create rectangle and check bounds
	color, validColor := getColorMap(colorName)
	rect := Rectangle{ll: Point{x1, y1}, ur: Point{x2, y2}, c: color}
	fmt.Println(rect.printShape())

	if outOfBounds(rect.ll, &display) || outOfBounds(rect.ur, &display) {
		fmt.Println(outOfBoundsErr)
		return
	} //Check valid color
	if !validColor || colorUnknown(color) {
		fmt.Println(colorUnknownErr)
		return
	} else { 
		// Valid case and draw rectangle
		rect.draw(&display)
		fmt.Println("Rectangle drawn successfully.")
	}
}

func handleTriangle() {
	var x0, y0, x1, y1, x2, y2 int
	var colorName string
	// Get 3 point coordinates and color from user
	fmt.Print("Enter the X and Y values of the first point of the triangle: ")
	fmt.Scanln(&x0, &y0)
	fmt.Print("Enter the X and Y values of the second point of the triangle: ")
	fmt.Scanln(&x1, &y1)
	fmt.Print("Enter the X and Y values of the third point of the triangle: ")
	fmt.Scanln(&x2, &y2)
	fmt.Print("Enter the color of the triangle: ")
	fmt.Scanln(&colorName)

	// Create triangle and check bounds
	color, validColor := getColorMap(colorName)
	tri := Triangle{pt0: Point{x0, y0}, pt1: Point{x1, y1}, pt2: Point{x2, y2}, c: color}
	fmt.Println(tri.printShape())

	// Check if triangle would go out of screen bounds
	if outOfBounds(tri.pt0, &display) || outOfBounds(tri.pt1, &display) || outOfBounds(tri.pt2, &display) {
		fmt.Println(outOfBoundsErr)
		return
	} else if !validColor || colorUnknown(color) {// Check valid color
		fmt.Println(colorUnknownErr)
		return
	} else { 
		// Valid case and draw triangle
		tri.draw(&display)
		fmt.Println("Triangle drawn successfully.")
	}
}

func handleCircle() {
	var x, y, radius int
	var colorName string

	// Get center coordinates, radius, and color from user
	fmt.Print("Enter the X and Y values of the center of the circle: ")
	fmt.Scanln(&x, &y)
	fmt.Print("Enter the value of the radius of the circle: ")
	fmt.Scanln(&radius)
	fmt.Print("Enter the color of the circle: ")
	fmt.Scanln(&colorName)

	color, validColor := getColorMap(colorName)
	circ := Circle{center: Point{x, y}, r: radius, c: color}
	fmt.Println(circ.printShape())

	// Check if circle would go out of screen bounds
	if x-radius < 0 || x+radius >= display.maxX || y-radius < 0 || y+radius >= display.maxY || radius < 0 {
		fmt.Println(outOfBoundsErr)
		return
	} // Check valid color
	if !validColor || colorUnknown(color) {
		fmt.Println(colorUnknownErr)
		return
	} else {
		// Valid case and draw circle
		circ.draw(&display)
		fmt.Println("Circle drawn successfully.")
	}
}

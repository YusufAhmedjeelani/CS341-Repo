
// Yusuf Ahmedjeelani
// CS341 Spring 2025
// Professor Kidane
// Project 5: Geometry Using Go Interfaces
// Using Go interfaces, draw various shapes with colors and size and same them to .ppm files
package main

import (
	"errors"
	"fmt"
	"math"
	"os"
)

// Color struct to RGB values from 0 to 255
type Color struct {
	R int
	G int
	B int
}

// ColorMap 
//Holds predefined RGB color values
var ColorMap = map[string]Color{
	"red":    {R: 255, G: 0, B: 0},
	"green":  {R: 0, G: 255, B: 0},
	"blue":   {R: 0, G: 0, B: 255},
	"yellow": {R: 255, G: 255, B: 0},
	"orange": {R: 255, G: 164, B: 0},
	"purple": {R: 128, G: 0, B: 128},
	"brown":  {R: 165, G: 42, B: 42},
	"black":  {R: 0, G: 0, B: 0},
	"white":  {R: 255, G: 255, B: 255},
}
//Return Color struct with RGB values from ColorMap based on string name
func getColorMap(name string) (Color, bool) {
	color, ok := ColorMap[name]
	return color, ok
}

// Point struct
//
//	x: the x position of the point
//	y: the y position of the point
type Point struct {
	x, y int
}

// Rectangle struct
//
//	ll: a Point representing the lower-left corner of the rectangle
//	ur: a Point representing the upper-right corner of the rectangle
//	c: the color of the rectangle
type Rectangle struct {
	ll, ur Point
	c      Color
}

// Triangle struct
//
//	pt0: a Point representing the first point of the triangle
//	pt1: a Point representing the second point of the triangle
//	pt2: a Point representing the third point of the triangle
//	c: the color of the triangle
type Triangle struct {
	pt0, pt1, pt2 Point
	c             Color
}

// Circle struct
//
//	center: a Point representing the center of the circle
//	r: an integer representing the radius of the circle
//	c: the color of the circle
type Circle struct {
	center Point
	r      int
	c      Color
}

// Display struct
//
//	maxX: the dimension of the display on the X-axis
//	maxY: the dimension of the display on the Y-axis
//	matrix: a slice of slices in which each element represents
//			the current color on the display for the given pixel
type Display struct {
	maxX, maxY int
	matrix     [][]Color
}

// Geometry interface
// Each type that implements this interface should implement the following methods:
//
//	draw() - Draw the filled-in shape on the screen
//	printShape() - Print the type of the object
type geometry interface {
	draw(scn screen) (err error)
	printShape() (s string)
}

// Screen interface
// Each type that implements this interface should implement the following methods:
//
//	initialize() - 	Initialize a screen of maxX times maxY
//				   	Called before any other method in screen interface
//				   	Clears the screen so that it is all white
//	getMaxXY() - 	Retrieve and return the maxX and maxY dimensions of the screen
//	drawPixel() -	Draw the pixel with a given color at a given location
//	getPixel() - 	Retrieve and return the color of the pixel at a given location
//	clearScreen() - Clear the whole screen by setting each pixel to white
//	screenShot() - 	Write the screen to a .ppm file
//					(which you can then view graphically with an image viewer)
type screen interface {
	initialize(x, y int)
	getMaxXY() (x, y int)
	drawPixel(x, y int, c Color) (err error)
	getPixel(x, y int) (c Color, err error)
	clearScreen()
	screenShot(f string) (err error)
}

// Package level variables for errors
//
//	outOfBoundsErr - Thrown when the figure is out of bounds of the screen
//	colorUnknownErr - Thrown when a Color is not valid
var outOfBoundsErr error
var colorUnknownErr error

// ----------------------------------------------------------------------
//
// init()
// Called before main(), sets the package level variables for errors
func init() {
	outOfBoundsErr = errors.New("**Error: Attempt to draw a figure out of bounds of the screen.")
	colorUnknownErr = errors.New("**Error: Attempt to use an invalid color.")
}

// ----------------------------------------------------------------------
//
// outOfBounds()
// Check if a given point would go out of bounds of the screen (return true)
// or not (return false)
func outOfBounds(p Point, scn screen) bool {
	screenMaxX, screenMaxY := scn.getMaxXY()
	return p.x < 0 || p.x >= screenMaxX || p.y < 0 || p.y >= screenMaxY
}

// ----------------------------------------------------------------------
//
// colorUnknown()
// Check if a given color is unknown (return true) or known (return false)
func colorUnknown(c Color) bool {
	for _, val := range ColorMap {
		if val == c {
			return false
		}
	}
	return true
}

// ----------------------------------------------------------------------
//
// draw() method with Rectangle receiver
// Draws a filled in rectangle
func (rect Rectangle) draw(scn screen) (err error) {
	//Check that both corner and color are valid
	if outOfBounds(rect.ll, scn) || outOfBounds(rect.ur, scn) {
		return outOfBoundsErr
	} else if colorUnknown(rect.c) { 
		return colorUnknownErr
	} else {
		for i := rect.ll.y; i < rect.ur.y; i++ { //// Loop through y-coordinates 
			for j := rect.ll.x; j < rect.ur.x; j++ { // Loop through x-coordinates
				err = scn.drawPixel(j, i, rect.c) // Draw each pixel 
				if err != nil { 
					return 
				}//Return if error occurs from drawPixel 
			}
		}
	}
	return
}

// ----------------------------------------------------------------------
//
// printShape() method with Rectangle receiver
// Prints the type (a Rectangle)
func (rect Rectangle) printShape() string {
	//Print rectangle coordinates 
	return fmt.Sprintf("Rectangle: (%d,%d) to (%d,%d)", rect.ll.x, rect.ll.y, rect.ur.x, rect.ur.y)
}

// ----------------------------------------------------------------------
//
// draw() method with Triangle receiver
// Draws a filled in triangle
// Reference: https://gabrielgambetta.com/computer-graphics-from-scratch/07-filled-triangles.html
//
// interpolate() is a helper function
func interpolate(l0, d0, l1, d1 int) (values []int) {
	a := float64(d1-d0) / float64(l1-l0)
	d := float64(d0)
	count := l1 - l0 + 1
	for ; count > 0; count-- {
		values = append(values, int(d))
		d = d + a
	}
	return
}

func (tri Triangle) draw(scn screen) (err error) {
	// Check if drawing this triangle would cause either error
	if outOfBounds(tri.pt0, scn) || outOfBounds(tri.pt1, scn) || outOfBounds(tri.pt2, scn) {
		return outOfBoundsErr
	}
	if colorUnknown(tri.c) {
		return colorUnknownErr
	}

	y0 := tri.pt0.y
	y1 := tri.pt1.y
	y2 := tri.pt2.y

	// Sort the points so that y0 <= y1 <= y2
	if y1 < y0 {
		tri.pt1, tri.pt0 = tri.pt0, tri.pt1
	}
	if y2 < y0 {
		tri.pt2, tri.pt0 = tri.pt0, tri.pt2
	}
	if y2 < y1 {
		tri.pt2, tri.pt1 = tri.pt1, tri.pt2
	}
	x0, y0, x1, y1, x2, y2 := tri.pt0.x, tri.pt0.y, tri.pt1.x, tri.pt1.y, tri.pt2.x, tri.pt2.y

	x01 := interpolate(y0, x0, y1, x1)
	x12 := interpolate(y1, x1, y2, x2)
	x02 := interpolate(y0, x0, y2, x2)

	// Concatenate the short sides
	x012 := append(x01[:len(x01)-1], x12...)

	// Determine which is left and which is right
	var x_left, x_right []int
	m := len(x012) / 2
	if x02[m] < x012[m] {
		x_left = x02
		x_right = x012
	} else {
		x_left = x012
		x_right = x02
	}

	// Draw the horizontal segments
	for y := y0; y <= y2; y++ {
		for x := x_left[y-y0]; x <= x_right[y-y0]; x++ {
			scn.drawPixel(x, y, tri.c)
		}
	}
	return
}

// ----------------------------------------------------------------------
//
// printShape() method with Triangle receiver
// Prints the type (a Triangle)
func (tri Triangle) printShape() string {
	//Print triangle coordinates
	return fmt.Sprintf("Triangle: (%d,%d), (%d,%d), (%d,%d)", tri.pt0.x, tri.pt0.y, tri.pt1.x, tri.pt1.y, tri.pt2.x, tri.pt2.y)
}

// ----------------------------------------------------------------------
//
// draw() method with Circle receiver
// Draws a filled in circle
// Reference: https://www.redblobgames.com/grids/circle-drawing/
//
// insideCircle() is a helper function
func insideCircle(center, tile Point, r float64) bool {
	var dx float64 = float64(center.x - tile.x)
	var dy float64 = float64(center.y - tile.y)
	var distance float64 = math.Sqrt(dx*dx + dy*dy)
	return distance <= r
}

func (circ Circle) draw(scn screen) (err error) {
	//Check if circle would go out of screen bounds 
	if outOfBounds(circ.center, scn) || outOfBounds(Point{circ.center.x + circ.r, circ.center.y + circ.r}, scn) {
		return outOfBoundsErr
	} //Check if color is valid
	if colorUnknown(circ.c) {
		return colorUnknownErr
	}
	// Loop through bounding box of the circle
	height := circ.center.y + circ.r
	width := circ.center.x + circ.r
	for y := 0; y < height; y++ {
		for x := 0; x < width; x++ {
			if insideCircle(circ.center, Point{x, y}, float64(circ.r)) { // Check if point is inside circle
				scn.drawPixel(x, y, circ.c) // Draw pixel inside circle
			}
		}
	}
	return
}

// ----------------------------------------------------------------------
//
// printShape() method with Circle receiver
// Prints the type (a Circle)
func (circ Circle) printShape() string {
	//Print circle coordinates and radius
	return fmt.Sprintf("Circle: centered around (%d,%d) with radius %d", circ.center.x, circ.center.y, circ.r)
}

// ----------------------------------------------------------------------
//
// clearScreen() method with Display pointer receiver
// Clears the screen by resetting it to white
func (display *Display) clearScreen() {
	for i := 0; i < display.maxY; i++ {
		for j := 0; j < display.maxX; j++ {
			display.matrix[i][j] = ColorMap["white"] // Set each pixel to white
		}
	}
}

// ----------------------------------------------------------------------
//
// initialize() method with Display pointer receiver
// Initializes a screen of maxX times maxY
// Clears the screen so that it is all white
func (display *Display) initialize(x, y int) {
	matrix := make([][]Color, x) 
	for i := 0; i < x; i++ {
		matrix[i] = make([]Color, y)
		for j := 0; j < y; j++ {
			matrix[i][j] = ColorMap["white"] // Set each pixel to white
		}
	}
	display.maxX = x // Store maxX dimension
	display.maxY = y // Store maxY dimension
	display.matrix = matrix // Store new pixel matrix
}

// ----------------------------------------------------------------------
//
// getMaxXY() method with Display pointer receiver
// Retrieve and return the maxX and maxY dimensions of the screen
func (display *Display) getMaxXY() (x, y int) {
	return display.maxX, display.maxY
}

// ----------------------------------------------------------------------
//
// drawPixel() method with Display pointer receiver
// Draw the pixel with a given color at a given location
func (display *Display) drawPixel(x, y int, c Color) (err error) {
	//Check if out of bounds
	if outOfBounds(Point{x, y}, display) {
		return outOfBoundsErr
	} //Check if color is valid
	if colorUnknown(c) {
		return colorUnknownErr
	}
	display.matrix[x][y] = c // Set pixel color
	return
}

// ----------------------------------------------------------------------
//
// getPixel() method with Display pointer receiver
// Retrieve and return the color of the pixel at a given location
func (display *Display) getPixel(x, y int) (c Color, err error) {
	//Check if out of bounds
	if outOfBounds(Point{x, y}, display) {
		return Color{}, outOfBoundsErr
	}
	return display.matrix[x][y], nil //Return pixel color
}
// ----------------------------------------------------------------------
//
// screenShot() method with Display pointer receiver
// Write the screen to a .ppm file
// (which you can then view graphically with an image viewer)
func (display *Display) screenShot(f string) (err error) {
	
	file, e := os.Create(f + ".ppm")
	if e != nil {
		fmt.Println("**Error creating ppm file: ", e)
		return e
	}
	fmt.Fprintln(file, "P3")
	//Store maxX and maxY dimensions
	x, y := display.getMaxXY()
	fmt.Fprintln(file, x, y) // Write dimensions to file
	fmt.Fprintln(file, 255) // Write max color value to file
	for i := 0; i < x; i++ {
		for j := 0; j < y; j++ {
			curr := display.matrix[i][j] // Get current pixel color
			fmt.Fprintf(file, "%d %d %d ", curr.R, curr.G, curr.B) // Write pixel RGB value to file
		}
		fmt.Fprint(file, "\n") // New line after each row of pixels
	}
	return
}
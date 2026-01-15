//
// F# program with test case for sum and list functions 
// in hw05.fs file
//
// Name: Yusuf Ahmedjeelani
// CS341 Spring 2025
// Original author: Prof. Joe Hummel
// Modified by: Ellen Kidane
//
open homework

//##################################################################
//
// main
//
[<EntryPoint>]
let main argv =
   printfn "Running test cases..."
   printfn ""

   // Test Case 1: does sum4x1TR work on a list with multiple elements?
   // Input: [3; 1; 2]
   // Expected Output: 27
   let L1 = [3; 1; 2]
   printfn "Test Case 1: does sum4x1TR work on a list with multiple elements?"
   let actualResult1 = hw05.sum4x1TR L1
   let expectedResult1 = 27
   if actualResult1 = expectedResult1 then
      printfn "Test Case 1 passed!"
      printfn "  sum4x1TR %A correctly returned: %A" L1 actualResult1
   else
      printfn "Test Case 1 failed."
      printfn "  sum4x1TR %A returned: %A" L1 actualResult1
      printfn "  The expected output is: %A" expectedResult1
   printfn ""

   // Write your own test cases here

   // Test Case 2: does sum4x1HO work on a list with multiple elements?
   // Input: [5; 5; 5]
   // Expected Output: 63
   let L2 = [5; 5; 5]
   printfn "Test Case 2: does sum4x1TR work on a list with multiple of same elements?"
   let actualResult2 = hw05.sum4x1TR L2
   let expectedResult2 = 63
   if actualResult2 = expectedResult2 then
      printfn "Test Case 2 passed!"
      printfn "  sum4x1TR %A correctly returned: %A" L2 actualResult2
   else
      printfn "Test Case 2 failed."
      printfn "  sum4x1TR %A returned: %A" L2 actualResult2
      printfn "  The expected output is: %A" expectedResult2
   printfn ""

   // Test Case 3: does sum4x1HO work on a list with a single element?
   // Input: [5]
   // Expected Output: 21  
   let L3 = [5]
   printfn "Test Case 3: does sum4x1HO work on a list with a single element?"
   let actualResult3 = hw05.sum4x1HO L3
   let expectedResult3 = 21
   if actualResult3 = expectedResult3 then
      printfn "Test Case 3 passed!"
      printfn "  sum4x1HO %A correctly returned: %A" L3 actualResult3
   else
      printfn "Test Case 3 failed."
      printfn "  sum4x1HO %A returned: %A" L3 actualResult3
      printfn "  The expected output is: %A" expectedResult3
   printfn ""

   // Test Case 4: does sum4x1HO work on a list with negative numbers?
   // Input: [-1; -2; -3]
   // Expected Output: -21  
   let L4 = [-1; -2; -3]
   printfn "Test Case 4: does sum4x1HO work on a list with negative numbers?"
   let actualResult4 = hw05.sum4x1HO L4
   let expectedResult4 = -21
   if actualResult4 = expectedResult4 then
      printfn "Test Case 4 passed!"
      printfn "  sum4x1HO %A correctly returned: %A" L4 actualResult4
   else
      printfn "Test Case 4 failed."
      printfn "  sum4x1HO %A returned: %A" L4 actualResult4
      printfn "  The expected output is: %A" expectedResult4
   printfn ""

   // Test Case 5: does sum4x1HO work on a list with zeros?
   // Input: [0; 0; 0]
   // Expected Output: 3
   let L5 = [0; 0; 0]
   printfn "Test Case 5: does sum4x1HO work on a list with zeros?"
   let actualResult5 = hw05.sum4x1HO L5
   let expectedResult5 = 3
   if actualResult5 = expectedResult5 then
      printfn "Test Case 5 passed!"
      printfn "  sum4x1HO %A correctly returned: %A" L5 actualResult5
   else
      printfn "Test Case 5 failed."
      printfn "  sum4x1HO %A returned: %A" L5 actualResult5
      printfn "  The expected output is: %A" expectedResult5
   printfn ""


   // Test Case 6: Does Tranpose match correct rows and columns?
   // Input: [(20; 30; 40); (200; 300; 400)]
   // Expected Output: [[20; 200]; [30; 300]; [40; 400]]
   let LT6 = [ (20, 30, 40); (200, 300, 400) ]
   printfn "Test Case 6: Match the rows and columns"
   let actualResult6 = hw05.transpose LT6
   let expectedResult6 = [ [20; 200]; [30; 300]; [40; 400] ]
   if actualResult6 = expectedResult6 then
      printfn "Test Case 6 passed!"
      printfn "  transpose %A correctly returned: %A" LT6 actualResult6
   else
      printfn "Test Case 6 failed."
      printfn "  transpose %A returned: %A" LT6 actualResult6
      printfn "  The expected output is: %A" expectedResult6
   printfn ""

   // Test Case 7:  Does Tranpose match correct rows and columns?
   // Input: [(50; 30; 40); (200; 300; 244)]
   // Expected Output: [[50; 200]; [30; 300]; [40; 244]]

   let LT7 = [ (50, 30, 40); (200, 300, 244) ]
   printfn "Test Case 7: Match the rows and columns"
   let actualResult7 = hw05.transpose LT7
   let expectedResult7 = [ [50; 200]; [30; 300]; [40; 244] ]
   if actualResult7 = expectedResult7 then
      printfn "Test Case 7 passed!"
      printfn "  transpose %A correctly returned: %A" LT7 actualResult7
   else
      printfn "Test Case 7 failed."
      printfn "  transpose %A returned: %A" LT7 actualResult7
      printfn "  The expected output is: %A" expectedResult7
   printfn ""
   
   // Test Case 8: Does transpose work on an empty list?
   // Input: []
   // Expected Output: [ []; []; [] ]
   let LT8 = []
   printfn "Test Case 8: Does transpose work on an empty list"
   let actualResultLT8 = hw05.transpose LT8
   let expectedResuLT8 = [ []; []; [] ]
   if actualResultLT8 = expectedResuLT8 then
      printfn "Test Case 8 passed!"
      printfn "  transpose %A correctly returned: %A" LT8 actualResultLT8
   else
      printfn "Test Case 8 failed."
      printfn "  transpose %A returned: %A" LT8 actualResultLT8
      printfn "  The expected output is: %A" expectedResuLT8
   printfn ""

   // Test Case 9: Does numbersInRange work for an increasing range?
   // Input: numbersInRange 1 5
   // Expected Output: [1; 2; 3; 4; 5]
   printfn "Test Case 9: Does numbersInRange work for an increasing range?"
   let actualResult9 = hw05.numbersInRange 1 5
   let expectedResult9 = [1; 2; 3; 4; 5]
   if actualResult9 = expectedResult9 then
      printfn "Test Case 9 passed!"
      printfn "  numbersInRange 1 5 correctly returned: %A" actualResult9
   else
      printfn "Test Case 9 failed."
      printfn "  numbersInRange 1 5 returned: %A" actualResult9
      printfn "  The expected output is: %A" expectedResult9
   printfn ""

   // Test Case 10: Does numbersInRange work for a decreasing range?
   // Input: numbersInRange 7 3
   // Expected Output: [7; 6; 5; 4; 3]
   printfn "Test Case 10: Does numbersInRange work for a decreasing range?"
   let actualResult10 = hw05.numbersInRange 7 3
   let expectedResult10 = [7; 6; 5; 4; 3]
   if actualResult10 = expectedResult10 then
      printfn "Test Case 10 passed!"
      printfn "  numbersInRange 7 3 correctly returned: %A" actualResult10
   else
      printfn "Test Case 10 failed."
      printfn "  numbersInRange 7 3 returned: %A" actualResult10
      printfn "  The expected output is: %A" expectedResult10
   printfn ""

   // Test Case 11: Does numbersInRange work when both numbers are the same?
   // Input: numbersInRange 10 10
   // Expected Output: [10]
   printfn "Test Case 11: Does numbersInRange work when both numbers are the same?"
   let actualResult11 = hw05.numbersInRange 10 10
   let expectedResult11 = [10]
   if actualResult11 = expectedResult11 then
      printfn "Test Case 11 passed!"
      printfn "  numbersInRange 10 10 correctly returned: %A" actualResult11
   else
      printfn "Test Case 11 failed."
      printfn "  numbersInRange 10 10 returned: %A" actualResult11
      printfn "  The expected output is: %A" expectedResult11
   printfn ""
   
   printfn ""
   printfn "Done!"

   0
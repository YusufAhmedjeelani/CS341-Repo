//
// F# program with sum and list functions 
//
// Name: Yusuf Ahmedjeelani
// CS341 Spring 2025
// Original author: Prof. Joe Hummel
// Modified by: Ellen Kidane
//

namespace homework

module hw05 =
   //
   // NOTE: all types, functions in the module must be indented.
   //
   // sum4h1TR L
   //
   // Given a list L of integers, computes sum(4x+1) where
   // x represents each element in L.
   // 
   // Example: sum4h1TR [3; 1; 2] => 27
   // 
   // NOTE: write a tail-recursive version using a helper function;
   // do not change the API of the original sum4h1TR function.
   //
   let sum4x1TR L =
      let rec helper L total =
         match L with
         | [] -> total //Base case no elements
         | head::tail -> helper tail (total + 4 * head + 1) //Multiply and add the head and recurse the tail
      helper L 0

   //
   // sum4h1HO L
   //
   // Given a list L of integers, computes sum(4x+1) where
   // x represents each element in L.
   // 
   // Example: sum4h1HO [3; 1; 2] => 27
   // 
   // NOTE: write this using a higher-order approach, 
   // using one or more of only the following functions: 
   //    List.map, List.iter, List.filter, List.reduce.
   //
   
   let sum4x1HO L =
    match L with
    | [] -> 0  // Base case: empty list returns 0
         // Use List.map to calculate 4x+1
         // List.reduce to sum 
    | _  -> 
        let mapL = List.map (fun h -> 4 * h + 1) L
        List.reduce (+) mapL

        

   //
   // transpose LT
   //
   // Given a list of tuples, where each tuple consists of 3 integers,
   // transpose the list so that the "rows" and "columns" are swapped. 
   // The result will be a list of lists.
   //
   // Example:
   //   transpose [ (1, 2, 3); (11, 12, 13) ]
   //     => [ [1; 11]; [2; 12]; [3; 13] ]
   //
   // You must solve using recursion; tail recursion is not necessary.
   //
   let rec transpose LT =
      match LT with
      | [] -> [ []; []; [] ] //Base case empty list
      // Match each tuple and recursively transpose rest
         | (h1, h2, h3)::tail -> 
               let newL = transpose tail 
               [h1::newL.[0]; h2::newL.[1]; h3::newL.[2]] 

   //
   // numbersInRange num1 num2
   //
   // Create and return a list containing all integers
   // within a given range.
   // If num2 is less than num1, the list should be in
   // decreasing order.
   // 
   // Examples: numbersInRange 1 5    => [1; 2; 3; 4; 5]
   //           numbersInRange 2 -1   => [2; 1; 0; -1]
   //           numbersInRange 10 10  => [10]
   // 
   // You can solve using recursion, or higher-order, or both; 
   // tail recursion is not necessary.
   //
   let rec numbersInRange num1 num2 =
      if num1 = num2 then [num1] // Base case: num1 = num2
      // If num1 less than num2, increment num1 and recurse
      elif num1 < num2 then num1 :: numbersInRange (num1 + 1) num2
      // If num1 greater than num2, decrement num1 and recurse
      else num1 :: numbersInRange (num1 - 1) num2


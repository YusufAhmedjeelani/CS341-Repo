//
// F# program to process a string in various ways
//
// Name: Yusuf Ahmedjeelani
// CS341 Spring 2025
// Original author: Prof. Joe Hummel
// Modified by: Ellen Kidane
//
//TEST CASES

// CASE 1: Empty String
// Check that length of string results in 0, 0 chars are counted and that "" is a palandrome.

// CASE 2: One Char
// EG: "A" or "C", check that addition for both char in general and vowel. Also a palandrome.

// CASE 3: Two Letter words
// EG: "By" or "As", Make sure that the functions can handle multiple char strings, as well as correctly sort different cases.

// CASE 4: Four Letter Words
// EG: "Book" or "John", Test strings with multple chars as well as strings with numbers 

// Case 5: All Capital letters
// EG: "ORANGE" or "BUS", to make sure that the vowel counting functions correctly count uppercase vowels as well as count uppercase chars.

// Case 6: All Lower Case letters
// EG: "orange" or "bus", to make sure that the vowel counting functions correctly count lowercase vowels as well as count lowercase chars.

// Case 7: Punctuation Only
// EG: ";.)", Ensure that punction does not get counted as a alphabet char and is corrected counted in option 4.

// Case 8: Numbers Only
// EG: "1203", Ensure that numbers does not get counted as alphabet chars and are not represented in any output data.

// Case 9: Simple Odd length Palendrome
// EG: "MOM" OR "DaD", test odd length palandrome to make sure both sides of the middle char are the same.

// Case 10: Long Even Palendrome
// EG: "DEED" OR "MADAMIAMADAM", Test that strings that split evenly has matching sides.

// Case 11: Simple Rotate vowels only
// EG: "BAD" -> "BED", test that the vowel changing function correctly identifies and swaps letters

// Case 12: Complicated Rotate with Consanants
// "GORILLA" -> "GUROLLE, ensure that consanants are not swapped and that all vowels get swapped and changed.

//
// explode:
//
// Given a string s, explodes the string into a list of characters.
// Example: explode "apple" => ['a';'p';'p';'l';'e']
//
let explode (S:string) = 
  List.ofArray (S.ToCharArray())

//
// implode:
//
// The opposite of explode --- given a list of characters, returns
// the list as a string. Example: implode ['t';'h';'e'] => "the"
//
let implode (L:char list) = 
  new string(List.toArray L)

//
// str_len:
//
// Recursively computes the length of a string.
//
let rec str_len (L:char list) = 
   match L with
    | [] -> 0 // Base case return 0
    | _::tail -> 1 + str_len tail // Recursive + 1 to represent a char

let isVowel (c: char) =
    match c with
    | 'a' | 'e' | 'i' | 'o' | 'u'
    | 'A' | 'E' | 'I' | 'O' | 'U' -> true //Match all upper and lower case vowels
    | _ -> false


let rec count_vowels (L:char list) =
    match L with
    | [] -> 0 // Base case
    | head::tail -> (if isVowel head then 1 else 0) + count_vowels tail // Recurse and check the head of the list for a vowel, increment if found


let rec count_each_vowel (L: char list) (a, e, i, o, u) =
    match L with
    | [] -> (a, e, i, o, u) //Base case, # of each values found and returns #'s
    | head::tail ->
        match head with
        | 'a' | 'A' -> count_each_vowel tail (a + 1, e, i, o, u) //Increment # of A's
        | 'e' | 'E' -> count_each_vowel tail (a, e + 1, i, o, u) //Increment # of E's
        | 'i' | 'I' -> count_each_vowel tail (a, e, i + 1, o, u) //Increment # of I's
        | 'o' | 'O' -> count_each_vowel tail (a, e, i, o + 1, u) //Increment # of O's
        | 'u' | 'U' -> count_each_vowel tail (a, e, i, o, u + 1) //Increment # of U's
        | _ -> count_each_vowel tail (a, e, i, o, u) //If not a vowel go to next char


let rec count_alpha (L: char list) (counts: (char * int) list) =
    match L with
    | [] -> counts //Return final count
    | head :: tail ->
        let lowercaseHead = if head >= 'A' && head <= 'Z' then char (int head + 32) else head //Check if value is Upercase and convert to lower case
        if List.exists (fun c -> c = lowercaseHead) ['a' .. 'z'] then //Check if valid letter
            let new_counts =
                if List.exists (fun (ch, _) -> ch = lowercaseHead) counts then //Map all same char together and increment key if multiple
                    List.map (fun (c, cnt) -> if c = lowercaseHead then (c, cnt + 1) else (c, cnt)) counts 
                //Add new value to map
                else
                    (lowercaseHead, 1) :: counts 
            count_alpha tail new_counts //Call recursive process for rest of tail
        //Skip non alpha chars
        else
            count_alpha tail counts 


let rec count_punc (L: char list) (counts: (char * int) list) =
    match L with
    | [] -> counts  //Return final count
    | head :: tail ->
        let puncArray = ['.'; '?'; '!'; ','; ';'; ':'; '-'; '('; ')'; '['; ']'; '{'; '}'] //Set up punctation array
        //Check if char is a punctation char
        if List.exists (fun c -> c = head) puncArray then 
            let new_counts =
                //Check if it already appears, if so increment it's map vlalue
                if List.exists (fun (ch, _) -> ch = head) counts then
                    List.map (fun (c, cnt) -> if c = head then (c, cnt + 1) else (c, cnt)) counts
                //Add a new single value to map
                else
                    (head, 1) :: counts
            //Call recursive process for rest of string
            count_punc tail new_counts
        //Skip non punctuation chars
        else
            count_punc tail counts


let rec count_odd_counts counts odd_count =
    match counts with
    | [] -> odd_count <= 1  //Base case, if at most one odd char count
    | (_, count) :: tail -> 
        let new_odd_count = if count % 2 <> 0 then odd_count + 1 else odd_count
        if new_odd_count > 1 then false  //More than one odd count
        else count_odd_counts tail new_odd_count //Keep recursing if count is even

let check_palindrome counts =
    count_odd_counts counts 0 //Start with 0 value


let rotate_vowel (c: char) =
    match c with
    | 'a' -> 'e' //Match lowercase vowel to lowercase alternate vowel
    | 'e' -> 'i'
    | 'i' -> 'o'
    | 'o' -> 'u'
    | 'u' -> 'a'
    | 'A' -> 'E' //Match uppercase vowel to uppercase alternate vowel
    | 'E' -> 'I'
    | 'I' -> 'O'
    | 'O' -> 'U'
    | 'U' -> 'A'
    | _ -> c  //Recurse if not vowel

let rec rotate_vowels (L: char list) =
    match L with
    | [] -> []  //Base case empty
    | head :: tail -> rotate_vowel head :: rotate_vowels tail  //Pass vowel char to function and continue recursing



//
// Entry point of the program
//
[<EntryPoint>]
let main argv =
  printfn "Starting..."
  printfn ""

  // Read in the string from user input
  printf "Enter your input> "
  let input = System.Console.ReadLine()
  printfn ""

  // Convert string to list of characters
  let L = explode input
  printfn "Exploded: %A" L
  printfn ""

  // Print the options
  printfn "Select a command:"
  printfn "  1. Determine the length of the phrase"
  printfn "  2. Find the number of vowels in the phrase"
  printfn "  3. Calculate the number of each vowel in the phrase"
  printfn "  4. Calculate the number of each character in the phrase"
  printfn "  5. Check if the phrase can be rearranged into a palindrome"
  printfn "  6. Rotate the vowels in the phrase"
  printfn "  7. All of the above!"
  printf "Your choice> "
  let cmd = int(System.Console.ReadLine())
  printfn ""

  // Execute the selected command
  match cmd with
  | 1 -> printfn "Length of phrase: %A" (str_len L) 
  | 2 -> printfn "Number of vowels: %A" (count_vowels L)
  | 3 -> 
        //Int a, e, i, o,u represents number of times each vowel appears
         let (a, e, i, o, u) = count_each_vowel L (0, 0, 0, 0, 0) //Pass 0 by default
         printfn "Number of each vowel in the phrase: \n'a': %A \n'e': %A \n'i': %A \n'o': %A \n'u': %A\n" a e i o u
  | 4 -> 
         let alphabetCounts = count_alpha L []  //Count all the alphabet chars
         let punctuationCounts = count_punc L []  //Count all the punctuation chars 

         printfn "Number of each character in the phrase:"

         let rec print_alpha_counts letters counts =
             match letters with
             | [] -> () //Base case
             | head :: tail -> 
                //Get count for each letter
                 let rec get_count counts char_to_find =
                     match counts with
                     | [] -> 0 //Empty/Letter does not appear
                     | (ch, cnt) :: rest -> if ch = char_to_find then cnt else get_count rest char_to_find //Output char and # of times it appears
                 
                 let count = get_count counts head 
                 printfn "'%c': %d" head count //Output char and # of times it appears
                 print_alpha_counts tail counts //recurse through tail

         let rec print_punc_counts punctuations counts =
             match punctuations with
             | [] -> () // base case
             | head :: tail -> 
                 let rec get_count counts char_to_find =
                     match counts with
                     | [] -> 0 //No punctuation char appears
                     | (ch, cnt) :: rest -> if ch = char_to_find then cnt else get_count rest char_to_find 

                 let count = get_count counts head //Start with head
                 printfn "'%c': %d" head count //Output char and # of times it appears
                 print_punc_counts tail counts//recurse through tail

         print_alpha_counts ['a' .. 'z'] alphabetCounts
         print_punc_counts ['.'; '?'; '!'; ','; ';'; ':'; '-'; '('; ')'; '['; ']'; '{'; '}'] punctuationCounts
  | 5 -> 
        //Check if true
         if check_palindrome (count_alpha L []) then
            printfn "The phrase can be rearranged into a palindrome!"
         else
            printfn "The phrase cannot be rearranged into a palindrome."
  | 6 -> printfn "Rotated vowels: %A" (implode (rotate_vowels L)) //Print imploded string returned from rotate_vowels.
  | 7 -> 
        // Task and Task2
         printfn "Length of phrase: %A" (str_len L) 
         printfn "Number of vowels: %A" (count_vowels L)
        
        //Task 3
         let (a, e, i, o, u) = count_each_vowel L (0, 0, 0, 0, 0) //Pass 0 by default
         printfn "Number of each vowel in the phrase: \n'a': %A\n'e': %A\n'i': %A\n'o': %A\n'u': %A\n" a e i o u

        //Task 4
         let alphabetCounts = count_alpha L []  //Count all the alphabet chars
         let punctuationCounts = count_punc L []  //Count all the punctuation chars 

         printfn "Number of each character in the phrase: "

         let rec print_alpha_counts letters counts =
             match letters with
             | [] -> () //Base case
             | head :: tail -> 
                //Get count for each letter
                 let rec get_count counts char_to_find =
                     match counts with
                     | [] -> 0 //Empty/Letter does not appear
                     | (ch, cnt) :: rest -> if ch = char_to_find then cnt else get_count rest char_to_find //Output char and # of times it appears
                 
                 let count = get_count counts head 
                 printfn "'%c': %d" head count //Output char and # of times it appears
                 print_alpha_counts tail counts //recurse through tail

         let rec print_punc_counts punctuations counts =
             match punctuations with
             | [] -> () // base case
             | head :: tail -> 
                 let rec get_count counts char_to_find =
                     match counts with
                     | [] -> 0 //No punctuation char appears
                     | (ch, cnt) :: rest -> if ch = char_to_find then cnt else get_count rest char_to_find 

                 let count = get_count counts head //Start with head
                 printfn "'%c': %d" head count //Output char and # of times it appears
                 print_punc_counts tail counts//recurse through tail
        
         print_alpha_counts ['a' .. 'z'] alphabetCounts
         print_punc_counts ['.'; '?'; '!'; ','; ';'; ':'; '-'; '('; ')'; '['; ']'; '{'; '}'] punctuationCounts
        //Task 5
         if check_palindrome (count_alpha L []) then
            printfn "The phrase can be rearranged into a palindrome!"
         else
            printfn "The phrase cannot be rearranged into a palindrome."
        //Task 6
         printfn "Rotated vowels: %A" (implode (rotate_vowels L)) //Print imploded string returned from rotate_vowels.

  | _ -> printfn "Command not recognized."

  printfn "Done!"
  0  // return 0 => success

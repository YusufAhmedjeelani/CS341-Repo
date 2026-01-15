// Yusuf Ahmedjeelani
// CS 341 Spring 2025
// Professor Kidane
// HW 6 - Recursive Descent Parser
// Using F# utilzie a lexer and recursive descent parser to parse a VerySimpleC program

namespace compiler

module parser =
  //
  // NOTE: all functions in the module must be indented.
  //

  //
  // matchToken
  //
  let private matchToken expected_token tokens =
    //
    // if the next token matches the expected token,  
    // keep parsing by returning the rest of the tokens.
    // Otherwise throw an exception because there's a 
    // syntax error, effectively stopping compilation
    // at the first error.
    //
    let next_token = List.head tokens

    if expected_token = next_token then  
      List.tail tokens
    else
      failwith ("expecting " + expected_token + ", but found " + next_token)

// startPattern
// A helper function to check if a string starts with a given pattern 
  let private startPattern (pattern: string) (literal: string) =
   literal.StartsWith(pattern) //Checks if the string starts with the pattern

//exprValue
// A helper function to check if a token is a literal
  let private exprValue tokens =
    match tokens with
    | token::_ when startPattern "int_literal" token -> List.tail tokens //Check pattern
    | token::_ when startPattern "str_literal" token -> List.tail tokens //Check pattern
    | "true"::_ -> matchToken "true" tokens //Match true literal
    | "false"::_ -> matchToken "false" tokens //Match false literal
    | token::_ -> failwith ("expecting literal, but found " + token) //Fail if not a literal
    | [] -> failwith "unexpected end of input" //Check for empty input

  // outputValue
  // A helper function to check if a token is a valid output value
  // If a literal it goes to exprValue
  let private outputValue tokens =
    match tokens with
    | "endl"::_ -> matchToken "endl" tokens
    | _ -> exprValue tokens

  // output
  // Matches the cout statement in the form:
  // cout << <value> ;
  let private output tokens =
    let t2 = matchToken "cout" tokens //Handle cout
    let t3 = matchToken "<<" t2 // Handle <<
    let t4 = outputValue t3 //Handle output value and recurse to literal if needed
    matchToken ";" t4 //Handle semicolon

  // stmt
  // Matches a statement in the form:
  // <stmt>; as well as ;
  let private stmt tokens =
    match tokens with
    | ";"::_ -> matchToken ";" tokens //Handle empty statement
    | "cout"::_ -> output tokens //Handle cout statement
    | token::_ -> failwith ("expecting statement, but found " + token) //Fail if not a statement
    | [] -> failwith "unexpected end of input" //Check for empty input

  // stmts
  // Matches a list of statements in the form:
  // <stmts> -> <stmt> <morestmts> 
  // Handles the first statement and then calls morestmts
  let rec private stmts tokens =
    let tokens' = stmt tokens //Handle first statement
    morestmts tokens' //Handle more statements

  // morestmts
  // Hadnels the rest of the statements in the form:
  // <morestmts> -> <stmt> <morestmts> | }
  // Handles the rest of the statememts and the final }
  and private morestmts tokens =
    match tokens with
    | "}"::_ -> tokens //Handle end of statements
    | _ ->
        let tokens' = stmt tokens //Handles statement
        morestmts tokens' //Handle more statements


  //
  // verySimpleC
  //
  let private verySimpleC tokens = 
    // 
    // TODO: Start here by filling it in and
    //       creating your other functions!
    //
    //Uses documentation given form for BNF grammar
    let T2 = matchToken "void" tokens //Handle void
    let T3 = matchToken "main" T2 //Handle main
    let T4 = matchToken "(" T3 //Handle (
    let T5 = matchToken ")" T4 //Handle )
    let T6 = matchToken "{" T5 //Handle {
    let T7 = stmts T6 //Handle statements
    let T8 = matchToken "}" T7  //Handle }
    let T9 = matchToken "$" T8 //Handle end of input
    T9 //Return the final token


  //
  // parse tokens
  //
  // Given a list of tokens, parses the list and determines
  // if the list represents a valid VerySimpleC program.  Returns
  // the string "success" if valid, otherwise returns a 
  // string of the form "syntax_error:...".
  //
  let parse tokens = 
    try
      let result = verySimpleC tokens
      "Success!"
    with 
      | ex -> "syntax_error: " + ex.Message

//
// Parser for SimpleC programs.  This component checks
// the input program to see if it meets the syntax rules
// of SimpleC.  The parser returns a string denoting
// success or failure.
//
// Returns: the string "success" if the input program is
// legal, otherwise the string "syntax_error: ..." is
// returned denoting an invalid SimpleC program.
//
// Yusuf Ahmedjeelani
//
// Original author:
//   Prof. Ellen Kidane
//   U. of Illinois, Chicago
//   CS 341, Spring 2025
//

namespace compiler

module parser =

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

  //
  // startPattern
  //
  // A helper function to check if a string starts with a given pattern 
  let private startPattern (pattern: string) (literal: string) =
    literal.StartsWith(pattern) //Checks if the string starts with the pattern

  //
  // exprValue
  //
  // helper function to check if token is an identifier, int_literal, str_literal or bool_literal
  // and return the rest of the tokens
  let private exprValue tokens =
    match tokens with
    | token::_ when startPattern "identifier" token -> List.tail tokens // match identifier
    | token::_ when startPattern "int_literal" token -> List.tail tokens // match int literal
    | token::_ when startPattern "str_literal" token -> List.tail tokens // match string literal
    | "true"::_ -> matchToken "true" tokens // match "true" bool literal 
    | "false"::_ -> matchToken "false" tokens // match "false" bool literal
    | token::_ -> failwith ("expecting identifier or literal, but found " + token) //Is not valid identifier or literal
    | [] -> failwith "unexpected end of input"

  //
  // expr_op
  //
  // helper function to check if token is an expression operator
  // and return the rest of the tokens
  let private expr_op tokens =
    match tokens with
    | "+"::_ -> matchToken "+" tokens
    | "-"::_ -> matchToken "-" tokens
    | "*"::_ -> matchToken "*" tokens
    | "/"::_ -> matchToken "/" tokens
    | "^"::_ -> matchToken "^" tokens
    | "<"::_ -> matchToken "<" tokens
    | "<="::_ -> matchToken "<=" tokens
    | ">"::_ -> matchToken ">" tokens
    | ">="::_ -> matchToken ">=" tokens
    | "=="::_ -> matchToken "==" tokens
    | "!="::_ -> matchToken "!=" tokens
    | token::_ -> failwith ("expecting expression operator, but found " + token)  //Is not valid expression operator
    | [] -> failwith "unexpected end of input"

  //
  // expr
  //
  // helper function to parse expression that can be single value or 
  // binary expression with operator
  let rec private expr tokens =
    let T2 = exprValue tokens // parse first value
    match T2 with
    | token::_ when List.exists (fun op -> token = op) ["+";"-";"*";"/";"^";"<";"<=";">";">=";"==";"!="] ->
        let T3 = expr_op T2 // parse operator
        exprValue T3 // parse second value
    | _ -> T2 // if no operator found, return tokens

  //
  // outputValue
  //
  // parse the output value which can be an expression or "endl"
  let private outputValue tokens =
    match tokens with
    | "endl"::_ -> matchToken "endl" tokens // match "endl"
    | _ -> exprValue tokens // parse expression

  //
  // output
  //
  // parse  output statement which starts with "cout" and ends with ";"
  let private output tokens =
    let T2 = matchToken "cout" tokens // match "cout"
    let T3 = matchToken "<<" T2 // match "<<"
    let T4 = outputValue T3 // parse output value
    matchToken ";" T4 // match ";"
  //
  // input
  //
  // parse input statement which starts with "cin" and ends with ";"
  // and followed by an identifier
  let private input tokens =
    let T2 = matchToken "cin" tokens // match "cin"
    let T3 = matchToken ">>" T2 // match ">>"
    match T3 with // check if next token is identifier
    | token::_ when startPattern "identifier" token -> 
        let T4 = List.tail T3 // parse identifier
        matchToken ";" T4 // match ";"
    | token::_ -> failwith ("expecting identifier, but found " + token) //Not valid identifier
    | [] -> failwith "unexpected end of input"

  //
  // vardecl
  //
  // parse variable declaration which starts with "int" and ends with ";"
  let private vardecl tokens =
    let T2 = matchToken "int" tokens // match "int"
    match T2 with 
    | token::_ when startPattern "identifier" token -> 
        let T3 = List.tail T2 // parse identifier
        matchToken ";" T3 // match ";"
    | token::_ -> failwith ("expecting identifier, but found " + token) //Not valid identifier
    | [] -> failwith "unexpected end of input"

  //
  // assignment
  //
  // parse assignment statement which starts with identifier, followed by "=" and expression
  let private assignment tokens =
    match tokens with
    | token::_ when startPattern "identifier" token -> 
        let T2 = List.tail tokens // parse identifier
        let T3 = matchToken "=" T2 // match "="
        let T4 = expr T3 // parse expression
        matchToken ";" T4 // match ";"
    | token::_ -> failwith ("expecting identifier, but found " + token) //Not valid identifier
    | [] -> failwith "unexpected end of input"

  //
  // stmt
  //
  // parse single statement which can be an output, input, vardecl, ifstmt, or assignment 
  let rec private stmt tokens =
    match tokens with
    | ";"::_ -> matchToken ";" tokens // match ";"
    | "cout"::_ -> output tokens // match output statement
    | "cin"::_ -> input tokens // match input statement
    | "int"::_ -> vardecl tokens // match variable declaration
    | "if"::_ -> ifstmt tokens // match if statement
    | token::_ when startPattern "identifier" token -> assignment tokens // match assignment statement
    | token::_ -> failwith ("expecting statement, but found " + token) //Not valid statement
    | [] -> failwith "unexpected end of input"

   //
  // then_part
  //
  // parse single statement then part of if statement
  and private then_part tokens =
    stmt tokens // parse statement

  //
  // else_part
  //
  // parse single statement else part of if statement
  and private else_part tokens =
    match tokens with
    | "else"::_ -> 
        let T2 = matchToken "else" tokens // match "else"
        stmt T2 // parse statement
    | _ -> tokens // if no else part, return tokens

  //
  // ifstmt
  //
  // parse if statement, condition, then part and else part
  and private ifstmt tokens =
    let T2 = matchToken "if" tokens // match "if"
    let T3 = matchToken "(" T2 // match "("
    let T4 = expr T3 // parse condition expression
    let T5 = matchToken ")" T4 // match ")"
    let T6 = then_part T5 // parse then part
    else_part T6 // parse else part

  //
  // stmts 
  //
  // parse multiple statements inside a block
  and private stmts tokens =
    let T2 = stmt tokens // parse first statement
    morestmts T2 // parse multiple statements

  //
  // morestmts
  //
  // parse multiple statements until end of block
  and private morestmts tokens =
    match tokens with
    | "}"::_ -> tokens // match end of block
    | _ -> 
        let T2 = stmt tokens // parse statement
        morestmts T2 // parse multiple statements
  //
  // simpleC
  //
  // parse the main function of SimpleC program
  let private simpleC tokens =
    let T2 = matchToken "void" tokens // match "void"
    let T3 = matchToken "main" T2 // match "main"
    let T4 = matchToken "(" T3 // match "("
    let T5 = matchToken ")" T4 // match ")"
    let T6 = matchToken "{" T5 // match "{"
    let T7 = stmts T6 // parse statements inside block
    let T8 = matchToken "}" T7 // match end of block
    matchToken "$" T8 // match end of program

  //
  // parse tokens
  //
  // Given a list of tokens, parses the list and determines
  // if the list represents a valid SimpleC program.  Returns
  // the string "success" if valid, otherwise returns a
  // string of the form "syntax_error:...".
  //
  let parse tokens =
    try
      let _ = simpleC tokens
      "Success!"
    with
    | ex -> "syntax_error: " + ex.Message

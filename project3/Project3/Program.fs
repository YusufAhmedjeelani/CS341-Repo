// Yusuf Ahmedjeelani
//
// UIC CS341 Spring 2025
// 
// Professor Kidane
//
// Project 03 - Divvy Rides Data Analysis with F#
//
// Using given CSV files, analyze the data and provide the user with
// stats and visualizations of data about Divvy bike rides in Chicago.

// --------------------------------------------------------------
// 
// ParseLine and ParseInput
//
// Given a sequence of strings representing Divvy data, 
// parses the strings and returns a list of lists. Each
// sub-list denotes one bike ride.
// 
// Example:
//   [ [21864678; 6035; 3000; 23; 317; 338; 1; 1; 1974]; ... ]
//
// The values are:
//    trip_id
//    bike_id
//    trip_duration   (seconds)
//    starting_hour   (between 0 and 23)
//    from_station_id
//    to_station_id
//    is_subscriber   (1 if yes, 0 if no)
//    gender          (0 if not specified, 1 if identifies as male, 2 if identifies as female)
//    birth_year      (0 if not specified)
// 


let ParseLine (line:string) = 
  let tokens = line.Split(',')
  let ints = Array.map System.Int32.Parse tokens
  Array.toList ints

let rec ParseInput lines = 
  let rides = Seq.map ParseLine lines
  Seq.toList rides

//Calculate number of Male and Female riders and their averages
let calcGender (ridedata: int list list) =
    let total = List.length ridedata //Total number of rides
    let genders = List.map (fun ride -> List.item 7 ride) ridedata //Grab gender data from each ride

    let numM = List.filter (fun g -> g = 1) genders |> List.length //Count Male riders
    let numF = List.filter (fun g -> g = 2) genders |> List.length //Count Female riders

    let totalM = (float numM) / (float total) * 100.0 //Average Male riders
    let totalF = (float numF) / (float total) * 100.0 //Average Female riders

    numM, totalM, numF, totalF //Return the counts and averages

//Calculates the average age of riders
let calcAge (ridedata: int list list) = 
    let currentYear = 2025 
    let validYears = 
        ridedata 
        |> List.map (fun ride -> List.item 8 ride) //Get birth year
        |> List.filter (fun year -> year <> 0) //Filter out invalid years less than 0

    let ages = List.map (fun year -> currentYear - year) validYears //Calculate ages

    if List.isEmpty ages then
        0.0 //If no valid ages, return 0.0
    else
        (List.sumBy float ages) / float (List.length ages) //Calculate average age

// Calculate the duration of rides and categorize them into categories
let calcDuration (ridedata: int list list) =
    let validRides =
        ridedata
        |> List.filter (fun ride -> List.item 2 ride >= 0) // Filter out invalid rides less than 0

    let total = List.length validRides // Total number of valid rides

    let numMinutes ride = float (List.item 2 ride) / 60.0 // Convert seconds to minutes

    let categorize mins =
        match mins with 
        | m when m <= 30.0 -> "0-30" // Categorize rides into 0-30 minutes
        | m when m <= 60.0 -> "30-60" // Categorize rides into 30-60 minutes
        | m when m <= 120.0 -> "60-120" // Categorize rides into 60-120 minutes
        | _ -> ">120" // Categorize rides into >120 minutes

    // Count the number of rides in each category
    let (d1, d2, d3, d4) =
        validRides
        |> List.map numMinutes // Convert ride duration to minutes
        |> List.map categorize // Categorize rides
        |> List.fold (fun (c1, c2, c3, c4) bucket ->
            match bucket with
            | "0-30" -> (c1 + 1, c2, c3, c4) // Increment count for 0-30 minutes
            | "30-60" -> (c1, c2 + 1, c3, c4) // Increment count for 30-60 minutes
            | "60-120" -> (c1, c2, c3 + 1, c4) // Increment count for 60-120 minutes
            | ">120" -> (c1, c2, c3, c4 + 1) // Increment count for >120 minutes
            | _ -> (c1, c2, c3, c4) // Default case, no increment
        ) (0, 0, 0, 0)

    let pct x = if total = 0 then 0.0 else (float x) / float total * 100.0 // Calculate percentage

    d1, pct d1, d2, pct d2, d3, pct d3, d4, pct d4 // Return counts and percentages

// Calculate histogram of start times
let calcHistogram (ridedata: int list list) =
   let startHour = List.map (fun ride -> List.item 3 ride) ridedata // Get start hour from each ride

   let counts =
       [0 .. 23] // Create a list of hours from 0 to 23
       |> List.map (fun hour -> 
           let count = List.filter (fun h -> h = hour) startHour |> List.length // Count rides for each hour
           (hour, count) 
       )
   let line (hour, count) =
       let starStr = String.replicate (count / 100) "*" // Create a string of stars based on count
       sprintf "  %2d: %s%d" hour starStr count // Format the line with hour and stars

   counts |> List.map line |> List.iter (printfn "%s") // Print each line of the histogram






// --------------------------------------------------------------
// main function
// 

[<EntryPoint>]
let main argv =

  printfn "Project 3: Divvy Rides Data Analysis with F#"
  printfn "CS 341, Spring 2025"
  printfn ""
  printfn "This application allows you to analyze and visualize"
  printfn "information about Divvy bike rides in Chicago, such as"
  printfn "the number of male/female riders, the average age, etc."
  printfn ""

  printf "Enter the name of the file with the Divvy ride data: "
  let filename = System.Console.ReadLine()
  let contents = System.IO.File.ReadLines(filename)
  let ridedata = ParseInput contents

  let (numM, totalM, numF, totalF) = calcGender ridedata // Get Gender data from calcGender
  let avgAge = calcAge ridedata // Get average age from calcAge
  let d1, p1, d2, p2, d3, p3, d4, p4 = calcDuration ridedata // Get ride duration data from calcDuration

  printfn ""
  printfn "Number of Trips: %A" (List.length ridedata) // Total number of rides
  printfn ""
  
  printfn "Number of Riders Identifying as Male: %A (%A%%)" numM totalM //Number and Percent of Male riders
  printfn "Number of Riders Identifying as Female: %A (%A%%)" numF totalF //Number and Percent of Female riders
  printfn ""
  
  printfn "Average Age: %A" avgAge //Average age of riders
  printfn ""
  
  printfn "Ride Durations: "
  printfn "   0-30 mins: %A (%A%%)" d1 p1 //Number and Percent of rides 0-30 mins
  printfn "   30-60 mins: %A (%A%%)" d2 p2 //Number and Percent of rides 30-60 mins
  printfn "   60-120 mins: %A (%A%%)" d3 p3 //Number and Percent of rides 60-120 mins
  printfn "   > 2 hours: %A (%A%%)" d4 p4   //Number and Percent of rides > 2 hours
  printfn ""
  
  printfn "Histogram of Start Times:"
  calcHistogram ridedata // Print histogram of start times


  printfn ""
  printfn "Exiting program."
  0
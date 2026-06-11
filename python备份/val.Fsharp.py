open System
open System.IO
open Newtonsoft.Json
type Val() =
    let mutable v_ = ""
    do
        if File.Exists("val.json") then
            use reader = new StreamReader("val.json")
            v_ <- reader.ReadToEnd()
    member this.Vale(su: string) =
        v_ <- su
        use writer = new StreamWriter("val.json")
        writer.Write(v_)
        printfn $"val_[{v_}]"
    member this.Rool() =
        v_ <- "1"
        printfn "release"
        use writer = new StreamWriter("val.json")
        writer.Write(v_)
        printfn $"val_[{v_}]"
let v = Val()

let main() =
    let rec loop() =
        Console.WriteLine()
        let ln = Console.ReadLine()
        match ln with
        | null -> ()
        | "rool" -> v.Rool()
        | _ when System.Text.RegularExpressions.Regex.IsMatch(ln, "^vale (\d+)") ->
            let m = System.Text.RegularExpressions.Regex.Match(ln, "^vale (\d+)")
            if m.Success then
                v.Vale(m.Groups.[1].Value)
        | _ -> Console.ForegroundColor <- ConsoleColor.Yellow
               Console.Write("_")
    try
        loop()
    with
    | _ -> Console.ForegroundColor <- ConsoleColor.Yellow
           Console.Write("_")

main()

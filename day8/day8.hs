module Main where

largeOffset :: Int
largeOffset = 100000000000000

getCharAt :: String -> Int -> Char
getCharAt seed x
    | x <= length seed = seed !! (x - 1)
    | otherwise =
        let x' = x - length seed
            n = ceiling ((sqrt (8 * fromIntegral x' + 1) - 1) / 2)
         in getCharAt seed (n * (n + 1) `div` 2 - x' + n)

main :: IO ()
main = do
    ls <- lines <$> readFile "input"
    let seed = (words (ls !! 0)) !! 1
    let start :: Int = read $ words (ls !! 1) !! 2
    let length :: Int = read $ words (ls !! 2) !! 2
    print $ "Part 1: " ++ map (getCharAt seed) [start .. start + length]
    print $ "Part 2: " ++ map (getCharAt seed) [start + largeOffset .. start + length + largeOffset]

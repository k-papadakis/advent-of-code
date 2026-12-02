use std::{env, error::Error, fs, iter};

const PATTERN: &str = "roygbv";

fn main() -> Result<(), Box<dyn Error>> {
    let file_path = env::args().nth(1).ok_or("file path not provided")?;
    let contents = fs::read_to_string(file_path)?;
    let program: Vec<_> = contents
        .trim()
        .chars()
        .map(|c| i32::try_from(PATTERN.find(c).unwrap()).unwrap())
        .collect();

    let pattern_length = i32::try_from(PATTERN.len()).unwrap();

    let part_1: i32 = iter::zip(
        iter::chain(iter::once(0), program.iter().copied()),
        program.iter().copied(),
    )
    .map(|(a, b)| (b - a).rem_euclid(pattern_length))
    .map(|x| if x == 0 { 6 } else { x })
    .sum();

    println!("Part 1: {part_1}");

    Ok(())
}

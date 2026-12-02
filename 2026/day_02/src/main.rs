use std::{env, fs, iter};

const PATTERN: &str = "roygbv";
const N: usize = PATTERN.len();

fn main() {
    let file_path = env::args().nth(1).unwrap();
    let contents = fs::read_to_string(file_path).unwrap();
    let program: Vec<_> = contents
        .trim()
        .chars()
        .map(|c| PATTERN.find(c).unwrap())
        .collect();

    let part_1: i32 = iter::zip(
        iter::chain(iter::once(0), program.iter().copied()),
        program.iter().copied(),
    )
    .map(|(a, b)| (b as i32 - a as i32).rem_euclid(N as i32))
    .map(|x| if x == 0 { 6 } else { x })
    .sum();

    println!("Part 1: {part_1}");

    let mut counts = vec![0; N];
    for x in program {
        counts[x] += 1;
    }

    println!("{counts:?}");

    // [118, 287, 0, 269, 123, 200] -> 118*6 + 5 + 199*6 + 5 + 122*6 + 5 + 268*6 + 4 + 286*6
}

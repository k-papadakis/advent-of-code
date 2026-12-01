use std::{
    cmp::{Ord, Reverse},
    collections::{BinaryHeap, HashMap},
    env,
    error::Error,
    fs,
    hash::Hash,
};

type Id = usize;

fn parse(contents: impl AsRef<str>) -> Result<Vec<Id>, String> {
    contents
        .as_ref()
        .lines()
        .map(|line| {
            line.parse()
                .map_err(|e| format!("could not parse {line}: {e}"))
        })
        .collect()
}

fn get_freqs<T: Eq + Hash + Clone>(xs: &[T]) -> HashMap<T, usize> {
    xs.iter().fold(HashMap::new(), |mut acc, key| {
        *acc.entry(key.clone()).or_insert(0) += 1;
        acc
    })
}

fn find_n_smallest<T: Ord>(xs: impl IntoIterator<Item = T>, n: usize) -> BinaryHeap<T> {
    // max heap holding the n smallest elements
    let mut pq = BinaryHeap::with_capacity(n);
    for x in xs.into_iter() {
        if pq.len() < n {
            pq.push(x);
        } else {
            if let Some(mut greatest_of_n) = pq.peek_mut()
                && x < *greatest_of_n
            {
                *greatest_of_n = x
            }
        }
    }
    pq
}

fn find_most_common<I, T, C>(freqs: I, n: usize) -> Vec<T>
where
    T: Ord,
    C: Ord,
    I: IntoIterator<Item = (T, C)>,
{
    find_n_smallest(freqs.into_iter().map(|(key, freq)| (Reverse(freq), key)), n)
        .into_iter()
        .map(|(_, id)| id)
        .collect()
}

fn find_least_common<I, T, C>(freqs: I, n: usize) -> Vec<T>
where
    T: Ord,
    C: Ord,
    I: IntoIterator<Item = (T, C)>,
{
    find_n_smallest(freqs.into_iter().map(|(key, freq)| (freq, key)), n)
        .into_iter()
        .map(|(_, id)| id)
        .collect()
}

fn main() -> Result<(), Box<dyn Error>> {
    let file_path = env::args().nth(1).ok_or("file path not provided")?;
    let contents = fs::read_to_string(file_path)?;
    let ids = parse(contents)?;
    let freqs = get_freqs(&ids);

    let most_common = find_most_common(&freqs, 3);
    let part_1: Id = most_common.into_iter().product();
    println!("Part 1: {part_1}");

    let least_common = find_least_common(&freqs, 3);
    let part_2: Id = least_common.into_iter().product();
    println!("Part 2: {part_2}");

    Ok(())
}

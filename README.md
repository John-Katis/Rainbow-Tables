# Rainbow Table attack demo

This code demonstates the creation and use of a rainbow table to find preimages for given hash values. 

## Acknowledgment

This code was originally writen as a solution to an Assignment for the Cybersecurity course of the master in CS @ HSG by [Marc Solèr](https://www.linkedin.com/in/marc-e-soler/?originalSubdomain=ch). We thank him for this contribution!

## Rainbow table attack 

Rainbow tables work in the following way:

__0) Parameters:__

`rows`: each row in the table is a chain of hash values and plain-text values
`chain length`: the length of the chain per row
`reduction function R`: a function that takes a hash value and converts it to plaintext in a given group

__1) Pre-compute the table:__

Start with a set of possible passwords. Assume for example that the password contain a maximum of 10 characters. We can select, for the given amount of rows that we want to create, arbitrary group values with 10 characters to begin with.

For each `row`, based on the `chain length`, apply the hash function to the plaintext and the reduction function to the hash output.

Store each such chain in the table. The only requirement is that every chain must end on some plaintext value.

__2) Lookup:__

Given a hash value, first apply `R` to it to derive a group element.

Then, we search all the final words of the chains in the rainbow tables. If we find a word that matches our reduction output, it is highly likely that we will find a preimage in that chain.

Go to the start of that specific chain and apply the hash and reduction functions as before. The goal is to find a matching hash value with the original value you had. If that is the case, you also found the plaintext, as it is the previous link in the chain.

__EXCEPTIONS__

If a collision happens during step __1)__, then this process might not return results. Also, if the plaintext words that our given hash values reduce to are not in the table, this process also gives no results.

## This repo

Contains 2 files:

- `rainbow.py`: implements the rainbow table construction and lookup
- `UseRainbow.ipynb`: jupyuter notebook that calls the methods from rainbow.py

## How to run

Requires jupyter-notebook. Go to `UseRainbow.ipynb` and run the cells.
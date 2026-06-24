# Codeforces Rating 1100 题目集

共 438 题



---

## 6B (rating 1100)
**Title:** President's Office
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

President of Berland has a very vast office-room, where, apart from him, work his subordinates. Each subordinate, as well as President himself, has his own desk of a unique colour. Each desk is rectangular, and its sides are parallel to the office walls. One day President decided to establish an assembly, of which all his deputies will be members. Unfortunately, he does not remember the exact amount of his deputies, but he remembers that the desk of each his deputy is adjacent to his own desk, that is to say, the two desks (President's and each deputy's) have a common side of a positive length.
The office-room plan can be viewed as a matrix with n rows and m columns. Each cell of this matrix is either empty, or contains a part of a desk. An uppercase Latin letter stands for each desk colour. The «period» character («.») stands for an empty cell.

Input
The first line contains two separated by a space integer numbers n, m (1 ≤ n, m ≤ 100) — the length and the width of the office-room, and c character — the President's desk colour. The following n lines contain m characters each — the office-room description. It is guaranteed that the colour of each desk is unique, and each desk represents a continuous subrectangle of the given matrix. All colours are marked by uppercase Latin letters.

Output
Print the only number — the amount of President's deputies.


---

## 7A (rating 1100)
**Title:** Kalevitch and Chess
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

A famous Berland's painter Kalevitch likes to shock the public. One of his last obsessions is chess. For more than a thousand years people have been playing this old game on uninteresting, monotonous boards. Kalevitch decided to put an end to this tradition and to introduce a new attitude to chessboards.
As before, the chessboard is a square-checkered board with the squares arranged in a 8 × 8 grid, each square is painted black or white. Kalevitch suggests that chessboards should be painted in the following manner: there should be chosen a horizontal or a vertical line of 8 squares (i.e. a row or a column), and painted black. Initially the whole chessboard is white, and it can be painted in the above described way one or more times. It is allowed to paint a square many times, but after the first time it does not change its colour any more and remains black. Kalevitch paints chessboards neatly, and it is impossible to judge by an individual square if it was painted with a vertical or a horizontal stroke.
Kalevitch hopes that such chessboards will gain popularity, and he will be commissioned to paint chessboards, which will help him ensure a comfortable old age. The clients will inform him what chessboard they want to have, and the painter will paint a white chessboard meeting the client's requirements.
It goes without saying that in such business one should economize on everything — for each commission he wants to know the minimum amount of strokes that he has to paint to fulfill the client's needs. You are asked to help Kalevitch with this task.

Input
The input file contains 8 lines, each of the lines contains 8 characters. The given matrix describes the client's requirements, W character stands for a white square, and B character — for a square painted black.
It is guaranteed that client's requirments can be fulfilled with a sequence of allowed strokes (vertical/column or horizontal/row).

Output
Output the only number — the minimum amount of rows and columns that Kalevitch has to paint on the white chessboard to meet the client's requirements.


---

## 12B (rating 1100)
**Title:** Correct Solution?
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One cold winter evening Alice and her older brother Bob was sitting at home near the fireplace and giving each other interesting problems to solve. When it was Alice's turn, she told the number n to Bob and said:
—Shuffle the digits in this number in order to obtain the smallest possible number without leading zeroes.
—No problem! — said Bob and immediately gave her an answer.
Alice said a random number, so she doesn't know whether Bob's answer is correct. Help her to find this out, because impatient brother is waiting for the verdict.

Input
The first line contains one integer n (0 ≤ n ≤ 10^(9)) without leading zeroes. The second lines contains one integer m (0 ≤ m ≤ 10^(9)) — Bob's answer, possibly with leading zeroes.

Output
Print OK if Bob's answer is correct and WRONG_ANSWER otherwise.


---

## 12C (rating 1100)
**Title:** Fruits
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The spring is coming and it means that a lot of fruits appear on the counters. One sunny day little boy Valera decided to go shopping. He made a list of m fruits he wanted to buy. If Valera want to buy more than one fruit of some kind, he includes it into the list several times.
When he came to the fruit stall of Ashot, he saw that the seller hadn't distributed price tags to the goods, but put all price tags on the counter. Later Ashot will attach every price tag to some kind of fruits, and Valera will be able to count the total price of all fruits from his list. But Valera wants to know now what can be the smallest total price (in case of the most «lucky» for him distribution of price tags) and the largest total price (in case of the most «unlucky» for him distribution of price tags).

Input
The first line of the input contains two integer number n and m (1 ≤ n, m ≤ 100) — the number of price tags (which is equal to the number of different kinds of fruits that Ashot sells) and the number of items in Valera's list. The second line contains n space-separated positive integer numbers. Each of them doesn't exceed 100 and stands for the price of one fruit of some kind. The following m lines contain names of the fruits from the list. Each name is a non-empty string of small Latin letters which length doesn't exceed 32. It is guaranteed that the number of distinct fruits from the list is less of equal to n. Also it is known that the seller has in stock all fruits that Valera wants to buy.

Output
Print two numbers a and b (a ≤ b) — the minimum and the maximum possible sum which Valera may need to buy all fruits from his list.


---

## 25B (rating 1100)
**Title:** Phone numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Phone number in Berland is a sequence of n digits. Often, to make it easier to memorize the number, it is divided into groups of two or three digits. For example, the phone number 1198733 is easier to remember as 11-987-33. Your task is to find for a given phone number any of its divisions into groups of two or three digits.

Input
The first line contains integer n (2 ≤ n ≤ 100) — amount of digits in the phone number. The second line contains n digits — the phone number to divide into groups.

Output
Output any of divisions of the given phone number into groups of two or three digits. Separate groups by single character -. If the answer is not unique, output any.


---

## 39D (rating 1100)
**Title:** Cubical Planet
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

You can find anything whatsoever in our Galaxy! A cubical planet goes round an icosahedral star. Let us introduce a system of axes so that the edges of the cubical planet are parallel to the coordinate axes and two opposite vertices lay in the points (0, 0, 0) and (1, 1, 1). Two flies live on the planet. At the moment they are sitting on two different vertices of the cubical planet. Your task is to determine whether they see each other or not. The flies see each other when the vertices they occupy lie on the same face of the cube.

Input
The first line contains three space-separated integers (0 or 1) — the coordinates of the first fly, the second line analogously contains the coordinates of the second fly.

Output
Output "YES" (without quotes) if the flies see each other. Otherwise, output "NO".


---

## 43B (rating 1100)
**Title:** Letter
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya decided to write an anonymous letter cutting the letters out of a newspaper heading. He knows heading s_1 and text s_2 that he wants to send. Vasya can use every single heading letter no more than once. Vasya doesn't have to cut the spaces out of the heading — he just leaves some blank space to mark them. Help him; find out if he will manage to compose the needed text.

Input
The first line contains a newspaper heading s_1. The second line contains the letter text s_2. s_1 и s_2 are non-empty lines consisting of spaces, uppercase and lowercase Latin letters, whose lengths do not exceed 200 symbols. The uppercase and lowercase letters should be differentiated. Vasya does not cut spaces out of the heading.

Output
If Vasya can write the given anonymous letter, print YES, otherwise print NO


---

## 46B (rating 1100)
**Title:** T-shirts from Sponsor
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day a well-known sponsor of a well-known contest decided to give every participant of the contest a T-shirt as a present. A natural problem occurred: on the one hand, it is not clear how many T-shirts of what sizes should be ordered, and on the other hand, one doesn't want to order too many T-shirts (and we do not exactly paper the walls with the oversupply). After considerable brain racking and some pre-estimating, the sponsor representatives ordered a certain number of T-shirts of sizes S, M, L, XL and XXL. The T-shirts turned out to bring good luck, that's why on the contest day there built up a line of K participants willing to get one. Every contestant is characterized by his/her desired T-shirt size (so it happens that for all the participants it is also one of the sizes S, M, L, XL and XXL). The participants come up to get a T-shirt one by one and try to choose the most suitable one, choosing it like this. If there is still a T-shirt of the optimal size left, that he/she takes it without further ado. Otherwise the contestant would prefer to choose a T-shirt with the size as close to the optimal one as possible (the distance between neighboring sizes is considered equal to one). If the variant of choice is not unique, the contestant will take a T-shirt of a bigger size (in case he/she grows more). For example, for a person whose optimal size is L the preference list looks like this: L, XL, M, XXL, S. Using the data on how many T-shirts of every size had been ordered by the organizers, on the size of contestants in the line determine who got a T-shirt of what size.

Input
The first line contains five non-negative integers N_S, N_M, N_L, N_XL, N_XXL not exceeding 1000 which represent the number of T-shirts of the corresponding sizes. The second line contains an integer K (1 ≤ K ≤ 1000) which represents the number of participants. The next K lines contain the optimal T-shirt sizes for the contestants. The sizes are given in the order in which the participants stand in the line. It is guaranteed that N_S + N_M + N_L + N_XL + N_XXL ≥ K.

Output
For each contestant, print a line containing the size of the T-shirt he/she got.


---

## 53A (rating 1100)
**Title:** Autocomplete
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Autocomplete is a program function that enables inputting the text (in editors, command line shells, browsers etc.) completing the text by its inputted part. Vasya is busy working on a new browser called 'BERowser'. He happens to be working on the autocomplete function in the address line at this very moment. A list consisting of n last visited by the user pages and the inputted part s are known. Your task is to complete s to make it an address of one of the pages from the list. You have to find the lexicographically smallest address having a prefix s.

Input
The first line contains the s line which is the inputted part. The second line contains an integer n (1 ≤ n ≤ 100) which is the number of visited pages. Then follow n lines which are the visited pages, one on each line. All the lines have lengths of from 1 to 100 symbols inclusively and consist of lowercase Latin letters only.

Output
If s is not the beginning of any of n addresses of the visited pages, print s. Otherwise, print the lexicographically minimal address of one of the visited pages starting from s.
The lexicographical order is the order of words in a dictionary. The lexicographical comparison of lines is realized by the '<' operator in the modern programming languages.


---

## 66B (rating 1100)
**Title:** Petya and Countryside
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya often travels to his grandmother in the countryside. The grandmother has a large garden, which can be represented as a rectangle 1 × n in size, when viewed from above. This rectangle is divided into n equal square sections. The garden is very unusual as each of the square sections possesses its own fixed height and due to the newest irrigation system we can create artificial rain above each section.
Creating artificial rain is an expensive operation. That's why we limit ourselves to creating the artificial rain only above one section. At that, the water from each watered section will flow into its neighbouring sections if their height does not exceed the height of the section. That is, for example, the garden can be represented by a 1 × 5 rectangle, where the section heights are equal to 4, 2, 3, 3, 2. Then if we create an artificial rain over any of the sections with the height of 3, the water will flow over all the sections, except the ones with the height of 4. See the illustration of this example at the picture:
[img] As Petya is keen on programming, he decided to find such a section that if we create artificial rain above it, the number of watered sections will be maximal. Help him.

Input
The first line contains a positive integer n (1 ≤ n ≤ 1000). The second line contains n positive integers which are the height of the sections. All the numbers are no less than 1 and not more than 1000.

Output
Print a single number, the maximal number of watered sections if we create artificial rain above exactly one section.


---

## 68A (rating 1100)
**Title:** Irrational problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya was given this problem for homework:
You are given function [img] (here [img] represents the operation of taking the remainder). His task is to count the number of integers x in range [a;b] with property f(x) = x.
It is a pity that Petya forgot the order in which the remainders should be taken and wrote down only 4 numbers. Each of 24 possible orders of taking the remainder has equal probability of being chosen. For example, if Petya has numbers 1, 2, 3, 4 then he can take remainders in that order or first take remainder modulo 4, then modulo 2, 3, 1. There also are 22 other permutations of these numbers that represent orders in which remainder can be taken. In this problem 4 numbers wrote down by Petya will be pairwise distinct.
Now it is impossible for Petya to complete the task given by teacher but just for fun he decided to find the number of integers [img] with property that probability that f(x) = x is not less than 31.4159265352718281828459045%. In other words, Petya will pick up the number x if there exist at least 7 permutations of numbers p_1, p_2, p_3, p_4, for which f(x) = x.

Input
First line of the input will contain 6 integers, separated by spaces: p_1, p_2, p_3, p_4, a, b (1 ≤ p_1, p_2, p_3, p_4 ≤ 1000, 0 ≤ a ≤ b ≤ 31415).
It is guaranteed that numbers p_1, p_2, p_3, p_4 will be pairwise distinct.

Output
Output the number of integers in the given range that have the given property.


---

## 82A (rating 1100)
**Title:** Double Cola
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Sheldon, Leonard, Penny, Rajesh and Howard are in the queue for a "Double Cola" drink vending machine; there are no other people in the queue. The first one in the queue (Sheldon) buys a can, drinks it and doubles! The resulting two Sheldons go to the end of the queue. Then the next in the queue (Leonard) buys a can, drinks it and gets to the end of the queue as two Leonards, and so on. This process continues ad infinitum.
For example, Penny drinks the third can of cola and the queue will look like this: Rajesh, Howard, Sheldon, Sheldon, Leonard, Leonard, Penny, Penny.
Write a program that will print the name of a man who will drink the n-th can.
Note that in the very beginning the queue looks like that: Sheldon, Leonard, Penny, Rajesh, Howard. The first person is Sheldon.

Input
The input data consist of a single integer n (1 ≤ n ≤ 10^(9)).
It is guaranteed that the pretests check the spelling of all the five names, that is, that they contain all the five possible answers.

Output
Print the single line — the name of the person who drinks the n-th can of cola. The cans are numbered starting from 1. Please note that you should spell the names like this: "Sheldon", "Leonard", "Penny", "Rajesh", "Howard" (without the quotes). In that order precisely the friends are in the queue initially.


---

## 90B (rating 1100)
**Title:** African Crossword
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

An African crossword is a rectangular table n × m in size. Each cell of the table contains exactly one letter. This table (it is also referred to as grid) contains some encrypted word that needs to be decoded.
To solve the crossword you should cross out all repeated letters in rows and columns. In other words, a letter should only be crossed out if and only if the corresponding column or row contains at least one more letter that is exactly the same. Besides, all such letters are crossed out simultaneously.
When all repeated letters have been crossed out, we should write the remaining letters in a string. The letters that occupy a higher position follow before the letters that occupy a lower position. If the letters are located in one row, then the letter to the left goes first. The resulting word is the answer to the problem.
You are suggested to solve an African crossword and print the word encrypted there.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 100). Next n lines contain m lowercase Latin letters each. That is the crossword grid.

Output
Print the encrypted word on a single line. It is guaranteed that the answer consists of at least one letter.


---

## 100A (rating 1100)
**Title:** Carpeting the Room
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

Soroush's room is a square with side length n. Before this contest he bought k fine Persian carpets to carpet his room for celebrating the 100th contest on his favorite site. Each Persian carpet is a square of side length n_1.
Soroush wants to cover all the area of his room. Carpets can be put over each other but it is not allowed to rotate the carpets. Can Soroush carpet his room completely?

Input
The input consists of three integer numbers n, k and n_1 (10 ≤ n ≤ 12, 1 ≤ k ≤ 10, [img]).

Output
Write a single YES or NO. Write YES if and only if Sorush can carpet his room completely.


---

## 103A (rating 1100)
**Title:** Testing Pants for Sadness
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The average miner Vaganych took refresher courses. As soon as a miner completes the courses, he should take exams. The hardest one is a computer test called "Testing Pants for Sadness".
The test consists of n questions; the questions are to be answered strictly in the order in which they are given, from question 1 to question n. Question i contains a_i answer variants, exactly one of them is correct.
A click is regarded as selecting any answer in any question. The goal is to select the correct answer for each of the n questions. If Vaganych selects a wrong answer for some question, then all selected answers become unselected and the test starts from the very beginning, from question 1 again. But Vaganych remembers everything. The order of answers for each question and the order of questions remain unchanged, as well as the question and answers themselves.
Vaganych is very smart and his memory is superb, yet he is unbelievably unlucky and knows nothing whatsoever about the test's theme. How many clicks will he have to perform in the worst case?

Input
The first line contains a positive integer n (1 ≤ n ≤ 100). It is the number of questions in the test. The second line contains space-separated n positive integers a_i (1 ≤ a_i ≤ 10^(9)), the number of answer variants to question i.

Output
Print a single number — the minimal number of clicks needed to pass the test it the worst-case scenario.
Please do not use the %lld specificator to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specificator.

Note
Note to the second sample. In the worst-case scenario you will need five clicks:
the first click selects the first variant to the first question, this answer turns out to be wrong.
the second click selects the second variant to the first question, it proves correct and we move on to the second question;
the third click selects the first variant to the second question, it is wrong and we go back to question 1;
the fourth click selects the second variant to the first question, it proves as correct as it was and we move on to the second question;
the fifth click selects the second variant to the second question, it proves correct, the test is finished.


---

## 110B (rating 1100)
**Title:** Lucky String
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Petya loves lucky numbers. We all know that lucky numbers are the positive integers whose decimal representations contain only the lucky digits 4 and 7. For example, numbers 47, 744, 4 are lucky and 5, 17, 467 are not.
Petya recently learned to determine whether a string of lowercase Latin letters is lucky. For each individual letter all its positions in the string are written out in the increasing order. This results in 26 lists of numbers; some of them can be empty. A string is considered lucky if and only if in each list the absolute difference of any two adjacent numbers is a lucky number.
For example, let's consider string "zbcdzefdzc". The lists of positions of equal letters are:
b: 2
c: 3, 10
d: 4, 8
e: 6
f: 7
z: 1, 5, 9
Lists of positions of letters a, g, h, ..., y are empty.

This string is lucky as all differences are lucky numbers. For letters z: 5 - 1 = 4, 9 - 5 = 4, for letters c: 10 - 3 = 7, for letters d: 8 - 4 = 4.
Note that if some letter occurs only once in a string, it doesn't influence the string's luckiness after building the lists of positions of equal letters. The string where all the letters are distinct is considered lucky.
Find the lexicographically minimal lucky string whose length equals n.

Input
The single line contains a positive integer n (1 ≤ n ≤ 10^(5)) — the length of the sought string.

Output
Print on the single line the lexicographically minimal lucky string whose length equals n.

Note
The lexical comparison of strings is performed by the < operator in modern programming languages. String a is lexicographically less than string b if exists such i (1 ≤ i ≤ n), that a_i < b_i, and for any j (1 ≤ j < i) a_j = b_j.


---

## 116B (rating 1100)
**Title:** Little Pigs and Wolves
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Once upon a time there were several little pigs and several wolves on a two-dimensional grid of size n × m. Each cell in this grid was either empty, containing one little pig, or containing one wolf.
A little pig and a wolf are adjacent if the cells that they are located at share a side. The little pigs are afraid of wolves, so there will be at most one wolf adjacent to each little pig. But each wolf may be adjacent to any number of little pigs.
They have been living peacefully for several years. But today the wolves got hungry. One by one, each wolf will choose one of the little pigs adjacent to it (if any), and eats the poor little pig. This process is not repeated. That is, each wolf will get to eat at most one little pig. Once a little pig gets eaten, it disappears and cannot be eaten by any other wolf.
What is the maximum number of little pigs that may be eaten by the wolves?

Input
The first line contains integers n and m (1 ≤ n, m ≤ 10) which denotes the number of rows and columns in our two-dimensional grid, respectively. Then follow n lines containing m characters each — that is the grid description. "." means that this cell is empty. "P" means that this cell contains a little pig. "W" means that this cell contains a wolf.
It is guaranteed that there will be at most one wolf adjacent to any little pig.

Output
Print a single number — the maximal number of little pigs that may be eaten by the wolves.

Note
In the first example, one possible scenario in which two little pigs get eaten by the wolves is as follows.
[img]


---

## 120B (rating 1100)
**Title:** Quiz League
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

A team quiz game called "What? Where? When?" is very popular in Berland. The game is centered on two teams competing. They are the team of six Experts versus the team of the Audience. A person from the audience asks a question and the experts are allowed a minute on brainstorming and finding the right answer to the question. All it takes to answer a typical question is general knowledge and common logic. The question sent be the audience are in envelops lain out in a circle on a round table. Each envelop is marked by the name of the asker's town. Each question is positioned in a separate sector. In the centre of the table is a spinning arrow. Thus, the table rather resembles a roulette table with no ball but with a spinning arrow instead. The host sets off the spinning arrow to choose a question for the experts: when the arrow stops spinning, the question it is pointing at is chosen. If the arrow points at the question that has already been asked, the host chooses the next unanswered question in the clockwise direction. Your task is to determine which will be the number of the next asked question if the arrow points at sector number k.

Input
The first line contains two positive integers n and k (1 ≤ n ≤ 1000 and 1 ≤ k ≤ n) — the numbers of sectors on the table and the number of the sector where the arrow is pointing. The second line contains n numbers: a_i = 0 if the question from sector i has already been asked and a_i = 1 if the question from sector i hasn't been asked yet (1 ≤ i ≤ n). The sectors are given in the clockwise order, the first sector follows after the n-th one.

Output
Print the single number — the number of the sector containing the question the experts will be asked. It is guaranteed that the answer exists, that is that not all the questions have already been asked.


---

## 120C (rating 1100)
**Title:** Winnie-the-Pooh and honey
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

As we all know, Winnie-the-Pooh just adores honey. Ones he and the Piglet found out that the Rabbit has recently gotten hold of an impressive amount of this sweet and healthy snack. As you may guess, Winnie and the Piglet asked to come at the Rabbit's place. Thus, there are n jars of honey lined up in front of Winnie-the-Pooh, jar number i contains a_i kilos of honey. Winnie-the-Pooh eats the honey like that: each time he chooses a jar containing most honey. If the jar has less that k kilos of honey or if Winnie-the-Pooh has already eaten from it three times, he gives the jar to Piglet. Otherwise he eats exactly k kilos of honey from the jar and puts it back. Winnie does so until he gives all jars to the Piglet. Count how much honey Piglet will overall get after Winnie satisfies his hunger.

Input
The first line contains two integers n and k (1 ≤ n ≤ 100, 1 ≤ k ≤ 100). The second line contains n integers a_1, a_2, ..., a_n, separated by spaces (1 ≤ a_i ≤ 100).

Output
Print a single number — how many kilos of honey gets Piglet.


---

## 121A (rating 1100)
**Title:** Lucky Sum
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Petya loves lucky numbers. Everybody knows that lucky numbers are positive integers whose decimal representation contains only the lucky digits 4 and 7. For example, numbers 47, 744, 4 are lucky and 5, 17, 467 are not.
Let next(x) be the minimum lucky number which is larger than or equals x. Petya is interested what is the value of the expression next(l) + next(l + 1) + ... + next(r - 1) + next(r). Help him solve this problem.

Input
The single line contains two integers l and r (1 ≤ l ≤ r ≤ 10^(9)) — the left and right interval limits.

Output
In the single line print the only number — the sum next(l) + next(l + 1) + ... + next(r - 1) + next(r).
Please do not use the %lld specificator to read or write 64-bit integers in C++. It is preferred to use the cin, cout streams or the %I64d specificator.

Note
In the first sample: next(2) + next(3) + next(4) + next(5) + next(6) + next(7) = 4 + 4 + 4 + 7 + 7 + 7 = 33
In the second sample: next(7) = 7


---

## 136B (rating 1100)
**Title:** Ternary Logic
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya very much likes computers. Recently he has received a new "Ternatron IV" as a gift from his mother. Unlike other modern computers, "Ternatron IV" operates with ternary and not binary logic. Petya immediately wondered how the xor operation is performed on this computer (and whether there is anything like it).
It turned out that the operation does exist (however, it is called tor) and it works like this. Suppose that we need to calculate the value of the expression a tor b. Both numbers a and b are written in the ternary notation one under the other one (b under a). If they have a different number of digits, then leading zeroes are added to the shorter number until the lengths are the same. Then the numbers are summed together digit by digit. The result of summing each two digits is calculated modulo 3. Note that there is no carry between digits (i. e. during this operation the digits aren't transferred). For example: 14_10 tor 50_10 = 0112_3 tor 1212_3 = 1021_3 = 34_10.
Petya wrote numbers a and c on a piece of paper. Help him find such number b, that a tor b = c. If there are several such numbers, print the smallest one.

Input
The first line contains two integers a and c (0 ≤ a, c ≤ 10^(9)). Both numbers are written in decimal notation.

Output
Print the single integer b, such that a tor b = c. If there are several possible numbers b, print the smallest one. You should print the number in decimal notation.


---

## 155B (rating 1100)
**Title:** Combination
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Ilya plays a card game by the following rules.
A player has several cards. Each card contains two non-negative integers inscribed, one at the top of the card and one at the bottom. At the beginning of the round the player chooses one of his cards to play it. If the top of the card contains number a_i, and the bottom contains number b_i, then when the player is playing the card, he gets a_i points and also gets the opportunity to play additional b_i cards. After the playing the card is discarded.
More formally: let's say that there is a counter of the cards that can be played. At the beginning of the round the counter equals one. When a card is played, the counter decreases by one for the played card and increases by the number b_i, which is written at the bottom of the card. Then the played card is discarded. If after that the counter is not equal to zero, the player gets the opportunity to play another card from the remaining cards. The round ends when the counter reaches zero or the player runs out of cards.
Of course, Ilya wants to get as many points as possible. Can you determine the maximum number of points he can score provided that you know his cards?

Input
The first line contains a single integer n (1 ≤ n ≤ 1000) — the number of cards Ilya has.
Each of the next n lines contains two non-negative space-separated integers — a_i and b_i (0 ≤ a_i, b_i ≤ 10^(4)) — the numbers, written at the top and the bottom of the i-th card correspondingly.

Output
Print the single number — the maximum number of points you can score in one round by the described rules.

Note
In the first sample none of two cards brings extra moves, so you should play the one that will bring more points.
In the second sample you should first play the third card that doesn't bring any points but lets you play both remaining cards.


---

## 158B (rating 1100)
**Title:** Taxi
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

After the lessons n groups of schoolchildren went outside and decided to visit Polycarpus to celebrate his birthday. We know that the i-th group consists of s_i friends (1 ≤ s_i ≤ 4), and they want to go to Polycarpus together. They decided to get there by taxi. Each car can carry at most four passengers. What minimum number of cars will the children need if all members of each group should ride in the same taxi (but one taxi can take more than one group)?

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the number of groups of schoolchildren. The second line contains a sequence of integers s_1, s_2, ..., s_n (1 ≤ s_i ≤ 4). The integers are separated by a space, s_i is the number of children in the i-th group.

Output
Print the single number — the minimum number of taxis necessary to drive all children to Polycarpus.

Note
In the first test we can sort the children into four cars like this:
the third group (consisting of four children),
the fourth group (consisting of three children),
the fifth group (consisting of three children),
the first and the second group (consisting of one and two children, correspondingly).

There are other ways to sort the groups into four cars.


---

## 159B (rating 1100)
**Title:** Matchmaker
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarpus has n markers and m marker caps. Each marker is described by two numbers: x_i is the color and y_i is the diameter. Correspondingly, each cap is described by two numbers: a_j is the color and b_j is the diameter. Cap (a_j, b_j) can close marker (x_i, y_i) only if their diameters match, that is, b_j = y_i. Besides, a marker is considered to be beautifully closed, if the cap color and the marker color match, that is, a_j = x_i.
Find the way to close the maximum number of markers. If there are several such ways, then choose the one that has the maximum number of beautifully closed markers.

Input
The first input line contains two space-separated integers n and m (1 ≤ n, m ≤ 10^(5)) — the number of markers and the number of caps, correspondingly.
Next n lines describe the markers. The i-th line contains two space-separated integers x_i, y_i (1 ≤ x_i, y_i ≤ 1000) — the i-th marker's color and diameter, correspondingly.
Next m lines describe the caps. The j-th line contains two space-separated integers a_j, b_j (1 ≤ a_j, b_j ≤ 1000) — the color and diameter of the j-th cap, correspondingly.

Output
Print two space-separated integers u, v, where u is the number of closed markers and v is the number of beautifully closed markers in the sought optimal way. Remember that you have to find the way to close the maximum number of markers, and if there are several such ways, you should choose the one where the number of beautifully closed markers is maximum.

Note
In the first test sample the first marker should be closed by the fourth cap, the second marker should be closed by the first cap and the third marker should be closed by the second cap. Thus, three markers will be closed, and two of them will be beautifully closed — the first and the third markers.


---

## 160B (rating 1100)
**Title:** Unlucky Ticket
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Each of you probably has your personal experience of riding public transportation and buying tickets. After a person buys a ticket (which traditionally has an even number of digits), he usually checks whether the ticket is lucky. Let us remind you that a ticket is lucky if the sum of digits in its first half matches the sum of digits in its second half.
But of course, not every ticket can be lucky. Far from it! Moreover, sometimes one look at a ticket can be enough to say right away that the ticket is not lucky. So, let's consider the following unluckiness criterion that can definitely determine an unlucky ticket. We'll say that a ticket is definitely unlucky if each digit from the first half corresponds to some digit from the second half so that each digit from the first half is strictly less than the corresponding digit from the second one or each digit from the first half is strictly more than the corresponding digit from the second one. Each digit should be used exactly once in the comparisons. In other words, there is such bijective correspondence between the digits of the first and the second half of the ticket, that either each digit of the first half turns out strictly less than the corresponding digit of the second half or each digit of the first half turns out strictly more than the corresponding digit from the second half.
For example, ticket 2421 meets the following unluckiness criterion and will not be considered lucky (the sought correspondence is 2 > 1 and 4 > 2), ticket 0135 also meets the criterion (the sought correspondence is 0 < 3 and 1 < 5), and ticket 3754 does not meet the criterion.
You have a ticket in your hands, it contains 2n digits. Your task is to check whether it meets the unluckiness criterion.

Input
The first line contains an integer n (1 ≤ n ≤ 100). The second line contains a string that consists of 2n digits and defines your ticket.

Output
In the first line print "YES" if the ticket meets the unluckiness criterion. Otherwise, print "NO" (without the quotes).


---

## 162A (rating 1100)
**Title:** Pentagonal numbers
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Pentagonal numbers are figurate numbers which can be calculated using the formula p_n = (3n^(2) - n) / 2 (always integer). You are given n; calculate n-th pentagonal number.

Input
The only line of input contains an integer n (1 ≤ n ≤ 100).

Output
Output the n-th pentagonal number.


---

## 166A (rating 1100)
**Title:** Rank List
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Another programming contest is over. You got hold of the contest's final results table. The table has the following data. For each team we are shown two numbers: the number of problems and the total penalty time. However, for no team we are shown its final place.
You know the rules of comparing the results of two given teams very well. Let's say that team a solved p_a problems with total penalty time t_a and team b solved p_b problems with total penalty time t_b. Team a gets a higher place than team b in the end, if it either solved more problems on the contest, or solved the same number of problems but in less total time. In other words, team a gets a higher place than team b in the final results' table if either p_a > p_b, or p_a = p_b and t_a < t_b.
It is considered that the teams that solve the same number of problems with the same penalty time share all corresponding places. More formally, let's say there is a group of x teams that solved the same number of problems with the same penalty time. Let's also say that y teams performed better than the teams from this group. In this case all teams from the group share places y + 1, y + 2, ..., y + x. The teams that performed worse than the teams from this group, get their places in the results table starting from the y + x + 1-th place.
Your task is to count what number of teams from the given list shared the k-th place.

Input
The first line contains two integers n and k (1 ≤ k ≤ n ≤ 50). Then n lines contain the description of the teams: the i-th line contains two integers p_i and t_i (1 ≤ p_i, t_i ≤ 50) — the number of solved problems and the total penalty time of the i-th team, correspondingly. All numbers in the lines are separated by spaces.

Output
In the only line print the sought number of teams that got the k-th place in the final results' table.

Note
The final results' table for the first sample is:
1-3 places — 4 solved problems, the penalty time equals 10
4 place — 3 solved problems, the penalty time equals 20
5-6 places — 2 solved problems, the penalty time equals 1
7 place — 1 solved problem, the penalty time equals 10

The table shows that the second place is shared by the teams that solved 4 problems with penalty time 10. There are 3 such teams.
The final table for the second sample is:
1 place — 5 solved problems, the penalty time equals 3
2-5 places — 3 solved problems, the penalty time equals 1

The table shows that the fourth place is shared by the teams that solved 3 problems with penalty time 1. There are 4 such teams.


---

## 169B (rating 1100)
**Title:** Replacing Digits
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given an integer a that consists of n digits. You are also given a sequence of digits s of length m. The digit in position j (1 ≤ j ≤ m) of sequence s means that you can choose an arbitrary position i (1 ≤ i ≤ n) in a and replace the digit in the chosen position i with s_j. Each element in the sequence s can participate in no more than one replacing operation.
Your task is to perform such sequence of replacements, that the given number a gets maximum value. You are allowed to use not all elements from s.

Input
The first line contains positive integer a. Its length n is positive and doesn't exceed 10^(5). The second line contains sequence of digits s. Its length m is positive and doesn't exceed 10^(5). The digits in the sequence s are written consecutively without any separators.
The given number a doesn't contain leading zeroes.

Output
Print the maximum value that can be obtained from a after a series of replacements. You are allowed to use not all elements from s. The printed number shouldn't contain any leading zeroes.


---

## 174A (rating 1100)
**Title:** Problem About Equation
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A group of n merry programmers celebrate Robert Floyd's birthday. Polucarpus has got an honourable task of pouring Ber-Cola to everybody. Pouring the same amount of Ber-Cola to everybody is really important. In other words, the drink's volume in each of the n mugs must be the same.
Polycarpus has already began the process and he partially emptied the Ber-Cola bottle. Now the first mug has a_1 milliliters of the drink, the second one has a_2 milliliters and so on. The bottle has b milliliters left and Polycarpus plans to pour them into the mugs so that the main equation was fulfilled.
Write a program that would determine what volume of the drink Polycarpus needs to add into each mug to ensure that the following two conditions were fulfilled simultaneously:
there were b milliliters poured in total. That is, the bottle need to be emptied;
after the process is over, the volumes of the drink in the mugs should be equal.

Input
The first line contains a pair of integers n, b (2 ≤ n ≤ 100, 1 ≤ b ≤ 100), where n is the total number of friends in the group and b is the current volume of drink in the bottle. The second line contains a sequence of integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 100), where a_i is the current volume of drink in the i-th mug.

Output
Print a single number "-1" (without the quotes), if there is no solution. Otherwise, print n float numbers c_1, c_2, ..., c_n, where c_i is the volume of the drink to add in the i-th mug. Print the numbers with no less than 6 digits after the decimal point, print each c_i on a single line. Polycarpus proved that if a solution exists then it is unique.
Russian locale is installed by default on the testing computer. Make sure that your solution use the point to separate the integer part of a real number from the decimal, not a comma.


---

## 178A3 (rating 1100)
**Title:** Educational Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Smart Beaver from ABBYY began to develop a new educational game for children. The rules of the game are fairly simple and are described below.
The playing field is a sequence of n non-negative integers a_i numbered from 1 to n. The goal of the game is to make numbers a_1, a_2, ..., a_k (i.e. some prefix of the sequence) equal to zero for some fixed k (k < n), and this should be done in the smallest possible number of moves.
One move is choosing an integer i (1 ≤ i ≤ n) such that a_i > 0 and an integer t (t ≥ 0) such that i + 2^(t) ≤ n. After the values of i and t have been selected, the value of a_i is decreased by 1, and the value of a_i + 2^(t) is increased by 1. For example, let n = 4 and a = (1, 0, 1, 2), then it is possible to make move i = 3, t = 0 and get a = (1, 0, 0, 3) or to make move i = 1, t = 1 and get a = (0, 0, 2, 2) (the only possible other move is i = 1, t = 0).
You are given n and the initial sequence a_i. The task is to calculate the minimum number of moves needed to make the first k elements of the original sequence equal to zero for each possible k (1 ≤ k < n).

Input
The first input line contains a single integer n. The second line contains n integers a_i (0 ≤ a_i ≤ 10^(4)), separated by single spaces.
The input limitations for getting 20 points are:
1 ≤ n ≤ 300

The input limitations for getting 50 points are:
1 ≤ n ≤ 2000

The input limitations for getting 100 points are:
1 ≤ n ≤ 10^(5)

Output
Print exactly n - 1 lines: the k-th output line must contain the minimum number of moves needed to make the first k elements of the original sequence a_i equal to zero.
Please do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams, or the %I64d specifier.


---

## 186A (rating 1100)
**Title:** Comparing Strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Some dwarves that are finishing the StUDY (State University for Dwarven Youngsters) Bachelor courses, have been told "no genome, no degree". That means that all dwarves should write a thesis on genome. Dwarven genome is far from simple. It is represented by a string that consists of lowercase Latin letters.
Dwarf Misha has already chosen the subject for his thesis: determining by two dwarven genomes, whether they belong to the same race. Two dwarves belong to the same race if we can swap two characters in the first dwarf's genome and get the second dwarf's genome as a result. Help Dwarf Misha and find out whether two gnomes belong to the same race or not.

Input
The first line contains the first dwarf's genome: a non-empty string, consisting of lowercase Latin letters.
The second line contains the second dwarf's genome: a non-empty string, consisting of lowercase Latin letters.
The number of letters in each genome doesn't exceed 10^(5). It is guaranteed that the strings that correspond to the genomes are different. The given genomes may have different length.

Output
Print "YES", if the dwarves belong to the same race. Otherwise, print "NO".

Note
First example: you can simply swap two letters in string "ab". So we get "ba".
Second example: we can't change string "aa" into string "ab", because "aa" does not contain letter "b".


---

## 188A (rating 1100)
**Title:** Hexagonal Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Hexagonal numbers are figurate numbers which can be calculated using the formula h_n = 2n^(2) - n. You are given n; calculate n-th hexagonal number.

Input
The only line of input contains an integer n (1 ≤ n ≤ 100).

Output
Output the n-th hexagonal number.


---

## 188D (rating 1100)
**Title:** Asterisks
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given a number n. Print n lines, i-th line should consist of i characters "*". Lines' indices are 1-based.

Input
The only line of input contains an integer n (1 ≤ n ≤ 50).

Output
Output the described pattern.


---

## 190A (rating 1100)
**Title:** Vasya and the Bus
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day Vasya heard a story: "In the city of High Bertown a bus number 62 left from the bus station. It had n grown-ups and m kids..."
The latter events happen to be of no importance to us. Vasya is an accountant and he loves counting money. So he wondered what maximum and minimum sum of money these passengers could have paid for the ride.
The bus fare equals one berland ruble in High Bertown. However, not everything is that easy — no more than one child can ride for free with each grown-up passenger. That means that a grown-up passenger who rides with his k (k > 0) children, pays overall k rubles: a ticket for himself and (k - 1) tickets for his children. Also, a grown-up can ride without children, in this case he only pays one ruble.
We know that in High Bertown children can't ride in a bus unaccompanied by grown-ups.
Help Vasya count the minimum and the maximum sum in Berland rubles, that all passengers of this bus could have paid in total.

Input
The input file consists of a single line containing two space-separated numbers n and m (0 ≤ n, m ≤ 10^(5)) — the number of the grown-ups and the number of the children in the bus, correspondingly.

Output
If n grown-ups and m children could have ridden in the bus, then print on a single line two space-separated integers — the minimum and the maximum possible total bus fare, correspondingly.
Otherwise, print "Impossible" (without the quotes).

Note
In the first sample a grown-up rides with two children and pays two rubles.
In the second sample there are only children in the bus, so the situation is impossible.
In the third sample there are two cases: Each of the two grown-ups rides with one children and pays one ruble for the tickets. In this case the passengers pay two rubles in total.
One of the grown-ups ride with two children's and pays two rubles, the another one rides alone and pays one ruble for himself. So, they pay three rubles in total.


---

## 192B (rating 1100)
**Title:** Walking in the Rain
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In Berland the opposition is going to arrange mass walking on the boulevard. The boulevard consists of n tiles that are lain in a row and are numbered from 1 to n from right to left. The opposition should start walking on the tile number 1 and the finish on the tile number n. During the walk it is allowed to move from right to left between adjacent tiles in a row, and jump over a tile. More formally, if you are standing on the tile number i (i < n - 1), you can reach the tiles number i + 1 or the tile number i + 2 from it (if you stand on the tile number n - 1, you can only reach tile number n). We can assume that all the opposition movements occur instantaneously.
In order to thwart an opposition rally, the Berland bloody regime organized the rain. The tiles on the boulevard are of poor quality and they are rapidly destroyed in the rain. We know that the i-th tile is destroyed after a_i days of rain (on day a_i tile isn't destroyed yet, and on day a_i + 1 it is already destroyed). Of course, no one is allowed to walk on the destroyed tiles! So the walk of the opposition is considered thwarted, if either the tile number 1 is broken, or the tile number n is broken, or it is impossible to reach the tile number n from the tile number 1 if we can walk on undestroyed tiles.
The opposition wants to gather more supporters for their walk. Therefore, the more time they have to pack, the better. Help the opposition to calculate how much time they still have and tell us for how many days the walk from the tile number 1 to the tile number n will be possible.

Input
The first line contains integer n (1 ≤ n ≤ 10^(3)) — the boulevard's length in tiles.
The second line contains n space-separated integers a_i — the number of days after which the i-th tile gets destroyed (1 ≤ a_i ≤ 10^(3)).

Output
Print a single number — the sought number of days.

Note
In the first sample the second tile gets destroyed after day three, and the only path left is 1 → 3 → 4. After day five there is a two-tile gap between the first and the last tile, you can't jump over it.
In the second sample path 1 → 3 → 5 is available up to day five, inclusive. On day six the last tile is destroyed and the walk is thwarted.


---

## 196A (rating 1100)
**Title:** Lexicographically Maximum Subsequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You've got string s, consisting of only lowercase English letters. Find its lexicographically maximum subsequence.
We'll call a non-empty string s[p_1p_2... p_k] = s_p_1s_p_2... s_p_k(1 ≤ p_1 < p_2 < ... < p_k ≤ |s|) a subsequence of string s = s_1s_2... s_|s|.
String x = x_1x_2... x_|x| is lexicographically larger than string y = y_1y_2... y_|y|, if either |x| > |y| and x_1 = y_1, x_2 = y_2, ... , x_|y| = y_|y|, or exists such number r (r < |x|, r < |y|), that x_1 = y_1, x_2 = y_2, ... , x_r = y_r and x_r + 1 > y_r + 1. Characters in lines are compared like their ASCII codes.

Input
The single line contains a non-empty string s, consisting only of lowercase English letters. The string's length doesn't exceed 10^(5).

Output
Print the lexicographically maximum subsequence of string s.

Note
Let's look at samples and see what the sought subsequences look like (they are marked with uppercase bold letters).
The first sample: aBaBBA
The second sample: abbCbCCaCbbCBaaBA


---

## 218A (rating 1100)
**Title:** Mountain Scenery
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Bolek has found a picture with n mountain peaks painted on it. The n painted peaks are represented by a non-closed polyline, consisting of 2n segments. The segments go through 2n + 1 points with coordinates (1, y_1), (2, y_2), ..., (2n + 1, y_2n + 1), with the i-th segment connecting the point (i, y_i) and the point (i + 1, y_i + 1). For any even i (2 ≤ i ≤ 2n) the following condition holds: y_i - 1 < y_i and y_i > y_i + 1.
We shall call a vertex of a polyline with an even x coordinate a mountain peak.
[img] The figure to the left shows the initial picture, the figure to the right shows what the picture looks like after Bolek's actions. The affected peaks are marked red, k = 2. Bolek fancied a little mischief. He chose exactly k mountain peaks, rubbed out the segments that went through those peaks and increased each peak's height by one (that is, he increased the y coordinate of the corresponding points). Then he painted the missing segments to get a new picture of mountain peaks. Let us denote the points through which the new polyline passes on Bolek's new picture as (1, r_1), (2, r_2), ..., (2n + 1, r_2n + 1).
Given Bolek's final picture, restore the initial one.

Input
The first line contains two space-separated integers n and k (1 ≤ k ≤ n ≤ 100). The next line contains 2n + 1 space-separated integers r_1, r_2, ..., r_2n + 1 (0 ≤ r_i ≤ 100) — the y coordinates of the polyline vertices on Bolek's picture.
It is guaranteed that we can obtain the given picture after performing the described actions on some picture of mountain peaks.

Output
Print 2n + 1 integers y_1, y_2, ..., y_2n + 1 — the y coordinates of the vertices of the polyline on the initial picture. If there are multiple answers, output any one of them.


---

## 218B (rating 1100)
**Title:** Airport
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Lolek and Bolek are about to travel abroad by plane. The local airport has a special "Choose Your Plane" offer. The offer's conditions are as follows:
it is up to a passenger to choose a plane to fly on;
if the chosen plane has x (x > 0) empty seats at the given moment, then the ticket for such a plane costs x zlotys (units of Polish currency).

The only ticket office of the airport already has a queue of n passengers in front of it. Lolek and Bolek have not stood in the queue yet, but they are already wondering what is the maximum and the minimum number of zlotys the airport administration can earn if all n passengers buy tickets according to the conditions of this offer?
The passengers buy tickets in turn, the first person in the queue goes first, then goes the second one, and so on up to n-th person.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 1000) — the number of passengers in the queue and the number of planes in the airport, correspondingly. The next line contains m integers a_1, a_2, ..., a_m (1 ≤ a_i ≤ 1000) — a_i stands for the number of empty seats in the i-th plane before the ticket office starts selling tickets.
The numbers in the lines are separated by a space. It is guaranteed that there are at least n empty seats in total.

Output
Print two integers — the maximum and the minimum number of zlotys that the airport administration can earn, correspondingly.

Note
In the first test sample the number of passengers is equal to the number of empty seats, so regardless of the way the planes are chosen, the administration will earn the same sum.
In the second sample the sum is maximized if the 1-st person in the queue buys a ticket to the 1-st plane, the 2-nd person — to the 2-nd plane, the 3-rd person — to the 3-rd plane, the 4-th person — to the 1-st plane. The sum is minimized if the 1-st person in the queue buys a ticket to the 1-st plane, the 2-nd person — to the 1-st plane, the 3-rd person — to the 2-nd plane, the 4-th person — to the 2-nd plane.


---

## 224A (rating 1100)
**Title:** Parallelepiped
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You've got a rectangular parallelepiped with integer edge lengths. You know the areas of its three faces that have a common vertex. Your task is to find the sum of lengths of all 12 edges of this parallelepiped.

Input
The first and the single line contains three space-separated integers — the areas of the parallelepiped's faces. The area's values are positive ( > 0) and do not exceed 10^(4). It is guaranteed that there exists at least one parallelepiped that satisfies the problem statement.

Output
Print a single number — the sum of all edges of the parallelepiped.

Note
In the first sample the parallelepiped has sizes 1 × 1 × 1, in the second one — 2 × 2 × 3.


---

## 225A (rating 1100)
**Title:** Dice Tower
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A dice is a cube, its faces contain distinct integers from 1 to 6 as black points. The sum of numbers at the opposite dice faces always equals 7. Please note that there are only two dice (these dices are mirror of each other) that satisfy the given constraints (both of them are shown on the picture on the left).
[img] Alice and Bob play dice. Alice has built a tower from n dice. We know that in this tower the adjacent dice contact with faces with distinct numbers. Bob wants to uniquely identify the numbers written on the faces of all dice, from which the tower is built. Unfortunately, Bob is looking at the tower from the face, and so he does not see all the numbers on the faces. Bob sees the number on the top of the tower and the numbers on the two adjacent sides (on the right side of the picture shown what Bob sees).
Help Bob, tell whether it is possible to uniquely identify the numbers on the faces of all the dice in the tower, or not.

Input
The first line contains a single integer n (1 ≤ n ≤ 100) — the number of dice in the tower.
The second line contains an integer x (1 ≤ x ≤ 6) — the number Bob sees at the top of the tower. Next n lines contain two space-separated integers each: the i-th line contains numbers a_i, b_i (1 ≤ a_i, b_i ≤ 6; a_i ≠ b_i) — the numbers Bob sees on the two sidelong faces of the i-th dice in the tower.
Consider the dice in the tower indexed from top to bottom from 1 to n. That is, the topmost dice has index 1 (the dice whose top face Bob can see). It is guaranteed that it is possible to make a dice tower that will look as described in the input.

Output
Print "YES" (without the quotes), if it is possible to to uniquely identify the numbers on the faces of all the dice in the tower. If it is impossible, print "NO" (without the quotes).


---

## 227B (rating 1100)
**Title:** Effective Approach
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Once at a team training Vasya, Petya and Sasha got a problem on implementing linear search in an array.
According to the boys, linear search works as follows. The array elements in a pre-selected order are in turn compared with the number that you need to find. Once you find the array element that is equal to the required one, the search ends. The efficiency of the algorithm is the number of performed comparisons. The fewer comparisons the linear search has made, the more effective it is.
Vasya believes that a linear search would work better if it sequentially iterates through the elements, starting with the 1-st one (in this problem we consider the elements of the array indexed from 1 to n) and ending with the n-th one. And Petya says that Vasya is wrong: the search will need less comparisons if it sequentially iterates the elements starting from the n-th and ending with the 1-st one. Sasha argues that the two approaches are equivalent.
To finally begin the task, the teammates decided to settle the debate and compare the two approaches on an example. For this, they took an array that is a permutation of integers from 1 to n, and generated m queries of the form: find element with value b_i in the array. They want to calculate for both approaches how many comparisons in total the linear search will need to respond to all queries. If the first search needs fewer comparisons, then the winner of the dispute is Vasya. If the second one does, then the winner is Petya. If both approaches make the same number of comparisons, then Sasha's got the upper hand.
But the problem is, linear search is too slow. That's why the boys aren't going to find out who is right before the end of the training, unless you come in here. Help them to determine who will win the dispute.

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the number of elements in the array. The second line contains n distinct space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ n) — the elements of array.
The third line contains integer m (1 ≤ m ≤ 10^(5)) — the number of queries. The last line contains m space-separated integers b_1, b_2, ..., b_m (1 ≤ b_i ≤ n) — the search queries. Note that the queries can repeat.

Output
Print two integers, showing how many comparisons Vasya's approach needs and how many comparisons Petya's approach needs. Separate the numbers by spaces.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use cin, cout streams or the %I64d specifier.

Note
In the first sample Vasya's approach will make one comparison (it starts with the 1-st element and immediately finds the required number), and Petya's approach makes two comparisons (first he compares with the 2-nd array element, doesn't find the search item and compares with the 1-st element).
In the second sample, on the contrary, Vasya's approach will need two comparisons (first with 1-st element, and then with the 2-nd), and Petya's approach will find the required value in one comparison (the first comparison with the 2-nd element).


---

## 242A (rating 1100)
**Title:** Heads or Tails
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Petya and Vasya are tossing a coin. Their friend Valera is appointed as a judge. The game is very simple. First Vasya tosses a coin x times, then Petya tosses a coin y times. If the tossing player gets head, he scores one point. If he gets tail, nobody gets any points. The winner is the player with most points by the end of the game. If boys have the same number of points, the game finishes with a draw.
At some point, Valera lost his count, and so he can not say exactly what the score is at the end of the game. But there are things he remembers for sure. He remembers that the entire game Vasya got heads at least a times, and Petya got heads at least b times. Moreover, he knows that the winner of the game was Vasya. Valera wants to use this information to know every possible outcome of the game, which do not contradict his memories.

Input
The single line contains four integers x, y, a, b (1 ≤ a ≤ x ≤ 100, 1 ≤ b ≤ y ≤ 100). The numbers on the line are separated by a space.

Output
In the first line print integer n — the number of possible outcomes of the game. Then on n lines print the outcomes. On the i-th line print a space-separated pair of integers c_i, d_i — the number of heads Vasya and Petya got in the i-th outcome of the game, correspondingly. Print pairs of integers (c_i, d_i) in the strictly increasing order.
Let us remind you that the pair of numbers (p_1, q_1) is less than the pair of numbers (p_2, q_2), if p_1 < p_2, or p_1 = p_2 and also q_1 < q_2.


---

## 242B (rating 1100)
**Title:** Big Segment
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A coordinate line has n segments, the i-th segment starts at the position l_i and ends at the position r_i. We will denote such a segment as [l_i, r_i].
You have suggested that one of the defined segments covers all others. In other words, there is such segment in the given set, which contains all other ones. Now you want to test your assumption. Find in the given set the segment which covers all other segments, and print its number. If such a segment doesn't exist, print -1.
Formally we will assume that segment [a, b] covers segment [c, d], if they meet this condition a ≤ c ≤ d ≤ b.

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the number of segments. Next n lines contain the descriptions of the segments. The i-th line contains two space-separated integers l_i, r_i (1 ≤ l_i ≤ r_i ≤ 10^(9)) — the borders of the i-th segment.
It is guaranteed that no two segments coincide.

Output
Print a single integer — the number of the segment that covers all other segments in the set. If there's no solution, print -1.
The segments are numbered starting from 1 in the order in which they appear in the input.


---

## 245B (rating 1100)
**Title:** Internet Address
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya is an active Internet user. One day he came across an Internet resource he liked, so he wrote its address in the notebook. We know that the address of the written resource has format:
<protocol>://<domain>.ru[/<context>] where:
<protocol> can equal either "http" (without the quotes) or "ftp" (without the quotes),
<domain> is a non-empty string, consisting of lowercase English letters,
the /<context> part may not be present. If it is present, then <context> is a non-empty string, consisting of lowercase English letters.

If string <context> isn't present in the address, then the additional character "/" isn't written. Thus, the address has either two characters "/" (the ones that go before the domain), or three (an extra one in front of the context).
When the boy came home, he found out that the address he wrote in his notebook had no punctuation marks. Vasya must have been in a lot of hurry and didn't write characters ":", "/", ".".
Help Vasya to restore the possible address of the recorded Internet resource.

Input
The first line contains a non-empty string that Vasya wrote out in his notebook. This line consists of lowercase English letters only.
It is guaranteed that the given string contains at most 50 letters. It is guaranteed that the given string can be obtained from some correct Internet resource address, described above.

Output
Print a single line — the address of the Internet resource that Vasya liked. If there are several addresses that meet the problem limitations, you are allowed to print any of them.

Note
In the second sample there are two more possible answers: "ftp://httpruru.ru" and "ftp://httpru.ru/ru".


---

## 252A (rating 1100)
**Title:** Little Xor
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya likes arrays that consist of non-negative integers a lot. Recently his mom has presented him one such array consisting of n elements. Petya immediately decided to find there a segment of consecutive elements, such that the xor of all numbers from this segment was maximal possible. Help him with that.
The xor operation is the bitwise exclusive "OR", that is denoted as "xor" in Pascal and "^" in C/C++/Java.

Input
The first line contains integer n (1 ≤ n ≤ 100) — the number of elements in the array. The second line contains the space-separated integers from the array. All numbers are non-negative integers strictly less than 2^(30).

Output
Print a single integer — the required maximal xor of a segment of consecutive elements.

Note
In the first sample one of the optimal segments is the segment that consists of the first and the second array elements, if we consider the array elements indexed starting from one.
The second sample contains only one optimal segment, which contains exactly one array element (element with index three).


---

## 253A (rating 1100)
**Title:** Boys and Girls
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

There are n boys and m girls studying in the class. They should stand in a line so that boys and girls alternated there as much as possible. Let's assume that positions in the line are indexed from left to right by numbers from 1 to n + m. Then the number of integers i (1 ≤ i < n + m) such that positions with indexes i and i + 1 contain children of different genders (position i has a girl and position i + 1 has a boy or vice versa) must be as large as possible.
Help the children and tell them how to form the line.

Input
The single line of the input contains two integers n and m (1 ≤ n, m ≤ 100), separated by a space.

Output
Print a line of n + m characters. Print on the i-th position of the line character "B", if the i-th position of your arrangement should have a boy and "G", if it should have a girl.
Of course, the number of characters "B" should equal n and the number of characters "G" should equal m. If there are multiple optimal solutions, print any of them.

Note
In the first sample another possible answer is BGBGBG.
In the second sample answer BBGBGB is also optimal.


---

## 257A (rating 1100)
**Title:** Sockets
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has got many devices that work on electricity. He's got n supply-line filters to plug the devices, the i-th supply-line filter has a_i sockets.
Overall Vasya has got m devices and k electrical sockets in his flat, he can plug the devices or supply-line filters directly. Of course, he can plug the supply-line filter to any other supply-line filter. The device (or the supply-line filter) is considered plugged to electricity if it is either plugged to one of k electrical sockets, or if it is plugged to some supply-line filter that is in turn plugged to electricity.
What minimum number of supply-line filters from the given set will Vasya need to plug all the devices he has to electricity? Note that all devices and supply-line filters take one socket for plugging and that he can use one socket to plug either one device or one supply-line filter.

Input
The first line contains three integers n, m, k (1 ≤ n, m, k ≤ 50) — the number of supply-line filters, the number of devices and the number of sockets that he can plug to directly, correspondingly. The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 50) — number a_i stands for the number of sockets on the i-th supply-line filter.

Output
Print a single number — the minimum number of supply-line filters that is needed to plug all the devices to electricity. If it is impossible to plug all the devices even using all the supply-line filters, print -1.

Note
In the first test case he can plug the first supply-line filter directly to electricity. After he plug it, he get 5 (3 on the supply-line filter and 2 remaining sockets for direct plugging) available sockets to plug. Thus, one filter is enough to plug 5 devices.
One of the optimal ways in the second test sample is to plug the second supply-line filter directly and plug the fourth supply-line filter to one of the sockets in the second supply-line filter. Thus, he gets exactly 7 sockets, available to plug: one to plug to the electricity directly, 2 on the second supply-line filter, 4 on the fourth supply-line filter. There's no way he can plug 7 devices if he use one supply-line filter.


---

## 258A (rating 1100)
**Title:** Little Elephant and Bits
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Little Elephant has an integer a, written in the binary notation. He wants to write this number on a piece of paper.
To make sure that the number a fits on the piece of paper, the Little Elephant ought to delete exactly one any digit from number a in the binary record. At that a new number appears. It consists of the remaining binary digits, written in the corresponding order (possible, with leading zeroes).
The Little Elephant wants the number he is going to write on the paper to be as large as possible. Help him find the maximum number that he can obtain after deleting exactly one binary digit and print it in the binary notation.

Input
The single line contains integer a, written in the binary notation without leading zeroes. This number contains more than 1 and at most 10^(5) digits.

Output
In the single line print the number that is written without leading zeroes in the binary notation — the answer to the problem.

Note
In the first sample the best strategy is to delete the second digit. That results in number 11_2 = 3_10.
In the second sample the best strategy is to delete the third or fourth digits — that results in number 11010_2 = 26_10.


---

## 259B (rating 1100)
**Title:** Little Elephant and Magic Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Elephant loves magic squares very much.
A magic square is a 3 × 3 table, each cell contains some positive integer. At that the sums of integers in all rows, columns and diagonals of the table are equal. The figure below shows the magic square, the sum of integers in all its rows, columns and diagonals equals 15.
[img] The Little Elephant remembered one magic square. He started writing this square on a piece of paper, but as he wrote, he forgot all three elements of the main diagonal of the magic square. Fortunately, the Little Elephant clearly remembered that all elements of the magic square did not exceed 10^(5).
Help the Little Elephant, restore the original magic square, given the Elephant's notes.

Input
The first three lines of the input contain the Little Elephant's notes. The first line contains elements of the first row of the magic square. The second line contains the elements of the second row, the third line is for the third row. The main diagonal elements that have been forgotten by the Elephant are represented by zeroes.
It is guaranteed that the notes contain exactly three zeroes and they are all located on the main diagonal. It is guaranteed that all positive numbers in the table do not exceed 10^(5).

Output
Print three lines, in each line print three integers — the Little Elephant's magic square. If there are multiple magic squares, you are allowed to print any of them. Note that all numbers you print must be positive and not exceed 10^(5).
It is guaranteed that there exists at least one magic square that meets the conditions.


---

## 270A (rating 1100)
**Title:** Fancy Fence
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Emuskald needs a fence around his farm, but he is too lazy to build it himself. So he purchased a fence-building robot.
He wants the fence to be a regular polygon. The robot builds the fence along a single path, but it can only make fence corners at a single angle a.
Will the robot be able to build the fence Emuskald wants? In other words, is there a regular polygon which angles are equal to a?

Input
The first line of input contains an integer t (0 < t < 180) — the number of tests. Each of the following t lines contains a single integer a (0 < a < 180) — the angle the robot can make corners at measured in degrees.

Output
For each test, output on a single line "YES" (without quotes), if the robot can build a fence Emuskald wants, and "NO" (without quotes), if it is impossible.

Note
In the first test case, it is impossible to build the fence, since there is no regular polygon with angle [img].
In the second test case, the fence is a regular triangle, and in the last test case — a square.


---

## 285A (rating 1100)
**Title:** Slightly Decreasing Permutations
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Permutation p is an ordered set of integers p_1, p_2, ..., p_n, consisting of n distinct positive integers, each of them doesn't exceed n. We'll denote the i-th element of permutation p as p_i. We'll call number n the size or the length of permutation p_1, p_2, ..., p_n.
The decreasing coefficient of permutation p_1, p_2, ..., p_n is the number of such i (1 ≤ i < n), that p_i > p_i + 1.
You have numbers n and k. Your task is to print the permutation of length n with decreasing coefficient k.

Input
The single line contains two space-separated integers: n, k (1 ≤ n ≤ 10^(5), 0 ≤ k < n) — the permutation length and the decreasing coefficient.

Output
In a single line print n space-separated integers: p_1, p_2, ..., p_n — the permutation of length n with decreasing coefficient k.
If there are several permutations that meet this condition, print any of them. It is guaranteed that the permutation with the sought parameters exists.


---

## 287A (rating 1100)
**Title:** IQ Test
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In the city of Ultima Thule job applicants are often offered an IQ test.
The test is as follows: the person gets a piece of squared paper with a 4 × 4 square painted on it. Some of the square's cells are painted black and others are painted white. Your task is to repaint at most one cell the other color so that the picture has a 2 × 2 square, completely consisting of cells of the same color. If the initial picture already has such a square, the person should just say so and the test will be completed.
Your task is to write a program that determines whether it is possible to pass the test. You cannot pass the test if either repainting any cell or no action doesn't result in a 2 × 2 square, consisting of cells of the same color.

Input
Four lines contain four characters each: the j-th character of the i-th line equals "." if the cell in the i-th row and the j-th column of the square is painted white, and "#", if the cell is black.

Output
Print "YES" (without the quotes), if the test can be passed and "NO" (without the quotes) otherwise.

Note
In the first test sample it is enough to repaint the first cell in the second row. After such repainting the required 2 × 2 square is on the intersection of the 1-st and 2-nd row with the 1-st and 2-nd column.


---

## 289A (rating 1100)
**Title:** Polo the Penguin and Segments 
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little penguin Polo adores integer segments, that is, pairs of integers [l; r] (l ≤ r).
He has a set that consists of n integer segments: [l_1; r_1], [l_2; r_2], ..., [l_n; r_n]. We know that no two segments of this set intersect. In one move Polo can either widen any segment of the set 1 unit to the left or 1 unit to the right, that is transform [l; r] to either segment [l - 1; r], or to segment [l; r + 1].
The value of a set of segments that consists of n segments [l_1; r_1], [l_2; r_2], ..., [l_n; r_n] is the number of integers x, such that there is integer j, for which the following inequality holds, l_j ≤ x ≤ r_j.
Find the minimum number of moves needed to make the value of the set of Polo's segments divisible by k.

Input
The first line contains two integers n and k (1 ≤ n, k ≤ 10^(5)). Each of the following n lines contain a segment as a pair of integers l_i and r_i ( - 10^(5) ≤ l_i ≤ r_i ≤ 10^(5)), separated by a space.
It is guaranteed that no two segments intersect. In other words, for any two integers i, j (1 ≤ i < j ≤ n) the following inequality holds, min(r_i, r_j) < max(l_i, l_j).

Output
In a single line print a single integer — the answer to the problem.


---

## 292A (rating 1100)
**Title:** SMSC
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Some large corporation where Polycarpus works has its own short message service center (SMSC). The center's task is to send all sorts of crucial information. Polycarpus decided to check the efficiency of the SMSC.
For that, he asked to give him the statistics of the performance of the SMSC for some period of time. In the end, Polycarpus got a list of n tasks that went to the SMSC of the corporation. Each task was described by the time it was received by the SMSC and the number of text messages to send. More formally, the i-th task was described by two integers t_i and c_i — the receiving time (the second) and the number of the text messages, correspondingly.
Polycarpus knows that the SMSC cannot send more than one text message per second. The SMSC uses a queue to organize its work. Consider a time moment x, the SMSC work at that moment as follows:
If at the time moment x the queue is not empty, then SMSC sends one message from the queue (SMSC gets the message from the head of the queue). Otherwise it doesn't send messages at the time moment x.
If at the time moment x SMSC receives a task, then it adds to the queue all the messages from this task (SMSC adds messages to the tail of the queue). Note, that the messages from the task cannot be send at time moment x. That's because the decision about sending message or not is made at point 1 before adding these messages to the queue.

Given the information about all n tasks, Polycarpus wants to count two values: the time when the last text message was sent and the maximum size of the queue at some time. Help him count these two characteristics he needs to evaluate the efficiency of the SMSC.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(3)) — the number of tasks of the SMSC. Next n lines contain the tasks' descriptions: the i-th line contains two space-separated integers t_i and c_i (1 ≤ t_i, c_i ≤ 10^(6)) — the time (the second) when the i-th task was received and the number of messages to send, correspondingly.
It is guaranteed that all tasks were received at different moments of time. It is guaranteed that the tasks are sorted in the chronological order, that is, t_i < t_i + 1 for all integer i (1 ≤ i < n).

Output
In a single line print two space-separated integers — the time when the last text message was sent and the maximum queue size at a certain moment of time.

Note
In the first test sample:
second 1: the first message has appeared in the queue, the queue's size is 1;
second 2: the first message is sent, the second message has been received, the queue's size is 1;
second 3: the second message is sent, the queue's size is 0,

Thus, the maximum size of the queue is 1, the last message was sent at the second 3.


---

## 296A (rating 1100)
**Title:** Yaroslav and Permutations
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Yaroslav has an array that consists of n integers. In one second Yaroslav can swap two neighboring array elements. Now Yaroslav is wondering if he can obtain an array where any two neighboring elements would be distinct in a finite time.
Help Yaroslav.

Input
The first line contains integer n (1 ≤ n ≤ 100) — the number of elements in the array. The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000) — the array elements.

Output
In the single line print "YES" (without the quotes) if Yaroslav can obtain the array he needs, and "NO" (without the quotes) otherwise.

Note
In the first sample the initial array fits well.
In the second sample Yaroslav can get array: 1, 2, 1. He can swap the last and the second last elements to obtain it.
In the third sample Yarosav can't get the array he needs.


---

## 300A (rating 1100)
**Title:** Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vitaly has an array of n distinct integers. Vitaly wants to divide this array into three non-empty sets so as the following conditions hold:
The product of all numbers in the first set is less than zero ( < 0).
The product of all numbers in the second set is greater than zero ( > 0).
The product of all numbers in the third set is equal to zero.
Each number from the initial array must occur in exactly one set.

Help Vitaly. Divide the given array.

Input
The first line of the input contains integer n (3 ≤ n ≤ 100). The second line contains n space-separated distinct integers a_1, a_2, ..., a_n (|a_i| ≤ 10^(3)) — the array elements.

Output
In the first line print integer n_1 (n_1 > 0) — the number of elements in the first set. Then print n_1 numbers — the elements that got to the first set.
In the next line print integer n_2 (n_2 > 0) — the number of elements in the second set. Then print n_2 numbers — the elements that got to the second set.
In the next line print integer n_3 (n_3 > 0) — the number of elements in the third set. Then print n_3 numbers — the elements that got to the third set.
The printed sets must meet the described conditions. It is guaranteed that the solution exists. If there are several solutions, you are allowed to print any of them.


---

## 312A (rating 1100)
**Title:** Whose sentence is it?
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day, liouzhou_101 got a chat record of Freda and Rainbow. Out of curiosity, he wanted to know which sentences were said by Freda, and which were said by Rainbow. According to his experience, he thought that Freda always said "lala." at the end of her sentences, while Rainbow always said "miao." at the beginning of his sentences. For each sentence in the chat record, help liouzhou_101 find whose sentence it is.

Input
The first line of the input contains an integer n (1 ≤ n ≤ 10), number of sentences in the chat record. Each of the next n lines contains a sentence. A sentence is a string that contains only Latin letters (A-Z, a-z), underline (_), comma (,), point (.) and space ( ). Its length doesn’t exceed 100.

Output
For each sentence, output "Freda's" if the sentence was said by Freda, "Rainbow's" if the sentence was said by Rainbow, or "OMG>.< I don't know!" if liouzhou_101 can’t recognize whose sentence it is. He can’t recognize a sentence if it begins with "miao." and ends with "lala.", or satisfies neither of the conditions.


---

## 313B (rating 1100)
**Title:** Ilya and Queries
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Ilya the Lion wants to help all his friends with passing exams. They need to solve the following problem to pass the IT exam.
You've got string s = s_1s_2... s_n (n is the length of the string), consisting only of characters "." and "#" and m queries. Each query is described by a pair of integers l_i, r_i (1 ≤ l_i < r_i ≤ n). The answer to the query l_i, r_i is the number of such integers i (l_i ≤ i < r_i), that s_i = s_i + 1.
Ilya the Lion wants to help his friends but is there anyone to help him? Help Ilya, solve the problem.

Input
The first line contains string s of length n (2 ≤ n ≤ 10^(5)). It is guaranteed that the given string only consists of characters "." and "#".
The next line contains integer m (1 ≤ m ≤ 10^(5)) — the number of queries. Each of the next m lines contains the description of the corresponding query. The i-th line contains integers l_i, r_i (1 ≤ l_i < r_i ≤ n).

Output
Print m integers — the answers to the queries in the order in which they are given in the input.


---

## 316A1 (rating 1100)
**Title:** Special Task
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Special Agent Smart Beaver works in a secret research department of ABBYY. He's been working there for a long time and is satisfied with his job, as it allows him to eat out in the best restaurants and order the most expensive and exotic wood types there.
The content special agent has got an important task: to get the latest research by British scientists on the English Language. These developments are encoded and stored in a large safe. The Beaver's teeth are strong enough, so the authorities assured that upon arriving at the place the beaver won't have any problems with opening the safe.
And he finishes his aspen sprig and leaves for this important task. Of course, the Beaver arrived at the location without any problems, but alas. He can't open the safe with his strong and big teeth. At this point, the Smart Beaver get a call from the headquarters and learns that opening the safe with the teeth is not necessary, as a reliable source has sent the following information: the safe code consists of digits and has no leading zeroes. There also is a special hint, which can be used to open the safe. The hint is string s with the following structure:
if s_i = "?", then the digit that goes i-th in the safe code can be anything (between 0 to 9, inclusively);
if s_i is a digit (between 0 to 9, inclusively), then it means that there is digit s_i on position i in code;
if the string contains letters from "A" to "J", then all positions with the same letters must contain the same digits and the positions with distinct letters must contain distinct digits.
The length of the safe code coincides with the length of the hint.

For example, hint "?JGJ9" has such matching safe code variants: "51919", "55959", "12329", "93539" and so on, and has wrong variants such as: "56669", "00111", "03539" and "13666".
After receiving such information, the authorities change the plan and ask the special agents to work quietly and gently and not to try to open the safe by mechanical means, and try to find the password using the given hint.
At a special agent school the Smart Beaver was the fastest in his platoon finding codes for such safes, but now he is not in that shape: the years take their toll ... Help him to determine the number of possible variants of the code to the safe, matching the given hint. After receiving this information, and knowing his own speed of entering codes, the Smart Beaver will be able to determine whether he will have time for tonight's show "Beavers are on the trail" on his favorite TV channel, or he should work for a sleepless night...

Input
The first line contains string s — the hint to the safe code. String s consists of the following characters: ?, 0-9, A-J. It is guaranteed that the first character of string s doesn't equal to character 0.
The input limits for scoring 30 points are (subproblem A1):
1 ≤ |s| ≤ 5.

The input limits for scoring 100 points are (subproblems A1+A2):
1 ≤ |s| ≤ 10^(5).

Here |s| means the length of string s.

Output
Print the number of codes that match the given hint.


---

## 331C1 (rating 1100)
**Title:** The Great Julya Calendar
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Yet another Armageddon is coming! This time the culprit is the Julya tribe calendar.
The beavers in this tribe knew math very well. Smart Beaver, an archaeologist, got a sacred plate with a magic integer on it. The translation from Old Beaverish is as follows:
"May the Great Beaver bless you! May your chacres open and may your third eye never turn blind from beholding the Truth! Take the magic number, subtract a digit from it (the digit must occur in the number) and get a new magic number. Repeat this operation until a magic number equals zero. The Earth will stand on Three Beavers for the time, equal to the number of subtractions you perform!"
Distinct subtraction sequences can obviously get you different number of operations. But the Smart Beaver is ready to face the worst and is asking you to count the minimum number of operations he needs to reduce the magic number to zero.

Input
The single line contains the magic integer n, 0 ≤ n.
to get 20 points, you need to solve the problem with constraints: n ≤ 10^(6) (subproblem C1);
to get 40 points, you need to solve the problem with constraints: n ≤ 10^(12) (subproblems C1+C2);
to get 100 points, you need to solve the problem with constraints: n ≤ 10^(18) (subproblems C1+C2+C3).

Output
Print a single integer — the minimum number of subtractions that turns the magic number to a zero.

Note
In the first test sample the minimum number of operations can be reached by the following sequence of subtractions:
24 → 20 → 18 → 10 → 9 → 0


---

## 347B (rating 1100)
**Title:** Fixed Points
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A permutation of length n is an integer sequence such that each integer from 0 to (n - 1) appears exactly once in it. For example, sequence [0, 2, 1] is a permutation of length 3 while both [0, 2, 2] and [1, 2, 3] are not.
A fixed point of a function is a point that is mapped to itself by the function. A permutation can be regarded as a bijective function. We'll get a definition of a fixed point in a permutation. An integer i is a fixed point of permutation a_0, a_1, ..., a_n - 1 if and only if a_i = i. For example, permutation [0, 2, 1] has 1 fixed point and permutation [0, 1, 2] has 3 fixed points.
You are given permutation a. You are allowed to swap two elements of the permutation at most once. Your task is to maximize the number of fixed points in the resulting permutation. Note that you are allowed to make at most one swap operation.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(5)). The second line contains n integers a_0, a_1, ..., a_n - 1 — the given permutation.

Output
Print a single integer — the maximum possible number of fixed points in the permutation after at most one swap operation.


---

## 349A (rating 1100)
**Title:** Cinema Line
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The new "Die Hard" movie has just been released! There are n people at the cinema box office standing in a huge line. Each of them has a single 100, 50 or 25 ruble bill. A "Die Hard" ticket costs 25 rubles. Can the booking clerk sell a ticket to each person and give the change if he initially has no money and sells the tickets strictly in the order people follow in the line?

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the number of people in the line. The next line contains n integers, each of them equals 25, 50 or 100 — the values of the bills the people have. The numbers are given in the order from the beginning of the line (at the box office) to the end of the line.

Output
Print "YES" (without the quotes) if the booking clerk can sell a ticket to each person and give the change. Otherwise print "NO".


---

## 355A (rating 1100)
**Title:** Vasya and Digital Root
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has recently found out what a digital root of a number is and he decided to share his knowledge with you.
Let's assume that S(n) is the sum of digits of number n, for example, S(4098) = 4 + 0 + 9 + 8 = 21. Then the digital root of number n equals to:
dr(n) = S(n), if S(n) < 10;
dr(n) = dr( S(n) ), if S(n) ≥ 10.

For example, dr(4098) = dr(21) = 3.
Vasya is afraid of large numbers, so the numbers he works with are at most 10^(1000). For all such numbers, he has proved that dr(n) = S( S( S( S(n) ) ) ) (n ≤ 10^(1000)).
Now Vasya wants to quickly find numbers with the given digital root. The problem is, he hasn't learned how to do that and he asked you to help him. You task is, given numbers k and d, find the number consisting of exactly k digits (the leading zeroes are not allowed), with digital root equal to d, or else state that such number does not exist.

Input
The first line contains two integers k and d (1 ≤ k ≤ 1000; 0 ≤ d ≤ 9).

Output
In a single line print either any number that meets the requirements (without the leading zeroes) or "No solution" (without the quotes), if the corresponding number does not exist.
The chosen number must consist of exactly k digits. We assume that number 0 doesn't contain any leading zeroes.

Note
For the first test sample dr(5881) = dr(22) = 4.
For the second test sample dr(36172) = dr(19) = dr(10) = 1.


---

## 355B (rating 1100)
**Title:** Vasya and Public Transport
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya often uses public transport. The transport in the city is of two types: trolleys and buses. The city has n buses and m trolleys, the buses are numbered by integers from 1 to n, the trolleys are numbered by integers from 1 to m.
Public transport is not free. There are 4 types of tickets:
A ticket for one ride on some bus or trolley. It costs c_1 burles;
A ticket for an unlimited number of rides on some bus or on some trolley. It costs c_2 burles;
A ticket for an unlimited number of rides on all buses or all trolleys. It costs c_3 burles;
A ticket for an unlimited number of rides on all buses and trolleys. It costs c_4 burles.

Vasya knows for sure the number of rides he is going to make and the transport he is going to use. He asked you for help to find the minimum sum of burles he will have to spend on the tickets.

Input
The first line contains four integers c_1, c_2, c_3, c_4 (1 ≤ c_1, c_2, c_3, c_4 ≤ 1000) — the costs of the tickets.
The second line contains two integers n and m (1 ≤ n, m ≤ 1000) — the number of buses and trolleys Vasya is going to use.
The third line contains n integers a_i (0 ≤ a_i ≤ 1000) — the number of times Vasya is going to use the bus number i.
The fourth line contains m integers b_i (0 ≤ b_i ≤ 1000) — the number of times Vasya is going to use the trolley number i.

Output
Print a single number — the minimum sum of burles Vasya will have to spend on the tickets.

Note
In the first sample the profitable strategy is to buy two tickets of the first type (for the first bus), one ticket of the second type (for the second bus) and one ticket of the third type (for all trolleys). It totals to (2·1) + 3 + 7 = 12 burles.
In the second sample the profitable strategy is to buy one ticket of the fourth type.
In the third sample the profitable strategy is to buy two tickets of the third type: for all buses and for all trolleys.


---

## 362B (rating 1100)
**Title:** Petya and Staircases
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Little boy Petya loves stairs very much. But he is bored from simple going up and down them — he loves jumping over several stairs at a time. As he stands on some stair, he can either jump to the next one or jump over one or two stairs at a time. But some stairs are too dirty and Petya doesn't want to step on them.
Now Petya is on the first stair of the staircase, consisting of n stairs. He also knows the numbers of the dirty stairs of this staircase. Help Petya find out if he can jump through the entire staircase and reach the last stair number n without touching a dirty stair once.
One has to note that anyway Petya should step on the first and last stairs, so if the first or the last stair is dirty, then Petya cannot choose a path with clean steps only.

Input
The first line contains two integers n and m (1 ≤ n ≤ 10^(9), 0 ≤ m ≤ 3000) — the number of stairs in the staircase and the number of dirty stairs, correspondingly. The second line contains m different space-separated integers d_1, d_2, ..., d_m (1 ≤ d_i ≤ n) — the numbers of the dirty stairs (in an arbitrary order).

Output
Print "YES" if Petya can reach stair number n, stepping only on the clean stairs. Otherwise print "NO".


---

## 363B (rating 1100)
**Title:** Fence
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

There is a fence in front of Polycarpus's home. The fence consists of n planks of the same width which go one after another from left to right. The height of the i-th plank is h_i meters, distinct planks can have distinct heights.
[img] Fence for n = 7 and h = [1, 2, 6, 1, 1, 7, 1] Polycarpus has bought a posh piano and is thinking about how to get it into the house. In order to carry out his plan, he needs to take exactly k consecutive planks from the fence. Higher planks are harder to tear off the fence, so Polycarpus wants to find such k consecutive planks that the sum of their heights is minimal possible.
Write the program that finds the indexes of k consecutive planks with minimal total height. Pay attention, the fence is not around Polycarpus's home, it is in front of home (in other words, the fence isn't cyclic).

Input
The first line of the input contains integers n and k (1 ≤ n ≤ 1.5·10^(5), 1 ≤ k ≤ n) — the number of planks in the fence and the width of the hole for the piano. The second line contains the sequence of integers h_1, h_2, ..., h_n (1 ≤ h_i ≤ 100), where h_i is the height of the i-th plank of the fence.

Output
Print such integer j that the sum of the heights of planks j, j + 1, ..., j + k - 1 is the minimum possible. If there are multiple such j's, print any of them.

Note
In the sample, your task is to find three consecutive planks with the minimum sum of heights. In the given case three planks with indexes 3, 4 and 5 have the required attribute, their total height is 8.


---

## 365A (rating 1100)
**Title:** Good Number
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Let's call a number k-good if it contains all digits not exceeding k (0, ..., k). You've got a number k and an array a containing n numbers. Find out how many k-good numbers are in a (count each number every time it occurs in array a).

Input
The first line contains integers n and k (1 ≤ n ≤ 100, 0 ≤ k ≤ 9). The i-th of the following n lines contains integer a_i without leading zeroes (1 ≤ a_i ≤ 10^(9)).

Output
Print a single integer — the number of k-good numbers in a.


---

## 365B (rating 1100)
**Title:** The Fibonacci Segment
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You have array a_1, a_2, ..., a_n. Segment [l, r] (1 ≤ l ≤ r ≤ n) is good if a_i = a_i - 1 + a_i - 2, for all i (l + 2 ≤ i ≤ r).
Let's define len([l, r]) = r - l + 1, len([l, r]) is the length of the segment [l, r]. Segment [l_1, r_1], is longer than segment [l_2, r_2], if len([l_1, r_1]) > len([l_2, r_2]).
Your task is to find a good segment of the maximum length in array a. Note that a segment of length 1 or 2 is always good.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(5)) — the number of elements in the array. The second line contains integers: a_1, a_2, ..., a_n (0 ≤ a_i ≤ 10^(9)).

Output
Print the length of the longest good segment in array a.


---

## 366A (rating 1100)
**Title:** Dima and Guards
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Nothing has changed since the last round. Dima and Inna still love each other and want to be together. They've made a deal with Seryozha and now they need to make a deal with the dorm guards...
There are four guardposts in Dima's dorm. Each post contains two guards (in Russia they are usually elderly women). You can bribe a guard by a chocolate bar or a box of juice. For each guard you know the minimum price of the chocolate bar she can accept as a gift and the minimum price of the box of juice she can accept as a gift. If a chocolate bar for some guard costs less than the minimum chocolate bar price for this guard is, or if a box of juice for some guard costs less than the minimum box of juice price for this guard is, then the guard doesn't accept such a gift.
In order to pass through a guardpost, one needs to bribe both guards.
The shop has an unlimited amount of juice and chocolate of any price starting with 1. Dima wants to choose some guardpost, buy one gift for each guard from the guardpost and spend exactly n rubles on it.
Help him choose a post through which he can safely sneak Inna or otherwise say that this is impossible. Mind you, Inna would be very sorry to hear that!

Input
The first line of the input contains integer n (1 ≤ n ≤ 10^(5)) — the money Dima wants to spend. Then follow four lines describing the guardposts. Each line contains four integers a, b, c, d (1 ≤ a, b, c, d ≤ 10^(5)) — the minimum price of the chocolate and the minimum price of the juice for the first guard and the minimum price of the chocolate and the minimum price of the juice for the second guard, correspondingly.

Output
In a single line of the output print three space-separated integers: the number of the guardpost, the cost of the first present and the cost of the second present. If there is no guardpost Dima can sneak Inna through at such conditions, print -1 in a single line.
The guardposts are numbered from 1 to 4 according to the order given in the input.
If there are multiple solutions, you can print any of them.

Note
Explanation of the first example.
The only way to spend 10 rubles to buy the gifts that won't be less than the minimum prices is to buy two 5 ruble chocolates to both guards from the first guardpost.
Explanation of the second example.
Dima needs 12 rubles for the first guardpost, 14 for the second one, 16 for the fourth one. So the only guardpost we can sneak through is the third one. So, Dima can buy 4 ruble chocolate for the first guard and 6 ruble juice of the second guard.


---

## 368B (rating 1100)
**Title:** Sereja and Suffixes
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Sereja has an array a, consisting of n integers a_1, a_2, ..., a_n. The boy cannot sit and do nothing, he decided to study an array. Sereja took a piece of paper and wrote out m integers l_1, l_2, ..., l_m (1 ≤ l_i ≤ n). For each number l_i he wants to know how many distinct numbers are staying on the positions l_i, l_i + 1, ..., n. Formally, he want to find the number of distinct numbers among a_l_i, a_l_i + 1, ..., a_n.?
Sereja wrote out the necessary array elements but the array was so large and the boy was so pressed for time. Help him, find the answer for the described question for each l_i.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 10^(5)). The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)) — the array elements.
Next m lines contain integers l_1, l_2, ..., l_m. The i-th line contains integer l_i (1 ≤ l_i ≤ n).

Output
Print m lines — on the i-th line print the answer to the number l_i.


---

## 370A (rating 1100)
**Title:** Rook, Bishop and King
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya is learning to play chess. He has already learned how to move a king, a rook and a bishop. Let us remind you the rules of moving chess pieces. A chessboard is 64 square fields organized into an 8 × 8 table. A field is represented by a pair of integers (r, c) — the number of the row and the number of the column (in a classical game the columns are traditionally indexed by letters). Each chess piece takes up exactly one field. To make a move is to move a chess piece, the pieces move by the following rules:
A rook moves any number of fields horizontally or vertically.
A bishop moves any number of fields diagonally.
A king moves one field in any direction — horizontally, vertically or diagonally.

[img] The pieces move like that Petya is thinking about the following problem: what minimum number of moves is needed for each of these pieces to move from field (r_1, c_1) to field (r_2, c_2)? At that, we assume that there are no more pieces besides this one on the board. Help him solve this problem.

Input
The input contains four integers r_1, c_1, r_2, c_2 (1 ≤ r_1, c_1, r_2, c_2 ≤ 8) — the coordinates of the starting and the final field. The starting field doesn't coincide with the final one.
You can assume that the chessboard rows are numbered from top to bottom 1 through 8, and the columns are numbered from left to right 1 through 8.

Output
Print three space-separated integers: the minimum number of moves the rook, the bishop and the king (in this order) is needed to move from field (r_1, c_1) to field (r_2, c_2). If a piece cannot make such a move, print a 0 instead of the corresponding number.


---

## 381B (rating 1100)
**Title:** Sereja and Stairs
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Sereja loves integer sequences very much. He especially likes stairs.
Sequence a_1, a_2, ..., a_|a| (|a| is the length of the sequence) is stairs if there is such index i (1 ≤ i ≤ |a|), that the following condition is met:
a_1 < a_2 < ... < a_i - 1 < a_i > a_i + 1 > ... > a_|a| - 1 > a_|a|.For example, sequences [1, 2, 3, 2] and [4, 2] are stairs and sequence [3, 1, 2] isn't.
Sereja has m cards with numbers. He wants to put some cards on the table in a row to get a stair sequence. What maximum number of cards can he put on the table?

Input
The first line contains integer m (1 ≤ m ≤ 10^(5)) — the number of Sereja's cards. The second line contains m integers b_i (1 ≤ b_i ≤ 5000) — the numbers on the Sereja's cards.

Output
In the first line print the number of cards you can put on the table. In the second line print the resulting stairs.


---

## 382A (rating 1100)
**Title:** Ksenia and Pan Scales
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Ksenia has ordinary pan scales and several weights of an equal mass. Ksenia has already put some weights on the scales, while other weights are untouched. Ksenia is now wondering whether it is possible to put all the remaining weights on the scales so that the scales were in equilibrium.
The scales is in equilibrium if the total sum of weights on the left pan is equal to the total sum of weights on the right pan.

Input
The first line has a non-empty sequence of characters describing the scales. In this sequence, an uppercase English letter indicates a weight, and the symbol "|" indicates the delimiter (the character occurs in the sequence exactly once). All weights that are recorded in the sequence before the delimiter are initially on the left pan of the scale. All weights that are recorded in the sequence after the delimiter are initially on the right pan of the scale.
The second line contains a non-empty sequence containing uppercase English letters. Each letter indicates a weight which is not used yet.
It is guaranteed that all the English letters in the input data are different. It is guaranteed that the input does not contain any extra characters.

Output
If you cannot put all the weights on the scales so that the scales were in equilibrium, print string "Impossible". Otherwise, print the description of the resulting scales, copy the format of the input.
If there are multiple answers, print any of them.


---

## 389B (rating 1100)
**Title:** Fox and Cross
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Fox Ciel has a board with n rows and n columns. So, the board consists of n × n cells. Each cell contains either a symbol '.', or a symbol '#'.
A cross on the board is a connected set of exactly five cells of the board that looks like a cross. The picture below shows how it looks.
[img]Ciel wants to draw several (may be zero) crosses on the board. Each cross must cover exactly five cells with symbols '#', and any cell with symbol '#' must belong to some cross. No two crosses can share a cell.
Please, tell Ciel if she can draw the crosses in the described way.

Input
The first line contains an integer n (3 ≤ n ≤ 100) — the size of the board.
Each of the next n lines describes one row of the board. The i-th line describes the i-th row of the board and consists of n characters. Each character is either a symbol '.', or a symbol '#'.

Output
Output a single line with "YES" if Ciel can draw the crosses in the described way. Otherwise output a single line with "NO".

Note
In example 1, you can draw two crosses. The picture below shows what they look like.
[img]In example 2, the board contains 16 cells with '#', but each cross contains 5. Since 16 is not a multiple of 5, so it's impossible to cover all.


---

## 402A (rating 1100)
**Title:** Nuts
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You have a nuts and lots of boxes. The boxes have a wonderful feature: if you put x (x ≥ 0) divisors (the spacial bars that can divide a box) to it, you get a box, divided into x + 1 sections.
You are minimalist. Therefore, on the one hand, you are against dividing some box into more than k sections. On the other hand, you are against putting more than v nuts into some section of the box. What is the minimum number of boxes you have to use if you want to put all the nuts in boxes, and you have b divisors?
Please note that you need to minimize the number of used boxes, not sections. You do not have to minimize the number of used divisors.

Input
The first line contains four space-separated integers k, a, b, v (2 ≤ k ≤ 1000; 1 ≤ a, b, v ≤ 1000) — the maximum number of sections in the box, the number of nuts, the number of divisors and the capacity of each section of the box.

Output
Print a single integer — the answer to the problem.

Note
In the first sample you can act like this:
Put two divisors to the first box. Now the first box has three sections and we can put three nuts into each section. Overall, the first box will have nine nuts.
Do not put any divisors into the second box. Thus, the second box has one section for the last nut.

In the end we've put all the ten nuts into boxes.
The second sample is different as we have exactly one divisor and we put it to the first box. The next two boxes will have one section each.


---

## 405B (rating 1100)
**Title:** Domino Effect
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Chris knows there's no fun in playing dominoes, he thinks it's too random and doesn't require skill. Instead, he decided to play with the dominoes and make a "domino show".
Chris arranges n dominoes in a line, placing each piece vertically upright. In the beginning, he simultaneously pushes some of the dominoes either to the left or to the right. However, somewhere between every two dominoes pushed in the same direction there is at least one domino pushed in the opposite direction.
After each second, each domino that is falling to the left pushes the adjacent domino on the left. Similarly, the dominoes falling to the right push their adjacent dominoes standing on the right. When a vertical domino has dominoes falling on it from both sides, it stays still due to the balance of the forces. The figure shows one possible example of the process.
[img] Given the initial directions Chris has pushed the dominoes, find the number of the dominoes left standing vertically at the end of the process!

Input
The first line contains a single integer n (1 ≤ n ≤ 3000), the number of the dominoes in the line. The next line contains a character string s of length n. The i-th character of the string s_i is equal to
"L", if the i-th domino has been pushed to the left;
"R", if the i-th domino has been pushed to the right;
".", if the i-th domino has not been pushed.

It is guaranteed that if s_i = s_j = "L" and i < j, then there exists such k that i < k < j and s_k = "R"; if s_i = s_j = "R" and i < j, then there exists such k that i < k < j and s_k = "L".

Output
Output a single integer, the number of the dominoes that remain vertical at the end of the process.

Note
The first example case is shown on the figure. The four pieces that remain standing vertically are highlighted with orange.
In the second example case, all pieces fall down since the first piece topples all the other pieces.
In the last example case, a single piece has not been pushed in either direction.


---

## 427B (rating 1100)
**Title:** Prison Transfer
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The prison of your city has n prisoners. As the prison can't accommodate all of them, the city mayor has decided to transfer c of the prisoners to a prison located in another city.
For this reason, he made the n prisoners to stand in a line, with a number written on their chests. The number is the severity of the crime he/she has committed. The greater the number, the more severe his/her crime was.
Then, the mayor told you to choose the c prisoners, who will be transferred to the other prison. He also imposed two conditions. They are,
The chosen c prisoners has to form a contiguous segment of prisoners.
Any of the chosen prisoner's crime level should not be greater then t. Because, that will make the prisoner a severe criminal and the mayor doesn't want to take the risk of his running away during the transfer.

Find the number of ways you can choose the c prisoners.

Input
The first line of input will contain three space separated integers n (1 ≤ n ≤ 2·10^(5)), t (0 ≤ t ≤ 10^(9)) and c (1 ≤ c ≤ n). The next line will contain n space separated integers, the i^(th) integer is the severity i^(th) prisoner's crime. The value of crime severities will be non-negative and will not exceed 10^(9).

Output
Print a single integer — the number of ways you can choose the c prisoners.


---

## 433A (rating 1100)
**Title:** Kitahara Haruki's Gift
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Kitahara Haruki has bought n apples for Touma Kazusa and Ogiso Setsuna. Now he wants to divide all the apples between the friends.
Each apple weights 100 grams or 200 grams. Of course Kitahara Haruki doesn't want to offend any of his friend. Therefore the total weight of the apples given to Touma Kazusa must be equal to the total weight of the apples given to Ogiso Setsuna.
But unfortunately Kitahara Haruki doesn't have a knife right now, so he cannot split any apple into some parts. Please, tell him: is it possible to divide all the apples in a fair way between his friends?

Input
The first line contains an integer n (1 ≤ n ≤ 100) — the number of apples. The second line contains n integers w_1, w_2, ..., w_n (w_i = 100 or w_i = 200), where w_i is the weight of the i-th apple.

Output
In a single line print "YES" (without the quotes) if it is possible to divide all the apples between his friends. Otherwise print "NO" (without the quotes).

Note
In the first test sample Kitahara Haruki can give the first and the last apple to Ogiso Setsuna and the middle apple to Touma Kazusa.


---

## 456A (rating 1100)
**Title:** Laptops
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

One day Dima and Alex had an argument about the price and quality of laptops. Dima thinks that the more expensive a laptop is, the better it is. Alex disagrees. Alex thinks that there are two laptops, such that the price of the first laptop is less (strictly smaller) than the price of the second laptop but the quality of the first laptop is higher (strictly greater) than the quality of the second laptop.
Please, check the guess of Alex. You are given descriptions of n laptops. Determine whether two described above laptops exist.

Input
The first line contains an integer n (1 ≤ n ≤ 10^(5)) — the number of laptops.
Next n lines contain two integers each, a_i and b_i (1 ≤ a_i, b_i ≤ n), where a_i is the price of the i-th laptop, and b_i is the number that represents the quality of the i-th laptop (the larger the number is, the higher is the quality).
All a_i are distinct. All b_i are distinct.

Output
If Alex is correct, print "Happy Alex", otherwise print "Poor Alex" (without the quotes).


---

## 463B (rating 1100)
**Title:** Caisa and Pylons
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Caisa solved the problem with the sugar and now he is on the way back to home.
Caisa is playing a mobile game during his path. There are (n + 1) pylons numbered from 0 to n in this game. The pylon with number 0 has zero height, the pylon with number i (i > 0) has height h_i. The goal of the game is to reach n-th pylon, and the only move the player can do is to jump from the current pylon (let's denote its number as k) to the next one (its number will be k + 1). When the player have made such a move, its energy increases by h_k - h_k + 1 (if this value is negative the player loses energy). The player must have non-negative amount of energy at any moment of the time.
Initially Caisa stand at 0 pylon and has 0 energy. The game provides a special opportunity: one can pay a single dollar and increase the height of anyone pylon by one. Caisa may use that opportunity several times, but he doesn't want to spend too much money. What is the minimal amount of money he must paid to reach the goal of the game?

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)). The next line contains n integers h_1, h_2, ..., h_n (1 ≤ h_i ≤ 10^(5)) representing the heights of the pylons.

Output
Print a single number representing the minimum number of dollars paid by Caisa.

Note
In the first sample he can pay 4 dollars and increase the height of pylon with number 0 by 4 units. Then he can safely pass to the last pylon.


---

## 467B (rating 1100)
**Title:** Fedor and New Game
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

After you had helped George and Alex to move in the dorm, they went to help their friend Fedor play a new computer game «Call of Soldiers 3».
The game has (m + 1) players and n types of soldiers in total. Players «Call of Soldiers 3» are numbered form 1 to (m + 1). Types of soldiers are numbered from 0 to n - 1. Each player has an army. Army of the i-th player can be described by non-negative integer x_i. Consider binary representation of x_i: if the j-th bit of number x_i equal to one, then the army of the i-th player has soldiers of the j-th type.
Fedor is the (m + 1)-th player of the game. He assume that two players can become friends if their armies differ in at most k types of soldiers (in other words, binary representations of the corresponding numbers differ in at most k bits). Help Fedor and count how many players can become his friends.

Input
The first line contains three integers n, m, k (1 ≤ k ≤ n ≤ 20; 1 ≤ m ≤ 1000).
The i-th of the next (m + 1) lines contains a single integer x_i (1 ≤ x_i ≤ 2^(n) - 1), that describes the i-th player's army. We remind you that Fedor is the (m + 1)-th player.

Output
Print a single integer — the number of Fedor's potential friends.


---

## 471A (rating 1100)
**Title:** MUH and Sticks
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Two polar bears Menshykov and Uslada from the St.Petersburg zoo and elephant Horace from the Kiev zoo got six sticks to play with and assess the animals' creativity. Menshykov, Uslada and Horace decided to make either an elephant or a bear from those sticks. They can make an animal from sticks in the following way:
Four sticks represent the animal's legs, these sticks should have the same length.
Two remaining sticks represent the animal's head and body. The bear's head stick must be shorter than the body stick. The elephant, however, has a long trunk, so his head stick must be as long as the body stick. Note that there are no limits on the relations between the leg sticks and the head and body sticks.

Your task is to find out which animal can be made from the given stick set. The zoo keeper wants the sticks back after the game, so they must never be broken, even bears understand it.

Input
The single line contains six space-separated integers l_i (1 ≤ l_i ≤ 9) — the lengths of the six sticks. It is guaranteed that the input is such that you cannot make both animals from the sticks.

Output
If you can make a bear from the given set, print string "Bear" (without the quotes). If you can make an elephant, print string "Elephant" (wıthout the quotes). If you can make neither a bear nor an elephant, print string "Alien" (without the quotes).

Note
If you're out of creative ideas, see instructions below which show how to make a bear and an elephant in the first two samples. The stick of length 2 is in red, the sticks of length 4 are in green, the sticks of length 5 are in blue.
[img]


---

## 475A (rating 1100)
**Title:** Bayan Bus
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The final round of Bayan Programming Contest will be held in Tehran, and the participants will be carried around with a yellow bus. The bus has 34 passenger seats: 4 seats in the last row and 3 seats in remaining rows.
[img] The event coordinator has a list of k participants who should be picked up at the airport. When a participant gets on the bus, he will sit in the last row with an empty seat. If there is more than one empty seat in that row, he will take the leftmost one.
In order to keep track of the people who are on the bus, the event coordinator needs a figure showing which seats are going to be taken by k participants. Your task is to draw the figure representing occupied seats.

Input
The only line of input contains integer k, (0 ≤ k ≤ 34), denoting the number of participants.

Output
Print the figure of a bus with k passengers as described in sample tests. Character '#' denotes an empty seat, while 'O' denotes a taken seat. 'D' is the bus driver and other characters in the output are for the purpose of beautifying the figure. Strictly follow the sample test cases output format. Print exactly six lines. Do not output extra space or other characters.


---

## 478A (rating 1100)
**Title:** Initial Bet
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

There are five people playing a game called "Generosity". Each person gives some non-zero number of coins b as an initial bet. After all players make their bets of b coins, the following operation is repeated for several times: a coin is passed from one player to some other player.
Your task is to write a program that can, given the number of coins each player has at the end of the game, determine the size b of the initial bet or find out that such outcome of the game cannot be obtained for any positive number of coins b in the initial bet.

Input
The input consists of a single line containing five integers c_1, c_2, c_3, c_4 and c_5 — the number of coins that the first, second, third, fourth and fifth players respectively have at the end of the game (0 ≤ c_1, c_2, c_3, c_4, c_5 ≤ 100).

Output
Print the only line containing a single positive integer b — the number of coins in the initial bet of each player. If there is no such value of b, then print the only value "-1" (quotes for clarity).

Note
In the first sample the following sequence of operations is possible:
One coin is passed from the fourth player to the second player;
One coin is passed from the fourth player to the fifth player;
One coin is passed from the first player to the third player;
One coin is passed from the fourth player to the second player.


---

## 483A (rating 1100)
**Title:** Counterexample 
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Your friend has recently learned about coprime numbers. A pair of numbers {a, b} is called coprime if the maximum number that divides both a and b is equal to one.
Your friend often comes up with different statements. He has recently supposed that if the pair (a, b) is coprime and the pair (b, c) is coprime, then the pair (a, c) is coprime.
You want to find a counterexample for your friend's statement. Therefore, your task is to find three distinct numbers (a, b, c), for which the statement is false, and the numbers meet the condition l ≤ a < b < c ≤ r.
More specifically, you need to find three numbers (a, b, c), such that l ≤ a < b < c ≤ r, pairs (a, b) and (b, c) are coprime, and pair (a, c) is not coprime.

Input
The single line contains two positive space-separated integers l, r (1 ≤ l ≤ r ≤ 10^(18); r - l ≤ 50).

Output
Print three positive space-separated integers a, b, c — three distinct numbers (a, b, c) that form the counterexample. If there are several solutions, you are allowed to print any of them. The numbers must be printed in ascending order.
If the counterexample does not exist, print the single number -1.

Note
In the first sample pair (2, 4) is not coprime and pairs (2, 3) and (3, 4) are.
In the second sample you cannot form a group of three distinct integers, so the answer is -1.
In the third sample it is easy to see that numbers 900000000000000009 and 900000000000000021 are divisible by three.


---

## 488A (rating 1100)
**Title:** Giga Tower
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Giga Tower is the tallest and deepest building in Cyberland. There are 17 777 777 777 floors, numbered from - 8 888 888 888 to 8 888 888 888. In particular, there is floor 0 between floor - 1 and floor 1. Every day, thousands of tourists come to this place to enjoy the wonderful view.
In Cyberland, it is believed that the number "8" is a lucky number (that's why Giga Tower has 8 888 888 888 floors above the ground), and, an integer is lucky, if and only if its decimal notation contains at least one digit "8". For example, 8, - 180, 808 are all lucky while 42, - 10 are not. In the Giga Tower, if you write code at a floor with lucky floor number, good luck will always be with you (Well, this round is #278, also lucky, huh?).
Tourist Henry goes to the tower to seek good luck. Now he is at the floor numbered a. He wants to find the minimum positive integer b, such that, if he walks b floors higher, he will arrive at a floor with a lucky number.

Input
The only line of input contains an integer a ( - 10^(9) ≤ a ≤ 10^(9)).

Output
Print the minimum b in a line.

Note
For the first sample, he has to arrive at the floor numbered 180.
For the second sample, he will arrive at 8.
Note that b should be positive, so the answer for the third sample is 10, not 0.


---

## 495A (rating 1100)
**Title:** Digital Counter
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Malek lives in an apartment block with 100 floors numbered from 0 to 99. The apartment has an elevator with a digital counter showing the floor that the elevator is currently on. The elevator shows each digit of a number with 7 light sticks by turning them on or off. The picture below shows how the elevator shows each digit.
[img]One day when Malek wanted to go from floor 88 to floor 0 using the elevator he noticed that the counter shows number 89 instead of 88. Then when the elevator started moving the number on the counter changed to 87. After a little thinking Malek came to the conclusion that there is only one explanation for this: One of the sticks of the counter was broken. Later that day Malek was thinking about the broken stick and suddenly he came up with the following problem.
Suppose the digital counter is showing number n. Malek calls an integer x (0 ≤ x ≤ 99) good if it's possible that the digital counter was supposed to show x but because of some(possibly none) broken sticks it's showing n instead. Malek wants to know number of good integers for a specific n. So you must write a program that calculates this number. Please note that the counter always shows two digits.

Input
The only line of input contains exactly two digits representing number n (0 ≤ n ≤ 99). Note that n may have a leading zero.

Output
In the only line of the output print the number of good integers.

Note
In the first sample the counter may be supposed to show 88 or 89.
In the second sample the good integers are 00, 08, 80 and 88.
In the third sample the good integers are 03, 08, 09, 33, 38, 39, 73, 78, 79, 83, 88, 89, 93, 98, 99.


---

## 501B (rating 1100)
**Title:** Misha and Changing Handles
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Misha hacked the Codeforces site. Then he decided to let all the users change their handles. A user can now change his handle any number of times. But each new handle must not be equal to any handle that is already used or that was used at some point.
Misha has a list of handle change requests. After completing the requests he wants to understand the relation between the original and the new handles of the users. Help him to do that.

Input
The first line contains integer q (1 ≤ q ≤ 1000), the number of handle change requests.
Next q lines contain the descriptions of the requests, one per line.
Each query consists of two non-empty strings old and new, separated by a space. The strings consist of lowercase and uppercase Latin letters and digits. Strings old and new are distinct. The lengths of the strings do not exceed 20.
The requests are given chronologically. In other words, by the moment of a query there is a single person with handle old, and handle new is not used and has not been used by anyone.

Output
In the first line output the integer n — the number of users that changed their handles at least once.
In the next n lines print the mapping between the old and the new handles of the users. Each of them must contain two strings, old and new, separated by a space, meaning that before the user had handle old, and after all the requests are completed, his handle is new. You may output lines in any order.
Each user who changes the handle must occur exactly once in this description.


---

## 505A (rating 1100)
**Title:** Mr. Kitayuta's Gift
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Mr. Kitayuta has kindly given you a string s consisting of lowercase English letters. You are asked to insert exactly one lowercase English letter into s to make it a palindrome. A palindrome is a string that reads the same forward and backward. For example, "noon", "testset" and "a" are all palindromes, while "test" and "kitayuta" are not.
You can choose any lowercase English letter, and insert it to any position of s, possibly to the beginning or the end of s. You have to insert a letter even if the given string is already a palindrome.
If it is possible to insert one lowercase English letter into s so that the resulting string will be a palindrome, print the string after the insertion. Otherwise, print "NA" (without quotes, case-sensitive). In case there is more than one palindrome that can be obtained, you are allowed to print any of them.

Input
The only line of the input contains a string s (1 ≤ |s| ≤ 10). Each character in s is a lowercase English letter.

Output
If it is possible to turn s into a palindrome by inserting one lowercase English letter, print the resulting string in a single line. Otherwise, print "NA" (without quotes, case-sensitive). In case there is more than one solution, any of them will be accepted.

Note
For the first sample, insert 'r' to the end of "revive" to obtain a palindrome "reviver".
For the second sample, there is more than one solution. For example, "eve" will also be accepted.
For the third sample, it is not possible to turn "kitayuta" into a palindrome by just inserting one letter.


---

## 508A (rating 1100)
**Title:** Pasha and Pixels
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Pasha loves his phone and also putting his hair up... But the hair is now irrelevant.
Pasha has installed a new game to his phone. The goal of the game is following. There is a rectangular field consisting of n row with m pixels in each row. Initially, all the pixels are colored white. In one move, Pasha can choose any pixel and color it black. In particular, he can choose the pixel that is already black, then after the boy's move the pixel does not change, that is, it remains black. Pasha loses the game when a 2 × 2 square consisting of black pixels is formed.
Pasha has made a plan of k moves, according to which he will paint pixels. Each turn in his plan is represented as a pair of numbers i and j, denoting respectively the row and the column of the pixel to be colored on the current move.
Determine whether Pasha loses if he acts in accordance with his plan, and if he does, on what move the 2 × 2 square consisting of black pixels is formed.

Input
The first line of the input contains three integers n, m, k (1 ≤ n, m ≤ 1000, 1 ≤ k ≤ 10^(5)) — the number of rows, the number of columns and the number of moves that Pasha is going to perform.
The next k lines contain Pasha's moves in the order he makes them. Each line contains two integers i and j (1 ≤ i ≤ n, 1 ≤ j ≤ m), representing the row number and column number of the pixel that was painted during a move.

Output
If Pasha loses, print the number of the move when the 2 × 2 square consisting of black pixels is formed.
If Pasha doesn't lose, that is, no 2 × 2 square consisting of black pixels is formed during the given k moves, print 0.


---

## 519B (rating 1100)
**Title:** A and B and Compilation Errors
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A and B are preparing themselves for programming contests.
B loves to debug his code. But before he runs the solution and starts debugging, he has to first compile the code.
Initially, the compiler displayed n compilation errors, each of them is represented as a positive integer. After some effort, B managed to fix some mistake and then another one mistake.
However, despite the fact that B is sure that he corrected the two errors, he can not understand exactly what compilation errors disappeared — the compiler of the language which B uses shows errors in the new order every time! B is sure that unlike many other programming languages, compilation errors for his programming language do not depend on each other, that is, if you correct one error, the set of other error does not change.
Can you help B find out exactly what two errors he corrected?

Input
The first line of the input contains integer n (3 ≤ n ≤ 10^(5)) — the initial number of compilation errors.
The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)) — the errors the compiler displayed for the first time.
The third line contains n - 1 space-separated integers b_1, b_2, ..., b_n - 1 — the errors displayed at the second compilation. It is guaranteed that the sequence in the third line contains all numbers of the second string except for exactly one.
The fourth line contains n - 2 space-separated integers с_1, с_2, ..., с_n - 2 — the errors displayed at the third compilation. It is guaranteed that the sequence in the fourth line contains all numbers of the third line except for exactly one.

Output
Print two numbers on a single line: the numbers of the compilation errors that disappeared after B made the first and the second correction, respectively.

Note
In the first test sample B first corrects the error number 8, then the error number 123.
In the second test sample B first corrects the error number 1, then the error number 3. Note that if there are multiple errors with the same number, B can correct only one of them in one step.


---

## 522B (rating 1100)
**Title:** Photo to Remember
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One day n friends met at a party, they hadn't seen each other for a long time and so they decided to make a group photo together.
Simply speaking, the process of taking photos can be described as follows. On the photo, each photographed friend occupies a rectangle of pixels: the i-th of them occupies the rectangle of width w_i pixels and height h_i pixels. On the group photo everybody stands in a line, thus the minimum pixel size of the photo including all the photographed friends, is W × H, where W is the total sum of all widths and H is the maximum height of all the photographed friends.
As is usually the case, the friends made n photos — the j-th (1 ≤ j ≤ n) photo had everybody except for the j-th friend as he was the photographer.
Print the minimum size of each made photo in pixels.

Input
The first line contains integer n (2 ≤ n ≤ 200 000) — the number of friends.
Then n lines follow: the i-th line contains information about the i-th friend. The line contains a pair of integers w_i, h_i (1 ≤ w_i ≤ 10, 1 ≤ h_i ≤ 1000) — the width and height in pixels of the corresponding rectangle.

Output
Print n space-separated numbers b_1, b_2, ..., b_n, where b_i — the total number of pixels on the minimum photo containing all friends expect for the i-th one.


---

## 525A (rating 1100)
**Title:** Vitaliy and Pie
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

After a hard day Vitaly got very hungry and he wants to eat his favorite potato pie. But it's not that simple. Vitaly is in the first room of the house with n room located in a line and numbered starting from one from left to right. You can go from the first room to the second room, from the second room to the third room and so on — you can go from the (n - 1)-th room to the n-th room. Thus, you can go to room x only from room x - 1.
The potato pie is located in the n-th room and Vitaly needs to go there.
Each pair of consecutive rooms has a door between them. In order to go to room x from room x - 1, you need to open the door between the rooms with the corresponding key.
In total the house has several types of doors (represented by uppercase Latin letters) and several types of keys (represented by lowercase Latin letters). The key of type t can open the door of type T if and only if t and T are the same letter, written in different cases. For example, key f can open door F.
Each of the first n - 1 rooms contains exactly one key of some type that Vitaly can use to get to next rooms. Once the door is open with some key, Vitaly won't get the key from the keyhole but he will immediately run into the next room. In other words, each key can open no more than one door.
Vitaly realizes that he may end up in some room without the key that opens the door to the next room. Before the start his run for the potato pie Vitaly can buy any number of keys of any type that is guaranteed to get to room n.
Given the plan of the house, Vitaly wants to know what is the minimum number of keys he needs to buy to surely get to the room n, which has a delicious potato pie. Write a program that will help Vitaly find out this number.

Input
The first line of the input contains a positive integer n (2 ≤ n ≤ 10^(5)) — the number of rooms in the house.
The second line of the input contains string s of length 2·n - 2. Let's number the elements of the string from left to right, starting from one.
The odd positions in the given string s contain lowercase Latin letters — the types of the keys that lie in the corresponding rooms. Thus, each odd position i of the given string s contains a lowercase Latin letter — the type of the key that lies in room number (i + 1) / 2.
The even positions in the given string contain uppercase Latin letters — the types of doors between the rooms. Thus, each even position i of the given string s contains an uppercase letter — the type of the door that leads from room i / 2 to room i / 2 + 1.

Output
Print the only integer — the minimum number of keys that Vitaly needs to buy to surely get from room one to room n.


---

## 527A (rating 1100)
**Title:** Playing with Paper
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One day Vasya was sitting on a not so interesting Maths lesson and making an origami from a rectangular a mm × b mm sheet of paper (a > b). Usually the first step in making an origami is making a square piece of paper from the rectangular sheet by folding the sheet along the bisector of the right angle, and cutting the excess part.
[img] After making a paper ship from the square piece, Vasya looked on the remaining (a - b) mm × b mm strip of paper. He got the idea to use this strip of paper in the same way to make an origami, and then use the remainder (if it exists) and so on. At the moment when he is left with a square piece of paper, he will make the last ship from it and stop.
Can you determine how many ships Vasya will make during the lesson?

Input
The first line of the input contains two integers a, b (1 ≤ b < a ≤ 10^(12)) — the sizes of the original sheet of paper.

Output
Print a single integer — the number of ships that Vasya will make.

Note
Pictures to the first and second sample test.
[img]


---

## 534A (rating 1100)
**Title:** Exam
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

An exam for n students will take place in a long and narrow room, so the students will sit in a line in some order. The teacher suspects that students with adjacent numbers (i and i + 1) always studied side by side and became friends and if they take an exam sitting next to each other, they will help each other for sure.
Your task is to choose the maximum number of students and make such an arrangement of students in the room that no two students with adjacent numbers sit side by side.

Input
A single line contains integer n (1 ≤ n ≤ 5000) — the number of students at an exam.

Output
In the first line print integer k — the maximum number of students who can be seated so that no two students with adjacent numbers sit next to each other.
In the second line print k distinct integers a_1, a_2, ..., a_k (1 ≤ a_i ≤ n), where a_i is the number of the student on the i-th position. The students on adjacent positions mustn't have adjacent numbers. Formally, the following should be true: |a_i - a_i + 1| ≠ 1 for all i from 1 to k - 1.
If there are several possible answers, output any of them.


---

## 535B (rating 1100)
**Title:** Tavas and SaDDas
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Once again Tavas started eating coffee mix without water! Keione told him that it smells awful, but he didn't stop doing that. That's why Keione told his smart friend, SaDDas to punish him! SaDDas took Tavas' headphones and told him: "If you solve the following problem, I'll return it to you."
[img] The problem is:
You are given a lucky number n. Lucky numbers are the positive integers whose decimal representations contain only the lucky digits 4 and 7. For example, numbers 47, 744, 4 are lucky and 5, 17, 467 are not.
If we sort all lucky numbers in increasing order, what's the 1-based index of n?
Tavas is not as smart as SaDDas, so he asked you to do him a favor and solve this problem so he can have his headphones back.

Input
The first and only line of input contains a lucky number n (1 ≤ n ≤ 10^(9)).

Output
Print the index of n among all lucky numbers.


---

## 544A (rating 1100)
**Title:** Set of Strings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string q. A sequence of k strings s_1, s_2, ..., s_k is called beautiful, if the concatenation of these strings is string q (formally, s_1 + s_2 + ... + s_k = q) and the first characters of these strings are distinct.
Find any beautiful sequence of strings or determine that the beautiful sequence doesn't exist.

Input
The first line contains a positive integer k (1 ≤ k ≤ 26) — the number of strings that should be in a beautiful sequence.
The second line contains string q, consisting of lowercase Latin letters. The length of the string is within range from 1 to 100, inclusive.

Output
If such sequence doesn't exist, then print in a single line "NO" (without the quotes). Otherwise, print in the first line "YES" (without the quotes) and in the next k lines print the beautiful sequence of strings s_1, s_2, ..., s_k.
If there are multiple possible answers, print any of them.

Note
In the second sample there are two possible answers: {"aaaca", "s"} and {"aaa", "cas"}.


---

## 545B (rating 1100)
**Title:** Equidistant String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Susie loves strings. Today she calculates distances between them. As Susie is a small girl after all, her strings contain only digits zero and one. She uses the definition of Hamming distance:
We will define the distance between two strings s and t of the same length consisting of digits zero and one as the number of positions i, such that s_i isn't equal to t_i.
As besides everything else Susie loves symmetry, she wants to find for two strings s and t of length n such string p of length n, that the distance from p to s was equal to the distance from p to t.
It's time for Susie to go to bed, help her find such string p or state that it is impossible.

Input
The first line contains string s of length n.
The second line contains string t of length n.
The length of string n is within range from 1 to 10^(5). It is guaranteed that both strings contain only digits zero and one.

Output
Print a string of length n, consisting of digits zero and one, that meets the problem statement. If no such string exist, print on a single line "impossible" (without the quotes).
If there are multiple possible answers, print any of them.

Note
In the first sample different answers are possible, namely — 0010, 0011, 0110, 0111, 1000, 1001, 1100, 1101.


---

## 548A (rating 1100)
**Title:** Mike and Fax
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

While Mike was walking in the subway, all the stuff in his back-bag dropped on the ground. There were several fax messages among them. He concatenated these strings in some order and now he has string s.
[img] He is not sure if this is his own back-bag or someone else's. He remembered that there were exactly k messages in his own bag, each was a palindrome string and all those strings had the same length.
He asked you to help him and tell him if he has worn his own back-bag. Check if the given string s is a concatenation of k palindromes of the same length.

Input
The first line of input contains string s containing lowercase English letters (1 ≤ |s| ≤ 1000).
The second line contains integer k (1 ≤ k ≤ 1000).

Output
Print "YES"(without quotes) if he has worn his own back-bag or "NO"(without quotes) otherwise.

Note
Palindrome is a string reading the same forward and backward.
In the second sample, the faxes in his back-bag can be "saddas" and "tavvat".


---

## 556B (rating 1100)
**Title:** Case of Fake Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrewid the Android is a galaxy-famous detective. He is now investigating a case of frauds who make fake copies of the famous Stolp's gears, puzzles that are as famous as the Rubik's cube once was.
Its most important components are a button and a line of n similar gears. Each gear has n teeth containing all numbers from 0 to n - 1 in the counter-clockwise order. When you push a button, the first gear rotates clockwise, then the second gear rotates counter-clockwise, the the third gear rotates clockwise an so on.
Besides, each gear has exactly one active tooth. When a gear turns, a new active tooth is the one following after the current active tooth according to the direction of the rotation. For example, if n = 5, and the active tooth is the one containing number 0, then clockwise rotation makes the tooth with number 1 active, or the counter-clockwise rotating makes the tooth number 4 active.
Andrewid remembers that the real puzzle has the following property: you can push the button multiple times in such a way that in the end the numbers on the active teeth of the gears from first to last form sequence 0, 1, 2, ..., n - 1. Write a program that determines whether the given puzzle is real or fake.

Input
The first line contains integer n (1 ≤ n ≤ 1000) — the number of gears.
The second line contains n digits a_1, a_2, ..., a_n (0 ≤ a_i ≤ n - 1) — the sequence of active teeth: the active tooth of the i-th gear contains number a_i.

Output
In a single line print "Yes" (without the quotes), if the given Stolp's gears puzzle is real, and "No" (without the quotes) otherwise.

Note
In the first sample test when you push the button for the first time, the sequence of active teeth will be 2 2 1, when you push it for the second time, you get 0 1 2.


---

## 557A (rating 1100)
**Title:** Ilya and Diplomas
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Soon a school Olympiad in Informatics will be held in Berland, n schoolchildren will participate there.
At a meeting of the jury of the Olympiad it was decided that each of the n participants, depending on the results, will get a diploma of the first, second or third degree. Thus, each student will receive exactly one diploma.
They also decided that there must be given at least min_1 and at most max_1 diplomas of the first degree, at least min_2 and at most max_2 diplomas of the second degree, and at least min_3 and at most max_3 diplomas of the third degree.
After some discussion it was decided to choose from all the options of distributing diplomas satisfying these limitations the one that maximizes the number of participants who receive diplomas of the first degree. Of all these options they select the one which maximizes the number of the participants who receive diplomas of the second degree. If there are multiple of these options, they select the option that maximizes the number of diplomas of the third degree.
Choosing the best option of distributing certificates was entrusted to Ilya, one of the best programmers of Berland. However, he found more important things to do, so it is your task now to choose the best option of distributing of diplomas, based on the described limitations.
It is guaranteed that the described limitations are such that there is a way to choose such an option of distributing diplomas that all n participants of the Olympiad will receive a diploma of some degree.

Input
The first line of the input contains a single integer n (3 ≤ n ≤ 3·10^(6)) — the number of schoolchildren who will participate in the Olympiad.
The next line of the input contains two integers min_1 and max_1 (1 ≤ min_1 ≤ max_1 ≤ 10^(6)) — the minimum and maximum limits on the number of diplomas of the first degree that can be distributed.
The third line of the input contains two integers min_2 and max_2 (1 ≤ min_2 ≤ max_2 ≤ 10^(6)) — the minimum and maximum limits on the number of diplomas of the second degree that can be distributed.
The next line of the input contains two integers min_3 and max_3 (1 ≤ min_3 ≤ max_3 ≤ 10^(6)) — the minimum and maximum limits on the number of diplomas of the third degree that can be distributed.
It is guaranteed that min_1 + min_2 + min_3 ≤ n ≤ max_1 + max_2 + max_3.

Output
In the first line of the output print three numbers, showing how many diplomas of the first, second and third degree will be given to students in the optimal variant of distributing diplomas.
The optimal variant of distributing diplomas is the one that maximizes the number of students who receive diplomas of the first degree. Of all the suitable options, the best one is the one which maximizes the number of participants who receive diplomas of the second degree. If there are several of these options, the best one is the one that maximizes the number of diplomas of the third degree.


---

## 558A (rating 1100)
**Title:** Lala Land and Apple Trees
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Amr lives in Lala Land. Lala Land is a very beautiful country that is located on a coordinate line. Lala Land is famous with its apple trees growing everywhere.
Lala Land has exactly n apple trees. Tree number i is located in a position x_i and has a_i apples growing on it. Amr wants to collect apples from the apple trees. Amr currently stands in x = 0 position. At the beginning, he can choose whether to go right or left. He'll continue in his direction until he meets an apple tree he didn't visit before. He'll take all of its apples and then reverse his direction, continue walking in this direction until he meets another apple tree he didn't visit before and so on. In the other words, Amr reverses his direction when visiting each new apple tree. Amr will stop collecting apples when there are no more trees he didn't visit in the direction he is facing.
What is the maximum number of apples he can collect?

Input
The first line contains one number n (1 ≤ n ≤ 100), the number of apple trees in Lala Land.
The following n lines contains two integers each x_i, a_i ( - 10^(5) ≤ x_i ≤ 10^(5), x_i ≠ 0, 1 ≤ a_i ≤ 10^(5)), representing the position of the i-th tree and number of apples on it.
It's guaranteed that there is at most one apple tree at each coordinate. It's guaranteed that no tree grows in point 0.

Output
Output the maximum number of apples Amr can collect.

Note
In the first sample test it doesn't matter if Amr chose at first to go left or right. In both cases he'll get all the apples.
In the second sample test the optimal solution is to go left to x = - 1, collect apples from there, then the direction will be reversed, Amr has to go to x = 1, collect apples from there, then the direction will be reversed and Amr goes to the final tree x = - 2.
In the third sample test the optimal solution is to go right to x = 1, collect apples from there, then the direction will be reversed and Amr will not be able to collect anymore apples because there are no apple trees to his left.


---

## 570A (rating 1100)
**Title:** Elections
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The country of Byalechinsk is running elections involving n candidates. The country consists of m cities. We know how many people in each city voted for each candidate.
The electoral system in the country is pretty unusual. At the first stage of elections the votes are counted for each city: it is assumed that in each city won the candidate who got the highest number of votes in this city, and if several candidates got the maximum number of votes, then the winner is the one with a smaller index.
At the second stage of elections the winner is determined by the same principle over the cities: the winner of the elections is the candidate who won in the maximum number of cities, and among those who got the maximum number of cities the winner is the one with a smaller index.
Determine who will win the elections.

Input
The first line of the input contains two integers n, m (1 ≤ n, m ≤ 100) — the number of candidates and of cities, respectively.
Each of the next m lines contains n non-negative integers, the j-th number in the i-th line a_ij (1 ≤ j ≤ n, 1 ≤ i ≤ m, 0 ≤ a_ij ≤ 10^(9)) denotes the number of votes for candidate j in city i.
It is guaranteed that the total number of people in all the cities does not exceed 10^(9).

Output
Print a single number — the index of the candidate who won the elections. The candidates are indexed starting from one.

Note
Note to the first sample test. At the first stage city 1 chosen candidate 3, city 2 chosen candidate 2, city 3 chosen candidate 2. The winner is candidate 2, he gained 2 votes.
Note to the second sample test. At the first stage in city 1 candidates 1 and 2 got the same maximum number of votes, but candidate 1 has a smaller index, so the city chose candidate 1. City 2 chosen candidate 3. City 3 chosen candidate 1, due to the fact that everyone has the same number of votes, and 1 has the smallest index. City 4 chosen the candidate 3. On the second stage the same number of cities chose candidates 1 and 3. The winner is candidate 1, the one with the smaller index.


---

## 581B (rating 1100)
**Title:** Luxurious Houses
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The capital of Berland has n multifloor buildings. The architect who built up the capital was very creative, so all the houses were built in one row.
Let's enumerate all the houses from left to right, starting with one. A house is considered to be luxurious if the number of floors in it is strictly greater than in all the houses with larger numbers. In other words, a house is luxurious if the number of floors in it is strictly greater than in all the houses, which are located to the right from it. In this task it is assumed that the heights of floors in the houses are the same.
The new architect is interested in n questions, i-th of them is about the following: "how many floors should be added to the i-th house to make it luxurious?" (for all i from 1 to n, inclusive). You need to help him cope with this task.
Note that all these questions are independent from each other — the answer to the question for house i does not affect other answers (i.e., the floors to the houses are not actually added).

Input
The first line of the input contains a single number n (1 ≤ n ≤ 10^(5)) — the number of houses in the capital of Berland.
The second line contains n space-separated positive integers h_i (1 ≤ h_i ≤ 10^(9)), where h_i equals the number of floors in the i-th house.

Output
Print n integers a_1, a_2, ..., a_n, where number a_i is the number of floors that need to be added to the house number i to make it luxurious. If the house is already luxurious and nothing needs to be added to it, then a_i should be equal to zero.
All houses are numbered from left to right, starting from one.


---

## 592B (rating 1100)
**Title:** The Monster and the Squirrel
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ari the monster always wakes up very early with the first ray of the sun and the first thing she does is feeding her squirrel.
Ari draws a regular convex polygon on the floor and numbers it's vertices 1, 2, ..., n in clockwise order. Then starting from the vertex 1 she draws a ray in the direction of each other vertex. The ray stops when it reaches a vertex or intersects with another ray drawn before. Ari repeats this process for vertex 2, 3, ..., n (in this particular order). And then she puts a walnut in each region inside the polygon.
[img] Ada the squirrel wants to collect all the walnuts, but she is not allowed to step on the lines drawn by Ari. That means Ada have to perform a small jump if she wants to go from one region to another. Ada can jump from one region P to another region Q if and only if P and Q share a side or a corner.
Assuming that Ada starts from outside of the picture, what is the minimum number of jumps she has to perform in order to collect all the walnuts?

Input
The first and only line of the input contains a single integer n (3 ≤ n ≤ 54321) - the number of vertices of the regular polygon drawn by Ari.

Output
Print the minimum number of jumps Ada should make to collect all the walnuts. Note, that she doesn't need to leave the polygon after.

Note
One of the possible solutions for the first sample is shown on the picture above.


---

## 596A (rating 1100)
**Title:** Wilbur and Swimming Pool
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After making bad dives into swimming pools, Wilbur wants to build a swimming pool in the shape of a rectangle in his backyard. He has set up coordinate axes, and he wants the sides of the rectangle to be parallel to them. Of course, the area of the rectangle must be positive. Wilbur had all four vertices of the planned pool written on a paper, until his friend came along and erased some of the vertices.
Now Wilbur is wondering, if the remaining n vertices of the initial rectangle give enough information to restore the area of the planned swimming pool.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 4) — the number of vertices that were not erased by Wilbur's friend.
Each of the following n lines contains two integers x_i and y_i ( - 1000 ≤ x_i, y_i ≤ 1000) —the coordinates of the i-th vertex that remains. Vertices are given in an arbitrary order.
It's guaranteed that these points are distinct vertices of some rectangle, that has positive area and which sides are parallel to the coordinate axes.

Output
Print the area of the initial rectangle if it could be uniquely determined by the points remaining. Otherwise, print - 1.

Note
In the first sample, two opposite corners of the initial rectangle are given, and that gives enough information to say that the rectangle is actually a unit square.
In the second sample there is only one vertex left and this is definitely not enough to uniquely define the area.


---

## 596B (rating 1100)
**Title:** Wilbur and Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Wilbur the pig is tinkering with arrays again. He has the array a_1, a_2, ..., a_n initially consisting of n zeros. At one step, he can choose any index i and either add 1 to all elements a_i, a_i + 1, ... , a_n or subtract 1 from all elements a_i, a_i + 1, ..., a_n. His goal is to end up with the array b_1, b_2, ..., b_n.
Of course, Wilbur wants to achieve this goal in the minimum number of steps and asks you to compute this value.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 200 000) — the length of the array a_i. Initially a_i = 0 for every position i, so this array is not given in the input.
The second line of the input contains n integers b_1, b_2, ..., b_n ( - 10^(9) ≤ b_i ≤ 10^(9)).

Output
Print the minimum number of steps that Wilbur needs to make in order to achieve a_i = b_i for all i.

Note
In the first sample, Wilbur may successively choose indices 1, 2, 3, 4, and 5, and add 1 to corresponding suffixes.
In the second sample, Wilbur first chooses indices 1 and 2 and adds 1 to corresponding suffixes, then he chooses index 4 and subtract 1.


---

## 602A (rating 1100)
**Title:** Two Bases
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After seeing the "ALL YOUR BASE ARE BELONG TO US" meme for the first time, numbers X and Y realised that they have different bases, which complicated their relations.
You're given a number X represented in base b_x and a number Y represented in base b_y. Compare those two numbers.

Input
The first line of the input contains two space-separated integers n and b_x (1 ≤ n ≤ 10, 2 ≤ b_x ≤ 40), where n is the number of digits in the b_x-based representation of X.
The second line contains n space-separated integers x_1, x_2, ..., x_n (0 ≤ x_i < b_x) — the digits of X. They are given in the order from the most significant digit to the least significant one.
The following two lines describe Y in the same way: the third line contains two space-separated integers m and b_y (1 ≤ m ≤ 10, 2 ≤ b_y ≤ 40, b_x ≠ b_y), where m is the number of digits in the b_y-based representation of Y, and the fourth line contains m space-separated integers y_1, y_2, ..., y_m (0 ≤ y_i < b_y) — the digits of Y.
There will be no leading zeroes. Both X and Y will be positive. All digits of both numbers are given in the standard decimal numeral system.

Output
Output a single character (quotes for clarity):
'<' if X < Y
'>' if X > Y
'=' if X = Y

Note
In the first sample, X = 101111_2 = 47_10 = Y.
In the second sample, X = 102_3 = 21_5 and Y = 24_5 = 112_3, thus X < Y.
In the third sample, [img] and Y = 4803150_9. We may notice that X starts with much larger digits and b_x is much larger than b_y, so X is clearly larger than Y.


---

## 609B (rating 1100)
**Title:** The Best Gift
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Emily's birthday is next week and Jack has decided to buy a present for her. He knows she loves books so he goes to the local bookshop, where there are n books on sale from one of m genres.
In the bookshop, Jack decides to buy two books of different genres.
Based on the genre of books on sale in the shop, find the number of options available to Jack for choosing two books of different genres for Emily. Options are considered different if they differ in at least one book.
The books are given by indices of their genres. The genres are numbered from 1 to m.

Input
The first line contains two positive integers n and m (2 ≤ n ≤ 2·10^(5), 2 ≤ m ≤ 10) — the number of books in the bookstore and the number of genres.
The second line contains a sequence a_1, a_2, ..., a_n, where a_i (1 ≤ a_i ≤ m) equals the genre of the i-th book.
It is guaranteed that for each genre there is at least one book of that genre.

Output
Print the only integer — the number of ways in which Jack can choose books.
It is guaranteed that the answer doesn't exceed the value 2·10^(9).

Note
The answer to the first test sample equals 5 as Sasha can choose:
the first and second books,
the first and third books,
the first and fourth books,
the second and third books,
the third and fourth books.


---

## 618B (rating 1100)
**Title:** Guess the Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Bob has a permutation of integers from 1 to n. Denote this permutation as p. The i-th element of p will be denoted as p_i. For all pairs of distinct integers i, j between 1 and n, he wrote the number a_i, j = min(p_i, p_j). He writes a_i, i = 0 for all integer i from 1 to n.
Bob gave you all the values of a_i, j that he wrote down. Your job is to reconstruct any permutation that could have generated these values. The input will be formed so that it is guaranteed that there is at least one solution that is consistent with the information given.

Input
The first line of the input will contain a single integer n (2 ≤ n ≤ 50).
The next n lines will contain the values of a_i, j. The j-th number on the i-th line will represent a_i, j. The i-th number on the i-th line will be 0. It's guaranteed that a_i, j = a_j, i and there is at least one solution consistent with the information given.

Output
Print n space separated integers, which represents a permutation that could have generated these values. If there are multiple possible solutions, print any of them.

Note
In the first case, the answer can be {1, 2} or {2, 1}.
In the second case, another possible answer is {2, 4, 5, 1, 3}.


---

## 624B (rating 1100)
**Title:** Making a String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an alphabet consisting of n letters, your task is to make a string of the maximum possible length so that the following conditions are satisfied:
the i-th letter occurs in the string no more than a_i times;
the number of occurrences of each letter in the string must be distinct for all the letters that occurred in the string at least once.

Input
The first line of the input contains a single integer n (2 ≤ n ≤ 26) — the number of letters in the alphabet.
The next line contains n integers a_i (1 ≤ a_i ≤ 10^(9)) — i-th of these integers gives the limitation on the number of occurrences of the i-th character in the string.

Output
Print a single integer — the maximum length of the string that meets all the requirements.

Note
For convenience let's consider an alphabet consisting of three letters: "a", "b", "c". In the first sample, some of the optimal strings are: "cccaabbccbb", "aabcbcbcbcb". In the second sample some of the optimal strings are: "acc", "cbc".


---

## 629B (rating 1100)
**Title:** Far Relative’s Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Famil Door wants to celebrate his birthday with his friends from Far Far Away. He has n friends and each of them can come to the party in a specific range of days of the year from a_i to b_i. Of course, Famil Door wants to have as many friends celebrating together with him as possible.
Far cars are as weird as Far Far Away citizens, so they can only carry two people of opposite gender, that is exactly one male and one female. However, Far is so far from here that no other transportation may be used to get to the party.
Famil Door should select some day of the year and invite some of his friends, such that they all are available at this moment and the number of male friends invited is equal to the number of female friends invited. Find the maximum number of friends that may present at the party.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 5000) — then number of Famil Door's friends.
Then follow n lines, that describe the friends. Each line starts with a capital letter 'F' for female friends and with a capital letter 'M' for male friends. Then follow two integers a_i and b_i (1 ≤ a_i ≤ b_i ≤ 366), providing that the i-th friend can come to the party from day a_i to day b_i inclusive.

Output
Print the maximum number of people that may come to Famil Door's party.

Note
In the first sample, friends 3 and 4 can come on any day in range [117, 128].
In the second sample, friends with indices 3, 4, 5 and 6 can come on day 140.


---

## 630C (rating 1100)
**Title:** Lucky Numbers
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

The numbers of all offices in the new building of the Tax Office of IT City will have lucky numbers.
Lucky number is a number that consists of digits 7 and 8 only. Find the maximum number of offices in the new building of the Tax Office given that a door-plate can hold a number not longer than n digits.

Input
The only line of input contains one integer n (1 ≤ n ≤ 55) — the maximum length of a number that a door-plate can hold.

Output
Output one integer — the maximum number of offices, than can have unique lucky numbers not longer than n digits.


---

## 630D (rating 1100)
**Title:** Hexagons!
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

After a probationary period in the game development company of IT City Petya was included in a group of the programmers that develops a new turn-based strategy game resembling the well known "Heroes of Might & Magic". A part of the game is turn-based fights of big squadrons of enemies on infinite fields where every cell is in form of a hexagon.
Some of magic effects are able to affect several field cells at once, cells that are situated not farther than n cells away from the cell in which the effect was applied. The distance between cells is the minimum number of cell border crosses on a path from one cell to another.
It is easy to see that the number of cells affected by a magic effect grows rapidly when n increases, so it can adversely affect the game performance. That's why Petya decided to write a program that can, given n, determine the number of cells that should be repainted after effect application, so that game designers can balance scale of the effects and the game performance. Help him to do it. Find the number of hexagons situated not farther than n cells away from a given cell.
[img]
Input
The only line of the input contains one integer n (0 ≤ n ≤ 10^(9)).

Output
Output one integer — the number of hexagons situated not farther than n cells away from a given cell.


---

## 630J (rating 1100)
**Title:** Divisibility
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

IT City company developing computer games invented a new way to reward its employees. After a new game release users start buying it actively, and the company tracks the number of sales with precision to each transaction. Every time when the next number of sales is divisible by all numbers from 2 to 10 every developer of this game gets a small bonus.
A game designer Petya knows that the company is just about to release a new game that was partly developed by him. On the basis of his experience he predicts that n people will buy the game during the first month. Now Petya wants to determine how many times he will get the bonus. Help him to know it.

Input
The only line of the input contains one integer n (1 ≤ n ≤ 10^(18)) — the prediction on the number of people who will buy the game.

Output
Output one integer showing how many numbers from 1 to n are divisible by all numbers from 2 to 10.


---

## 633A (rating 1100)
**Title:** Ebony and Ivory
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Dante is engaged in a fight with "The Savior". Before he can fight it with his sword, he needs to break its shields. He has two guns, Ebony and Ivory, each of them is able to perform any non-negative number of shots.
For every bullet that hits the shield, Ebony deals a units of damage while Ivory deals b units of damage. In order to break the shield Dante has to deal exactly c units of damage. Find out if this is possible.

Input
The first line of the input contains three integers a, b, c (1 ≤ a, b ≤ 100, 1 ≤ c ≤ 10 000) — the number of units of damage dealt by Ebony gun and Ivory gun, and the total number of damage required to break the shield, respectively.

Output
Print "Yes" (without quotes) if Dante can deal exactly c damage to the shield and "No" (without quotes) otherwise.

Note
In the second sample, Dante can fire 1 bullet from Ebony and 2 from Ivory to deal exactly 1·3 + 2·2 = 7 damage. In the third sample, Dante can fire 1 bullet from ebony and no bullets from ivory to do 1·6 + 0·11 = 6 damage.


---

## 635A (rating 1100)
**Title:** Orchestra
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Paul is at the orchestra. The string section is arranged in an r × c rectangular grid and is filled with violinists with the exception of n violists. Paul really likes violas, so he would like to take a picture including at least k of them. Paul can take a picture of any axis-parallel rectangle in the orchestra. Count the number of possible pictures that Paul can take.
Two pictures are considered to be different if the coordinates of corresponding rectangles are different.

Input
The first line of input contains four space-separated integers r, c, n, k (1 ≤ r, c, n ≤ 10, 1 ≤ k ≤ n) — the number of rows and columns of the string section, the total number of violas, and the minimum number of violas Paul would like in his photograph, respectively.
The next n lines each contain two integers x_i and y_i (1 ≤ x_i ≤ r, 1 ≤ y_i ≤ c): the position of the i-th viola. It is guaranteed that no location appears more than once in the input.

Output
Print a single integer — the number of photographs Paul can take which include at least k violas.

Note
We will use '*' to denote violinists and '#' to denote violists.
In the first sample, the orchestra looks as follows

*#
**
Paul can take a photograph of just the viola, the 1 × 2 column containing the viola, the 2 × 1 row containing the viola, or the entire string section, for 4 pictures total.In the second sample, the orchestra looks as follows

#*
*#
#*
Paul must take a photograph of the entire section.In the third sample, the orchestra looks the same as in the second sample.


---

## 638A (rating 1100)
**Title:** Home Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The main street of Berland is a straight line with n houses built along it (n is an even number). The houses are located at both sides of the street. The houses with odd numbers are at one side of the street and are numbered from 1 to n - 1 in the order from the beginning of the street to the end (in the picture: from left to right). The houses with even numbers are at the other side of the street and are numbered from 2 to n in the order from the end of the street to its beginning (in the picture: from right to left). The corresponding houses with even and odd numbers are strictly opposite each other, that is, house 1 is opposite house n, house 3 is opposite house n - 2, house 5 is opposite house n - 4 and so on.
[img] Vasya needs to get to house number a as quickly as possible. He starts driving from the beginning of the street and drives his car to house a. To get from the beginning of the street to houses number 1 and n, he spends exactly 1 second. He also spends exactly one second to drive the distance between two neighbouring houses. Vasya can park at any side of the road, so the distance between the beginning of the street at the houses that stand opposite one another should be considered the same.
Your task is: find the minimum time Vasya needs to reach house a.

Input
The first line of the input contains two integers, n and a (1 ≤ a ≤ n ≤ 100 000) — the number of houses on the street and the number of the house that Vasya needs to reach, correspondingly. It is guaranteed that number n is even.

Output
Print a single integer — the minimum time Vasya needs to get from the beginning of the street to house a.

Note
In the first sample there are only four houses on the street, two houses at each side. House 2 will be the last at Vasya's right.
The second sample corresponds to picture with n = 8. House 5 is the one before last at Vasya's left.


---

## 648C (rating 1100)
**Title:** Путь Робота
*time limit: 2 секунды | memory limit: 256 мегабайт | input: стандартный ввод | output: стандартный вывод*

Вам задано прямоугольное клетчатое поле, состоящее из n строк и m столбцов. Поле содержит цикл из символов «*», такой что:
цикл можно обойти, посетив каждую его клетку ровно один раз, перемещаясь каждый раз вверх/вниз/вправо/влево на одну клетку;
цикл не содержит самопересечений и самокасаний, то есть две клетки цикла соседствуют по стороне тогда и только тогда, когда они соседние при перемещении вдоль цикла (самокасание по углу тоже запрещено).

Ниже изображены несколько примеров допустимых циклов:
[img] Все клетки поля, отличные от цикла, содержат символ «.». Цикл на поле ровно один. Посещать клетки, отличные от цикла, Роботу нельзя.
В одной из клеток цикла находится Робот. Эта клетка помечена символом «S». Найдите последовательность команд для Робота, чтобы обойти цикл. Каждая из четырёх возможных команд кодируется буквой и обозначает перемещение Робота на одну клетку:
«U» — сдвинуться на клетку вверх,
«R» — сдвинуться на клетку вправо,
«D» — сдвинуться на клетку вниз,
«L» — сдвинуться на клетку влево.

Робот должен обойти цикл, побывав в каждой его клетке ровно один раз (кроме стартовой точки — в ней он начинает и заканчивает свой путь).
Найдите искомую последовательность команд, допускается любое направление обхода цикла.

Входные данные
В первой строке входных данных записаны два целых числа n и m (3 ≤ n, m ≤ 100) — количество строк и столбцов прямоугольного клетчатого поля соответственно.
В следующих n строках записаны по m символов, каждый из которых — «.», «*» или «S». Гарантируется, что отличные от «.» символы образуют цикл без самопересечений и самокасаний. Также гарантируется, что на поле ровно одна клетка содержит «S» и что она принадлежит циклу. Робот не может посещать клетки, помеченные символом «.».

Выходные данные
В первую строку выходных данных выведите искомую последовательность команд для Робота. Направление обхода цикла Роботом может быть любым.

Примечание
В первом тестовом примере для обхода по часовой стрелке последовательность посещенных роботом клеток выглядит следующим образом:
клетка (3, 2);
клетка (3, 1);
клетка (2, 1);
клетка (1, 1);
клетка (1, 2);
клетка (1, 3);
клетка (2, 3);
клетка (3, 3);
клетка (3, 2).


---

## 651A (rating 1100)
**Title:** Joysticks
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Friends are going to play console. They have two joysticks and only one charger for them. Initially first joystick is charged at a_1 percent and second one is charged at a_2 percent. You can connect charger to a joystick only at the beginning of each minute. In one minute joystick either discharges by 2 percent (if not connected to a charger) or charges by 1 percent (if connected to a charger).
Game continues while both joysticks have a positive charge. Hence, if at the beginning of minute some joystick is charged by 1 percent, it has to be connected to a charger, otherwise the game stops. If some joystick completely discharges (its charge turns to 0), the game also stops.
Determine the maximum number of minutes that game can last. It is prohibited to pause the game, i. e. at each moment both joysticks should be enabled. It is allowed for joystick to be charged by more than 100 percent.

Input
The first line of the input contains two positive integers a_1 and a_2 (1 ≤ a_1, a_2 ≤ 100), the initial charge level of first and second joystick respectively.

Output
Output the only integer, the maximum number of minutes that the game can last. Game continues until some joystick is discharged.

Note
In the first sample game lasts for 6 minute by using the following algorithm:
at the beginning of the first minute connect first joystick to the charger, by the end of this minute first joystick is at 4%, second is at 3%;
continue the game without changing charger, by the end of the second minute the first joystick is at 5%, second is at 1%;
at the beginning of the third minute connect second joystick to the charger, after this minute the first joystick is at 3%, the second one is at 2%;
continue the game without changing charger, by the end of the fourth minute first joystick is at 1%, second one is at 3%;
at the beginning of the fifth minute connect first joystick to the charger, after this minute the first joystick is at 2%, the second one is at 1%;
at the beginning of the sixth minute connect second joystick to the charger, after this minute the first joystick is at 0%, the second one is at 2%.

After that the first joystick is completely discharged and the game is stopped.


---

## 667A (rating 1100)
**Title:** Pouring Rain
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A lot of people in Berland hates rain, but you do not. Rain pacifies, puts your thoughts in order. By these years you have developed a good tradition — when it rains, you go on the street and stay silent for a moment, contemplate all around you, enjoy freshness, think about big deeds you have to do.
Today everything had changed quietly. You went on the street with a cup contained water, your favorite drink. In a moment when you were drinking a water you noticed that the process became quite long: the cup still contained water because of rain. You decided to make a formal model of what was happening and to find if it was possible to drink all water in that situation.
Thus, your cup is a cylinder with diameter equals d centimeters. Initial level of water in cup equals h centimeters from the bottom.
[img] You drink a water with a speed equals v milliliters per second. But rain goes with such speed that if you do not drink a water from the cup, the level of water increases on e centimeters per second. The process of drinking water from the cup and the addition of rain to the cup goes evenly and continuously.
Find the time needed to make the cup empty or find that it will never happen. It is guaranteed that if it is possible to drink all water, it will happen not later than after 10^(4) seconds.
Note one milliliter equals to one cubic centimeter.

Input
The only line of the input contains four integer numbers d, h, v, e (1 ≤ d, h, v, e ≤ 10^(4)), where:
d — the diameter of your cylindrical cup,
h — the initial level of water in the cup,
v — the speed of drinking process from the cup in milliliters per second,
e — the growth of water because of rain if you do not drink from the cup.

Output
If it is impossible to make the cup empty, print "NO" (without quotes).
Otherwise print "YES" (without quotes) in the first line. In the second line print a real number — time in seconds needed the cup will be empty. The answer will be considered correct if its relative or absolute error doesn't exceed 10^( - 4). It is guaranteed that if the answer exists, it doesn't exceed 10^(4).

Note
In the first example the water fills the cup faster than you can drink from it.
In the second example area of the cup's bottom equals to [img], thus we can conclude that you decrease the level of water by [img] centimeters per second. At the same time water level increases by 1 centimeter per second due to rain. Thus, cup will be empty in [img] seconds.


---

## 667B (rating 1100)
**Title:** Coat of Anticubism
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] As some of you know, cubism is a trend in art, where the problem of constructing volumetrical shape on a plane with a combination of three-dimensional geometric shapes comes to the fore.
A famous sculptor Cicasso, whose self-portrait you can contemplate, hates cubism. He is more impressed by the idea to transmit two-dimensional objects through three-dimensional objects by using his magnificent sculptures. And his new project is connected with this. Cicasso wants to make a coat for the haters of anticubism. To do this, he wants to create a sculpture depicting a well-known geometric primitive — convex polygon.
Cicasso prepared for this a few blanks, which are rods with integer lengths, and now he wants to bring them together. The i-th rod is a segment of length l_i.
The sculptor plans to make a convex polygon with a nonzero area, using all rods he has as its sides. Each rod should be used as a side to its full length. It is forbidden to cut, break or bend rods. However, two sides may form a straight angle [img].
Cicasso knows that it is impossible to make a convex polygon with a nonzero area out of the rods with the lengths which he had chosen. Cicasso does not want to leave the unused rods, so the sculptor decides to make another rod-blank with an integer length so that his problem is solvable. Of course, he wants to make it as short as possible, because the materials are expensive, and it is improper deed to spend money for nothing.
Help sculptor!

Input
The first line contains an integer n (3 ≤ n ≤ 10^(5)) — a number of rod-blanks.
The second line contains n integers l_i (1 ≤ l_i ≤ 10^(9)) — lengths of rods, which Cicasso already has. It is guaranteed that it is impossible to make a polygon with n vertices and nonzero area using the rods Cicasso already has.

Output
Print the only integer z — the minimum length of the rod, so that after adding it it can be possible to construct convex polygon with (n + 1) vertices and nonzero area from all of the rods.

Note
In the first example triangle with sides {1 + 1 = 2, 2, 1} can be formed from a set of lengths {1, 1, 1, 2}.
In the second example you can make a triangle with lengths {20, 11, 4 + 3 + 2 + 1 = 10}.


---

## 675A (rating 1100)
**Title:** Infinite Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya likes everything infinite. Now he is studying the properties of a sequence s, such that its first element is equal to a (s_1 = a), and the difference between any two neighbouring elements is equal to c (s_i - s_i - 1 = c). In particular, Vasya wonders if his favourite integer b appears in this sequence, that is, there exists a positive integer i, such that s_i = b. Of course, you are the person he asks for a help.

Input
The first line of the input contain three integers a, b and c ( - 10^(9) ≤ a, b, c ≤ 10^(9)) — the first element of the sequence, Vasya's favorite number and the difference between any two neighbouring elements of the sequence, respectively.

Output
If b appears in the sequence s print "YES" (without quotes), otherwise print "NO" (without quotes).

Note
In the first sample, the sequence starts from integers 1, 4, 7, so 7 is its element.
In the second sample, the favorite integer of Vasya is equal to the first element of the sequence.
In the third sample all elements of the sequence are greater than Vasya's favorite integer.
In the fourth sample, the sequence starts from 0, 50, 100, and all the following elements are greater than Vasya's favorite integer.


---

## 682A (rating 1100)
**Title:** Alyona and Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After finishing eating her bun, Alyona came up with two integers n and m. She decided to write down two columns of integers — the first column containing integers from 1 to n and the second containing integers from 1 to m. Now the girl wants to count how many pairs of integers she can choose, one from the first column and the other from the second column, such that their sum is divisible by 5.
Formally, Alyona wants to count the number of pairs of integers (x, y) such that 1 ≤ x ≤ n, 1 ≤ y ≤ m and [img] equals 0.
As usual, Alyona has some troubles and asks you to help.

Input
The only line of the input contains two integers n and m (1 ≤ n, m ≤ 1 000 000).

Output
Print the only integer — the number of pairs of integers (x, y) such that 1 ≤ x ≤ n, 1 ≤ y ≤ m and (x + y) is divisible by 5.

Note
Following pairs are suitable in the first sample case:
for x = 1 fits y equal to 4 or 9;
for x = 2 fits y equal to 3 or 8;
for x = 3 fits y equal to 2, 7 or 12;
for x = 4 fits y equal to 1, 6 or 11;
for x = 5 fits y equal to 5 or 10;
for x = 6 fits y equal to 4 or 9.

Only the pair (1, 4) is suitable in the third sample case.


---

## 686B (rating 1100)
**Title:** Little Robber Girl's Zoo
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Robber Girl likes to scare animals in her zoo for fun. She decided to arrange the animals in a row in the order of non-decreasing height. However, the animals were so scared that they couldn't stay in the right places.
The robber girl was angry at first, but then she decided to arrange the animals herself. She repeatedly names numbers l and r such that r - l + 1 is even. After that animals that occupy positions between l and r inclusively are rearranged as follows: the animal at position l swaps places with the animal at position l + 1, the animal l + 2 swaps with the animal l + 3, ..., finally, the animal at position r - 1 swaps with the animal r.
Help the robber girl to arrange the animals in the order of non-decreasing height. You should name at most 20 000 segments, since otherwise the robber girl will become bored and will start scaring the animals again.

Input
The first line contains a single integer n (1 ≤ n ≤ 100) — number of animals in the robber girl's zoo.
The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)), where a_i is the height of the animal occupying the i-th place.

Output
Print the sequence of operations that will rearrange the animals by non-decreasing height.
The output should contain several lines, i-th of the lines should contain two space-separated integers l_i and r_i (1 ≤ l_i < r_i ≤ n) — descriptions of segments the robber girl should name. The segments should be described in the order the operations are performed.
The number of operations should not exceed 20 000.
If the animals are arranged correctly from the start, you are allowed to output nothing.

Note
Note that you don't have to minimize the number of operations. Any solution that performs at most 20 000 operations is allowed.


---

## 690A1 (rating 1100)
**Title:** Collective Mindsets (easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tonight is brain dinner night and all zombies will gather together to scarf down some delicious brains. The artful Heidi plans to crash the party, incognito, disguised as one of them. Her objective is to get away with at least one brain, so she can analyze the zombies' mindset back home and gain a strategic advantage.
They will be N guests tonight: N - 1 real zombies and a fake one, our Heidi. The living-dead love hierarchies as much as they love brains: each one has a unique rank in the range 1 to N - 1, and Heidi, who still appears slightly different from the others, is attributed the highest rank, N. Tonight there will be a chest with brains on display and every attendee sees how many there are. These will then be split among the attendees according to the following procedure:
The zombie of the highest rank makes a suggestion on who gets how many brains (every brain is an indivisible entity). A vote follows. If at least half of the attendees accept the offer, the brains are shared in the suggested way and the feast begins. But if majority is not reached, then the highest-ranked zombie is killed, and the next zombie in hierarchy has to make a suggestion. If he is killed too, then the third highest-ranked makes one, etc. (It's enough to have exactly half of the votes – in case of a tie, the vote of the highest-ranked alive zombie counts twice, and he will of course vote in favor of his own suggestion in order to stay alive.)
You should know that zombies are very greedy and sly, and they know this too – basically all zombie brains are alike. Consequently, a zombie will never accept an offer which is suboptimal for him. That is, if an offer is not strictly better than a potential later offer, he will vote against it. And make no mistake: while zombies may normally seem rather dull, tonight their intellects are perfect. Each zombie's priorities for tonight are, in descending order:
survive the event (they experienced death already once and know it is no fun),
get as many brains as possible.

Heidi goes first and must make an offer which at least half of the attendees will accept, and which allocates at least one brain for Heidi herself.
What is the smallest number of brains that have to be in the chest for this to be possible?

Input
The only line of input contains one integer: N, the number of attendees (1 ≤ N ≤ 10^(9)).

Output
Output one integer: the smallest number of brains in the chest which allows Heidi to take one brain home.

Note


---

## 705B (rating 1100)
**Title:** Spider Man
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Peter Parker wants to play a game with Dr. Octopus. The game is about cycles. Cycle is a sequence of vertices, such that first one is connected with the second, second is connected with third and so on, while the last one is connected with the first one again. Cycle may consist of a single isolated vertex.
Initially there are k cycles, i-th of them consisting of exactly v_i vertices. Players play alternatively. Peter goes first. On each turn a player must choose a cycle with at least 2 vertices (for example, x vertices) among all available cycles and replace it by two cycles with p and x - p vertices where 1 ≤ p < x is chosen by the player. The player who cannot make a move loses the game (and his life!).
Peter wants to test some configurations of initial cycle sets before he actually plays with Dr. Octopus. Initially he has an empty set. In the i-th test he adds a cycle with a_i vertices to the set (this is actually a multiset because it can contain two or more identical cycles). After each test, Peter wants to know that if the players begin the game with the current set of cycles, who wins?
Peter is pretty good at math, but now he asks you to help.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 100 000) — the number of tests Peter is about to make.
The second line contains n space separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)), i-th of them stands for the number of vertices in the cycle added before the i-th test.

Output
Print the result of all tests in order they are performed. Print 1 if the player who moves first wins or 2 otherwise.

Note
In the first sample test:
In Peter's first test, there's only one cycle with 1 vertex. First player cannot make a move and loses.
In his second test, there's one cycle with 1 vertex and one with 2. No one can make a move on the cycle with 1 vertex. First player can replace the second cycle with two cycles of 1 vertex and second player can't make any move and loses.
In his third test, cycles have 1, 2 and 3 vertices. Like last test, no one can make a move on the first cycle. First player can replace the third cycle with one cycle with size 1 and one with size 2. Now cycles have 1, 1, 2, 2 vertices. Second player's only move is to replace a cycle of size 2 with 2 cycles of size 1. And cycles are 1, 1, 1, 1, 2. First player replaces the last cycle with 2 cycles with size 1 and wins.
In the second sample test:
Having cycles of size 1 is like not having them (because no one can make a move on them).
In Peter's third test: There a cycle of size 5 (others don't matter). First player has two options: replace it with cycles of sizes 1 and 4 or 2 and 3.
If he replaces it with cycles of sizes 1 and 4: Only second cycle matters. Second player will replace it with 2 cycles of sizes 2. First player's only option to replace one of them with two cycles of size 1. Second player does the same thing with the other cycle. First player can't make any move and loses.
If he replaces it with cycles of sizes 2 and 3: Second player will replace the cycle of size 3 with two of sizes 1 and 2. Now only cycles with more than one vertex are two cycles of size 2. As shown in previous case, with 2 cycles of size 2 second player wins.

So, either way first player loses.


---

## 706B (rating 1100)
**Title:** Interesting drink
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasiliy likes to rest after a hard work, so you may often meet him in some bar nearby. As all programmers do, he loves the famous drink "Beecola", which can be bought in n different shops in the city. It's known that the price of one bottle in the shop i is equal to x_i coins.
Vasiliy plans to buy his favorite drink for q consecutive days. He knows, that on the i-th day he will be able to spent m_i coins. Now, for each of the days he want to know in how many different shops he can buy a bottle of "Beecola".

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 100 000) — the number of shops in the city that sell Vasiliy's favourite drink.
The second line contains n integers x_i (1 ≤ x_i ≤ 100 000) — prices of the bottles of the drink in the i-th shop.
The third line contains a single integer q (1 ≤ q ≤ 100 000) — the number of days Vasiliy plans to buy the drink.
Then follow q lines each containing one integer m_i (1 ≤ m_i ≤ 10^(9)) — the number of coins Vasiliy can spent on the i-th day.

Output
Print q integers. The i-th of them should be equal to the number of shops where Vasiliy will be able to buy a bottle of the drink on the i-th day.

Note
On the first day, Vasiliy won't be able to buy a drink in any of the shops.
On the second day, Vasiliy can buy a drink in the shops 1, 2, 3 and 4.
On the third day, Vasiliy can buy a drink only in the shop number 1.
Finally, on the last day Vasiliy can buy a drink in any shop.


---

## 712B (rating 1100)
**Title:** Memory and Trident
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Memory is performing a walk on the two-dimensional plane, starting at the origin. He is given a string s with his directions for motion:
An 'L' indicates he should move one unit left.
An 'R' indicates he should move one unit right.
A 'U' indicates he should move one unit up.
A 'D' indicates he should move one unit down.

But now Memory wants to end at the origin. To do this, he has a special trident. This trident can replace any character in s with any of 'L', 'R', 'U', or 'D'. However, because he doesn't want to wear out the trident, he wants to make the minimum number of edits possible. Please tell Memory what is the minimum number of changes he needs to make to produce a string that, when walked, will end at the origin, or if there is no such string.

Input
The first and only line contains the string s (1 ≤ |s| ≤ 100 000) — the instructions Memory is given.

Output
If there is a string satisfying the conditions, output a single integer — the minimum number of edits required. In case it's not possible to change the sequence in such a way that it will bring Memory to to the origin, output -1.

Note
In the first sample test, Memory is told to walk right, then right, then up. It is easy to see that it is impossible to edit these instructions to form a valid walk.
In the second sample test, Memory is told to walk up, then down, then up, then right. One possible solution is to change s to "LDUR". This string uses 1 edit, which is the minimum possible. It also ends at the origin.


---

## 714A (rating 1100)
**Title:** Meeting of Old Friends
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Today an outstanding event is going to happen in the forest — hedgehog Filya will come to his old fried Sonya!
Sonya is an owl and she sleeps during the day and stay awake from minute l_1 to minute r_1 inclusive. Also, during the minute k she prinks and is unavailable for Filya.
Filya works a lot and he plans to visit Sonya from minute l_2 to minute r_2 inclusive.
Calculate the number of minutes they will be able to spend together.

Input
The only line of the input contains integers l_1, r_1, l_2, r_2 and k (1 ≤ l_1, r_1, l_2, r_2, k ≤ 10^(18), l_1 ≤ r_1, l_2 ≤ r_2), providing the segments of time for Sonya and Filya and the moment of time when Sonya prinks.

Output
Print one integer — the number of minutes Sonya and Filya will be able to spend together.

Note
In the first sample, they will be together during minutes 9 and 10.
In the second sample, they will be together from minute 50 to minute 74 and from minute 76 to minute 100.


---

## 719A (rating 1100)
**Title:** Vitya in the Countryside
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Every summer Vitya comes to visit his grandmother in the countryside. This summer, he got a huge wart. Every grandma knows that one should treat warts when the moon goes down. Thus, Vitya has to catch the moment when the moon is down.
Moon cycle lasts 30 days. The size of the visible part of the moon (in Vitya's units) for each day is 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, and then cycle repeats, thus after the second 1 again goes 0.
As there is no internet in the countryside, Vitya has been watching the moon for n consecutive days and for each of these days he wrote down the size of the visible part of the moon. Help him find out whether the moon will be up or down next day, or this cannot be determined by the data he has.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 92) — the number of consecutive days Vitya was watching the size of the visible part of the moon.
The second line contains n integers a_i (0 ≤ a_i ≤ 15) — Vitya's records.
It's guaranteed that the input data is consistent.

Output
If Vitya can be sure that the size of visible part of the moon on day n + 1 will be less than the size of the visible part on day n, then print "DOWN" at the only line of the output. If he might be sure that the size of the visible part will increase, then print "UP". If it's impossible to determine what exactly will happen with the moon, print -1.

Note
In the first sample, the size of the moon on the next day will be equal to 8, thus the answer is "UP".
In the second sample, the size of the moon on the next day will be 11, thus the answer is "DOWN".
In the third sample, there is no way to determine whether the size of the moon on the next day will be 7 or 9, thus the answer is -1.


---

## 721B (rating 1100)
**Title:** Passwords
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vanya is managed to enter his favourite site Codehorses. Vanya uses n distinct passwords for sites at all, however he can't remember which one exactly he specified during Codehorses registration.
Vanya will enter passwords in order of non-decreasing their lengths, and he will enter passwords of same length in arbitrary order. Just when Vanya will have entered the correct password, he is immediately authorized on the site. Vanya will not enter any password twice.
Entering any passwords takes one second for Vanya. But if Vanya will enter wrong password k times, then he is able to make the next try only 5 seconds after that. Vanya makes each try immediately, that is, at each moment when Vanya is able to enter password, he is doing that.
Determine how many seconds will Vanya need to enter Codehorses in the best case for him (if he spends minimum possible number of second) and in the worst case (if he spends maximum possible amount of seconds).

Input
The first line of the input contains two integers n and k (1 ≤ n, k ≤ 100) — the number of Vanya's passwords and the number of failed tries, after which the access to the site is blocked for 5 seconds.
The next n lines contains passwords, one per line — pairwise distinct non-empty strings consisting of latin letters and digits. Each password length does not exceed 100 characters.
The last line of the input contains the Vanya's Codehorses password. It is guaranteed that the Vanya's Codehorses password is equal to some of his n passwords.

Output
Print two integers — time (in seconds), Vanya needs to be authorized to Codehorses in the best case for him and in the worst case respectively.

Note
Consider the first sample case. As soon as all passwords have the same length, Vanya can enter the right password at the first try as well as at the last try. If he enters it at the first try, he spends exactly 1 second. Thus in the best case the answer is 1. If, at the other hand, he enters it at the last try, he enters another 4 passwords before. He spends 2 seconds to enter first 2 passwords, then he waits 5 seconds as soon as he made 2 wrong tries. Then he spends 2 more seconds to enter 2 wrong passwords, again waits 5 seconds and, finally, enters the correct password spending 1 more second. In summary in the worst case he is able to be authorized in 15 seconds.
Consider the second sample case. There is no way of entering passwords and get the access to the site blocked. As soon as the required password has length of 2, Vanya enters all passwords of length 1 anyway, spending 2 seconds for that. Then, in the best case, he immediately enters the correct password and the answer for the best case is 3, but in the worst case he enters wrong password of length 2 and only then the right one, spending 4 seconds at all.


---

## 723B (rating 1100)
**Title:** Text Document Analysis
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Modern text editors usually show some information regarding the document being edited. For example, the number of words, the number of pages, or the number of characters.
In this problem you should implement the similar functionality.
You are given a string which only consists of:
uppercase and lowercase English letters,
underscore symbols (they are used as separators),
parentheses (both opening and closing).

It is guaranteed that each opening parenthesis has a succeeding closing parenthesis. Similarly, each closing parentheses has a preceding opening parentheses matching it. For each pair of matching parentheses there are no other parenthesis between them. In other words, each parenthesis in the string belongs to a matching "opening-closing" pair, and such pairs can't be nested.
For example, the following string is valid: "_Hello_Vasya(and_Petya)__bye_(and_OK)".
Word is a maximal sequence of consecutive letters, i.e. such sequence that the first character to the left and the first character to the right of it is an underscore, a parenthesis, or it just does not exist. For example, the string above consists of seven words: "Hello", "Vasya", "and", "Petya", "bye", "and" and "OK". Write a program that finds:
the length of the longest word outside the parentheses (print 0, if there is no word outside the parentheses),
the number of words inside the parentheses (print 0, if there is no word inside the parentheses).

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 255) — the length of the given string. The second line contains the string consisting of only lowercase and uppercase English letters, parentheses and underscore symbols.

Output
Print two space-separated integers:
the length of the longest word outside the parentheses (print 0, if there is no word outside the parentheses),
the number of words inside the parentheses (print 0, if there is no word inside the parentheses).

Note
In the first sample, the words "Hello", "Vasya" and "bye" are outside any of the parentheses, and the words "and", "Petya", "and" and "OK" are inside. Note, that the word "and" is given twice and you should count it twice in the answer.


---

## 731B (rating 1100)
**Title:** Coupons and Discounts
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The programming competition season has already started and it's time to train for ICPC. Sereja coaches his teams for a number of year and he knows that to get ready for the training session it's not enough to prepare only problems and editorial. As the training sessions lasts for several hours, teams become hungry. Thus, Sereja orders a number of pizzas so they can eat right after the end of the competition.
Teams plan to train for n times during n consecutive days. During the training session Sereja orders exactly one pizza for each team that is present this day. He already knows that there will be a_i teams on the i-th day.
There are two types of discounts in Sereja's favourite pizzeria. The first discount works if one buys two pizzas at one day, while the second is a coupon that allows to buy one pizza during two consecutive days (two pizzas in total).
As Sereja orders really a lot of pizza at this place, he is the golden client and can use the unlimited number of discounts and coupons of any type at any days.
Sereja wants to order exactly a_i pizzas on the i-th day while using only discounts and coupons. Note, that he will never buy more pizzas than he need for this particular day. Help him determine, whether he can buy the proper amount of pizzas each day if he is allowed to use only coupons and discounts. Note, that it's also prohibited to have any active coupons after the end of the day n.

Input
The first line of input contains a single integer n (1 ≤ n ≤ 200 000) — the number of training sessions.
The second line contains n integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 10 000) — the number of teams that will be present on each of the days.

Output
If there is a way to order pizzas using only coupons and discounts and do not buy any extra pizzas on any of the days, then print "YES" (without quotes) in the only line of output. Otherwise, print "NO" (without quotes).

Note
In the first sample, Sereja can use one coupon to buy one pizza on the first and the second days, one coupon to buy pizza on the second and the third days and one discount to buy pizzas on the fourth days. This is the only way to order pizzas for this sample.
In the second sample, Sereja can't use neither the coupon nor the discount without ordering an extra pizza. Note, that it's possible that there will be no teams attending the training sessions on some days.


---

## 733B (rating 1100)
**Title:** Parade
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Very soon there will be a parade of victory over alien invaders in Berland. Unfortunately, all soldiers died in the war and now the army consists of entirely new recruits, many of whom do not even know from which leg they should begin to march. The civilian population also poorly understands from which leg recruits begin to march, so it is only important how many soldiers march in step.
There will be n columns participating in the parade, the i-th column consists of l_i soldiers, who start to march from left leg, and r_i soldiers, who start to march from right leg.
The beauty of the parade is calculated by the following formula: if L is the total number of soldiers on the parade who start to march from the left leg, and R is the total number of soldiers on the parade who start to march from the right leg, so the beauty will equal |L - R|.
No more than once you can choose one column and tell all the soldiers in this column to switch starting leg, i.e. everyone in this columns who starts the march from left leg will now start it from right leg, and vice versa. Formally, you can pick no more than one index i and swap values l_i and r_i.
Find the index of the column, such that switching the starting leg for soldiers in it will maximize the the beauty of the parade, or determine, that no such operation can increase the current beauty.

Input
The first line contains single integer n (1 ≤ n ≤ 10^(5)) — the number of columns.
The next n lines contain the pairs of integers l_i and r_i (1 ≤ l_i, r_i ≤ 500) — the number of soldiers in the i-th column which start to march from the left or the right leg respectively.

Output
Print single integer k — the number of the column in which soldiers need to change the leg from which they start to march, or 0 if the maximum beauty is already reached.
Consider that columns are numbered from 1 to n in the order they are given in the input data.
If there are several answers, print any of them.

Note
In the first example if you don't give the order to change the leg, the number of soldiers, who start to march from the left leg, would equal 5 + 8 + 10 = 23, and from the right leg — 6 + 9 + 3 = 18. In this case the beauty of the parade will equal |23 - 18| = 5.
If you give the order to change the leg to the third column, so the number of soldiers, who march from the left leg, will equal 5 + 8 + 3 = 16, and who march from the right leg — 6 + 9 + 10 = 25. In this case the beauty equals |16 - 25| = 9.
It is impossible to reach greater beauty by giving another orders. Thus, the maximum beauty that can be achieved is 9.


---

## 735B (rating 1100)
**Title:** Urbanization
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Local authorities have heard a lot about combinatorial abilities of Ostap Bender so they decided to ask his help in the question of urbanization. There are n people who plan to move to the cities. The wealth of the i of them is equal to a_i. Authorities plan to build two cities, first for n_1 people and second for n_2 people. Of course, each of n candidates can settle in only one of the cities. Thus, first some subset of candidates of size n_1 settle in the first city and then some subset of size n_2 is chosen among the remaining candidates and the move to the second city. All other candidates receive an official refuse and go back home.
To make the statistic of local region look better in the eyes of their bosses, local authorities decided to pick subsets of candidates in such a way that the sum of arithmetic mean of wealth of people in each of the cities is as large as possible. Arithmetic mean of wealth in one city is the sum of wealth a_i among all its residents divided by the number of them (n_1 or n_2 depending on the city). The division should be done in real numbers without any rounding.
Please, help authorities find the optimal way to pick residents for two cities.

Input
The first line of the input contains three integers n, n_1 and n_2 (1 ≤ n, n_1, n_2 ≤ 100 000, n_1 + n_2 ≤ n) — the number of candidates who want to move to the cities, the planned number of residents of the first city and the planned number of residents of the second city.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100 000), the i-th of them is equal to the wealth of the i-th candidate.

Output
Print one real value — the maximum possible sum of arithmetic means of wealth of cities' residents. You answer will be considered correct if its absolute or relative error does not exceed 10^( - 6).
Namely: let's assume that your answer is a, and the answer of the jury is b. The checker program will consider your answer correct, if [img].

Note
In the first sample, one of the optimal solutions is to move candidate 1 to the first city and candidate 2 to the second.
In the second sample, the optimal solution is to pick candidates 3 and 4 for the first city, and candidate 2 for the second one. Thus we obtain (a_3 + a_4) / 2 + a_2 = (3 + 2) / 2 + 4 = 6.5


---

## 754B (rating 1100)
**Title:** Ilya and tic-tac-toe game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ilya is an experienced player in tic-tac-toe on the 4 × 4 field. He always starts and plays with Xs. He played a lot of games today with his friend Arseny. The friends became tired and didn't finish the last game. It was Ilya's turn in the game when they left it. Determine whether Ilya could have won the game by making single turn or not.
The rules of tic-tac-toe on the 4 × 4 field are as follows. Before the first turn all the field cells are empty. The two players take turns placing their signs into empty cells (the first player places Xs, the second player places Os). The player who places Xs goes first, the another one goes second. The winner is the player who first gets three of his signs in a row next to each other (horizontal, vertical or diagonal).

Input
The tic-tac-toe position is given in four lines.
Each of these lines contains four characters. Each character is '.' (empty cell), 'x' (lowercase English letter x), or 'o' (lowercase English letter o). It is guaranteed that the position is reachable playing tic-tac-toe, and it is Ilya's turn now (in particular, it means that the game is not finished). It is possible that all the cells are empty, it means that the friends left without making single turn.

Output
Print single line: "YES" in case Ilya could have won by making single turn, and "NO" otherwise.

Note
In the first example Ilya had two winning moves: to the empty cell in the left column and to the leftmost empty cell in the first row.
In the second example it wasn't possible to win by making single turn.
In the third example Ilya could have won by placing X in the last row between two existing Xs.
In the fourth example it wasn't possible to win by making single turn.


---

## 755B (rating 1100)
**Title:** PolandBall and Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

PolandBall is playing a game with EnemyBall. The rules are simple. Players have to say words in turns. You cannot say a word which was already said. PolandBall starts. The Ball which can't say a new word loses.
You're given two lists of words familiar to PolandBall and EnemyBall. Can you determine who wins the game, if both play optimally?

Input
The first input line contains two integers n and m (1 ≤ n, m ≤ 10^(3)) — number of words PolandBall and EnemyBall know, respectively.
Then n strings follow, one per line — words familiar to PolandBall.
Then m strings follow, one per line — words familiar to EnemyBall.
Note that one Ball cannot know a word more than once (strings are unique), but some words can be known by both players.
Each word is non-empty and consists of no more than 500 lowercase English alphabet letters.

Output
In a single line of print the answer — "YES" if PolandBall wins and "NO" otherwise. Both Balls play optimally.

Note
In the first example PolandBall knows much more words and wins effortlessly.
In the second example if PolandBall says kremowka first, then EnemyBall cannot use that word anymore. EnemyBall can only say wiedenska. PolandBall says wadowicka and wins.


---

## 758B (rating 1100)
**Title:** Blown Garland
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Nothing is eternal in the world, Kostya understood it on the 7-th of January when he saw partially dead four-color garland.
Now he has a goal to replace dead light bulbs, however he doesn't know how many light bulbs for each color are required. It is guaranteed that for each of four colors at least one light is working.
It is known that the garland contains light bulbs of four colors: red, blue, yellow and green. The garland is made as follows: if you take any four consecutive light bulbs then there will not be light bulbs with the same color among them. For example, the garland can look like "RYBGRYBGRY", "YBGRYBGRYBG", "BGRYB", but can not look like "BGRYG", "YBGRYBYGR" or "BGYBGY". Letters denote colors: 'R' — red, 'B' — blue, 'Y' — yellow, 'G' — green.
Using the information that for each color at least one light bulb still works count the number of dead light bulbs of each four colors.

Input
The first and the only line contains the string s (4 ≤ |s| ≤ 100), which describes the garland, the i-th symbol of which describes the color of the i-th light bulb in the order from the beginning of garland:
'R' — the light bulb is red,
'B' — the light bulb is blue,
'Y' — the light bulb is yellow,
'G' — the light bulb is green,
'!' — the light bulb is dead.

The string s can not contain other symbols except those five which were described.
It is guaranteed that in the given string at least once there is each of four letters 'R', 'B', 'Y' and 'G'.
It is guaranteed that the string s is correct garland with some blown light bulbs, it means that for example the line "GRBY!!!B" can not be in the input data.

Output
In the only line print four integers k_r, k_b, k_y, k_g — the number of dead light bulbs of red, blue, yellow and green colors accordingly.

Note
In the first example there are no dead light bulbs.
In the second example it is obvious that one blue bulb is blown, because it could not be light bulbs of other colors on its place according to the statements.


---

## 765B (rating 1100)
**Title:** Code obfuscation
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Kostya likes Codeforces contests very much. However, he is very disappointed that his solutions are frequently hacked. That's why he decided to obfuscate (intentionally make less readable) his code before upcoming contest.
To obfuscate the code, Kostya first looks at the first variable name used in his program and replaces all its occurrences with a single symbol a, then he looks at the second variable name that has not been replaced yet, and replaces all its occurrences with b, and so on. Kostya is well-mannered, so he doesn't use any one-letter names before obfuscation. Moreover, there are at most 26 unique identifiers in his programs.
You are given a list of identifiers of some program with removed spaces and line breaks. Check if this program can be a result of Kostya's obfuscation.

Input
In the only line of input there is a string S of lowercase English letters (1 ≤ |S| ≤ 500) — the identifiers of a program with removed whitespace characters.

Output
If this program can be a result of Kostya's obfuscation, print "YES" (without quotes), otherwise print "NO".

Note
In the first sample case, one possible list of identifiers would be "number string number character number string number". Here how Kostya would obfuscate the program:
replace all occurences of number with a, the result would be "a string a character a string a",
replace all occurences of string with b, the result would be "a b a character a b a",
replace all occurences of character with c, the result would be "a b a c a b a",
all identifiers have been replaced, thus the obfuscation is finished.


---

## 767A (rating 1100)
**Title:** Snacktower
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

According to an old legeng, a long time ago Ankh-Morpork residents did something wrong to miss Fortune, and she cursed them. She said that at some time n snacks of distinct sizes will fall on the city, and the residents should build a Snacktower of them by placing snacks one on another. Of course, big snacks should be at the bottom of the tower, while small snacks should be at the top.
Years passed, and once different snacks started to fall onto the city, and the residents began to build the Snacktower.
[img] However, they faced some troubles. Each day exactly one snack fell onto the city, but their order was strange. So, at some days the residents weren't able to put the new stack on the top of the Snacktower: they had to wait until all the bigger snacks fell. Of course, in order to not to anger miss Fortune again, the residents placed each snack on the top of the tower immediately as they could do it.
Write a program that models the behavior of Ankh-Morpork residents.

Input
The first line contains single integer n (1 ≤ n ≤ 100 000) — the total number of snacks.
The second line contains n integers, the i-th of them equals the size of the snack which fell on the i-th day. Sizes are distinct integers from 1 to n.

Output
Print n lines. On the i-th of them print the sizes of the snacks which the residents placed on the top of the Snacktower on the i-th day in the order they will do that. If no snack is placed on some day, leave the corresponding line empty.

Note
In the example a snack of size 3 fell on the first day, and the residents immediately placed it. On the second day a snack of size 1 fell, and the residents weren't able to place it because they were missing the snack of size 2. On the third day a snack of size 2 fell, and the residents immediately placed it. Right after that they placed the snack of size 1 which had fallen before.


---

## 779B (rating 1100)
**Title:** Weird Rounding
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is crazy about round numbers. He especially likes the numbers divisible by 10^(k).
In the given number of n Polycarp wants to remove the least number of digits to get a number that is divisible by 10^(k). For example, if k = 3, in the number 30020 it is enough to delete a single digit (2). In this case, the result is 3000 that is divisible by 10^(3) = 1000.
Write a program that prints the minimum number of digits to be deleted from the given integer number n, so that the result is divisible by 10^(k). The result should not start with the unnecessary leading zero (i.e., zero can start only the number 0, which is required to be written as exactly one digit).
It is guaranteed that the answer exists.

Input
The only line of the input contains two integer numbers n and k (0 ≤ n ≤ 2 000 000 000, 1 ≤ k ≤ 9).
It is guaranteed that the answer exists. All numbers in the input are written in traditional notation of integers, that is, without any extra leading zeros.

Output
Print w — the required minimal number of digits to erase. After removing the appropriate w digits from the number n, the result should have a value that is divisible by 10^(k). The result can start with digit 0 in the single case (the result is zero and written by exactly the only digit 0).

Note
In the example 2 you can remove two digits: 1 and any 0. The result is number 0 which is divisible by any number.


---

## 785B (rating 1100)
**Title:** Anton and Classes
*time limit: 4 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Anton likes to play chess. Also he likes to do programming. No wonder that he decided to attend chess classes and programming classes.
Anton has n variants when he will attend chess classes, i-th variant is given by a period of time (l_1, i, r_1, i). Also he has m variants when he will attend programming classes, i-th variant is given by a period of time (l_2, i, r_2, i).
Anton needs to choose exactly one of n possible periods of time when he will attend chess classes and exactly one of m possible periods of time when he will attend programming classes. He wants to have a rest between classes, so from all the possible pairs of the periods he wants to choose the one where the distance between the periods is maximal.
The distance between periods (l_1, r_1) and (l_2, r_2) is the minimal possible distance between a point in the first period and a point in the second period, that is the minimal possible |i - j|, where l_1 ≤ i ≤ r_1 and l_2 ≤ j ≤ r_2. In particular, when the periods intersect, the distance between them is 0.
Anton wants to know how much time his rest between the classes will last in the best case. Help Anton and find this number!

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 200 000) — the number of time periods when Anton can attend chess classes.
Each of the following n lines of the input contains two integers l_1, i and r_1, i (1 ≤ l_1, i ≤ r_1, i ≤ 10^(9)) — the i-th variant of a period of time when Anton can attend chess classes.
The following line of the input contains a single integer m (1 ≤ m ≤ 200 000) — the number of time periods when Anton can attend programming classes.
Each of the following m lines of the input contains two integers l_2, i and r_2, i (1 ≤ l_2, i ≤ r_2, i ≤ 10^(9)) — the i-th variant of a period of time when Anton can attend programming classes.

Output
Output one integer — the maximal possible distance between time periods.

Note
In the first sample Anton can attend chess classes in the period (2, 3) and attend programming classes in the period (6, 8). It's not hard to see that in this case the distance between the periods will be equal to 3.
In the second sample if he chooses any pair of periods, they will intersect. So the answer is 0.


---

## 789A (rating 1100)
**Title:** Anastasia and pebbles
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Anastasia loves going for a walk in Central Uzhlyandian Park. But she became uninterested in simple walking, so she began to collect Uzhlyandian pebbles. At first, she decided to collect all the pebbles she could find in the park.
She has only two pockets. She can put at most k pebbles in each pocket at the same time. There are n different pebble types in the park, and there are w_i pebbles of the i-th type. Anastasia is very responsible, so she never mixes pebbles of different types in same pocket. However, she can put different kinds of pebbles in different pockets at the same time. Unfortunately, she can't spend all her time collecting pebbles, so she can collect pebbles from the park only once a day.
Help her to find the minimum number of days needed to collect all the pebbles of Uzhlyandian Central Park, taking into consideration that Anastasia can't place pebbles of different types in same pocket.

Input
The first line contains two integers n and k (1 ≤ n ≤ 10^(5), 1 ≤ k ≤ 10^(9)) — the number of different pebble types and number of pebbles Anastasia can place in one pocket.
The second line contains n integers w_1, w_2, ..., w_n (1 ≤ w_i ≤ 10^(4)) — number of pebbles of each type.

Output
The only line of output contains one integer — the minimum number of days Anastasia needs to collect all the pebbles.

Note
In the first sample case, Anastasia can collect all pebbles of the first type on the first day, of second type — on the second day, and of third type — on the third day.
Optimal sequence of actions in the second sample case:
In the first day Anastasia collects 8 pebbles of the third type.
In the second day she collects 8 pebbles of the fourth type.
In the third day she collects 3 pebbles of the first type and 1 pebble of the fourth type.
In the fourth day she collects 7 pebbles of the fifth type.
In the fifth day she collects 1 pebble of the second type.


---

## 792A (rating 1100)
**Title:** New Bus Route
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are n cities situated along the main road of Berland. Cities are represented by their coordinates — integer numbers a_1, a_2, ..., a_n. All coordinates are pairwise distinct.
It is possible to get from one city to another only by bus. But all buses and roads are very old, so the Minister of Transport decided to build a new bus route. The Minister doesn't want to spend large amounts of money — he wants to choose two cities in such a way that the distance between them is minimal possible. The distance between two cities is equal to the absolute value of the difference between their coordinates.
It is possible that there are multiple pairs of cities with minimal possible distance, so the Minister wants to know the quantity of such pairs.
Your task is to write a program that will calculate the minimal possible distance between two pairs of cities and the quantity of pairs which have this distance.

Input
The first line contains one integer number n (2 ≤ n ≤ 2·10^(5)).
The second line contains n integer numbers a_1, a_2, ..., a_n ( - 10^(9) ≤ a_i ≤ 10^(9)). All numbers a_i are pairwise distinct.

Output
Print two integer numbers — the minimal distance and the quantity of pairs with this distance.

Note
In the first example the distance between the first city and the fourth city is |4 - 6| = 2, and it is the only pair with this distance.


---

## 797A (rating 1100)
**Title:** k-Factorization
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a positive integer n, find k integers (not necessary distinct) such that all these integers are strictly greater than 1, and their product is equal to n.

Input
The first line contains two integers n and k (2 ≤ n ≤ 100000, 1 ≤ k ≤ 20).

Output
If it's impossible to find the representation of n as a product of k numbers, print -1.
Otherwise, print k integers in any order. Their product must be equal to n. If there are multiple answers, print any of them.


---

## 799A (rating 1100)
**Title:** Carrot Cakes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In some game by Playrix it takes t minutes for an oven to bake k carrot cakes, all cakes are ready at the same moment t minutes after they started baking. Arkady needs at least n cakes to complete a task, but he currently don't have any. However, he has infinitely many ingredients and one oven. Moreover, Arkady can build one more similar oven to make the process faster, it would take d minutes to build the oven. While the new oven is being built, only old one can bake cakes, after the new oven is built, both ovens bake simultaneously. Arkady can't build more than one oven.
Determine if it is reasonable to build the second oven, i.e. will it decrease the minimum time needed to get n cakes or not. If the time needed with the second oven is the same as with one oven, then it is unreasonable.

Input
The only line contains four integers n, t, k, d (1 ≤ n, t, k, d ≤ 1 000) — the number of cakes needed, the time needed for one oven to bake k cakes, the number of cakes baked at the same time, the time needed to build the second oven.

Output
If it is reasonable to build the second oven, print "YES". Otherwise print "NO".

Note
In the first example it is possible to get 8 cakes in 12 minutes using one oven. The second oven can be built in 5 minutes, so after 6 minutes the first oven bakes 4 cakes, the second oven bakes 4 more ovens after 11 minutes. Thus, it is reasonable to build the second oven.
In the second example it doesn't matter whether we build the second oven or not, thus it takes 12 minutes to bake 8 cakes in both cases. Thus, it is unreasonable to build the second oven.
In the third example the first oven bakes 11 cakes in 3 minutes, that is more than needed 10. It is unreasonable to build the second oven, because its building takes more time that baking the needed number of cakes using the only oven.


---

## 801A (rating 1100)
**Title:** Vicious Keyboard
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Tonio has a keyboard with only two letters, "V" and "K".
One day, he has typed out a string s with only these two letters. He really likes it when the string "VK" appears, so he wishes to change at most one letter in the string (or do no changes) to maximize the number of occurrences of that string. Compute the maximum number of times "VK" can appear as a substring (i. e. a letter "K" right after a letter "V") in the resulting string.

Input
The first line will contain a string s consisting only of uppercase English letters "V" and "K" with length not less than 1 and not greater than 100.

Output
Output a single integer, the maximum number of times "VK" can appear as a substring of the given string after changing at most one character.

Note
For the first case, we do not change any letters. "VK" appears once, which is the maximum number of times it could appear.
For the second case, we can change the second character from a "V" to a "K". This will give us the string "VK". This has one occurrence of the string "VK" as a substring.
For the fourth case, we can change the fourth character from a "K" to a "V". This will give us the string "VKKVKKKKKKVVVVVVVVVK". This has three occurrences of the string "VK" as a substring. We can check no other moves can give us strictly more occurrences.


---

## 813A (rating 1100)
**Title:** The Contest
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Pasha is participating in a contest on one well-known website. This time he wants to win the contest and will do anything to get to the first place!
This contest consists of n problems, and Pasha solves ith problem in a_i time units (his solutions are always correct). At any moment of time he can be thinking about a solution to only one of the problems (that is, he cannot be solving two problems at the same time). The time Pasha spends to send his solutions is negligible. Pasha can send any number of solutions at the same moment.
Unfortunately, there are too many participants, and the website is not always working. Pasha received the information that the website will be working only during m time periods, jth period is represented by its starting moment l_j and ending moment r_j. Of course, Pasha can send his solution only when the website is working. In other words, Pasha can send his solution at some moment T iff there exists a period x such that l_x ≤ T ≤ r_x.
Pasha wants to know his best possible result. We need to tell him the minimal moment of time by which he is able to have solutions to all problems submitted, if he acts optimally, or say that it's impossible no matter how Pasha solves the problems.

Input
The first line contains one integer n (1 ≤ n ≤ 1000) — the number of problems. The second line contains n integers a_i (1 ≤ a_i ≤ 10^(5)) — the time Pasha needs to solve ith problem.
The third line contains one integer m (0 ≤ m ≤ 1000) — the number of periods of time when the website is working. Next m lines represent these periods. jth line contains two numbers l_j and r_j (1 ≤ l_j < r_j ≤ 10^(5)) — the starting and the ending moment of jth period.
It is guaranteed that the periods are not intersecting and are given in chronological order, so for every j > 1 the condition l_j > r_j - 1 is met.

Output
If Pasha can solve and submit all the problems before the end of the contest, print the minimal moment of time by which he can have all the solutions submitted.
Otherwise print "-1" (without brackets).

Note
In the first example Pasha can act like this: he solves the second problem in 4 units of time and sends it immediately. Then he spends 3 time units to solve the first problem and sends it 7 time units after the contest starts, because at this moment the website starts working again.
In the second example Pasha invents the solution only after the website stops working for the last time.
In the third example Pasha sends the solution exactly at the end of the first period.


---

## 825A (rating 1100)
**Title:** Binary Protocol
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp has just invented a new binary protocol for data transmission. He is encoding positive integer decimal number to binary string using following algorithm:
Each digit is represented with number of '1' characters equal to the value of that digit (for 0 it is zero ones).
Digits are written one by one in order corresponding to number and separated by single '0' character.

Though Polycarp learnt how to encode the numbers, he has no idea how to decode them back. Help him calculate the decoded number.

Input
The first line contains one integer number n (1 ≤ n ≤ 89) — length of the string s.
The second line contains string s — sequence of '0' and '1' characters, number in its encoded format. It is guaranteed that the number corresponding to the string is positive and doesn't exceed 10^(9). The string always starts with '1'.

Output
Print the decoded number.


---

## 834B (rating 1100)
**Title:** The Festive Evening
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] It's the end of July – the time when a festive evening is held at Jelly Castle! Guests from all over the kingdom gather here to discuss new trends in the world of confectionery. Yet some of the things discussed here are not supposed to be disclosed to the general public: the information can cause discord in the kingdom of Sweetland in case it turns out to reach the wrong hands. So it's a necessity to not let any uninvited guests in.
There are 26 entrances in Jelly Castle, enumerated with uppercase English letters from A to Z. Because of security measures, each guest is known to be assigned an entrance he should enter the castle through. The door of each entrance is opened right before the first guest's arrival and closed right after the arrival of the last guest that should enter the castle through this entrance. No two guests can enter the castle simultaneously.
For an entrance to be protected from possible intrusion, a candy guard should be assigned to it. There are k such guards in the castle, so if there are more than k opened doors, one of them is going to be left unguarded! Notice that a guard can't leave his post until the door he is assigned to is closed.
Slastyona had a suspicion that there could be uninvited guests at the evening. She knows the order in which the invited guests entered the castle, and wants you to help her check whether there was a moment when more than k doors were opened.

Input
Two integers are given in the first string: the number of guests n and the number of guards k (1 ≤ n ≤ 10^(6), 1 ≤ k ≤ 26).
In the second string, n uppercase English letters s_1s_2... s_n are given, where s_i is the entrance used by the i-th guest.

Output
Output «YES» if at least one door was unguarded during some time, and «NO» otherwise.
You can output each letter in arbitrary case (upper or lower).

Note
In the first sample case, the door A is opened right before the first guest's arrival and closed when the second guest enters the castle. The door B is opened right before the arrival of the third guest, and closed after the fifth one arrives. One guard can handle both doors, as the first one is closed before the second one is opened.
In the second sample case, the door B is opened before the second guest's arrival, but the only guard can't leave the door A unattended, as there is still one more guest that should enter the castle through this door.


---

## 835B (rating 1100)
**Title:** The number on the board
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Some natural number was written on the board. Its sum of digits was not less than k. But you were distracted a bit, and someone changed this number to n, replacing some digits with others. It's known that the length of the number didn't change.
You have to find the minimum number of digits in which these two numbers can differ.

Input
The first line contains integer k (1 ≤ k ≤ 10^(9)).
The second line contains integer n (1 ≤ n < 10^(100000)).
There are no leading zeros in n. It's guaranteed that this situation is possible.

Output
Print the minimum number of digits in which the initial number and n can differ.

Note
In the first example, the initial number could be 12.
In the second example the sum of the digits of n is not less than k. The initial number could be equal to n.


---

## 841B (rating 1100)
**Title:** Godsend
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Leha somehow found an array consisting of n integers. Looking at it, he came up with a task. Two players play the game on the array. Players move one by one. The first player can choose for his move a subsegment of non-zero length with an odd sum of numbers and remove it from the array, after that the remaining parts are glued together into one array and the game continues. The second player can choose a subsegment of non-zero length with an even sum and remove it. Loses the one who can not make a move. Who will win if both play optimally?

Input
First line of input data contains single integer n (1 ≤ n ≤ 10^(6)) — length of the array.
Next line contains n integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 10^(9)).

Output
Output answer in single line. "First", if first player wins, and "Second" otherwise (without quotes).

Note
In first sample first player remove whole array in one move and win.
In second sample first player can't make a move and lose.


---

## 842B (rating 1100)
**Title:** Gleb And Pizza
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Gleb ordered pizza home. When the courier delivered the pizza, he was very upset, because several pieces of sausage lay on the crust, and he does not really like the crust.
The pizza is a circle of radius r and center at the origin. Pizza consists of the main part — circle of radius r - d with center at the origin, and crust around the main part of the width d. Pieces of sausage are also circles. The radius of the i -th piece of the sausage is r_i, and the center is given as a pair (x_i, y_i).
Gleb asks you to help determine the number of pieces of sausage caught on the crust. A piece of sausage got on the crust, if it completely lies on the crust.

Input
First string contains two integer numbers r and d (0 ≤ d < r ≤ 500) — the radius of pizza and the width of crust.
Next line contains one integer number n — the number of pieces of sausage (1 ≤ n ≤ 10^(5)).
Each of next n lines contains three integer numbers x_i, y_i and r_i ( - 500 ≤ x_i, y_i ≤ 500, 0 ≤ r_i ≤ 500), where x_i and y_i are coordinates of the center of i-th peace of sausage, r_i — radius of i-th peace of sausage.

Output
Output the number of pieces of sausage that lay on the crust.

Note
Below is a picture explaining the first example. Circles of green color denote pieces of sausage lying on the crust.
[img]


---

## 845A (rating 1100)
**Title:** Chess Tourney
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Berland annual chess tournament is coming!
Organizers have gathered 2·n chess players who should be divided into two teams with n people each. The first team is sponsored by BerOil and the second team is sponsored by BerMobile. Obviously, organizers should guarantee the win for the team of BerOil.
Thus, organizers should divide all 2·n players into two teams with n people each in such a way that the first team always wins.
Every chess player has its rating r_i. It is known that chess player with the greater rating always wins the player with the lower rating. If their ratings are equal then any of the players can win.
After teams assignment there will come a drawing to form n pairs of opponents: in each pair there is a player from the first team and a player from the second team. Every chess player should be in exactly one pair. Every pair plays once. The drawing is totally random.
Is it possible to divide all 2·n players into two teams with n people each so that the player from the first team in every pair wins regardless of the results of the drawing?

Input
The first line contains one integer n (1 ≤ n ≤ 100).
The second line contains 2·n integers a_1, a_2, ... a_2n (1 ≤ a_i ≤ 1000).

Output
If it's possible to divide all 2·n players into two teams with n people each so that the player from the first team in every pair wins regardless of the results of the drawing, then print "YES". Otherwise print "NO".


---

## 858A (rating 1100)
**Title:** k-rounding
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

For a given positive integer n denote its k-rounding as the minimum positive integer x, such that x ends with k or more zeros in base 10 and is divisible by n.
For example, 4-rounding of 375 is 375·80 = 30000. 30000 is the minimum integer such that it ends with 4 or more zeros and is divisible by 375.
Write a program that will perform the k-rounding of n.

Input
The only line contains two integers n and k (1 ≤ n ≤ 10^(9), 0 ≤ k ≤ 8).

Output
Print the k-rounding of n.


---

## 869A (rating 1100)
**Title:** The Artful Expedient
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Rock... Paper!
After Karen have found the deterministic winning (losing?) strategy for rock-paper-scissors, her brother, Koyomi, comes up with a new game as a substitute. The game works as follows.
A positive integer n is decided first. Both Koyomi and Karen independently choose n distinct positive integers, denoted by x_1, x_2, ..., x_n and y_1, y_2, ..., y_n respectively. They reveal their sequences, and repeat until all of 2n integers become distinct, which is the only final state to be kept and considered.
Then they count the number of ordered pairs (i, j) (1 ≤ i, j ≤ n) such that the value x_i xor y_j equals to one of the 2n integers. Here xor means the bitwise exclusive or operation on two integers, and is denoted by operators ^ and/or xor in most programming languages.
Karen claims a win if the number of such pairs is even, and Koyomi does otherwise. And you're here to help determine the winner of their latest game.

Input
The first line of input contains a positive integer n (1 ≤ n ≤ 2 000) — the length of both sequences.
The second line contains n space-separated integers x_1, x_2, ..., x_n (1 ≤ x_i ≤ 2·10^(6)) — the integers finally chosen by Koyomi.
The third line contains n space-separated integers y_1, y_2, ..., y_n (1 ≤ y_i ≤ 2·10^(6)) — the integers finally chosen by Karen.
Input guarantees that the given 2n integers are pairwise distinct, that is, no pair (i, j) (1 ≤ i, j ≤ n) exists such that one of the following holds: x_i = y_j; i ≠ j and x_i = x_j; i ≠ j and y_i = y_j.

Output
Output one line — the name of the winner, that is, "Koyomi" or "Karen" (without quotes). Please be aware of the capitalization.

Note
In the first example, there are 6 pairs satisfying the constraint: (1, 1), (1, 2), (2, 1), (2, 3), (3, 2) and (3, 3). Thus, Karen wins since 6 is an even number.
In the second example, there are 16 such pairs, and Karen wins again.


---

## 869B (rating 1100)
**Title:** The Eternal Immortality
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Even if the world is full of counterfeits, I still regard it as wonderful.
Pile up herbs and incense, and arise again from the flames and ashes of its predecessor — as is known to many, the phoenix does it like this.
The phoenix has a rather long lifespan, and reincarnates itself once every a! years. Here a! denotes the factorial of integer a, that is, a! = 1 × 2 × ... × a. Specifically, 0! = 1.
Koyomi doesn't care much about this, but before he gets into another mess with oddities, he is interested in the number of times the phoenix will reincarnate in a timespan of b! years, that is, [img]. Note that when b ≥ a this value is always integer.
As the answer can be quite large, it would be enough for Koyomi just to know the last digit of the answer in decimal representation. And you're here to provide Koyomi with this knowledge.

Input
The first and only line of input contains two space-separated integers a and b (0 ≤ a ≤ b ≤ 10^(18)).

Output
Output one line containing a single decimal digit — the last digit of the value that interests Koyomi.

Note
In the first example, the last digit of [img] is 2;
In the second example, the last digit of [img] is 0;
In the third example, the last digit of [img] is 2.


---

## 877A (rating 1100)
**Title:** Alex and broken contest
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One day Alex was creating a contest about his friends, but accidentally deleted it. Fortunately, all the problems were saved, but now he needs to find them among other problems.
But there are too many problems, to do it manually. Alex asks you to write a program, which will determine if a problem is from this contest by its name.
It is known, that problem is from this contest if and only if its name contains one of Alex's friends' name exactly once. His friends' names are "Danil", "Olya", "Slava", "Ann" and "Nikita".
Names are case sensitive.

Input
The only line contains string from lowercase and uppercase letters and "_" symbols of length, not more than 100 — the name of the problem.

Output
Print "YES", if problem is from this contest, and "NO" otherwise.


---

## 883M (rating 1100)
**Title:** Quadcopter Competition
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp takes part in a quadcopter competition. According to the rules a flying robot should:
start the race from some point of a field,
go around the flag,
close cycle returning back to the starting point.

Polycarp knows the coordinates of the starting point (x_1, y_1) and the coordinates of the point where the flag is situated (x_2, y_2). Polycarp’s quadcopter can fly only parallel to the sides of the field each tick changing exactly one coordinate by 1. It means that in one tick the quadcopter can fly from the point (x, y) to any of four points: (x - 1, y), (x + 1, y), (x, y - 1) or (x, y + 1).
Thus the quadcopter path is a closed cycle starting and finishing in (x_1, y_1) and containing the point (x_2, y_2) strictly inside.
[img] The picture corresponds to the first example: the starting (and finishing) point is in (1, 5) and the flag is in (5, 2). What is the minimal length of the quadcopter path?

Input
The first line contains two integer numbers x_1 and y_1 ( - 100 ≤ x_1, y_1 ≤ 100) — coordinates of the quadcopter starting (and finishing) point.
The second line contains two integer numbers x_2 and y_2 ( - 100 ≤ x_2, y_2 ≤ 100) — coordinates of the flag.
It is guaranteed that the quadcopter starting point and the flag do not coincide.

Output
Print the length of minimal path of the quadcopter to surround the flag and return back.


---

## 884B (rating 1100)
**Title:** Japanese Crosswords Strike Back
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A one-dimensional Japanese crossword can be represented as a binary string of length x. An encoding of this crossword is an array a of size n, where n is the number of segments formed completely of 1's, and a_i is the length of i-th segment. No two segments touch or intersect.
For example:
If x = 6 and the crossword is 111011, then its encoding is an array {3, 2};
If x = 8 and the crossword is 01101010, then its encoding is an array {2, 1, 1};
If x = 5 and the crossword is 11111, then its encoding is an array {5};
If x = 5 and the crossword is 00000, then its encoding is an empty array.

Mishka wants to create a new one-dimensional Japanese crossword. He has already picked the length and the encoding for this crossword. And now he needs to check if there is exactly one crossword such that its length and encoding are equal to the length and encoding he picked. Help him to check it!

Input
The first line contains two integer numbers n and x (1 ≤ n ≤ 100000, 1 ≤ x ≤ 10^(9)) — the number of elements in the encoding and the length of the crossword Mishka picked.
The second line contains n integer numbers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10000) — the encoding.

Output
Print YES if there exists exaclty one crossword with chosen length and encoding. Otherwise, print NO.


---

## 898B (rating 1100)
**Title:** Proper Nutrition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has n burles. One bottle of Ber-Cola costs a burles and one Bars bar costs b burles. He can buy any non-negative integer number of bottles of Ber-Cola and any non-negative integer number of Bars bars.
Find out if it's possible to buy some amount of bottles of Ber-Cola and Bars bars and spend exactly n burles.
In other words, you should find two non-negative integers x and y such that Vasya can buy x bottles of Ber-Cola and y Bars bars and x·a + y·b = n or tell that it's impossible.

Input
First line contains single integer n (1 ≤ n ≤ 10 000 000) — amount of money, that Vasya has.
Second line contains single integer a (1 ≤ a ≤ 10 000 000) — cost of one bottle of Ber-Cola.
Third line contains single integer b (1 ≤ b ≤ 10 000 000) — cost of one Bars bar.

Output
If Vasya can't buy Bars and Ber-Cola in such a way to spend exactly n burles print «NO» (without quotes).
Otherwise in first line print «YES» (without quotes). In second line print two non-negative integers x and y — number of bottles of Ber-Cola and number of Bars bars Vasya should buy in order to spend exactly n burles, i.e. x·a + y·b = n. If there are multiple answers print any of them.
Any of numbers x and y can be equal 0.

Note
In first example Vasya can buy two bottles of Ber-Cola and one Bars bar. He will spend exactly 2·2 + 1·3 = 7 burles.
In second example Vasya can spend exactly n burles multiple ways:
buy two bottles of Ber-Cola and five Bars bars;
buy four bottles of Ber-Cola and don't buy Bars bars;
don't buy Ber-Cola and buy 10 Bars bars.

In third example it's impossible to but Ber-Cola and Bars bars in order to spend exactly n burles.


---

## 902A (rating 1100)
**Title:** Visiting a Friend
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Pig is visiting a friend.
Pig's house is located at point 0, and his friend's house is located at point m on an axis.
Pig can use teleports to move along the axis.
To use a teleport, Pig should come to a certain point (where the teleport is located) and choose where to move: for each teleport there is the rightmost point it can move Pig to, this point is known as the limit of the teleport.
Formally, a teleport located at point x with limit y can move Pig from point x to any point within the segment [x; y], including the bounds.
[img] Determine if Pig can visit the friend using teleports only, or he should use his car.

Input
The first line contains two integers n and m (1 ≤ n ≤ 100, 1 ≤ m ≤ 100) — the number of teleports and the location of the friend's house.
The next n lines contain information about teleports.
The i-th of these lines contains two integers a_i and b_i (0 ≤ a_i ≤ b_i ≤ m), where a_i is the location of the i-th teleport, and b_i is its limit.
It is guaranteed that a_i ≥ a_i - 1 for every i (2 ≤ i ≤ n).

Output
Print "YES" if there is a path from Pig's house to his friend's house that uses only teleports, and "NO" otherwise.
You can print each letter in arbitrary case (upper or lower).

Note
The first example is shown on the picture below:
[img] Pig can use the first teleport from his house (point 0) to reach point 2, then using the second teleport go from point 2 to point 3, then using the third teleport go from point 3 to point 5, where his friend lives.
The second example is shown on the picture below:
[img] You can see that there is no path from Pig's house to his friend's house that uses only teleports.


---

## 911A (rating 1100)
**Title:** Nearest Minimums
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given an array of n integer numbers a_0, a_1, ..., a_n - 1. Find the distance between two closest (nearest) minimums in it. It is guaranteed that in the array a minimum occurs at least two times.

Input
The first line contains positive integer n (2 ≤ n ≤ 10^(5)) — size of the given array. The second line contains n integers a_0, a_1, ..., a_n - 1 (1 ≤ a_i ≤ 10^(9)) — elements of the array. It is guaranteed that in the array a minimum occurs at least two times.

Output
Print the only number — distance between two nearest minimums in the array.


---

## 919B (rating 1100)
**Title:** Perfect Number
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

We consider a positive integer perfect, if and only if the sum of its digits is exactly $10$. Given a positive integer $k$, your task is to find the $k$-th smallest perfect positive integer.

Input
A single line with a positive integer $k$ ($1 \leq k \leq 10\,000$).

Output
A single number, denoting the $k$-th smallest perfect integer.

Note
The first perfect integer is $19$ and the second one is $28$.


---

## 938B (rating 1100)
**Title:** Run For Your Prize
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You and your friend are participating in a TV show "Run For Your Prize".
At the start of the show n prizes are located on a straight line. i-th prize is located at position a_i. Positions of all prizes are distinct. You start at position 1, your friend — at position 10^(6) (and there is no prize in any of these two positions). You have to work as a team and collect all prizes in minimum possible time, in any order.
You know that it takes exactly 1 second to move from position x to position x + 1 or x - 1, both for you and your friend. You also have trained enough to instantly pick up any prize, if its position is equal to your current position (and the same is true for your friend). Carrying prizes does not affect your speed (or your friend's speed) at all.
Now you may discuss your strategy with your friend and decide who will pick up each prize. Remember that every prize must be picked up, either by you or by your friend.
What is the minimum number of seconds it will take to pick up all the prizes?

Input
The first line contains one integer n (1 ≤ n ≤ 10^(5)) — the number of prizes.
The second line contains n integers a_1, a_2, ..., a_n (2 ≤ a_i ≤ 10^(6) - 1) — the positions of the prizes. No two prizes are located at the same position. Positions are given in ascending order.

Output
Print one integer — the minimum number of seconds it will take to collect all prizes.

Note
In the first example you take all the prizes: take the first at 1, the second at 2 and the third at 8.
In the second example you take the first prize in 1 second and your friend takes the other in 5 seconds, you do this simultaneously, so the total time is 5.


---

## 946B (rating 1100)
**Title:** Weird Subtraction Process
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have two variables a and b. Consider the following sequence of actions performed with these variables:
If a = 0 or b = 0, end the process. Otherwise, go to step 2;
If a ≥ 2·b, then set the value of a to a - 2·b, and repeat step 1. Otherwise, go to step 3;
If b ≥ 2·a, then set the value of b to b - 2·a, and repeat step 1. Otherwise, end the process.

Initially the values of a and b are positive integers, and so the process will be finite.
You have to determine the values of a and b after the process ends.

Input
The only line of the input contains two integers n and m (1 ≤ n, m ≤ 10^(18)). n is the initial value of variable a, and m is the initial value of variable b.

Output
Print two integers — the values of a and b after the end of the process.

Note
Explanations to the samples:
a = 12, b = 5 [img] a = 2, b = 5 [img] a = 2, b = 1 [img] a = 0, b = 1;
a = 31, b = 12 [img] a = 7, b = 12.


---

## 950B (rating 1100)
**Title:** Intercepted Message
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Hacker Zhorik wants to decipher two secret messages he intercepted yesterday. Yeah message is a sequence of encrypted blocks, each of them consists of several bytes of information.
Zhorik knows that each of the messages is an archive containing one or more files. Zhorik knows how each of these archives was transferred through the network: if an archive consists of k files of sizes l_1, l_2, ..., l_k bytes, then the i-th file is split to one or more blocks b_i, 1, b_i, 2, ..., b_i, m_i (here the total length of the blocks b_i, 1 + b_i, 2 + ... + b_i, m_i is equal to the length of the file l_i), and after that all blocks are transferred through the network, maintaining the order of files in the archive.
Zhorik thinks that the two messages contain the same archive, because their total lengths are equal. However, each file can be split in blocks in different ways in the two messages.
You are given the lengths of blocks in each of the two messages. Help Zhorik to determine what is the maximum number of files could be in the archive, if the Zhorik's assumption is correct.

Input
The first line contains two integers n, m (1 ≤ n, m ≤ 10^(5)) — the number of blocks in the first and in the second messages.
The second line contains n integers x_1, x_2, ..., x_n (1 ≤ x_i ≤ 10^(6)) — the length of the blocks that form the first message.
The third line contains m integers y_1, y_2, ..., y_m (1 ≤ y_i ≤ 10^(6)) — the length of the blocks that form the second message.
It is guaranteed that x_1 + ... + x_n = y_1 + ... + y_m. Also, it is guaranteed that x_1 + ... + x_n ≤ 10^(6).

Output
Print the maximum number of files the intercepted array could consist of.

Note
In the first example the maximum number of files in the archive is 3. For example, it is possible that in the archive are three files of sizes 2 + 5 = 7, 15 = 3 + 1 + 11 = 8 + 2 + 4 + 1 and 4 + 4 = 8.
In the second example it is possible that the archive contains two files of sizes 1 and 110 = 10 + 100 = 100 + 10. Note that the order of files is kept while transferring archives through the network, so we can't say that there are three files of sizes 1, 10 and 100.
In the third example the only possibility is that the archive contains a single file of size 4.


---

## 955A (rating 1100)
**Title:** Feed the cat
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After waking up at hh:mm, Andrew realised that he had forgotten to feed his only cat for yet another time (guess why there's only one cat). The cat's current hunger level is H points, moreover each minute without food increases his hunger by D points.
At any time Andrew can visit the store where tasty buns are sold (you can assume that is doesn't take time to get to the store and back). One such bun costs C roubles and decreases hunger by N points. Since the demand for bakery drops heavily in the evening, there is a special 20% discount for buns starting from 20:00 (note that the cost might become rational). Of course, buns cannot be sold by parts.
Determine the minimum amount of money Andrew has to spend in order to feed his cat. The cat is considered fed if its hunger level is less than or equal to zero.

Input
The first line contains two integers hh and mm (00 ≤ hh ≤ 23, 00 ≤ mm ≤ 59) — the time of Andrew's awakening.
The second line contains four integers H, D, C and N (1 ≤ H ≤ 10^(5), 1 ≤ D, C, N ≤ 10^(2)).

Output
Output the minimum amount of money to within three decimal digits. You answer is considered correct, if its absolute or relative error does not exceed 10^( - 4).
Formally, let your answer be a, and the jury's answer be b. Your answer is considered correct if [img].

Note
In the first sample Andrew can visit the store at exactly 20:00. The cat's hunger will be equal to 315, hence it will be necessary to purchase 315 buns. The discount makes the final answer 25200 roubles.
In the second sample it's optimal to visit the store right after he wakes up. Then he'll have to buy 91 bins per 15 roubles each and spend a total of 1365 roubles.


---

## 967A (rating 1100)
**Title:** Mind the Gap
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

These days Arkady works as an air traffic controller at a large airport. He controls a runway which is usually used for landings only. Thus, he has a schedule of planes that are landing in the nearest future, each landing lasts $1$ minute.
He was asked to insert one takeoff in the schedule. The takeoff takes $1$ minute itself, but for safety reasons there should be a time space between the takeoff and any landing of at least $s$ minutes from both sides.
Find the earliest time when Arkady can insert the takeoff.

Input
The first line of input contains two integers $n$ and $s$ ($1 \le n \le 100$, $1 \le s \le 60$) — the number of landings on the schedule and the minimum allowed time (in minutes) between a landing and a takeoff.
Each of next $n$ lines contains two integers $h$ and $m$ ($0 \le h \le 23$, $0 \le m \le 59$) — the time, in hours and minutes, when a plane will land, starting from current moment (i. e. the current time is $0$ $0$). These times are given in increasing order.

Output
Print two integers $h$ and $m$ — the hour and the minute from the current moment of the earliest time Arkady can insert the takeoff.

Note
In the first example note that there is not enough time between 1:20 and 3:21, because each landing and the takeoff take one minute.
In the second example there is no gaps in the schedule, so Arkady can only add takeoff after all landings. Note that it is possible that one should wait more than $24$ hours to insert the takeoff.
In the third example Arkady can insert the takeoff even between the first landing.


---

## 975B (rating 1100)
**Title:** Mancala
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Mancala is a game famous in the Middle East. It is played on a board that consists of 14 holes.
[img] Initially, each hole has $a_i$ stones. When a player makes a move, he chooses a hole which contains a positive number of stones. He takes all the stones inside it and then redistributes these stones one by one in the next holes in a counter-clockwise direction.
Note that the counter-clockwise order means if the player takes the stones from hole $i$, he will put one stone in the $(i+1)$-th hole, then in the $(i+2)$-th, etc. If he puts a stone in the $14$-th hole, the next one will be put in the first hole.
After the move, the player collects all the stones from holes that contain even number of stones. The number of stones collected by player is the score, according to Resli.
Resli is a famous Mancala player. He wants to know the maximum score he can obtain after one move.

Input
The only line contains 14 integers $a_1, a_2, \ldots, a_{14}$ ($0 \leq a_i \leq 10^9$) — the number of stones in each hole.
It is guaranteed that for any $i$ ($1\leq i \leq 14$) $a_i$ is either zero or odd, and there is at least one stone in the board.

Output
Output one integer, the maximum possible score after one move.

Note
In the first test case the board after the move from the hole with $7$ stones will look like 1 2 2 0 0 0 0 0 0 0 1 1 1 1. Then the player collects the even numbers and ends up with a score equal to $4$.


---

## 984B (rating 1100)
**Title:** Minesweeper
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

One day Alex decided to remember childhood when computers were not too powerful and lots of people played only default games. Alex enjoyed playing Minesweeper that time. He imagined that he saved world from bombs planted by terrorists, but he rarely won.
Alex has grown up since then, so he easily wins the most difficult levels. This quickly bored him, and he thought: what if the computer gave him invalid fields in the childhood and Alex could not win because of it?
He needs your help to check it.
A Minesweeper field is a rectangle $n \times m$, where each cell is either empty, or contains a digit from $1$ to $8$, or a bomb. The field is valid if for each cell:
if there is a digit $k$ in the cell, then exactly $k$ neighboring cells have bombs.
if the cell is empty, then all neighboring cells have no bombs.

Two cells are neighbors if they have a common side or a corner (i. e. a cell has at most $8$ neighboring cells).

Input
The first line contains two integers $n$ and $m$ ($1 \le n, m \le 100$) — the sizes of the field.
The next $n$ lines contain the description of the field. Each line contains $m$ characters, each of them is "." (if this cell is empty), "*" (if there is bomb in this cell), or a digit from $1$ to $8$, inclusive.

Output
Print "YES", if the field is valid and "NO" otherwise.
You can choose the case (lower or upper) for each letter arbitrarily.

Note
In the second example the answer is "NO" because, if the positions of the bombs are preserved, the first line of the field should be *2*1.
You can read more about Minesweeper in Wikipedia's article.


---

## 985A (rating 1100)
**Title:** Chess Placing
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a chessboard of size 1 × n. It is guaranteed that n is even. The chessboard is painted like this: "BWBW...BW".
Some cells of the board are occupied by the chess pieces. Each cell contains no more than one chess piece. It is known that the total number of pieces equals to [img].
In one step you can move one of the pieces one cell to the left or to the right. You cannot move pieces beyond the borders of the board. You also cannot move pieces to the cells that are already occupied.
Your task is to place all the pieces in the cells of the same color using the minimum number of moves (all the pieces must occupy only the black cells or only the white cells after all the moves are made).

Input
The first line of the input contains one integer n (2 ≤ n ≤ 100, n is even) — the size of the chessboard.
The second line of the input contains [img] integer numbers [img] (1 ≤ p_i ≤ n) — initial positions of the pieces. It is guaranteed that all the positions are distinct.

Output
Print one integer — the minimum number of moves you have to make to place all the pieces in the cells of the same color.

Note
In the first example the only possible strategy is to move the piece at the position 6 to the position 5 and move the piece at the position 2 to the position 3. Notice that if you decide to place the pieces in the white cells the minimum number of moves will be 3.
In the second example the possible strategy is to move [img] in 4 moves, then [img] in 3 moves, [img] in 2 moves and [img] in 1 move.


---

## 987B (rating 1100)
**Title:** High School: Become Human
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Year 2118. Androids are in mass production for decades now, and they do all the work for humans. But androids have to go to school to be able to solve creative tasks. Just like humans before.
It turns out that high school struggles are not gone. If someone is not like others, he is bullied. Vasya-8800 is an economy-class android which is produced by a little-known company. His design is not perfect, his characteristics also could be better. So he is bullied by other androids.
One of the popular pranks on Vasya is to force him to compare $x^y$ with $y^x$. Other androids can do it in milliseconds while Vasya's memory is too small to store such big numbers.
Please help Vasya! Write a fast program to compare $x^y$ with $y^x$ for Vasya, maybe then other androids will respect him.

Input
On the only line of input there are two integers $x$ and $y$ ($1 \le x, y \le 10^{9}$).

Output
If $x^y \lt y^x$, then print '<' (without quotes). If $x^y \gt y^x$, then print '>' (without quotes). If $x^y = y^x$, then print '=' (without quotes).

Note
In the first example $5^8 = 5 \cdot 5 \cdot 5 \cdot 5 \cdot 5 \cdot 5 \cdot 5 \cdot 5 = 390625$, and $8^5 = 8 \cdot 8 \cdot 8 \cdot 8 \cdot 8 = 32768$. So you should print '>'.
In the second example $10^3 = 1000 \lt 3^{10} = 59049$.
In the third example $6^6 = 46656 = 6^6$.


---

## 988B (rating 1100)
**Title:** Substrings Sort
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ strings. Each string consists of lowercase English letters. Rearrange (reorder) the given strings in such a way that for every string, all strings that are placed before it are its substrings.
String $a$ is a substring of string $b$ if it is possible to choose several consecutive letters in $b$ in such a way that they form $a$. For example, string "for" is contained as a substring in strings "codeforces", "for" and "therefore", but is not contained as a substring in strings "four", "fofo" and "rof".

Input
The first line contains an integer $n$ ($1 \le n \le 100$) — the number of strings.
The next $n$ lines contain the given strings. The number of letters in each string is from $1$ to $100$, inclusive. Each string consists of lowercase English letters.
Some strings might be equal.

Output
If it is impossible to reorder $n$ given strings in required order, print "NO" (without quotes).
Otherwise print "YES" (without quotes) and $n$ given strings in required order.

Note
In the second example you cannot reorder the strings because the string "abab" is not a substring of the string "abacaba".


---

## 1001A (rating 1100)
**Title:** Generate plus state or minus state
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a qubit in state [img] and an integer sign.
Your task is to convert the given qubit to state [img] if sign = 1 or [img] if sign = - 1.

Input
You have to implement an operation which takes a qubit and an integer as an input and has no output. The "output" of your solution is the state in which it left the input qubit.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (q : Qubit, sign : Int) : ()
{
body
{
// your code here
}
}
}


---

## 1015C (rating 1100)
**Title:** Songs Compression
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ivan has $n$ songs on his phone. The size of the $i$-th song is $a_i$ bytes. Ivan also has a flash drive which can hold at most $m$ bytes in total. Initially, his flash drive is empty.
Ivan wants to copy all $n$ songs to the flash drive. He can compress the songs. If he compresses the $i$-th song, the size of the $i$-th song reduces from $a_i$ to $b_i$ bytes ($b_i \lt a_i$).
Ivan can compress any subset of the songs (possibly empty) and copy all the songs to his flash drive if the sum of their sizes is at most $m$. He can compress any subset of the songs (not necessarily contiguous).
Ivan wants to find the minimum number of songs he needs to compress in such a way that all his songs fit on the drive (i.e. the sum of their sizes is less than or equal to $m$).
If it is impossible to copy all the songs (even if Ivan compresses all the songs), print "-1". Otherwise print the minimum number of songs Ivan needs to compress.

Input
The first line of the input contains two integers $n$ and $m$ ($1 \le n \le 10^5, 1 \le m \le 10^9$) — the number of the songs on Ivan's phone and the capacity of Ivan's flash drive.
The next $n$ lines contain two integers each: the $i$-th line contains two integers $a_i$ and $b_i$ ($1 \le a_i, b_i \le 10^9$, $a_i \gt b_i$) — the initial size of the $i$-th song and the size of the $i$-th song after compression.

Output
If it is impossible to compress a subset of the songs in such a way that all songs fit on the flash drive, print "-1". Otherwise print the minimum number of the songs to compress.

Note
In the first example Ivan can compress the first and the third songs so after these moves the sum of sizes will be equal to $8 + 7 + 1 + 5 = 21 \le 21$. Also Ivan can compress the first and the second songs, then the sum of sizes will be equal $8 + 4 + 3 + 5 = 20 \le 21$. Note that compressing any single song is not sufficient to copy all the songs on the flash drive (for example, after compressing the second song the sum of sizes will be equal to $10 + 4 + 3 + 5 = 22 \gt 21$).
In the second example even if Ivan compresses all the songs the sum of sizes will be equal $8 + 4 + 1 + 4 = 17 \gt 16$.


---

## 1030B (rating 1100)
**Title:** Vasya and Cornfield
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya owns a cornfield which can be defined with two integers $n$ and $d$. The cornfield can be represented as rectangle with vertices having Cartesian coordinates $(0, d), (d, 0), (n, n - d)$ and $(n - d, n)$.
[img] An example of a cornfield with $n = 7$ and $d = 2$. Vasya also knows that there are $m$ grasshoppers near the field (maybe even inside it). The $i$-th grasshopper is at the point $(x_i, y_i)$. Vasya does not like when grasshoppers eat his corn, so for each grasshopper he wants to know whether its position is inside the cornfield (including the border) or outside.
Help Vasya! For each grasshopper determine if it is inside the field (including the border).

Input
The first line contains two integers $n$ and $d$ ($1 \le d \lt n \le 100$).
The second line contains a single integer $m$ ($1 \le m \le 100$) — the number of grasshoppers.
The $i$-th of the next $m$ lines contains two integers $x_i$ and $y_i$ ($0 \le x_i, y_i \le n$) — position of the $i$-th grasshopper.

Output
Print $m$ lines. The $i$-th line should contain "YES" if the position of the $i$-th grasshopper lies inside or on the border of the cornfield. Otherwise the $i$-th line should contain "NO".
You can print each letter in any case (upper or lower).

Note
The cornfield from the first example is pictured above. Grasshoppers with indices $1$ (coordinates $(2, 4)$) and $4$ (coordinates $(4, 5)$) are inside the cornfield.
The cornfield from the second example is pictured below. Grasshoppers with indices $1$ (coordinates $(4, 4)$), $3$ (coordinates $(8, 1)$) and $4$ (coordinates $(6, 1)$) are inside the cornfield.
[img]


---

## 1033B (rating 1100)
**Title:** Square Difference
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice has a lovely piece of cloth. It has the shape of a square with a side of length $a$ centimeters. Bob also wants such piece of cloth. He would prefer a square with a side of length $b$ centimeters (where $b \lt a$). Alice wanted to make Bob happy, so she cut the needed square out of the corner of her piece and gave it to Bob. Now she is left with an ugly L shaped cloth (see pictures below).
Alice would like to know whether the area of her cloth expressed in square centimeters is prime. Could you help her to determine it?

Input
The first line contains a number $t$ ($1 \leq t \leq 5$) — the number of test cases.
Each of the next $t$ lines describes the $i$-th test case. It contains two integers $a$ and $b~(1 \leq b \lt a \leq 10^{11})$ — the side length of Alice's square and the side length of the square that Bob wants.

Output
Print $t$ lines, where the $i$-th line is the answer to the $i$-th test case. Print "YES" (without quotes) if the area of the remaining piece of cloth is prime, otherwise print "NO".
You can print each letter in an arbitrary case (upper or lower).

Note
The figure below depicts the first test case. The blue part corresponds to the piece which belongs to Bob, and the red part is the piece that Alice keeps for herself. The area of the red part is $6^2 - 5^2 = 36 - 25 = 11$, which is prime, so the answer is "YES".
[img] In the second case, the area is $16^2 - 13^2 = 87$, which is divisible by $3$.
[img] In the third case, the area of the remaining piece is $61690850361^2 - 24777622630^2 = 3191830435068605713421$. This number is not prime because $3191830435068605713421 = 36913227731 \cdot 86468472991 $.
In the last case, the area is $34^2 - 33^2 = 67$.


---

## 1038B (rating 1100)
**Title:** Non-Coprime Partition
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Find out if it is possible to partition the first $n$ positive integers into two non-empty disjoint sets $S_1$ and $S_2$ such that:
$\mathrm{gcd}(\mathrm{sum}(S_1), \mathrm{sum}(S_2)) \gt 1$ Here $\mathrm{sum}(S)$ denotes the sum of all elements present in set $S$ and $\mathrm{gcd}$ means thegreatest common divisor.
Every integer number from $1$ to $n$ should be present in exactly one of $S_1$ or $S_2$.

Input
The only line of the input contains a single integer $n$ ($1 \le n \le 45\,000$)

Output
If such partition doesn't exist, print "No" (quotes for clarity).
Otherwise, print "Yes" (quotes for clarity), followed by two lines, describing $S_1$ and $S_2$ respectively.
Each set description starts with the set size, followed by the elements of the set in any order. Each set must be non-empty.
If there are multiple possible partitions — print any of them.

Note
In the first example, there is no way to partition a single number into two non-empty sets, hence the answer is "No".
In the second example, the sums of the sets are $2$ and $4$ respectively. The $\mathrm{gcd}(2, 4) = 2 \gt 1$, hence that is one of the possible answers.


---

## 1042A (rating 1100)
**Title:** Benches
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ benches in the Berland Central park. It is known that $a_i$ people are currently sitting on the $i$-th bench. Another $m$ people are coming to the park and each of them is going to have a seat on some bench out of $n$ available.
Let $k$ be the maximum number of people sitting on one bench after additional $m$ people came to the park. Calculate the minimum possible $k$ and the maximum possible $k$.
Nobody leaves the taken seat during the whole process.

Input
The first line contains a single integer $n$ $(1 \le n \le 100)$ — the number of benches in the park.
The second line contains a single integer $m$ $(1 \le m \le 10\,000)$ — the number of people additionally coming to the park.
Each of the next $n$ lines contains a single integer $a_i$ $(1 \le a_i \le 100)$ — the initial number of people on the $i$-th bench.

Output
Print the minimum possible $k$ and the maximum possible $k$, where $k$ is the maximum number of people sitting on one bench after additional $m$ people came to the park.

Note
In the first example, each of four benches is occupied by a single person. The minimum $k$ is $3$. For example, it is possible to achieve if two newcomers occupy the first bench, one occupies the second bench, one occupies the third bench, and two remaining — the fourth bench. The maximum $k$ is $7$. That requires all six new people to occupy the same bench.
The second example has its minimum $k$ equal to $15$ and maximum $k$ equal to $15$, as there is just a single bench in the park and all $10$ people will occupy it.


---

## 1060B (rating 1100)
**Title:** Maximum Sum of Digits
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given a positive integer $n$.
Let $S(x)$ be sum of digits in base 10 representation of $x$, for example, $S(123) = 1 + 2 + 3 = 6$, $S(0) = 0$.
Your task is to find two integers $a, b$, such that $0 \leq a, b \leq n$, $a + b = n$ and $S(a) + S(b)$ is the largest possible among all such pairs.

Input
The only line of input contains an integer $n$ $(1 \leq n \leq 10^{12})$.

Output
Print largest $S(a) + S(b)$ among all pairs of integers $a, b$, such that $0 \leq a, b \leq n$ and $a + b = n$.

Note
In the first example, you can choose, for example, $a = 17$ and $b = 18$, so that $S(17) + S(18) = 1 + 7 + 1 + 8 = 17$. It can be shown that it is impossible to get a larger answer.
In the second test example, you can choose, for example, $a = 5000000001$ and $b = 4999999999$, with $S(5000000001) + S(4999999999) = 91$. It can be shown that it is impossible to get a larger answer.


---

## 1066A (rating 1100)
**Title:** Vova and Train
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vova plans to go to the conference by train. Initially, the train is at the point $1$ and the destination point of the path is the point $L$. The speed of the train is $1$ length unit per minute (i.e. at the first minute the train is at the point $1$, at the second minute — at the point $2$ and so on).
There are lanterns on the path. They are placed at the points with coordinates divisible by $v$ (i.e. the first lantern is at the point $v$, the second is at the point $2v$ and so on).
There is also exactly one standing train which occupies all the points from $l$ to $r$ inclusive.
Vova can see the lantern at the point $p$ if $p$ is divisible by $v$ and there is no standing train at this position ($p \not\in [l; r]$). Thus, if the point with the lantern is one of the points covered by the standing train, Vova can't see this lantern.
Your problem is to say the number of lanterns Vova will see during the path. Vova plans to go to $t$ different conferences, so you should answer $t$ independent queries.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of queries.
Then $t$ lines follow. The $i$-th line contains four integers $L_i, v_i, l_i, r_i$ ($1 \le L, v \le 10^9$, $1 \le l \le r \le L$) — destination point of the $i$-th path, the period of the lantern appearance and the segment occupied by the standing train.

Output
Print $t$ lines. The $i$-th line should contain one integer — the answer for the $i$-th query.

Note
For the first example query, the answer is $3$. There are lanterns at positions $2$, $4$, $6$, $8$ and $10$, but Vova didn't see the lanterns at positions $4$ and $6$ because of the standing train.
For the second example query, the answer is $0$ because the only lantern is at the point $51$ and there is also a standing train at this point.
For the third example query, the answer is $1134$ because there are $1234$ lanterns, but Vova didn't see the lanterns from the position $100$ to the position $199$ inclusive.
For the fourth example query, the answer is $0$ because the standing train covers the whole path.


---

## 1070K (rating 1100)
**Title:** Video Posts
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp took $n$ videos, the duration of the $i$-th video is $a_i$ seconds. The videos are listed in the chronological order, i.e. the $1$-st video is the earliest, the $2$-nd video is the next, ..., the $n$-th video is the last.
Now Polycarp wants to publish exactly $k$ ($1 \le k \le n$) posts in Instabram. Each video should be a part of a single post. The posts should preserve the chronological order, it means that the first post should contain one or more of the earliest videos, the second post should contain a block (one or more videos) going next and so on. In other words, if the number of videos in the $j$-th post is $s_j$ then:
$s_1+s_2+\dots+s_k=n$ ($s_i \gt 0$),
the first post contains the videos: $1, 2, \dots, s_1$;
the second post contains the videos: $s_1+1, s_1+2, \dots, s_1+s_2$;
the third post contains the videos: $s_1+s_2+1, s_1+s_2+2, \dots, s_1+s_2+s_3$;
...
the $k$-th post contains videos: $n-s_k+1,n-s_k+2,\dots,n$.

Polycarp is a perfectionist, he wants the total duration of videos in each post to be the same.
Help Polycarp to find such positive integer values $s_1, s_2, \dots, s_k$ that satisfy all the conditions above.

Input
The first line contains two integers $n$ and $k$ ($1 \le k \le n \le 10^5$). The next line contains $n$ positive integer numbers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^4$), where $a_i$ is the duration of the $i$-th video.

Output
If solution exists, print "Yes" in the first line. Print $k$ positive integers $s_1, s_2, \dots, s_k$ ($s_1+s_2+\dots+s_k=n$) in the second line. The total duration of videos in each post should be the same. It can be easily proven that the answer is unique (if it exists).
If there is no solution, print a single line "No".


---

## 1085B (rating 1100)
**Title:** Div Times Mod
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya likes to solve equations. Today he wants to solve $(x~\mathrm{div}~k) \cdot (x \bmod k) = n$, where $\mathrm{div}$ and $\mathrm{mod}$ stand for integer division and modulo operations (refer to the Notes below for exact definition). In this equation, $k$ and $n$ are positive integer parameters, and $x$ is a positive integer unknown. If there are several solutions, Vasya wants to find the smallest possible $x$. Can you help him?

Input
The first line contains two integers $n$ and $k$ ($1 \leq n \leq 10^6$, $2 \leq k \leq 1000$).

Output
Print a single integer $x$ — the smallest positive integer solution to $(x~\mathrm{div}~k) \cdot (x \bmod k) = n$. It is guaranteed that this equation has at least one positive integer solution.

Note
The result of integer division $a~\mathrm{div}~b$ is equal to the largest integer $c$ such that $b \cdot c \leq a$. $a$ modulo $b$ (shortened $a \bmod b$) is the only integer $c$ such that $0 \leq c \lt b$, and $a - c$ is divisible by $b$.
In the first sample, $11~\mathrm{div}~3 = 3$ and $11 \bmod 3 = 2$. Since $3 \cdot 2 = 6$, then $x = 11$ is a solution to $(x~\mathrm{div}~3) \cdot (x \bmod 3) = 6$. One can see that $19$ is the only other positive integer solution, hence $11$ is the smallest one.


---

## 1099B (rating 1100)
**Title:** Squares and Segments
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Sofia is in fourth grade. Today in the geometry lesson she learned about segments and squares. On the way home, she decided to draw $n$ squares in the snow with a side length of $1$. For simplicity, we assume that Sofia lives on a plane and can draw only segments of length $1$, parallel to the coordinate axes, with vertices at integer points.
In order to draw a segment, Sofia proceeds as follows. If she wants to draw a vertical segment with the coordinates of the ends $(x, y)$ and $(x, y+1)$. Then Sofia looks if there is already a drawn segment with the coordinates of the ends $(x', y)$ and $(x', y+1)$ for some $x'$. If such a segment exists, then Sofia quickly draws a new segment, using the old one as a guideline. If there is no such segment, then Sofia has to take a ruler and measure a new segment for a long time. Same thing happens when Sofia wants to draw a horizontal segment, but only now she checks for the existence of a segment with the same coordinates $x$, $x+1$ and the differing coordinate $y$.
For example, if Sofia needs to draw one square, she will have to draw two segments using a ruler:
[img] After that, she can draw the remaining two segments, using the first two as a guide:
[img] If Sofia needs to draw two squares, she will have to draw three segments using a ruler:
[img] After that, she can draw the remaining four segments, using the first three as a guide:
[img] Sofia is in a hurry, so she wants to minimize the number of segments that she will have to draw with a ruler without a guide. Help her find this minimum number.

Input
The only line of input contains a single integer $n$ ($1 \le n \le 10^{9}$), the number of squares that Sofia wants to draw.

Output
Print single integer, the minimum number of segments that Sofia will have to draw with a ruler without a guide in order to draw $n$ squares in the manner described above.


---

## 1105A (rating 1100)
**Title:** Salem and Sticks 
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Salem gave you $n$ sticks with integer positive lengths $a_1, a_2, \ldots, a_n$.
For every stick, you can change its length to any other positive integer length (that is, either shrink or stretch it). The cost of changing the stick's length from $a$ to $b$ is $|a - b|$, where $|x|$ means the absolute value of $x$.
A stick length $a_i$ is called almost good for some integer $t$ if $|a_i - t| \le 1$.
Salem asks you to change the lengths of some sticks (possibly all or none), such that all sticks' lengths are almost good for some positive integer $t$ and the total cost of changing is minimum possible. The value of $t$ is not fixed in advance and you can choose it as any positive integer.
As an answer, print the value of $t$ and the minimum cost. If there are multiple optimal choices for $t$, print any of them.

Input
The first line contains a single integer $n$ ($1 \le n \le 1000$) — the number of sticks.
The second line contains $n$ integers $a_i$ ($1 \le a_i \le 100$) — the lengths of the sticks.

Output
Print the value of $t$ and the minimum possible cost. If there are multiple optimal choices for $t$, print any of them.

Note
In the first example, we can change $1$ into $2$ and $10$ into $4$ with cost $|1 - 2| + |10 - 4| = 1 + 6 = 7$ and the resulting lengths $[2, 4, 4]$ are almost good for $t = 3$.
In the second example, the sticks lengths are already almost good for $t = 2$, so we don't have to do anything.


---

## 1105B (rating 1100)
**Title:** Zuhair and Strings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a string $s$ of length $n$ and integer $k$ ($1 \le k \le n$). The string $s$ has a level $x$, if $x$ is largest non-negative integer, such that it's possible to find in $s$:
$x$ non-intersecting (non-overlapping) substrings of length $k$,
all characters of these $x$ substrings are the same (i.e. each substring contains only one distinct character and this character is the same for all the substrings).

A substring is a sequence of consecutive (adjacent) characters, it is defined by two integers $i$ and $j$ ($1 \le i \le j \le n$), denoted as $s[i \dots j]$ = "$s_{i}s_{i+1} \dots s_{j}$".
For example, if $k = 2$, then:
the string "aabb" has level $1$ (you can select substring "aa"),
the strings "zzzz" and "zzbzz" has level $2$ (you can select two non-intersecting substrings "zz" in each of them),
the strings "abed" and "aca" have level $0$ (you can't find at least one substring of the length $k=2$ containing the only distinct character).

Zuhair gave you the integer $k$ and the string $s$ of length $n$. You need to find $x$, the level of the string $s$.

Input
The first line contains two integers $n$ and $k$ ($1 \le k \le n \le 2 \cdot 10^5$) — the length of the string and the value of $k$.
The second line contains the string $s$ of length $n$ consisting only of lowercase Latin letters.

Output
Print a single integer $x$ — the level of the string.

Note
In the first example, we can select $2$ non-intersecting substrings consisting of letter 'a': "(aa)ac(aa)bb", so the level is $2$.
In the second example, we can select either substring "a" or "b" to get the answer $1$.


---

## 1108B (rating 1100)
**Title:** Divisors of Two Integers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently you have received two positive integer numbers $x$ and $y$. You forgot them, but you remembered a shuffled list containing all divisors of $x$ (including $1$ and $x$) and all divisors of $y$ (including $1$ and $y$). If $d$ is a divisor of both numbers $x$ and $y$ at the same time, there are two occurrences of $d$ in the list.
For example, if $x=4$ and $y=6$ then the given list can be any permutation of the list $[1, 2, 4, 1, 2, 3, 6]$. Some of the possible lists are: $[1, 1, 2, 4, 6, 3, 2]$, $[4, 6, 1, 1, 2, 3, 2]$ or $[1, 6, 3, 2, 4, 1, 2]$.
Your problem is to restore suitable positive integer numbers $x$ and $y$ that would yield the same list of divisors (possibly in different order).
It is guaranteed that the answer exists, i.e. the given list of divisors corresponds to some positive integers $x$ and $y$.

Input
The first line contains one integer $n$ ($2 \le n \le 128$) — the number of divisors of $x$ and $y$.
The second line of the input contains $n$ integers $d_1, d_2, \dots, d_n$ ($1 \le d_i \le 10^4$), where $d_i$ is either divisor of $x$ or divisor of $y$. If a number is divisor of both numbers $x$ and $y$ then there are two copies of this number in the list.

Output
Print two positive integer numbers $x$ and $y$ — such numbers that merged list of their divisors is the permutation of the given list of integers. It is guaranteed that the answer exists.


---

## 1115G1 (rating 1100)
**Title:** AND oracle
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Implement a quantum oracle on $N$ qubits which implements the following function: $$f(\vec{x}) = x_0 \wedge x_1 \wedge \dotsb \wedge x_{N-1}$$
You have to implement an operation which takes the following inputs:
an array of $N$ ($1 \le N \le 8$) qubits $x$ in an arbitrary state (input register),
a qubit $y$ in an arbitrary state (output qubit),

and performs a transformation $|x\rangle|y\rangle \rightarrow |x\rangle|y \oplus f(x)\rangle$. The operation doesn't have an output; its "output" is the state in which it leaves the qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (x : Qubit[], y : Qubit) : Unit {
body (...) {
// your code here
}
adjoint auto;
}
}


---

## 1117A (rating 1100)
**Title:** Best Subsegment
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given array $a_1, a_2, \dots, a_n$. Find the subsegment $a_l, a_{l+1}, \dots, a_r$ ($1 \le l \le r \le n$) with maximum arithmetic mean $\frac{1}{r - l + 1}\sum\limits_{i=l}^{r}{a_i}$ (in floating-point numbers, i.e. without any rounding).
If there are many such subsegments find the longest one.

Input
The first line contains single integer $n$ ($1 \le n \le 10^5$) — length of the array $a$.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^9$) — the array $a$.

Output
Print the single integer — the length of the longest subsegment with maximum possible arithmetic mean.

Note
The subsegment $[3, 4]$ is the longest among all subsegments with maximum arithmetic mean.


---

## 1119A (rating 1100)
**Title:** Ilya and a Colorful Walk
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ilya lives in a beautiful city of Chordalsk.
There are $n$ houses on the street Ilya lives, they are numerated from $1$ to $n$ from left to right; the distance between every two neighboring houses is equal to $1$ unit. The neighboring houses are $1$ and $2$, $2$ and $3$, ..., $n-1$ and $n$. The houses $n$ and $1$ are not neighboring.
The houses are colored in colors $c_1, c_2, \ldots, c_n$ so that the $i$-th house is colored in the color $c_i$. Everyone knows that Chordalsk is not boring, so there are at least two houses colored in different colors.
Ilya wants to select two houses $i$ and $j$ so that $1 \leq i \lt j \leq n$, and they have different colors: $c_i \neq c_j$. He will then walk from the house $i$ to the house $j$ the distance of $(j-i)$ units.
Ilya loves long walks, so he wants to choose the houses so that the distance between them is the maximum possible.
Help Ilya, find this maximum possible distance.

Input
The first line contains a single integer $n$ ($3 \leq n \leq 300\,000$) — the number of cities on the street.
The second line contains $n$ integers $c_1, c_2, \ldots, c_n$ ($1 \leq c_i \leq n$) — the colors of the houses.
It is guaranteed that there is at least one pair of indices $i$ and $j$ so that $1 \leq i \lt j \leq n$ and $c_i \neq c_j$.

Output
Print a single integer — the maximum possible distance Ilya can walk.

Note
In the first example the optimal way is to walk from the first house to the last one, where Ilya can walk the distance of $5-1 = 4$ units.
In the second example the optimal way is to either walk from the first house to the second or from the second to the third. Both these ways have the distance of $1$ unit.
In the third example the optimal way is to walk from the third house to the last one, where Ilya can walk the distance of $7-3 = 4$ units.


---

## 1121A (rating 1100)
**Title:** Technogoblet of Fire
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Everybody knows that the $m$-coder Tournament will happen soon. $m$ schools participate in the tournament, and only one student from each school participates.
There are a total of $n$ students in those schools. Before the tournament, all students put their names and the names of their schools into the Technogoblet of Fire. After that, Technogoblet selects the strongest student from each school to participate.
Arkady is a hacker who wants to have $k$ Chosen Ones selected by the Technogoblet. Unfortunately, not all of them are the strongest in their schools, but Arkady can make up some new school names and replace some names from Technogoblet with those. You can't use each made-up name more than once. In that case, Technogoblet would select the strongest student in those made-up schools too.
You know the power of each student and schools they study in. Calculate the minimal number of schools Arkady has to make up so that $k$ Chosen Ones would be selected by the Technogoblet.

Input
The first line contains three integers $n$, $m$ and $k$ ($1 \le n \le 100$, $1 \le m, k \le n$) — the total number of students, the number of schools and the number of the Chosen Ones.
The second line contains $n$ different integers $p_1, p_2, \ldots, p_n$ ($1 \le p_i \le n$), where $p_i$ denotes the power of $i$-th student. The bigger the power, the stronger the student.
The third line contains $n$ integers $s_1, s_2, \ldots, s_n$ ($1 \le s_i \le m$), where $s_i$ denotes the school the $i$-th student goes to. At least one student studies in each of the schools.
The fourth line contains $k$ different integers $c_1, c_2, \ldots, c_k$ ($1 \le c_i \le n$) — the id's of the Chosen Ones.

Output
Output a single integer — the minimal number of schools to be made up by Arkady so that $k$ Chosen Ones would be selected by the Technogoblet.

Note
In the first example there's just a single Chosen One with id $3$. His power is equal to $3$, but in the same school $1$, there's a student with id $5$ and power $6$, and that means inaction would not lead to the latter being chosen. If we, however, make up a new school (let its id be $4$) for the Chosen One, Technogoblet would select students with ids $2$ (strongest in $3$), $5$ (strongest in $1$), $6$ (strongest in $2$) and $3$ (strongest in $4$).
In the second example, you can change the school of student $3$ to the made-up $5$ and the school of student $4$ to the made-up $6$. It will cause the Technogoblet to choose students $8$, $7$, $6$, $5$, $3$ and $4$.


---

## 1132A (rating 1100)
**Title:** Regular Bracket Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A string is called bracket sequence if it does not contain any characters other than "(" and ")". A bracket sequence is called regular if it it is possible to obtain correct arithmetic expression by inserting characters "+" and "1" into this sequence. For example, "", "(())" and "()()" are regular bracket sequences; "))" and ")((" are bracket sequences (but not regular ones), and "(a)" and "(1)+(1)" are not bracket sequences at all.
You have a number of strings; each string is a bracket sequence of length $2$. So, overall you have $cnt_1$ strings "((", $cnt_2$ strings "()", $cnt_3$ strings ")(" and $cnt_4$ strings "))". You want to write all these strings in some order, one after another; after that, you will get a long bracket sequence of length $2(cnt_1 + cnt_2 + cnt_3 + cnt_4)$. You wonder: is it possible to choose some order of the strings you have such that you will get a regular bracket sequence? Note that you may not remove any characters or strings, and you may not add anything either.

Input
The input consists of four lines, $i$-th of them contains one integer $cnt_i$ ($0 \le cnt_i \le 10^9$).

Output
Print one integer: $1$ if it is possible to form a regular bracket sequence by choosing the correct order of the given strings, $0$ otherwise.

Note
In the first example it is possible to construct a string "(())()(()((()()()())))", which is a regular bracket sequence.
In the second example it is possible to construct a string "", which is a regular bracket sequence.


---

## 1146B (rating 1100)
**Title:** Hate "A"
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Bob has a string $s$ consisting of lowercase English letters. He defines $s'$ to be the string after removing all "a" characters from $s$ (keeping all other characters in the same order). He then generates a new string $t$ by concatenating $s$ and $s'$. In other words, $t=s+s'$ (look at notes for an example).
You are given a string $t$. Your task is to find some $s$ that Bob could have used to generate $t$. It can be shown that if an answer exists, it will be unique.

Input
The first line of input contains a string $t$ ($1 \leq |t| \leq 10^5$) consisting of lowercase English letters.

Output
Print a string $s$ that could have generated $t$. It can be shown if an answer exists, it is unique. If no string exists, print ":(" (without double quotes, there is no space between the characters).

Note
In the first example, we have $s = $ "aaaaa", and $s' = $ "".
In the second example, no such $s$ can work that will generate the given $t$.
In the third example, we have $s = $ "ababacac", and $s' = $ "bbcc", and $t = s + s' = $ "ababacacbbcc".


---

## 1157A (rating 1100)
**Title:** Reachable Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's denote a function $f(x)$ in such a way: we add $1$ to $x$, then, while there is at least one trailing zero in the resulting number, we remove that zero. For example,
$f(599) = 6$: $599 + 1 = 600 \rightarrow 60 \rightarrow 6$;
$f(7) = 8$: $7 + 1 = 8$;
$f(9) = 1$: $9 + 1 = 10 \rightarrow 1$;
$f(10099) = 101$: $10099 + 1 = 10100 \rightarrow 1010 \rightarrow 101$.

We say that some number $y$ is reachable from $x$ if we can apply function $f$ to $x$ some (possibly zero) times so that we get $y$ as a result. For example, $102$ is reachable from $10098$ because $f(f(f(10098))) = f(f(10099)) = f(101) = 102$; and any number is reachable from itself.
You are given a number $n$; your task is to count how many different numbers are reachable from $n$.

Input
The first line contains one integer $n$ ($1 \le n \le 10^9$).

Output
Print one integer: the number of different numbers that are reachable from $n$.

Note
The numbers that are reachable from $1098$ are:
$1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 1098, 1099$.


---

## 1165A (rating 1100)
**Title:** Remainder
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a huge decimal number consisting of $n$ digits. It is guaranteed that this number has no leading zeros. Each digit of this number is either 0 or 1.
You may perform several (possibly zero) operations with this number. During each operation you are allowed to change any digit of your number; you may change 0 to 1 or 1 to 0. It is possible that after some operation you can obtain a number with leading zeroes, but it does not matter for this problem.
You are also given two integers $0 \le y \lt x \lt n$. Your task is to calculate the minimum number of operations you should perform to obtain the number that has remainder $10^y$ modulo $10^x$. In other words, the obtained number should have remainder $10^y$ when divided by $10^x$.

Input
The first line of the input contains three integers $n, x, y$ ($0 \le y \lt x \lt n \le 2 \cdot 10^5$) — the length of the number and the integers $x$ and $y$, respectively.
The second line of the input contains one decimal number consisting of $n$ digits, each digit of this number is either 0 or 1. It is guaranteed that the first digit of the number is 1.

Output
Print one integer — the minimum number of operations you should perform to obtain the number having remainder $10^y$ modulo $10^x$. In other words, the obtained number should have remainder $10^y$ when divided by $10^x$.

Note
In the first example the number will be $11010100100$ after performing one operation. It has remainder $100$ modulo $100000$.
In the second example the number will be $11010100010$ after performing three operations. It has remainder $10$ modulo $100000$.


---

## 1166B (rating 1100)
**Title:** All the Vowels Please
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tom loves vowels, and he likes long words with many vowels. His favorite words are vowelly words. We say a word of length $k$ is vowelly if there are positive integers $n$ and $m$ such that $n\cdot m = k$ and when the word is written by using $n$ rows and $m$ columns (the first row is filled first, then the second and so on, with each row filled from left to right), every vowel of the English alphabet appears at least once in every row and every column.
You are given an integer $k$ and you must either print a vowelly word of length $k$ or print $-1$ if no such word exists.
In this problem the vowels of the English alphabet are 'a', 'e', 'i', 'o' ,'u'.

Input
Input consists of a single line containing the integer $k$ ($1\leq k \leq 10^4$) — the required length.

Output
The output must consist of a single line, consisting of a vowelly word of length $k$ consisting of lowercase English letters if it exists or $-1$ if it does not.
If there are multiple possible words, you may output any of them.

Note
In the second example, the word "agoeuioaeiruuimaeoieauoweouoiaouimae" can be arranged into the following $6 \times 6$ grid:
[img] It is easy to verify that every row and every column contain all the vowels.


---

## 1173B (rating 1100)
**Title:** Nauuo and Chess
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Nauuo is a girl who loves playing chess.
One day she invented a game by herself which needs $n$ chess pieces to play on a $m\times m$ chessboard. The rows and columns are numbered from $1$ to $m$. We denote a cell on the intersection of the $r$-th row and $c$-th column as $(r,c)$.
The game's goal is to place $n$ chess pieces numbered from $1$ to $n$ on the chessboard, the $i$-th piece lies on $(r_i,\,c_i)$, while the following rule is satisfied: for all pairs of pieces $i$ and $j$, $|r_i-r_j|+|c_i-c_j|\ge|i-j|$. Here $|x|$ means the absolute value of $x$.
However, Nauuo discovered that sometimes she couldn't find a solution because the chessboard was too small.
She wants to find the smallest chessboard on which she can put $n$ pieces according to the rules.
She also wonders how to place the pieces on such a chessboard. Can you help her?

Input
The only line contains a single integer $n$ ($1\le n\le 1000$) — the number of chess pieces for the game.

Output
The first line contains a single integer — the minimum value of $m$, where $m$ is the length of sides of the suitable chessboard.
The $i$-th of the next $n$ lines contains two integers $r_i$ and $c_i$ ($1\le r_i,c_i\le m$) — the coordinates of the $i$-th chess piece.
If there are multiple answers, print any.

Note
In the first example, you can't place the two pieces on a $1\times1$ chessboard without breaking the rule. But you can place two pieces on a $2\times2$ chessboard like this:
[img]
In the second example, you can't place four pieces on a $2\times2$ chessboard without breaking the rule. For example, if you place the pieces like this:
[img]
then $|r_1-r_3|+|c_1-c_3|=|1-2|+|1-1|=1$, $|1-3|=2$, $1 \lt 2$; and $|r_1-r_4|+|c_1-c_4|=|1-2|+|1-2|=2$, $|1-4|=3$, $2 \lt 3$. It doesn't satisfy the rule.
However, on a $3\times3$ chessboard, you can place four pieces like this:
[img]


---

## 1176B (rating 1100)
**Title:** Merge it!
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers $a_1, a_2, \dots , a_n$.
In one operation you can choose two elements of the array and replace them with the element equal to their sum (it does not matter where you insert the new element). For example, from the array $[2, 1, 4]$ you can obtain the following arrays: $[3, 4]$, $[1, 6]$ and $[2, 5]$.
Your task is to find the maximum possible number of elements divisible by $3$ that are in the array after performing this operation an arbitrary (possibly, zero) number of times.
You have to answer $t$ independent queries.

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of queries.
The first line of each query contains one integer $n$ ($1 \le n \le 100$).
The second line of each query contains $n$ integers $a_1, a_2, \dots , a_n$ ($1 \le a_i \le 10^9$).

Output
For each query print one integer in a single line — the maximum possible number of elements divisible by $3$ that are in the array after performing described operation an arbitrary (possibly, zero) number of times.

Note
In the first query of the example you can apply the following sequence of operations to obtain $3$ elements divisible by $3$: $[3, 1, 2, 3, 1] \rightarrow [3, 3, 3, 1]$.
In the second query you can obtain $3$ elements divisible by $3$ with the following sequence of operations: $[1, 1, 1, 1, 1, 2, 2] \rightarrow [1, 1, 1, 1, 2, 3] \rightarrow [1, 1, 1, 3, 3] \rightarrow [2, 1, 3, 3] \rightarrow [3, 3, 3]$.


---

## 1189B (rating 1100)
**Title:** Number Circle
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ numbers $a_1, a_2, \ldots, a_n$. Is it possible to arrange them in a circle in such a way that every number is strictly less than the sum of its neighbors?
For example, for the array $[1, 4, 5, 6, 7, 8]$, the arrangement on the left is valid, while arrangement on the right is not, as $5\ge 4 + 1$ and $8 \gt 1 + 6$.
[img]
Input
The first line contains a single integer $n$ ($3\le n \le 10^5$) — the number of numbers.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \le 10^9$) — the numbers. The given numbers are not necessarily distinct (i.e. duplicates are allowed).

Output
If there is no solution, output "NO" in the first line.
If there is a solution, output "YES" in the first line. In the second line output $n$ numbers — elements of the array in the order they will stay in the circle. The first and the last element you output are considered neighbors in the circle. If there are multiple solutions, output any of them. You can print the circle starting with any element.

Note
One of the possible arrangements is shown in the first example:
$4 \lt 2 + 3$;
$2 \lt 4 + 3$;
$3 \lt 4 + 2$.
One of the possible arrangements is shown in the second example.
No matter how we arrange $13, 8, 5$ in a circle in the third example, $13$ will have $8$ and $5$ as neighbors, but $13\ge 8 + 5$.
There is no solution in the fourth example.


---

## 1202A (rating 1100)
**Title:** You Are Given Two Binary Strings...
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two binary strings $x$ and $y$, which are binary representations of some two integers (let's denote these integers as $f(x)$ and $f(y)$). You can choose any integer $k \ge 0$, calculate the expression $s_k = f(x) + f(y) \cdot 2^k$ and write the binary representation of $s_k$ in reverse order (let's denote it as $rev_k$). For example, let $x = 1010$ and $y = 11$; you've chosen $k = 1$ and, since $2^1 = 10_2$, so $s_k = 1010_2 + 11_2 \cdot 10_2 = 10000_2$ and $rev_k = 00001$.
For given $x$ and $y$, you need to choose such $k$ that $rev_k$ is lexicographically minimal (read notes if you don't know what does "lexicographically" means).
It's guaranteed that, with given constraints, $k$ exists and is finite.

Input
The first line contains a single integer $T$ ($1 \le T \le 100$) — the number of queries.
Next $2T$ lines contain a description of queries: two lines per query. The first line contains one binary string $x$, consisting of no more than $10^5$ characters. Each character is either 0 or 1.
The second line contains one binary string $y$, consisting of no more than $10^5$ characters. Each character is either 0 or 1.
It's guaranteed, that $1 \le f(y) \le f(x)$ (where $f(x)$ is the integer represented by $x$, and $f(y)$ is the integer represented by $y$), both representations don't have any leading zeroes, the total length of $x$ over all queries doesn't exceed $10^5$, and the total length of $y$ over all queries doesn't exceed $10^5$.

Output
Print $T$ integers (one per query). For each query print such $k$ that $rev_k$ is lexicographically minimal.

Note
The first query was described in the legend.
In the second query, it's optimal to choose $k = 3$. The $2^3 = 1000_2$ so $s_3 = 10001_2 + 110_2 \cdot 1000_2 = 10001 + 110000 = 1000001$ and $rev_3 = 1000001$. For example, if $k = 0$, then $s_0 = 10111$ and $rev_0 = 11101$, but $rev_3 = 1000001$ is lexicographically smaller than $rev_0 = 11101$.
In the third query $s_0 = 10$ and $rev_0 = 01$. For example, $s_2 = 101$ and $rev_2 = 101$. And $01$ is lexicographically smaller than $101$.
The quote from Wikipedia: "To determine which of two strings of characters comes when arranging in lexicographical order, their first letters are compared. If they differ, then the string whose first letter comes earlier in the alphabet comes before the other string. If the first letters are the same, then the second letters are compared, and so on. If a position is reached where one string has no more letters to compare while the other does, then the first (shorter) string is deemed to come first in alphabetical order."


---

## 1213B (rating 1100)
**Title:** Bad Prices
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp analyzes the prices of the new berPhone. At his disposal are the prices for $n$ last days: $a_1, a_2, \dots, a_n$, where $a_i$ is the price of berPhone on the day $i$.
Polycarp considers the price on the day $i$ to be bad if later (that is, a day with a greater number) berPhone was sold at a lower price. For example, if $n=6$ and $a=[3, 9, 4, 6, 7, 5]$, then the number of days with a bad price is $3$ — these are days $2$ ($a_2=9$), $4$ ($a_4=6$) and $5$ ($a_5=7$).
Print the number of days with a bad price.
You have to answer $t$ independent data sets.

Input
The first line contains an integer $t$ ($1 \le t \le 10000$) — the number of sets of input data in the test. Input data sets must be processed independently, one after another.
Each input data set consists of two lines. The first line contains an integer $n$ ($1 \le n \le 150000$) — the number of days. The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$), where $a_i$ is the price on the $i$-th day.
It is guaranteed that the sum of $n$ over all data sets in the test does not exceed $150000$.

Output
Print $t$ integers, the $j$-th of which should be equal to the number of days with a bad price in the $j$-th input data set.


---

## 1214B (rating 1100)
**Title:** Badges
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

There are $b$ boys and $g$ girls participating in Olympiad of Metropolises. There will be a board games tournament in the evening and $n$ participants have accepted the invitation. The organizers do not know how many boys and girls are among them.
Organizers are preparing red badges for girls and blue ones for boys.
Vasya prepared $n+1$ decks of badges. The $i$-th (where $i$ is from $0$ to $n$, inclusive) deck contains $i$ blue badges and $n-i$ red ones. The total number of badges in any deck is exactly $n$.
Determine the minimum number of decks among these $n+1$ that Vasya should take, so that there will be a suitable deck no matter how many girls and boys there will be among the participants of the tournament.

Input
The first line contains an integer $b$ ($1 \le b \le 300$), the number of boys.
The second line contains an integer $g$ ($1 \le g \le 300$), the number of girls.
The third line contains an integer $n$ ($1 \le n \le b + g$), the number of the board games tournament participants.

Output
Output the only integer, the minimum number of badge decks that Vasya could take.

Note
In the first example, each of 4 decks should be taken: (0 blue, 3 red), (1 blue, 2 red), (2 blue, 1 red), (3 blue, 0 red).
In the second example, 4 decks should be taken: (2 blue, 3 red), (3 blue, 2 red), (4 blue, 1 red), (5 blue, 0 red). Piles (0 blue, 5 red) and (1 blue, 4 red) can not be used.


---

## 1221B (rating 1100)
**Title:** Knights
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a chess board with $n$ rows and $n$ columns. Initially all cells of the board are empty, and you have to put a white or a black knight into each cell of the board.
A knight is a chess piece that can attack a piece in cell ($x_2$, $y_2$) from the cell ($x_1$, $y_1$) if one of the following conditions is met:
$|x_1 - x_2| = 2$ and $|y_1 - y_2| = 1$, or
$|x_1 - x_2| = 1$ and $|y_1 - y_2| = 2$.

Here are some examples of which cells knight can attack. In each of the following pictures, if the knight is currently in the blue cell, it can attack all red cells (and only them).
[img] A duel of knights is a pair of knights of different colors such that these knights attack each other. You have to put a knight (a white one or a black one) into each cell in such a way that the number of duels is maximum possible.

Input
The first line contains one integer $n$ ($3 \le n \le 100$) — the number of rows (and columns) in the board.

Output
Print $n$ lines with $n$ characters in each line. The $j$-th character in the $i$-th line should be W, if the cell ($i$, $j$) contains a white knight, or B, if it contains a black knight. The number of duels should be maximum possible. If there are multiple optimal answers, print any of them.

Note
In the first example, there are $8$ duels:
the white knight in ($1$, $1$) attacks the black knight in ($3$, $2$);
the white knight in ($1$, $1$) attacks the black knight in ($2$, $3$);
the white knight in ($1$, $3$) attacks the black knight in ($3$, $2$);
the white knight in ($1$, $3$) attacks the black knight in ($2$, $1$);
the white knight in ($3$, $1$) attacks the black knight in ($1$, $2$);
the white knight in ($3$, $1$) attacks the black knight in ($2$, $3$);
the white knight in ($3$, $3$) attacks the black knight in ($1$, $2$);
the white knight in ($3$, $3$) attacks the black knight in ($2$, $1$).


---

## 1227A (rating 1100)
**Title:** Math Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Your math teacher gave you the following problem:
There are $n$ segments on the $x$-axis, $[l_1; r_1], [l_2; r_2], \ldots, [l_n; r_n]$. The segment $[l; r]$ includes the bounds, i.e. it is a set of such $x$ that $l \le x \le r$. The length of the segment $[l; r]$ is equal to $r - l$.
Two segments $[a; b]$ and $[c; d]$ have a common point (intersect) if there exists $x$ that $a \leq x \leq b$ and $c \leq x \leq d$. For example, $[2; 5]$ and $[3; 10]$ have a common point, but $[5; 6]$ and $[1; 4]$ don't have.
You should add one segment, which has at least one common point with each of the given segments and as short as possible (i.e. has minimal length). The required segment can degenerate to be a point (i.e a segment with length zero). The added segment may or may not be among the given $n$ segments.
In other words, you need to find a segment $[a; b]$, such that $[a; b]$ and every $[l_i; r_i]$ have a common point for each $i$, and $b-a$ is minimal.

Input
The first line contains integer number $t$ ($1 \le t \le 100$) — the number of test cases in the input. Then $t$ test cases follow.
The first line of each test case contains one integer $n$ ($1 \le n \le 10^{5}$) — the number of segments. The following $n$ lines contain segment descriptions: the $i$-th of them contains two integers $l_i,r_i$ ($1 \le l_i \le r_i \le 10^{9}$).
The sum of all values $n$ over all the test cases in the input doesn't exceed $10^5$.

Output
For each test case, output one integer — the smallest possible length of the segment which has at least one common point with all given segments.

Note
In the first test case of the example, we can choose the segment $[5;7]$ as the answer. It is the shortest segment that has at least one common point with all given segments.


---

## 1231C (rating 1100)
**Title:** Increasing Matrix
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In this problem, a $n \times m$ rectangular matrix $a$ is called increasing if, for each row of $i$, when go from left to right, the values strictly increase (that is, $a_{i,1} \lt a_{i,2} \lt \dots \lt a_{i,m}$) and for each column $j$, when go from top to bottom, the values strictly increase (that is, $a_{1,j} \lt a_{2,j} \lt \dots \lt a_{n,j}$).
In a given matrix of non-negative integers, it is necessary to replace each value of $0$ with some positive integer so that the resulting matrix is increasing and the sum of its elements is maximum, or find that it is impossible.
It is guaranteed that in a given value matrix all values of $0$ are contained only in internal cells (that is, not in the first or last row and not in the first or last column).

Input
The first line contains integers $n$ and $m$ ($3 \le n, m \le 500$) — the number of rows and columns in the given matrix $a$.
The following lines contain $m$ each of non-negative integers — the values in the corresponding row of the given matrix: $a_{i,1}, a_{i,2}, \dots, a_{i,m}$ ($0 \le a_{i,j} \le 8000$).
It is guaranteed that for all $a_{i,j}=0$, $1 \lt i \lt n$ and $1 \lt j \lt m$ are true.

Output
If it is possible to replace all zeros with positive numbers so that the matrix is increasing, print the maximum possible sum of matrix elements. Otherwise, print -1.

Note
In the first example, the resulting matrix is as follows:

1 3 5 6 7
3 6 7 8 9
5 7 8 9 10
8 9 10 11 12
In the second example, the value $3$ must be put in the middle cell.
In the third example, the desired resultant matrix does not exist.


---

## 1255B (rating 1100)
**Title:** Fridge Lockers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Hanh lives in a shared apartment. There are $n$ people (including Hanh) living there, each has a private fridge.
$n$ fridges are secured by several steel chains. Each steel chain connects two different fridges and is protected by a digital lock. The owner of a fridge knows passcodes of all chains connected to it. A fridge can be open only if all chains connected to it are unlocked. For example, if a fridge has no chains connected to it at all, then any of $n$ people can open it.
[img] For exampe, in the picture there are $n=4$ people and $5$ chains. The first person knows passcodes of two chains: $1-4$ and $1-2$. The fridge $1$ can be open by its owner (the person $1$), also two people $2$ and $4$ (acting together) can open it. The weights of these fridges are $a_1, a_2, \ldots, a_n$. To make a steel chain connecting fridges $u$ and $v$, you have to pay $a_u + a_v$ dollars. Note that the landlord allows you to create multiple chains connecting the same pair of fridges.
Hanh's apartment landlord asks you to create exactly $m$ steel chains so that all fridges are private. A fridge is private if and only if, among $n$ people living in the apartment, only the owner can open it (i.e. no other person acting alone can do it). In other words, the fridge $i$ is not private if there exists the person $j$ ($i \ne j$) that the person $j$ can open the fridge $i$.
For example, in the picture all the fridges are private. On the other hand, if there are $n=2$ fridges and only one chain (which connects them) then both fridges are not private (both fridges can be open not only by its owner but also by another person).
Of course, the landlord wants to minimize the total cost of all steel chains to fulfill his request. Determine whether there exists any way to make exactly $m$ chains, and if yes, output any solution that minimizes the total cost.

Input
Each test contains multiple test cases. The first line contains the number of test cases $T$ ($1 \le T \le 10$). Then the descriptions of the test cases follow.
The first line of each test case contains two integers $n$, $m$ ($2 \le n \le 1000$, $1 \le m \le n$) — the number of people living in Hanh's apartment and the number of steel chains that the landlord requires, respectively.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^4$) — weights of all fridges.

Output
For each test case:
If there is no solution, print a single integer $-1$.
Otherwise, print a single integer $c$ — the minimum total cost. The $i$-th of the next $m$ lines contains two integers $u_i$ and $v_i$ ($1 \le u_i, v_i \le n$, $u_i \ne v_i$), meaning that the $i$-th steel chain connects fridges $u_i$ and $v_i$. An arbitrary number of chains can be between a pair of fridges.

If there are multiple answers, print any.


---

## 1263A (rating 1100)
**Title:** Sweet Problem
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have three piles of candies: red, green and blue candies:
the first pile contains only red candies and there are $r$ candies in it,
the second pile contains only green candies and there are $g$ candies in it,
the third pile contains only blue candies and there are $b$ candies in it.

Each day Tanya eats exactly two candies of different colors. She is free to choose the colors of eaten candies: the only restriction that she can't eat two candies of the same color in a day.
Find the maximal number of days Tanya can eat candies? Each day she needs to eat exactly two candies.

Input
The first line contains integer $t$ ($1 \le t \le 1000$) — the number of test cases in the input. Then $t$ test cases follow.
Each test case is given as a separate line of the input. It contains three integers $r$, $g$ and $b$ ($1 \le r, g, b \le 10^8$) — the number of red, green and blue candies, respectively.

Output
Print $t$ integers: the $i$-th printed integer is the answer on the $i$-th test case in the input.

Note
In the first example, Tanya can eat candies for one day only. She can eat any pair of candies this day because all of them have different colors.
In the second example, Tanya can eat candies for two days. For example, she can eat red and green candies on the first day, and green and blue candies on the second day.
In the third example, Tanya can eat candies for two days. For example, she can eat red and green candies on the first day, and red and blue candies on the second day. Note, that two red candies will remain uneaten.


---

## 1288A (rating 1100)
**Title:** Deadline
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Adilbek was assigned to a special project. For Adilbek it means that he has $n$ days to run a special program and provide its results. But there is a problem: the program needs to run for $d$ days to calculate the results.
Fortunately, Adilbek can optimize the program. If he spends $x$ ($x$ is a non-negative integer) days optimizing the program, he will make the program run in $\left\lceil \frac{d}{x + 1} \right\rceil$ days ($\left\lceil a \right\rceil$ is the ceiling function: $\left\lceil 2.4 \right\rceil = 3$, $\left\lceil 2 \right\rceil = 2$). The program cannot be run and optimized simultaneously, so the total number of days he will spend is equal to $x + \left\lceil \frac{d}{x + 1} \right\rceil$.
Will Adilbek be able to provide the generated results in no more than $n$ days?

Input
The first line contains a single integer $T$ ($1 \le T \le 50$) — the number of test cases.
The next $T$ lines contain test cases – one per line. Each line contains two integers $n$ and $d$ ($1 \le n \le 10^9$, $1 \le d \le 10^9$) — the number of days before the deadline and the number of days the program runs.

Output
Print $T$ answers — one per test case. For each test case print YES (case insensitive) if Adilbek can fit in $n$ days or NO (case insensitive) otherwise.

Note
In the first test case, Adilbek decides not to optimize the program at all, since $d \le n$.
In the second test case, Adilbek can spend $1$ day optimizing the program and it will run $\left\lceil \frac{5}{2} \right\rceil = 3$ days. In total, he will spend $4$ days and will fit in the limit.
In the third test case, it's impossible to fit in the limit. For example, if Adilbek will optimize the program $2$ days, it'll still work $\left\lceil \frac{11}{2+1} \right\rceil = 4$ days.


---

## 1288B (rating 1100)
**Title:** Yet Another Meme Problem
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $A$ and $B$, calculate the number of pairs $(a, b)$ such that $1 \le a \le A$, $1 \le b \le B$, and the equation $a \cdot b + a + b = conc(a, b)$ is true; $conc(a, b)$ is the concatenation of $a$ and $b$ (for example, $conc(12, 23) = 1223$, $conc(100, 11) = 10011$). $a$ and $b$ should not contain leading zeroes.

Input
The first line contains $t$ ($1 \le t \le 100$) — the number of test cases.
Each test case contains two integers $A$ and $B$ $(1 \le A, B \le 10^9)$.

Output
Print one integer — the number of pairs $(a, b)$ such that $1 \le a \le A$, $1 \le b \le B$, and the equation $a \cdot b + a + b = conc(a, b)$ is true.

Note
There is only one suitable pair in the first test case: $a = 1$, $b = 9$ ($1 + 9 + 1 \cdot 9 = 19$).


---

## 1293A (rating 1100)
**Title:** ConneR and the A.R.C. Markland-N
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Sakuzyo - Imprinting

A.R.C. Markland-N is a tall building with $n$ floors numbered from $1$ to $n$. Between each two adjacent floors in the building, there is a staircase connecting them.
It's lunchtime for our sensei Colin "ConneR" Neumann Jr, and he's planning for a location to enjoy his meal.
ConneR's office is at floor $s$ of the building. On each floor (including floor $s$, of course), there is a restaurant offering meals. However, due to renovations being in progress, $k$ of the restaurants are currently closed, and as a result, ConneR can't enjoy his lunch there.
CooneR wants to reach a restaurant as quickly as possible to save time. What is the minimum number of staircases he needs to walk to reach a closest currently open restaurant.
Please answer him quickly, and you might earn his praise and even enjoy the lunch with him in the elegant Neumanns' way!

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases in the test. Then the descriptions of $t$ test cases follow.
The first line of a test case contains three integers $n$, $s$ and $k$ ($2 \le n \le 10^9$, $1 \le s \le n$, $1 \le k \le \min(n-1, 1000)$) — respectively the number of floors of A.R.C. Markland-N, the floor where ConneR is in, and the number of closed restaurants.
The second line of a test case contains $k$ distinct integers $a_1, a_2, \ldots, a_k$ ($1 \le a_i \le n$) — the floor numbers of the currently closed restaurants.
It is guaranteed that the sum of $k$ over all test cases does not exceed $1000$.

Output
For each test case print a single integer — the minimum number of staircases required for ConneR to walk from the floor $s$ to a floor with an open restaurant.

Note
In the first example test case, the nearest floor with an open restaurant would be the floor $4$.
In the second example test case, the floor with ConneR's office still has an open restaurant, so Sensei won't have to go anywhere.
In the third example test case, the closest open restaurant is on the $6$-th floor.


---

## 1304B (rating 1100)
**Title:** Longest Palindrome
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Returning back to problem solving, Gildong is now studying about palindromes. He learned that a palindrome is a string that is the same as its reverse. For example, strings "pop", "noon", "x", and "kkkkkk" are palindromes, while strings "moon", "tv", and "abab" are not. An empty string is also a palindrome.
Gildong loves this concept so much, so he wants to play with it. He has $n$ distinct strings of equal length $m$. He wants to discard some of the strings (possibly none or all) and reorder the remaining strings so that the concatenation becomes a palindrome. He also wants the palindrome to be as long as possible. Please help him find one.

Input
The first line contains two integers $n$ and $m$ ($1 \le n \le 100$, $1 \le m \le 50$) — the number of strings and the length of each string.
Next $n$ lines contain a string of length $m$ each, consisting of lowercase Latin letters only. All strings are distinct.

Output
In the first line, print the length of the longest palindrome string you made.
In the second line, print that palindrome. If there are multiple answers, print any one of them. If the palindrome is empty, print an empty line or don't print this line at all.

Note
In the first example, "battab" is also a valid answer.
In the second example, there can be 4 different valid answers including the sample output. We are not going to provide any hints for what the others are.
In the third example, the empty string is the only valid palindrome string.


---

## 1324B (rating 1100)
**Title:** Yet Another Palindrome Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers.
Your task is to determine if $a$ has some subsequence of length at least $3$ that is a palindrome.
Recall that an array $b$ is called a subsequence of the array $a$ if $b$ can be obtained by removing some (possibly, zero) elements from $a$ (not necessarily consecutive) without changing the order of remaining elements. For example, $[2]$, $[1, 2, 1, 3]$ and $[2, 3]$ are subsequences of $[1, 2, 1, 3]$, but $[1, 1, 2]$ and $[4]$ are not.
Also, recall that a palindrome is an array that reads the same backward as forward. In other words, the array $a$ of length $n$ is the palindrome if $a_i = a_{n - i - 1}$ for all $i$ from $1$ to $n$. For example, arrays $[1234]$, $[1, 2, 1]$, $[1, 3, 2, 2, 3, 1]$ and $[10, 100, 10]$ are palindromes, but arrays $[1, 2]$ and $[1, 2, 3, 1]$ are not.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 100$) — the number of test cases.
Next $2t$ lines describe test cases. The first line of the test case contains one integer $n$ ($3 \le n \le 5000$) — the length of $a$. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$ ($\sum n \le 5000$).

Output
For each test case, print the answer — "YES" (without quotes) if $a$ has some subsequence of length at least $3$ that is a palindrome and "NO" otherwise.

Note
In the first test case of the example, the array $a$ has a subsequence $[1, 2, 1]$ which is a palindrome.
In the second test case of the example, the array $a$ has two subsequences of length $3$ which are palindromes: $[2, 3, 2]$ and $[2, 2, 2]$.
In the third test case of the example, the array $a$ has no subsequences of length at least $3$ which are palindromes.
In the fourth test case of the example, the array $a$ has one subsequence of length $4$ which is a palindrome: $[1, 2, 2, 1]$ (and has two subsequences of length $3$ which are palindromes: both are $[1, 2, 1]$).
In the fifth test case of the example, the array $a$ has no subsequences of length at least $3$ which are palindromes.


---

## 1324C (rating 1100)
**Title:** Frog Jumps
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a frog staying to the left of the string $s = s_1 s_2 \ldots s_n$ consisting of $n$ characters (to be more precise, the frog initially stays at the cell $0$). Each character of $s$ is either 'L' or 'R'. It means that if the frog is staying at the $i$-th cell and the $i$-th character is 'L', the frog can jump only to the left. If the frog is staying at the $i$-th cell and the $i$-th character is 'R', the frog can jump only to the right. The frog can jump only to the right from the cell $0$.
Note that the frog can jump into the same cell twice and can perform as many jumps as it needs.
The frog wants to reach the $n+1$-th cell. The frog chooses some positive integer value $d$ before the first jump (and cannot change it later) and jumps by no more than $d$ cells at once. I.e. if the $i$-th character is 'L' then the frog can jump to any cell in a range $[max(0, i - d); i - 1]$, and if the $i$-th character is 'R' then the frog can jump to any cell in a range $[i + 1; min(n + 1; i + d)]$.
The frog doesn't want to jump far, so your task is to find the minimum possible value of $d$ such that the frog can reach the cell $n+1$ from the cell $0$ if it can jump by no more than $d$ cells at once. It is guaranteed that it is always possible to reach $n+1$ from $0$.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The next $t$ lines describe test cases. The $i$-th test case is described as a string $s$ consisting of at least $1$ and at most $2 \cdot 10^5$ characters 'L' and 'R'.
It is guaranteed that the sum of lengths of strings over all test cases does not exceed $2 \cdot 10^5$ ($\sum |s| \le 2 \cdot 10^5$).

Output
For each test case, print the answer — the minimum possible value of $d$ such that the frog can reach the cell $n+1$ from the cell $0$ if it jumps by no more than $d$ at once.

Note
The picture describing the first test case of the example and one of the possible answers:
[img]
In the second test case of the example, the frog can only jump directly from $0$ to $n+1$.
In the third test case of the example, the frog can choose $d=3$, jump to the cell $3$ from the cell $0$ and then to the cell $4$ from the cell $3$.
In the fourth test case of the example, the frog can choose $d=1$ and jump $5$ times to the right.
In the fifth test case of the example, the frog can only jump directly from $0$ to $n+1$.
In the sixth test case of the example, the frog can choose $d=1$ and jump $2$ times to the right.


---

## 1327A (rating 1100)
**Title:** Sum of Odd Integers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $n$ and $k$. Your task is to find if $n$ can be represented as a sum of $k$ distinct positive odd (not divisible by $2$) integers or not.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^5$) — the number of test cases.
The next $t$ lines describe test cases. The only line of the test case contains two integers $n$ and $k$ ($1 \le n, k \le 10^7$).

Output
For each test case, print the answer — "YES" (without quotes) if $n$ can be represented as a sum of $k$ distinct positive odd (not divisible by $2$) integers and "NO" otherwise.

Note
In the first test case, you can represent $3$ as $3$.
In the second test case, the only way to represent $4$ is $1+3$.
In the third test case, you cannot represent $10$ as the sum of three distinct positive odd integers.
In the fourth test case, you can represent $10$ as $3+7$, for example.
In the fifth test case, you can represent $16$ as $1+3+5+7$.
In the sixth test case, you cannot represent $16$ as the sum of five distinct positive odd integers.


---

## 1332A (rating 1100)
**Title:** Exercising Walk
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Alice has a cute cat. To keep her cat fit, Alice wants to design an exercising walk for her cat!
Initially, Alice's cat is located in a cell $(x,y)$ of an infinite grid. According to Alice's theory, cat needs to move:
exactly $a$ steps left: from $(u,v)$ to $(u-1,v)$;
exactly $b$ steps right: from $(u,v)$ to $(u+1,v)$;
exactly $c$ steps down: from $(u,v)$ to $(u,v-1)$;
exactly $d$ steps up: from $(u,v)$ to $(u,v+1)$.

Note that the moves can be performed in an arbitrary order. For example, if the cat has to move $1$ step left, $3$ steps right and $2$ steps down, then the walk right, down, left, right, right, down is valid.
Alice, however, is worrying that her cat might get lost if it moves far away from her. So she hopes that her cat is always in the area $[x_1,x_2]\times [y_1,y_2]$, i.e. for every cat's position $(u,v)$ of a walk $x_1 \le u \le x_2$ and $y_1 \le v \le y_2$ holds.
Also, note that the cat can visit the same cell multiple times.
Can you help Alice find out if there exists a walk satisfying her wishes?
Formally, the walk should contain exactly $a+b+c+d$ unit moves ($a$ to the left, $b$ to the right, $c$ to the down, $d$ to the up). Alice can do the moves in any order. Her current position $(u, v)$ should always satisfy the constraints: $x_1 \le u \le x_2$, $y_1 \le v \le y_2$. The staring point is $(x, y)$.
You are required to answer $t$ test cases independently.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of testcases.
The first line of each test case contains four integers $a$, $b$, $c$, $d$ ($0 \le a,b,c,d \le 10^8$, $a+b+c+d \ge 1$).
The second line of the test case contains six integers $x$, $y$, $x_1$, $y_1$, $x_2$, $y_2$ ($-10^8 \le x_1\le x \le x_2 \le 10^8$, $-10^8 \le y_1 \le y \le y_2 \le 10^8$).

Output
For each test case, output "YES" in a separate line, if there exists a walk satisfying her wishes. Otherwise, output "NO" in a separate line.
You can print each letter in any case (upper or lower).

Note
In the first test case, one valid exercising walk is $$(0,0)\rightarrow (-1,0) \rightarrow (-2,0)\rightarrow (-2,1) \rightarrow (-2,2)\rightarrow (-1,2)\rightarrow(0,2)\rightarrow (0,1)\rightarrow (0,0) \rightarrow (-1,0)$$


---

## 1333B (rating 1100)
**Title:** Kind Anton
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Once again, Boris needs the help of Anton in creating a task. This time Anton needs to solve the following problem:
There are two arrays of integers $a$ and $b$ of length $n$. It turned out that array $a$ contains only elements from the set $\{-1, 0, 1\}$.
Anton can perform the following sequence of operations any number of times:
Choose any pair of indexes $(i, j)$ such that $1 \le i \lt j \le n$. It is possible to choose the same pair $(i, j)$ more than once.
Add $a_i$ to $a_j$. In other words, $j$-th element of the array becomes equal to $a_i + a_j$.

For example, if you are given array $[1, -1, 0]$, you can transform it only to $[1, -1, -1]$, $[1, 0, 0]$ and $[1, -1, 1]$ by one operation.
Anton wants to predict if it is possible to apply some number (zero or more) of these operations to the array $a$ so that it becomes equal to array $b$. Can you help him?

Input
Each test contains multiple test cases.
The first line contains the number of test cases $t$ ($1 \le t \le 10000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of arrays.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($-1 \le a_i \le 1$) — elements of array $a$. There can be duplicates among elements.
The third line of each test case contains $n$ integers $b_1, b_2, \dots, b_n$ ($-10^9 \le b_i \le 10^9$) — elements of array $b$. There can be duplicates among elements.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $10^5$.

Output
For each test case, output one line containing "YES" if it's possible to make arrays $a$ and $b$ equal by performing the described operations, or "NO" if it's impossible.
You can print each letter in any case (upper or lower).

Note
In the first test-case we can choose $(i, j)=(2, 3)$ twice and after that choose $(i, j)=(1, 2)$ twice too. These operations will transform $[1, -1, 0] \to [1, -1, -2] \to [1, 1, -2]$
In the second test case we can't make equal numbers on the second position.
In the third test case we can choose $(i, j)=(1, 2)$ $41$ times. The same about the fourth test case.
In the last lest case, it is impossible to make array $a$ equal to the array $b$.


---

## 1334B (rating 1100)
**Title:** Middle Class
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Many years ago Berland was a small country where only $n$ people lived. Each person had some savings: the $i$-th one had $a_i$ burles.
The government considered a person as wealthy if he had at least $x$ burles. To increase the number of wealthy people Berland decided to carry out several reforms. Each reform looked like that:
the government chooses some subset of people (maybe all of them);
the government takes all savings from the chosen people and redistributes the savings among the chosen people equally.

For example, consider the savings as list $[5, 1, 2, 1]$: if the government chose the $1$-st and the $3$-rd persons then it, at first, will take all $5 + 2 = 7$ burles and after that will return $3.5$ burles to the chosen people. As a result, the savings will become $[3.5, 1, 3.5, 1]$.
A lot of data was lost from that time, so we don't know how many reforms were implemented and to whom. All we can do is ask you to calculate the maximum possible number of wealthy people after several (maybe zero) reforms.

Input
The first line contains single integer $T$ ($1 \le T \le 1000$) — the number of test cases.
Next $2T$ lines contain the test cases — two lines per test case. The first line contains two integers $n$ and $x$ ($1 \le n \le 10^5$, $1 \le x \le 10^9$) — the number of people and the minimum amount of money to be considered as wealthy.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the initial savings of each person.
It's guaranteed that the total sum of $n$ doesn't exceed $10^5$.

Output
Print $T$ integers — one per test case. For each test case print the maximum possible number of wealthy people after several (maybe zero) reforms.

Note
The first test case is described in the statement.
In the second test case, the government, for example, could carry out two reforms: $[\underline{11}, \underline{9}, 11, 9] \rightarrow [10, 10, \underline{11}, \underline{9}] \rightarrow [10, 10, 10, 10]$.
In the third test case, the government couldn't make even one person wealthy.
In the fourth test case, the government could choose all people to carry out a reform: $[\underline{9}, \underline{4}, \underline{9}] \rightarrow [7\frac{1}{3}, 7\frac{1}{3}, 7\frac{1}{3}]$.


---

## 1335C (rating 1100)
**Title:** Two Teams Composing
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have $n$ students under your control and you have to compose exactly two teams consisting of some subset of your students. Each student had his own skill, the $i$-th student skill is denoted by an integer $a_i$ (different students can have the same skills).
So, about the teams. Firstly, these two teams should have the same size. Two more constraints:
The first team should consist of students with distinct skills (i.e. all skills in the first team are unique).
The second team should consist of students with the same skills (i.e. all skills in the second team are equal).

Note that it is permissible that some student of the first team has the same skill as a student of the second team.
Consider some examples (skills are given):
$[1, 2, 3]$, $[4, 4]$ is not a good pair of teams because sizes should be the same;
$[1, 1, 2]$, $[3, 3, 3]$ is not a good pair of teams because the first team should not contain students with the same skills;
$[1, 2, 3]$, $[3, 4, 4]$ is not a good pair of teams because the second team should contain students with the same skills;
$[1, 2, 3]$, $[3, 3, 3]$ is a good pair of teams;
$[5]$, $[6]$ is a good pair of teams.

Your task is to find the maximum possible size $x$ for which it is possible to compose a valid pair of teams, where each team size is $x$ (skills in the first team needed to be unique, skills in the second team should be the same between them). A student cannot be part of more than one team.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of students. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$), where $a_i$ is the skill of the $i$-th student. Different students can have the same skills.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each test case, print the answer — the maximum possible size $x$ for which it is possible to compose a valid pair of teams, where each team size is $x$.

Note
In the first test case of the example, it is possible to construct two teams of size $3$: the first team is $[1, 2, 4]$ and the second team is $[4, 4, 4]$. Note, that there are some other ways to construct two valid teams of size $3$.


---

## 1342B (rating 1100)
**Title:** Binary Period
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's say string $s$ has period $k$ if $s_i = s_{i + k}$ for all $i$ from $1$ to $|s| - k$ ($|s|$ means length of string $s$) and $k$ is the minimum positive integer with this property.
Some examples of a period: for $s$="0101" the period is $k=2$, for $s$="0000" the period is $k=1$, for $s$="010" the period is $k=2$, for $s$="0011" the period is $k=4$.
You are given string $t$ consisting only of 0's and 1's and you need to find such string $s$ that:
String $s$ consists only of 0's and 1's;
The length of $s$ doesn't exceed $2 \cdot |t|$;
String $t$ is a subsequence of string $s$;
String $s$ has smallest possible period among all strings that meet conditions 1—3.

Let us recall that $t$ is a subsequence of $s$ if $t$ can be derived from $s$ by deleting zero or more elements (any) without changing the order of the remaining elements. For example, $t$="011" is a subsequence of $s$="10101".

Input
The first line contains single integer $T$ ($1 \le T \le 100$) — the number of test cases.
Next $T$ lines contain test cases — one per line. Each line contains string $t$ ($1 \le |t| \le 100$) consisting only of 0's and 1's.

Output
Print one string for each test case — string $s$ you needed to find. If there are multiple solutions print any one of them.

Note
In the first and second test cases, $s = t$ since it's already one of the optimal solutions. Answers have periods equal to $1$ and $2$, respectively.
In the third test case, there are shorter optimal solutions, but it's okay since we don't need to minimize the string $s$. String $s$ has period equal to $1$.


---

## 1345B (rating 1100)
**Title:** Card Constructions
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A card pyramid of height $1$ is constructed by resting two cards against each other. For $h \gt 1$, a card pyramid of height $h$ is constructed by placing a card pyramid of height $h-1$ onto a base. A base consists of $h$ pyramids of height $1$, and $h-1$ cards on top. For example, card pyramids of heights $1$, $2$, and $3$ look as follows:
[img] You start with $n$ cards and build the tallest pyramid that you can. If there are some cards remaining, you build the tallest pyramid possible with the remaining cards. You repeat this process until it is impossible to build another pyramid. In the end, how many pyramids will you have constructed?

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1\le t\le 1000$) — the number of test cases. Next $t$ lines contain descriptions of test cases.
Each test case contains a single integer $n$ ($1\le n\le 10^9$) — the number of cards.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^9$.

Output
For each test case output a single integer — the number of pyramids you will have constructed in the end.

Note
In the first test, you construct a pyramid of height $1$ with $2$ cards. There is $1$ card remaining, which is not enough to build a pyramid.
In the second test, you build two pyramids, each of height $2$, with no cards remaining.
In the third test, you build one pyramid of height $3$, with no cards remaining.
In the fourth test, you build one pyramid of height $3$ with $9$ cards remaining. Then you build a pyramid of height $2$ with $2$ cards remaining. Then you build a final pyramid of height $1$ with no cards remaining.
In the fifth test, one card is not enough to build any pyramids.


---

## 1360C (rating 1100)
**Title:** Similar Pairs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

We call two numbers $x$ and $y$ similar if they have the same parity (the same remainder when divided by $2$), or if $|x-y|=1$. For example, in each of the pairs $(2, 6)$, $(4, 3)$, $(11, 7)$, the numbers are similar to each other, and in the pairs $(1, 4)$, $(3, 12)$, they are not.
You are given an array $a$ of $n$ ($n$ is even) positive integers. Check if there is such a partition of the array into pairs that each element of the array belongs to exactly one pair and the numbers in each pair are similar to each other.
For example, for the array $a = [11, 14, 16, 12]$, there is a partition into pairs $(11, 12)$ and $(14, 16)$. The numbers in the first pair are similar because they differ by one, and in the second pair because they are both even.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then $t$ test cases follow.
Each test case consists of two lines.
The first line contains an even positive integer $n$ ($2 \le n \le 50$) — length of array $a$.
The second line contains $n$ positive integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 100$).

Output
For each test case print:
YES if the such a partition exists,
NO otherwise.

The letters in the words YES and NO can be displayed in any case.

Note
The first test case was explained in the statement.
In the second test case, the two given numbers are not similar.
In the third test case, any partition is suitable.


---

## 1365A (rating 1100)
**Title:** Matrix Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ashish and Vivek play a game on a matrix consisting of $n$ rows and $m$ columns, where they take turns claiming cells. Unclaimed cells are represented by $0$, while claimed cells are represented by $1$. The initial state of the matrix is given. There can be some claimed cells in the initial state.
In each turn, a player must claim a cell. A cell may be claimed if it is unclaimed and does not share a row or column with any other already claimed cells. When a player is unable to make a move, he loses and the game ends.
If Ashish and Vivek take turns to move and Ashish goes first, determine the winner of the game if both of them are playing optimally.
Optimal play between two players means that both players choose the best possible strategy to achieve the best possible outcome for themselves.

Input
The first line consists of a single integer $t$ $(1 \le t \le 50)$ — the number of test cases. The description of the test cases follows.
The first line of each test case consists of two space-separated integers $n$, $m$ $(1 \le n, m \le 50)$ — the number of rows and columns in the matrix.
The following $n$ lines consist of $m$ integers each, the $j$-th integer on the $i$-th line denoting $a_{i,j}$ $(a_{i,j} \in \{0, 1\})$.

Output
For each test case if Ashish wins the game print "Ashish" otherwise print "Vivek" (without quotes).

Note
For the first case: One possible scenario could be: Ashish claims cell $(1, 1)$, Vivek then claims cell $(2, 2)$. Ashish can neither claim cell $(1, 2)$, nor cell $(2, 1)$ as cells $(1, 1)$ and $(2, 2)$ are already claimed. Thus Ashish loses. It can be shown that no matter what Ashish plays in this case, Vivek will win.
For the second case: Ashish claims cell $(1, 1)$, the only cell that can be claimed in the first move. After that Vivek has no moves left.
For the third case: Ashish cannot make a move, so Vivek wins.
For the fourth case: If Ashish claims cell $(2, 3)$, Vivek will have no moves left.


---

## 1366A (rating 1100)
**Title:** Shovels and Swords
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp plays a well-known computer game (we won't mention its name). In this game, he can craft tools of two types — shovels and swords. To craft a shovel, Polycarp spends two sticks and one diamond; to craft a sword, Polycarp spends two diamonds and one stick.
Each tool can be sold for exactly one emerald. How many emeralds can Polycarp earn, if he has $a$ sticks and $b$ diamonds?

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The only line of each test case contains two integers $a$ and $b$ ($0 \le a, b \le 10^9$) — the number of sticks and the number of diamonds, respectively.

Output
For each test case print one integer — the maximum number of emeralds Polycarp can earn.

Note
In the first test case Polycarp can earn two emeralds as follows: craft one sword and one shovel.
In the second test case Polycarp does not have any diamonds, so he cannot craft anything.


---

## 1370B (rating 1100)
**Title:** GCD Compression
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ashish has an array $a$ of consisting of $2n$ positive integers. He wants to compress $a$ into an array $b$ of size $n-1$. To do this, he first discards exactly $2$ (any two) elements from $a$. He then performs the following operation until there are no elements left in $a$:
Remove any two elements from $a$ and append their sum to $b$.

The compressed array $b$ has to have a special property. The greatest common divisor ($\mathrm{gcd}$) of all its elements should be greater than $1$.
Recall that the $\mathrm{gcd}$ of an array of positive integers is the biggest integer that is a divisor of all integers in the array.
It can be proven that it is always possible to compress array $a$ into an array $b$ of size $n-1$ such that $gcd(b_1, b_2..., b_{n-1}) \gt 1$.
Help Ashish find a way to do so.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 1000$).
The second line of each test case contains $2n$ integers $a_1, a_2, \ldots, a_{2n}$ ($1 \leq a_i \leq 1000$) — the elements of the array $a$.

Output
For each test case, output $n-1$ lines — the operations performed to compress the array $a$ to the array $b$. The initial discard of the two elements is not an operation, you don't need to output anything about it.
The $i$-th line should contain two integers, the indices ($1$ —based) of the two elements from the array $a$ that are used in the $i$-th operation. All $2n-2$ indices should be distinct integers from $1$ to $2n$.
You don't need to output two initially discarded elements from $a$.
If there are multiple answers, you can find any.

Note
In the first test case, $b = \{3+6, 4+5\} = \{9, 9\}$ and $\mathrm{gcd}(9, 9) = 9$.
In the second test case, $b = \{9+10\} = \{19\}$ and $\mathrm{gcd}(19) = 19$.
In the third test case, $b = \{1+2, 3+3, 4+5, 90+3\} = \{3, 6, 9, 93\}$ and $\mathrm{gcd}(3, 6, 9, 93) = 3$.


---

## 1375A (rating 1100)
**Title:** Sign Flipping
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ integers $a_1, a_2, \dots, a_n$, where $n$ is odd. You are allowed to flip the sign of some (possibly all or none) of them. You wish to perform these flips in such a way that the following conditions hold:
At least $\frac{n - 1}{2}$ of the adjacent differences $a_{i + 1} - a_i$ for $i = 1, 2, \dots, n - 1$ are greater than or equal to $0$.
At least $\frac{n - 1}{2}$ of the adjacent differences $a_{i + 1} - a_i$ for $i = 1, 2, \dots, n - 1$ are less than or equal to $0$.

Find any valid way to flip the signs. It can be shown that under the given constraints, there always exists at least one choice of signs to flip that satisfies the required condition. If there are several solutions, you can find any of them.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \le t \le 500$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($3 \le n \le 99$, $n$ is odd) — the number of integers given to you.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($-10^9 \le a_i \le 10^9$) — the numbers themselves.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10000$.

Output
For each test case, print $n$ integers $b_1, b_2, \dots, b_n$, corresponding to the integers after flipping signs. $b_i$ has to be equal to either $a_i$ or $-a_i$, and of the adjacent differences $b_{i + 1} - b_i$ for $i = 1, \dots, n - 1$, at least $\frac{n - 1}{2}$ should be non-negative and at least $\frac{n - 1}{2}$ should be non-positive.
It can be shown that under the given constraints, there always exists at least one choice of signs to flip that satisfies the required condition. If there are several solutions, you can find any of them.

Note
In the first test case, the difference $(-4) - (-2) = -2$ is non-positive, while the difference $3 - (-4) = 7$ is non-negative.
In the second test case, we don't have to flip any signs. All $4$ differences are equal to $0$, which is both non-positive and non-negative.
In the third test case, $7 - (-4)$ and $4 - (-6)$ are non-negative, while $(-4) - (-2)$ and $(-6) - 7$ are non-positive.


---

## 1382B (rating 1100)
**Title:** Sequential Nim
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ piles of stones, where the $i$-th pile has $a_i$ stones. Two people play a game, where they take alternating turns removing stones.
In a move, a player may remove a positive number of stones from the first non-empty pile (the pile with the minimal index, that has at least one stone). The first player who cannot make a move (because all piles are empty) loses the game. If both players play optimally, determine the winner of the game.

Input
The first line contains a single integer $t$ ($1\le t\le 1000$) — the number of test cases. Next $2t$ lines contain descriptions of test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 10^5$) — the number of piles.
The second line of each test case contains $n$ integers $a_1,\ldots,a_n$ ($1\le a_i\le 10^9$) — $a_i$ is equal to the number of stones in the $i$-th pile.
It is guaranteed that the sum of $n$ for all test cases does not exceed $10^5$.

Output
For each test case, if the player who makes the first move will win, output "First". Otherwise, output "Second".

Note
In the first test case, the first player will win the game. His winning strategy is:
The first player should take the stones from the first pile. He will take $1$ stone. The numbers of stones in piles will be $[1, 5, 4]$.
The second player should take the stones from the first pile. He will take $1$ stone because he can't take any other number of stones. The numbers of stones in piles will be $[0, 5, 4]$.
The first player should take the stones from the second pile because the first pile is empty. He will take $4$ stones. The numbers of stones in piles will be $[0, 1, 4]$.
The second player should take the stones from the second pile because the first pile is empty. He will take $1$ stone because he can't take any other number of stones. The numbers of stones in piles will be $[0, 0, 4]$.
The first player should take the stones from the third pile because the first and second piles are empty. He will take $4$ stones. The numbers of stones in piles will be $[0, 0, 0]$.
The second player will lose the game because all piles will be empty.


---

## 1395B (rating 1100)
**Title:** Boboniu Plays Chess
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Boboniu likes playing chess with his employees. As we know, no employee can beat the boss in the chess game, so Boboniu has never lost in any round.
You are a new applicant for his company. Boboniu will test you with the following chess question:
Consider a $n\times m$ grid (rows are numbered from $1$ to $n$, and columns are numbered from $1$ to $m$). You have a chess piece, and it stands at some cell $(S_x,S_y)$ which is not on the border (i.e. $2 \le S_x \le n-1$ and $2 \le S_y \le m-1$).
From the cell $(x,y)$, you can move your chess piece to $(x,y')$ ($1\le y'\le m, y' \neq y$) or $(x',y)$ ($1\le x'\le n, x'\neq x$). In other words, the chess piece moves as a rook. From the cell, you can move to any cell on the same row or column.
Your goal is to visit each cell exactly once. Can you find a solution?
Note that cells on the path between two adjacent cells in your route are not counted as visited, and it is not required to return to the starting point.

Input
The only line of the input contains four integers $n$, $m$, $S_x$ and $S_y$ ($3\le n,m\le 100$, $2 \le S_x \le n-1$, $2 \le S_y \le m-1$) — the number of rows, the number of columns, and the initial position of your chess piece, respectively.

Output
You should print $n\cdot m$ lines.
The $i$-th line should contain two integers $x_i$ and $y_i$ ($1 \leq x_i \leq n$, $1 \leq y_i \leq m$), denoting the $i$-th cell that you visited. You should print exactly $nm$ pairs $(x_i, y_i)$, they should cover all possible pairs $(x_i, y_i)$, such that $1 \leq x_i \leq n$, $1 \leq y_i \leq m$.
We can show that under these constraints there always exists a solution. If there are multiple answers, print any.

Note
Possible routes for two examples:
[img]


---

## 1401B (rating 1100)
**Title:** Ternary Sequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two sequences $a_1, a_2, \dots, a_n$ and $b_1, b_2, \dots, b_n$. Each element of both sequences is either $0$, $1$ or $2$. The number of elements $0$, $1$, $2$ in the sequence $a$ is $x_1$, $y_1$, $z_1$ respectively, and the number of elements $0$, $1$, $2$ in the sequence $b$ is $x_2$, $y_2$, $z_2$ respectively.
You can rearrange the elements in both sequences $a$ and $b$ however you like. After that, let's define a sequence $c$ as follows:
$c_i = \begin{cases} a_i b_i & \mbox{if }a_i \gt b_i \\ 0 & \mbox{if }a_i = b_i \\ -a_i b_i & \mbox{if }a_i \lt b_i \end{cases}$
You'd like to make $\sum_{i=1}^n c_i$ (the sum of all elements of the sequence $c$) as large as possible. What is the maximum possible sum?

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines. The first line of each test case contains three integers $x_1$, $y_1$, $z_1$ ($0 \le x_1, y_1, z_1 \le 10^8$) — the number of $0$-s, $1$-s and $2$-s in the sequence $a$.
The second line of each test case also contains three integers $x_2$, $y_2$, $z_2$ ($0 \le x_2, y_2, z_2 \le 10^8$; $x_1 + y_1 + z_1 = x_2 + y_2 + z_2 \gt 0$) — the number of $0$-s, $1$-s and $2$-s in the sequence $b$.

Output
For each test case, print the maximum possible sum of the sequence $c$.

Note
In the first sample, one of the optimal solutions is:
$a = \{2, 0, 1, 1, 0, 2, 1\}$
$b = \{1, 0, 1, 0, 2, 1, 0\}$
$c = \{2, 0, 0, 0, 0, 2, 0\}$
In the second sample, one of the optimal solutions is:
$a = \{0, 2, 0, 0, 0\}$
$b = \{1, 1, 0, 1, 0\}$
$c = \{0, 2, 0, 0, 0\}$
In the third sample, the only possible solution is:
$a = \{2\}$
$b = \{2\}$
$c = \{0\}$


---

## 1407A (rating 1100)
**Title:** Ahahahahahahahaha
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alexandra has an even-length array $a$, consisting of $0$s and $1$s. The elements of the array are enumerated from $1$ to $n$. She wants to remove at most $\frac{n}{2}$ elements (where $n$ — length of array) in the way that alternating sum of the array will be equal $0$ (i.e. $a_1 - a_2 + a_3 - a_4 + \dotsc = 0$). In other words, Alexandra wants sum of all elements at the odd positions and sum of all elements at the even positions to become equal. The elements that you remove don't have to be consecutive.
For example, if she has $a = [1, 0, 1, 0, 0, 0]$ and she removes $2$nd and $4$th elements, $a$ will become equal $[1, 1, 0, 0]$ and its alternating sum is $1 - 1 + 0 - 0 = 0$.
Help her!

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$). Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^3$, $n$ is even) — length of the array.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 1$) — elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^3$.

Output
For each test case, firstly, print $k$ ($\frac{n}{2} \leq k \leq n$) — number of elements that will remain after removing in the order they appear in $a$. Then, print this $k$ numbers. Note that you should print the numbers themselves, not their indices.
We can show that an answer always exists. If there are several answers, you can output any of them.

Note
In the first and second cases, alternating sum of the array, obviously, equals $0$.
In the third case, alternating sum of the array equals $1 - 1 = 0$.
In the fourth case, alternating sum already equals $1 - 1 + 0 - 0 = 0$, so we don't have to remove anything.


---

## 1409B (rating 1100)
**Title:** Minimum Product
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given four integers $a$, $b$, $x$ and $y$. Initially, $a \ge x$ and $b \ge y$. You can do the following operation no more than $n$ times:
Choose either $a$ or $b$ and decrease it by one. However, as a result of this operation, value of $a$ cannot become less than $x$, and value of $b$ cannot become less than $y$.

Your task is to find the minimum possible product of $a$ and $b$ ($a \cdot b$) you can achieve by applying the given operation no more than $n$ times.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. Then $t$ test cases follow.
The only line of the test case contains five integers $a$, $b$, $x$, $y$ and $n$ ($1 \le a, b, x, y, n \le 10^9$). Additional constraint on the input: $a \ge x$ and $b \ge y$ always holds.

Output
For each test case, print one integer: the minimum possible product of $a$ and $b$ ($a \cdot b$) you can achieve by applying the given operation no more than $n$ times.

Note
In the first test case of the example, you need to decrease $b$ three times and obtain $10 \cdot 7 = 70$.
In the second test case of the example, you need to decrease $a$ one time, $b$ one time and obtain $11 \cdot 7 = 77$.
In the sixth test case of the example, you need to decrease $a$ five times and obtain $5 \cdot 11 = 55$.
In the seventh test case of the example, you need to decrease $b$ ten times and obtain $10 \cdot 1 = 10$.


---

## 1413B (rating 1100)
**Title:** A New Technique
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

All techniques in the ninja world consist of hand seals. At the moment Naruto is learning a new technique, which consists of $n\cdot m$ different seals, denoted by distinct numbers. All of them were written in an $n\times m$ table.
The table is lost now. Naruto managed to remember elements of each row from left to right, and elements of each column from top to bottom, but he doesn't remember the order of rows and columns. Please restore the table consistent with this data so that Naruto will be able to learn the new technique.

Input
The first line of the input contains the only integer $t$ ($1\leq t\leq 100\,000$) denoting the number of test cases. Their descriptions follow.
The first line of each test case description consists of two space-separated integers $n$ and $m$ ($1 \leq n, m \leq 500$) standing for the number of rows and columns in the table, respectively. All hand seals are encoded by the positive integers from $1$ to $n\cdot m$.
The following $n$ lines contain $m$ space separated integers each, denoting elements of an arbitrary row in the table left to right.
The following $m$ lines contain $n$ space separated integers each, denoting elements of an arbitrary column in the table top to bottom.
Sum of $nm$ over all test cases does not exceed $250\,000$. It is guaranteed that each row occurs in the input exactly once, as well as each column. It is also guaranteed that each number from $1$ to $nm$ occurs exactly once in all rows, as well as in all columns. Finally, it is guaranteed that a table consistent with the input exists.

Output
For each test case, output $n$ lines with $m$ space-separated integers each, denoting the restored table. One can show that the answer is always unique.

Note
Consider the first test case. The matrix is $2 \times 3$. You are given the rows and columns in arbitrary order.
One of the rows is $[6, 5, 4]$. One of the rows is $[1, 2, 3]$.
One of the columns is $[1, 6]$. One of the columns is $[2, 5]$. One of the columns is $[3, 4]$.
You are to reconstruct the matrix. The answer is given in the output.


---

## 1415B (rating 1100)
**Title:** Repainting Street
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a street with $n$ houses in a line, numbered from $1$ to $n$. The house $i$ is initially painted in color $c_i$. The street is considered beautiful if all houses are painted in the same color. Tom, the painter, is in charge of making the street beautiful. Tom's painting capacity is defined by an integer, let's call it $k$.
On one day, Tom can do the following repainting process that consists of two steps:
He chooses two integers $l$ and $r$ such that $ 1 \le l \le r \le n $ and $ r - l + 1 = k $.
For each house $i$ such that $l \le i \le r$, he can either repaint it with any color he wants, or ignore it and let it keep its current color.

Note that in the same day Tom can use different colors to repaint different houses.
Tom wants to know the minimum number of days needed to repaint the street so that it becomes beautiful.

Input
The first line of input contains a single integer $t$ ($ 1 \le t \le 10^4$), the number of test cases. Description of test cases follows.
In the first line of a test case description there are two integers $n$ and $k$ ($1 \le k \le n \le 10^5$).
The second line contains $n$ space-separated integers. The $i$-th of these integers represents $c_i$ ($1 \le c_i \le 100$), the color which house $i$ is initially painted in.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
Print $t$ lines, each with one integer: the minimum number of days Tom needs to make the street beautiful for each test case.

Note
In the first test case Tom should paint houses 1 and 2 in the first day in color 2, houses 5 and 6 in the second day in color 2, and the last house in color 2 on the third day.
In the second test case Tom can, for example, spend 6 days to paint houses 1, 2, 4, 5, 6, 7 in color 3.
In the third test case Tom can paint the first house in the first day and houses 6, 7, and 8 in the second day in color 3.


---

## 1417B (rating 1100)
**Title:** Two Arrays
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

RedDreamer has an array $a$ consisting of $n$ non-negative integers, and an unlucky integer $T$.
Let's denote the misfortune of array $b$ having length $m$ as $f(b)$ — the number of pairs of integers $(i, j)$ such that $1 \le i \lt j \le m$ and $b_i + b_j = T$. RedDreamer has to paint each element of $a$ into one of two colors, white and black (for each element, the color is chosen independently), and then create two arrays $c$ and $d$ so that all white elements belong to $c$, and all black elements belong to $d$ (it is possible that one of these two arrays becomes empty). RedDreamer wants to paint the elements in such a way that $f(c) + f(d)$ is minimum possible.
For example:
if $n = 6$, $T = 7$ and $a = [1, 2, 3, 4, 5, 6]$, it is possible to paint the $1$-st, the $4$-th and the $5$-th elements white, and all other elements black. So $c = [1, 4, 5]$, $d = [2, 3, 6]$, and $f(c) + f(d) = 0 + 0 = 0$;
if $n = 3$, $T = 6$ and $a = [3, 3, 3]$, it is possible to paint the $1$-st element white, and all other elements black. So $c = [3]$, $d = [3, 3]$, and $f(c) + f(d) = 0 + 1 = 1$.

Help RedDreamer to paint the array optimally!

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains two integers $n$ and $T$ ($1 \le n \le 10^5$, $0 \le T \le 10^9$) — the number of elements in the array and the unlucky integer, respectively.
The second line contains $n$ integers $a_1$, $a_2$, ..., $a_n$ ($0 \le a_i \le 10^9$) — the elements of the array.
The sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print $n$ integers: $p_1$, $p_2$, ..., $p_n$ (each $p_i$ is either $0$ or $1$) denoting the colors. If $p_i$ is $0$, then $a_i$ is white and belongs to the array $c$, otherwise it is black and belongs to the array $d$.
If there are multiple answers that minimize the value of $f(c) + f(d)$, print any of them.


---

## 1421B (rating 1100)
**Title:** Putting Bricks in the Wall
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Pink Floyd are pulling a prank on Roger Waters. They know he doesn't like walls, he wants to be able to walk freely, so they are blocking him from exiting his room which can be seen as a grid.
Roger Waters has a square grid of size $n\times n$ and he wants to traverse his grid from the upper left ($1,1$) corner to the lower right corner ($n,n$). Waters can move from a square to any other square adjacent by a side, as long as he is still in the grid. Also except for the cells ($1,1$) and ($n,n$) every cell has a value $0$ or $1$ in it.
Before starting his traversal he will pick either a $0$ or a $1$ and will be able to only go to cells values in which are equal to the digit he chose. The starting and finishing cells ($1,1$) and ($n,n$) are exempt from this rule, he may go through them regardless of picked digit. Because of this the cell ($1,1$) takes value the letter 'S' and the cell ($n,n$) takes value the letter 'F'.
For example, in the first example test case, he can go from ($1, 1$) to ($n, n$) by using the zeroes on this path: ($1, 1$), ($2, 1$), ($2, 2$), ($2, 3$), ($3, 3$), ($3, 4$), ($4, 4$)
The rest of the band (Pink Floyd) wants Waters to not be able to do his traversal, so while he is not looking they will invert at most two cells in the grid (from $0$ to $1$ or vice versa). They are afraid they will not be quick enough and asked for your help in choosing the cells. Note that you cannot invert cells $(1, 1)$ and $(n, n)$.
We can show that there always exists a solution for the given constraints.
Also note that Waters will pick his digit of the traversal after the band has changed his grid, so he must not be able to reach ($n,n$) no matter what digit he picks.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 50$). Description of the test cases follows.
The first line of each test case contains one integers $n$ ($3 \le n \le 200$).
The following $n$ lines of each test case contain the binary grid, square ($1, 1$) being colored in 'S' and square ($n, n$) being colored in 'F'.
The sum of values of $n$ doesn't exceed $200$.

Output
For each test case output on the first line an integer $c$ ($0 \le c \le 2$) — the number of inverted cells.
In $i$-th of the following $c$ lines, print the coordinates of the $i$-th cell you inverted. You may not invert the same cell twice. Note that you cannot invert cells $(1, 1)$ and $(n, n)$.

Note
For the first test case, after inverting the cell, we get the following grid:

S010
0001
1001
111F


---

## 1426C (rating 1100)
**Title:** Increase and Copy
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Initially, you have the array $a$ consisting of one element $1$ ($a = [1]$).
In one move, you can do one of the following things:
Increase some (single) element of $a$ by $1$ (choose some $i$ from $1$ to the current length of $a$ and increase $a_i$ by one);
Append the copy of some (single) element of $a$ to the end of the array (choose some $i$ from $1$ to the current length of $a$ and append $a_i$ to the end of the array).

For example, consider the sequence of five moves:
You take the first element $a_1$, append its copy to the end of the array and get $a = [1, 1]$.
You take the first element $a_1$, increase it by $1$ and get $a = [2, 1]$.
You take the second element $a_2$, append its copy to the end of the array and get $a = [2, 1, 1]$.
You take the first element $a_1$, append its copy to the end of the array and get $a = [2, 1, 1, 2]$.
You take the fourth element $a_4$, increase it by $1$ and get $a = [2, 1, 1, 3]$.

Your task is to find the minimum number of moves required to obtain the array with the sum at least $n$.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then $t$ test cases follow.
The only line of the test case contains one integer $n$ ($1 \le n \le 10^9$) — the lower bound on the sum of the array.

Output
For each test case, print the answer: the minimum number of moves required to obtain the array with the sum at least $n$.


---

## 1428C (rating 1100)
**Title:** ABBB
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Zookeeper is playing a game. In this game, Zookeeper must use bombs to bomb a string that consists of letters 'A' and 'B'. He can use bombs to bomb a substring which is either "AB" or "BB". When he bombs such a substring, the substring gets deleted from the string and the remaining parts of the string get concatenated.
For example, Zookeeper can use two such operations: AABABBA $\to$ AABBA $\to$ AAA.
Zookeeper wonders what the shortest string he can make is. Can you help him find the length of the shortest string?

Input
Each test contains multiple test cases. The first line contains a single integer $t$ $(1 \leq t \leq 20000)$ — the number of test cases. The description of the test cases follows.
Each of the next $t$ lines contains a single test case each, consisting of a non-empty string $s$: the string that Zookeeper needs to bomb. It is guaranteed that all symbols of $s$ are either 'A' or 'B'.
It is guaranteed that the sum of $|s|$ (length of $s$) among all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer: the length of the shortest string that Zookeeper can make.

Note
For the first test case, you can't make any moves, so the answer is $3$.
For the second test case, one optimal sequence of moves is BABA $\to$ BA. So, the answer is $2$.
For the third test case, one optimal sequence of moves is AABBBABBBB $\to$ AABBBABB $\to$ AABBBB $\to$ ABBB $\to$ AB $\to$ (empty string). So, the answer is $0$.


---

## 1455C (rating 1100)
**Title:** Ping-pong
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob play ping-pong with simplified rules.
During the game, the player serving the ball commences a play. The server strikes the ball then the receiver makes a return by hitting the ball back. Thereafter, the server and receiver must alternately make a return until one of them doesn't make a return.
The one who doesn't make a return loses this play. The winner of the play commences the next play. Alice starts the first play.
Alice has $x$ stamina and Bob has $y$. To hit the ball (while serving or returning) each player spends $1$ stamina, so if they don't have any stamina, they can't return the ball (and lose the play) or can't serve the ball (in this case, the other player serves the ball instead). If both players run out of stamina, the game is over.
Sometimes, it's strategically optimal not to return the ball, lose the current play, but save the stamina. On the contrary, when the server commences a play, they have to hit the ball, if they have some stamina left.
Both Alice and Bob play optimally and want to, firstly, maximize their number of wins and, secondly, minimize the number of wins of their opponent.
Calculate the resulting number of Alice's and Bob's wins.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first and only line of each test case contains two integers $x$ and $y$ ($1 \le x, y \le 10^6$) — Alice's and Bob's initial stamina.

Output
For each test case, print two integers — the resulting number of Alice's and Bob's wins, if both of them play optimally.

Note
In the first test case, Alice serves the ball and spends $1$ stamina. Then Bob returns the ball and also spends $1$ stamina. Alice can't return the ball since she has no stamina left and loses the play. Both of them ran out of stamina, so the game is over with $0$ Alice's wins and $1$ Bob's wins.
In the second test case, Alice serves the ball and spends $1$ stamina. Bob decides not to return the ball — he loses the play but saves stamina. Alice, as the winner of the last play, serves the ball in the next play and spends $1$ more stamina. This time, Bob returns the ball and spends $1$ stamina. Alice doesn't have any stamina left, so she can't return the ball and loses the play. Both of them ran out of stamina, so the game is over with $1$ Alice's and $1$ Bob's win.
In the third test case, Alice serves the ball and spends $1$ stamina. Bob returns the ball and spends $1$ stamina. Alice ran out of stamina, so she can't return the ball and loses the play. Bob, as a winner, serves the ball in the next $6$ plays. Each time Alice can't return the ball and loses each play. The game is over with $0$ Alice's and $7$ Bob's wins.


---

## 1463A (rating 1100)
**Title:** Dungeon
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are playing a new computer game in which you have to fight monsters. In a dungeon you are trying to clear, you met three monsters; the first of them has $a$ health points, the second has $b$ health points, and the third has $c$.
To kill the monsters, you can use a cannon that, when fired, deals $1$ damage to the selected monster. Every $7$-th (i. e. shots with numbers $7$, $14$, $21$ etc.) cannon shot is enhanced and deals $1$ damage to all monsters, not just one of them. If some monster's current amount of health points is $0$, it can't be targeted by a regular shot and does not receive damage from an enhanced shot.
You want to pass the dungeon beautifully, i. e., kill all the monsters with the same enhanced shot (i. e. after some enhanced shot, the health points of each of the monsters should become equal to $0$ for the first time). Each shot must hit a monster, i. e. each shot deals damage to at least one monster.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of a single line that contains three integers $a$, $b$ and $c$ ($1 \le a, b, c \le 10^8$) — the number of health points each monster has.

Output
For each test case, print YES if you can kill all the monsters with the same enhanced shot. Otherwise, print NO. You may print each letter in any case (for example, YES, Yes, yes, yEs will all be recognized as positive answer).

Note
In the first test case, you can do as follows: $1$-th shot to the first monster, $2$-th shot to the second monster, $3$-th shot to the third monster, $4$-th shot to the first monster, $5$-th shot to the third monster, $6$-th shot to the third monster, and $7$-th enhanced shot will kill all the monsters.
In the second test case, you can't kill monsters with the same enhanced shot, because the total number of health points of monsters is $3$, and you will kill them in the first 3 shots.


---

## 1471B (rating 1100)
**Title:** Strange List
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have given an array $a$ of length $n$ and an integer $x$ to a brand new robot. What the robot does is the following: it iterates over the elements of the array, let the current element be $q$. If $q$ is divisible by $x$, the robot adds $x$ copies of the integer $\frac{q}{x}$ to the end of the array, and moves on to the next element. Note that the newly added elements could be processed by the robot later. Otherwise, if $q$ is not divisible by $x$, the robot shuts down.
Please determine the sum of all values of the array at the end of the process.

Input
The first input line contains a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases.
The first line of each test case contains two integers $n$ and $x$ ($1 \leq n \leq 10^5$, $2 \leq x \leq 10^9$) — the length of the array and the value which is used by the robot.
The next line contains integers $a_1$, $a_2$, ..., $a_n$ ($1 \leq a_i \leq 10^9$) — the initial values in the array.
It is guaranteed that the sum of values $n$ over all test cases does not exceed $10^5$.

Output
For each test case output one integer — the sum of all elements at the end of the process.

Note
In the first test case the array initially consists of a single element $[12]$, and $x=2$. After the robot processes the first element, the array becomes $[12, 6, 6]$. Then the robot processes the second element, and the array becomes $[12, 6, 6, 3, 3]$. After the robot processes the next element, the array becomes $[12, 6, 6, 3, 3, 3, 3]$, and then the robot shuts down, since it encounters an element that is not divisible by $x = 2$. The sum of the elements in the resulting array is equal to $36$.
In the second test case the array initially contains integers $[4, 6, 8, 2]$, and $x=2$. The resulting array in this case looks like $ [4, 6, 8, 2, 2, 2, 3, 3, 4, 4, 1, 1, 1, 1, 1, 1]$.


---

## 1472C (rating 1100)
**Title:** Long Jumps
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp found under the Christmas tree an array $a$ of $n$ elements and instructions for playing with it:
At first, choose index $i$ ($1 \leq i \leq n$) — starting position in the array. Put the chip at the index $i$ (on the value $a_i$).
While $i \leq n$, add $a_i$ to your score and move the chip $a_i$ positions to the right (i.e. replace $i$ with $i + a_i$).
If $i \gt n$, then Polycarp ends the game.

For example, if $n = 5$ and $a = [7, 3, 1, 2, 3]$, then the following game options are possible:
Polycarp chooses $i = 1$. Game process: $i = 1 \overset{+7}{\longrightarrow} 8$. The score of the game is: $a_1 = 7$.
Polycarp chooses $i = 2$. Game process: $i = 2 \overset{+3}{\longrightarrow} 5 \overset{+3}{\longrightarrow} 8$. The score of the game is: $a_2 + a_5 = 6$.
Polycarp chooses $i = 3$. Game process: $i = 3 \overset{+1}{\longrightarrow} 4 \overset{+2}{\longrightarrow} 6$. The score of the game is: $a_3 + a_4 = 3$.
Polycarp chooses $i = 4$. Game process: $i = 4 \overset{+2}{\longrightarrow} 6$. The score of the game is: $a_4 = 2$.
Polycarp chooses $i = 5$. Game process: $i = 5 \overset{+3}{\longrightarrow} 8$. The score of the game is: $a_5 = 3$.

Help Polycarp to find out the maximum score he can get if he chooses the starting index in an optimal way.

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains one integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of the array $a$.
The next line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^9$) — elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output on a separate line one number — the maximum score that Polycarp can get by playing the game on the corresponding array according to the instruction from the statement. Note that Polycarp chooses any starting position from $1$ to $n$ in such a way as to maximize his result.

Note
The first test case is explained in the statement.
In the second test case, the maximum score can be achieved by choosing $i = 1$.
In the third test case, the maximum score can be achieved by choosing $i = 2$.
In the fourth test case, the maximum score can be achieved by choosing $i = 1$.


---

## 1478B (rating 1100)
**Title:** Nezzar and Lucky Number
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Nezzar's favorite digit among $1,\ldots,9$ is $d$. He calls a positive integer lucky if $d$ occurs at least once in its decimal representation.
Given $q$ integers $a_1,a_2,\ldots,a_q$, for each $1 \le i \le q$ Nezzar would like to know if $a_i$ can be equal to a sum of several (one or more) lucky numbers.

Input
The first line contains a single integer $t$ ($1 \le t \le 9$) — the number of test cases.
The first line of each test case contains two integers $q$ and $d$ ($1 \le q \le 10^4$, $1 \le d \le 9$).
The second line of each test case contains $q$ integers $a_1,a_2,\ldots,a_q$ ($1 \le a_i \le 10^9$).

Output
For each integer in each test case, print "YES" in a single line if $a_i$ can be equal to a sum of lucky numbers. Otherwise, print "NO".
You can print letters in any case (upper or lower).

Note
In the first test case, $24 = 17 + 7$, $27$ itself is a lucky number, $25$ cannot be equal to a sum of lucky numbers.


---

## 1481B (rating 1100)
**Title:** New Colony
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

After reaching your destination, you want to build a new colony on the new planet. Since this planet has many mountains and the colony must be built on a flat surface you decided to flatten the mountains using boulders (you are still dreaming so this makes sense to you).
[img] You are given an array $h_1, h_2, \dots, h_n$, where $h_i$ is the height of the $i$-th mountain, and $k$ — the number of boulders you have.
You will start throwing boulders from the top of the first mountain one by one and they will roll as follows (let's assume that the height of the current mountain is $h_i$):
if $h_i \ge h_{i + 1}$, the boulder will roll to the next mountain;
if $h_i \lt h_{i + 1}$, the boulder will stop rolling and increase the mountain height by $1$ ($h_i = h_i + 1$);
if the boulder reaches the last mountain it will fall to the waste collection system and disappear.

You want to find the position of the $k$-th boulder or determine that it will fall into the waste collection system.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.
Each test case consists of two lines. The first line in each test case contains two integers $n$ and $k$ ($1 \le n \le 100$; $1 \le k \le 10^9$) — the number of mountains and the number of boulders.
The second line contains $n$ integers $h_1, h_2, \dots, h_n$ ($1 \le h_i \le 100$) — the height of the mountains.
It is guaranteed that the sum of $n$ over all test cases does not exceed $100$.

Output
For each test case, print $-1$ if the $k$-th boulder will fall into the collection system. Otherwise, print the position of the $k$-th boulder.

Note
Let's simulate the first case:
The first boulder starts at $i = 1$; since $h_1 \ge h_2$ it rolls to $i = 2$ and stops there because $h_2 \lt h_3$.
The new heights are $[4,2,2,3]$.
The second boulder starts at $i = 1$; since $h_1 \ge h_2$ the boulder rolls to $i = 2$; since $h_2 \ge h_3$ the boulder rolls to $i = 3$ and stops there because $h_3 \lt h_4$.
The new heights are $[4,2,3,3]$.
The third boulder starts at $i = 1$; since $h_1 \ge h_2$ it rolls to $i = 2$ and stops there because $h_2 \lt h_3$.
The new heights are $[4,3,3,3]$.

The positions where each boulder stopped are the following: $[2,3,2]$.
In the second case, all $7$ boulders will stop right at the first mountain rising its height from $1$ to $8$.
The third case is similar to the first one but now you'll throw $5$ boulders. The first three will roll in the same way as in the first test case. After that, mountain heights will be equal to $[4, 3, 3, 3]$, that's why the other two boulders will fall into the collection system.
In the fourth case, the first and only boulders will fall straight into the collection system.


---

## 1490C (rating 1100)
**Title:** Sum of Cubes
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a positive integer $x$. Check whether the number $x$ is representable as the sum of the cubes of two positive integers.
Formally, you need to check if there are two integers $a$ and $b$ ($1 \le a, b$) such that $a^3+b^3=x$.
For example, if $x = 35$, then the numbers $a=2$ and $b=3$ are suitable ($2^3+3^3=8+27=35$). If $x=4$, then no pair of numbers $a$ and $b$ is suitable.

Input
The first line contains one integer $t$ ($1 \le t \le 100$) — the number of test cases. Then $t$ test cases follow.
Each test case contains one integer $x$ ($1 \le x \le 10^{12}$).
Please note, that the input for some test cases won't fit into $32$-bit integer type, so you should use at least $64$-bit integer type in your programming language.

Output
For each test case, output on a separate line:
"YES" if $x$ is representable as the sum of the cubes of two positive integers.
"NO" otherwise.

You can output "YES" and "NO" in any case (for example, the strings yEs, yes, Yes and YES will be recognized as positive).

Note
The number $1$ is not representable as the sum of two cubes.
The number $2$ is represented as $1^3+1^3$.
The number $4$ is not representable as the sum of two cubes.
The number $34$ is not representable as the sum of two cubes.
The number $35$ is represented as $2^3+3^3$.
The number $16$ is represented as $2^3+2^3$.
The number $703657519796$ is represented as $5779^3+7993^3$.


---

## 1492B (rating 1100)
**Title:** Card Deck
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

You have a deck of $n$ cards, and you'd like to reorder it to a new one.
Each card has a value between $1$ and $n$ equal to $p_i$. All $p_i$ are pairwise distinct. Cards in a deck are numbered from bottom to top, i. e. $p_1$ stands for the bottom card, $p_n$ is the top card.
In each step you pick some integer $k \gt 0$, take the top $k$ cards from the original deck and place them, in the order they are now, on top of the new deck. You perform this operation until the original deck is empty. (Refer to the notes section for the better understanding.)
Let's define an order of a deck as $\sum\limits_{i = 1}^{n}{n^{n - i} \cdot p_i}$.
Given the original deck, output the deck with maximum possible order you can make using the operation above.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains the single integer $n$ ($1 \le n \le 10^5$) — the size of deck you have.
The second line contains $n$ integers $p_1, p_2,\dots, p_n$ ($1 \le p_i \le n$; $p_i \neq p_j$ if $i \neq j$) — values of card in the deck from bottom to top.
It's guaranteed that the sum of $n$ over all test cases doesn't exceed $10^5$.

Output
For each test case print the deck with maximum possible order. Print values of cards in the deck from bottom to top.
If there are multiple answers, print any of them.

Note
In the first test case, one of the optimal strategies is the next one:
take $1$ card from the top of $p$ and move it to $p'$: $p$ becomes $[1, 2, 3]$, $p'$ becomes $[4]$;
take $1$ card from the top of $p$: $p$ becomes $[1, 2]$, $p'$ becomes $[4, 3]$;
take $1$ card from the top of $p$: $p$ becomes $[1]$, $p'$ becomes $[4, 3, 2]$;
take $1$ card from the top of $p$: $p$ becomes empty, $p'$ becomes $[4, 3, 2, 1]$.

In result, $p'$ has order equal to $4^3 \cdot 4 + 4^2 \cdot 3 + 4^1 \cdot 2 + 4^0 \cdot 1$ $=$ $256 + 48 + 8 + 1 = 313$.In the second test case, one of the optimal strategies is:
take $4$ cards from the top of $p$ and move it to $p'$: $p$ becomes $[1]$, $p'$ becomes $[5, 2, 4, 3]$;
take $1$ card from the top of $p$ and move it to $p'$: $p$ becomes empty, $p'$ becomes $[5, 2, 4, 3, 1]$;

In result, $p'$ has order equal to $5^4 \cdot 5 + 5^3 \cdot 2 + 5^2 \cdot 4 + 5^1 \cdot 3 + 5^0 \cdot 1$ $=$ $3125 + 250 + 100 + 15 + 1 = 3491$.In the third test case, one of the optimal strategies is:
take $2$ cards from the top of $p$ and move it to $p'$: $p$ becomes $[4, 2, 5, 3]$, $p'$ becomes $[6, 1]$;
take $2$ cards from the top of $p$ and move it to $p'$: $p$ becomes $[4, 2]$, $p'$ becomes $[6, 1, 5, 3]$;
take $2$ cards from the top of $p$ and move it to $p'$: $p$ becomes empty, $p'$ becomes $[6, 1, 5, 3, 4, 2]$.

In result, $p'$ has order equal to $6^5 \cdot 6 + 6^4 \cdot 1 + 6^3 \cdot 5 + 6^2 \cdot 3 + 6^1 \cdot 4 + 6^0 \cdot 2$ $=$ $46656 + 1296 + 1080 + 108 + 24 + 2 = 49166$.


---

## 1496B (rating 1100)
**Title:** Max and Mex
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a multiset $S$ initially consisting of $n$ distinct non-negative integers. A multiset is a set, that can contain some elements multiple times.
You will perform the following operation $k$ times:
Add the element $\lceil\frac{a+b}{2}\rceil$ (rounded up) into $S$, where $a = \operatorname{mex}(S)$ and $b = \max(S)$. If this number is already in the set, it is added again.

Here $\operatorname{max}$ of a multiset denotes the maximum integer in the multiset, and $\operatorname{mex}$ of a multiset denotes the smallest non-negative integer that is not present in the multiset. For example:
$\operatorname{mex}(\{1,4,0,2\})=3$;
$\operatorname{mex}(\{2,5,1\})=0$.

Your task is to calculate the number of distinct elements in $S$ after $k$ operations will be done.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1\le t\le 100$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$, $k$ ($1\le n\le 10^5$, $0\le k\le 10^9$) — the initial size of the multiset $S$ and how many operations you need to perform.
The second line of each test case contains $n$ distinct integers $a_1,a_2,\dots,a_n$ ($0\le a_i\le 10^9$) — the numbers in the initial multiset.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print the number of distinct elements in $S$ after $k$ operations will be done.

Note
In the first test case, $S=\{0,1,3,4\}$, $a=\operatorname{mex}(S)=2$, $b=\max(S)=4$, $\lceil\frac{a+b}{2}\rceil=3$. So $3$ is added into $S$, and $S$ becomes $\{0,1,3,3,4\}$. The answer is $4$.
In the second test case, $S=\{0,1,4\}$, $a=\operatorname{mex}(S)=2$, $b=\max(S)=4$, $\lceil\frac{a+b}{2}\rceil=3$. So $3$ is added into $S$, and $S$ becomes $\{0,1,3,4\}$. The answer is $4$.


---

## 1506B (rating 1100)
**Title:** Partial Replacement
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a number $k$ and a string $s$ of length $n$, consisting of the characters '.' and '*'. You want to replace some of the '*' characters with 'x' characters so that the following conditions are met:
The first character '*' in the original string should be replaced with 'x';
The last character '*' in the original string should be replaced with 'x';
The distance between two neighboring replaced characters 'x' must not exceed $k$ (more formally, if you replaced characters at positions $i$ and $j$ ($i \lt j$) and at positions $[i+1, j-1]$ there is no "x" symbol, then $j-i$ must be no more than $k$).

For example, if $n=7$, $s=$.**.*** and $k=3$, then the following strings will satisfy the conditions above:
.xx.*xx;
.x*.x*x;
.xx.xxx.

But, for example, the following strings will not meet the conditions: .**.*xx (the first character '*' should be replaced with 'x');
.x*.xx* (the last character '*' should be replaced with 'x');
.x*.*xx (the distance between characters at positions $2$ and $6$ is greater than $k=3$).

Given $n$, $k$, and $s$, find the minimum number of '*' characters that must be replaced with 'x' in order to meet the above conditions.

Input
The first line contains one integer $t$ ($1 \le t \le 500$). Then $t$ test cases follow.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 50$).
The second line of each test case contains a string $s$ of length $n$, consisting of the characters '.' and '*'.
It is guaranteed that there is at least one '*' in the string $s$.
It is guaranteed that the distance between any two neighboring '*' characters does not exceed $k$.

Output
For each test case output the minimum number of '*' characters that must be replaced with 'x' characters in order to satisfy the conditions above.


---

## 1509B (rating 1100)
**Title:** TMT Document
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The student council has a shared document file. Every day, some members of the student council write the sequence TMT (short for Towa Maji Tenshi) in it.
However, one day, the members somehow entered the sequence into the document at the same time, creating a jumbled mess. Therefore, it is Suguru Doujima's task to figure out whether the document has malfunctioned. Specifically, he is given a string of length $n$ whose characters are all either T or M, and he wants to figure out if it is possible to partition it into some number of disjoint subsequences, all of which are equal to TMT. That is, each character of the string should belong to exactly one of the subsequences.
A string $a$ is a subsequence of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero) characters.

Input
The first line contains an integer $t$ ($1 \le t \le 5000$) — the number of test cases.
The first line of each test case contains an integer $n$ ($3 \le n \lt 10^5$), the number of characters in the string entered in the document. It is guaranteed that $n$ is divisible by $3$.
The second line of each test case contains a string of length $n$ consisting of only the characters T and M.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print a single line containing YES if the described partition exists, and a single line containing NO otherwise.

Note
In the first test case, the string itself is already a sequence equal to TMT.
In the third test case, we may partition the string into the subsequences TMTMTT. Both the bolded and the non-bolded subsequences are equal to TMT.


---

## 1511B (rating 1100)
**Title:** GCD Length
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three integers $a$, $b$ and $c$.
Find two positive integers $x$ and $y$ ($x \gt 0$, $y \gt 0$) such that:
the decimal representation of $x$ without leading zeroes consists of $a$ digits;
the decimal representation of $y$ without leading zeroes consists of $b$ digits;
the decimal representation of $gcd(x, y)$ without leading zeroes consists of $c$ digits.

$gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.
Output $x$ and $y$. If there are multiple answers, output any of them.

Input
The first line contains a single integer $t$ ($1 \le t \le 285$) — the number of testcases.
Each of the next $t$ lines contains three integers $a$, $b$ and $c$ ($1 \le a, b \le 9$, $1 \le c \le min(a, b)$) — the required lengths of the numbers.
It can be shown that the answer exists for all testcases under the given constraints.
Additional constraint on the input: all testcases are different.

Output
For each testcase print two positive integers — $x$ and $y$ ($x \gt 0$, $y \gt 0$) such that
the decimal representation of $x$ without leading zeroes consists of $a$ digits;
the decimal representation of $y$ without leading zeroes consists of $b$ digits;
the decimal representation of $gcd(x, y)$ without leading zeroes consists of $c$ digits.

Note
In the example:
$gcd(11, 492) = 1$
$gcd(13, 26) = 13$
$gcd(140133, 160776) = 21$
$gcd(1, 1) = 1$


---

## 1511C (rating 1100)
**Title:** Yet Another Card Deck
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a card deck of $n$ cards, numbered from top to bottom, i. e. the top card has index $1$ and bottom card — index $n$. Each card has its color: the $i$-th card has color $a_i$.
You should process $q$ queries. The $j$-th query is described by integer $t_j$. For each query you should:
find the highest card in the deck with color $t_j$, i. e. the card with minimum index;
print the position of the card you found;
take the card and place it on top of the deck.

Input
The first line contains two integers $n$ and $q$ ($2 \le n \le 3 \cdot 10^5$; $1 \le q \le 3 \cdot 10^5$) — the number of cards in the deck and the number of queries.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 50$) — the colors of cards.
The third line contains $q$ integers $t_1, t_2, \dots, t_q$ ($1 \le t_j \le 50$) — the query colors. It's guaranteed that queries ask only colors that are present in the deck.

Output
Print $q$ integers — the answers for each query.

Note
Description of the sample:
the deck is $[2, 1, 1, 4, \underline{3}, 3, 1]$ and the first card with color $t_1 = 3$ has position $5$;
the deck is $[3, \underline{2}, 1, 1, 4, 3, 1]$ and the first card with color $t_2 = 2$ has position $2$;
the deck is $[2, 3, \underline{1}, 1, 4, 3, 1]$ and the first card with color $t_3 = 1$ has position $3$;
the deck is $[\underline{1}, 2, 3, 1, 4, 3, 1]$ and the first card with color $t_4 = 1$ has position $1$;
the deck is $[1, 2, 3, 1, \underline{4}, 3, 1]$ and the first card with color $t_5 = 4$ has position $5$.


---

## 1523B (rating 1100)
**Title:** Lord of the Values
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] While trading on his favorite exchange trader William realized that he found a vulnerability. Using this vulnerability he could change the values of certain internal variables to his advantage. To play around he decided to change the values of all internal variables from $a_1, a_2, \ldots, a_n$ to $-a_1, -a_2, \ldots, -a_n$. For some unknown reason, the number of service variables is always an even number.
William understands that with his every action he attracts more and more attention from the exchange's security team, so the number of his actions must not exceed $5\,000$ and after every operation no variable can have an absolute value greater than $10^{18}$. William can perform actions of two types for two chosen variables with indices $i$ and $j$, where $i \lt j$:
Perform assignment $a_i = a_i + a_j$
Perform assignment $a_j = a_j - a_i$

William wants you to develop a strategy that will get all the internal variables to the desired values.
Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 20$). Description of the test cases follows.
The first line of each test case contains a single even integer $n$ ($2 \le n \le 10^3$), which is the number of internal variables.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ $(1 \le a_i \le 10^9)$, which are initial values of internal variables.

Output
For each test case print the answer in the following format:
The first line of output must contain the total number of actions $k$, which the strategy will perform. Note that you do not have to minimize $k$. The inequality $k \le 5\,000$ must be satisfied.
Each of the next $k$ lines must contain actions formatted as "type i j", where "type" is equal to "1" if the strategy needs to perform an assignment of the first type and "2" if the strategy needs to perform an assignment of the second type. Note that $i \lt j$ should hold.
We can show that an answer always exists.

Note
For the first sample test case one possible sequence of operations is as follows:
"2 1 2". Values of variables after performing the operation: [1, 0, 1, 1]
"2 1 2". Values of variables after performing the operation: [1, -1, 1, 1]
"2 1 3". Values of variables after performing the operation: [1, -1, 0, 1]
"2 1 3". Values of variables after performing the operation: [1, -1, -1, 1]
"2 1 4". Values of variables after performing the operation: [1, -1, -1, 0]
"2 1 4". Values of variables after performing the operation: [1, -1, -1, -1]
"1 1 2". Values of variables after performing the operation: [0, -1, -1, -1]
"1 1 2". Values of variables after performing the operation: [-1, -1, -1, -1]

For the second sample test case one possible sequence of operations is as follows:
"2 1 4". Values of variables after performing the operation: [4, 3, 1, -2]
"1 2 4". Values of variables after performing the operation: [4, 1, 1, -2]
"1 2 4". Values of variables after performing the operation: [4, -1, 1, -2]
"1 2 4". Values of variables after performing the operation: [4, -3, 1, -2]
"1 3 4". Values of variables after performing the operation: [4, -3, -1, -2]
"1 1 2". Values of variables after performing the operation: [1, -3, -1, -2]
"1 1 2". Values of variables after performing the operation: [-2, -3, -1, -2]
"1 1 4". Values of variables after performing the operation: [-4, -3, -1, -2]


---

## 1529B (rating 1100)
**Title:** Sifid and Strange Subsequences
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A sequence $(b_1, b_2, \ldots, b_k)$ is called strange, if the absolute difference between any pair of its elements is greater than or equal to the maximum element in the sequence. Formally speaking, it's strange if for every pair $(i, j)$ with $1 \le i \lt j \le k$, we have $|a_i-a_j|\geq MAX$, where $MAX$ is the largest element of the sequence. In particular, any sequence of length at most $1$ is strange.
For example, the sequences $(-2021, -1, -1, -1)$ and $(-1, 0, 1)$ are strange, but $(3, 0, 1)$ is not, because $|0 - 1| \lt 3$.
Sifid has an array $a$ of $n$ integers. Sifid likes everything big, so among all the strange subsequences of $a$, he wants to find the length of the longest one. Can you help him?
A sequence $c$ is a subsequence of an array $d$ if $c$ can be obtained from $d$ by deletion of several (possibly, zero or all) elements.

Input
The first line contains an integer $t$ $(1\le t\le 10^4)$ — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ $(1\le n\le 10^5)$ — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ $(-10^9\le a_i \le 10^9)$ — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $10^5$.

Output
For each test case output a single integer — the length of the longest strange subsequence of $a$.

Note
In the first test case, one of the longest strange subsequences is $(a_1, a_2, a_3, a_4)$
In the second test case, one of the longest strange subsequences is $(a_1, a_3, a_4, a_5, a_7)$.
In the third test case, one of the longest strange subsequences is $(a_1, a_3, a_4, a_5)$.
In the fourth test case, one of the longest strange subsequences is $(a_2)$.
In the fifth test case, one of the longest strange subsequences is $(a_1, a_2, a_4)$.


---

## 1534B (rating 1100)
**Title:** Histogram Ugliness
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Dormi received a histogram with $n$ bars of height $a_1, a_2, \ldots, a_n$ for Christmas. However, the more he played with his new histogram, the more he realized its imperfections, so today he wanted to modify it to his liking.
To modify the histogram, Little Dormi is able to perform the following operation an arbitrary number of times:
Select an index $i$ ($1 \le i \le n$) where $a_i \gt 0$, and assign $a_i := a_i-1$.

Little Dormi defines the ugliness score of his histogram (after performing some number of operations) as the sum of the vertical length of its outline and the number of operations he performed on it. And to make the histogram as perfect as possible, he would like to minimize the ugliness score after modifying it with some number of operations.
However, as his histogram is very large, Little Dormi is having trouble minimizing the ugliness score, so as Little Dormi's older brother, help him find the minimal ugliness.
Consider the following example where the histogram has $4$ columns of heights $4,8,9,6$:
[img] The blue region represents the histogram, and the red lines represent the vertical portion of the outline. Currently, the vertical length of the outline is $4+4+1+3+6 = 18$, so if Little Dormi does not modify the histogram at all, the ugliness would be $18$.
However, Little Dormi can apply the operation once on column $2$ and twice on column $3$, resulting in a histogram with heights $4,7,7,6$:
[img] Now, as the total vertical length of the outline (red lines) is $4+3+1+6=14$, the ugliness is $14+3=17$ dollars. It can be proven that this is optimal.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 4 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $4 \cdot 10^5$.

Output
For each test case output one integer, the minimal ugliness Little Dormi can achieve with the histogram in that test case.

Note
Example $1$ is the example described in the statement.
The initial histogram for example $2$ is given below:
[img] The ugliness is currently $2+1+6+3+4=16$.
By applying the operation once on column $1$, six times on column $3$, and three times on column $4$, we can end up with a histogram with heights $1,1,1,1,0,0$:
[img] The vertical length of the outline is now $1+1=2$ and Little Dormi made $1+6+3=10$ operations, so the final ugliness is $2+10=12$, which can be proven to be optimal.


---

## 1547C (rating 1100)
**Title:** Pair Programming
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Monocarp and Polycarp are learning new programming techniques. Now they decided to try pair programming.
It's known that they have worked together on the same file for $n + m$ minutes. Every minute exactly one of them made one change to the file. Before they started, there were already $k$ lines written in the file.
Every minute exactly one of them does one of two actions: adds a new line to the end of the file or changes one of its lines.
Monocarp worked in total for $n$ minutes and performed the sequence of actions $[a_1, a_2, \dots, a_n]$. If $a_i = 0$, then he adds a new line to the end of the file. If $a_i \gt 0$, then he changes the line with the number $a_i$. Monocarp performed actions strictly in this order: $a_1$, then $a_2$, ..., $a_n$.
Polycarp worked in total for $m$ minutes and performed the sequence of actions $[b_1, b_2, \dots, b_m]$. If $b_j = 0$, then he adds a new line to the end of the file. If $b_j \gt 0$, then he changes the line with the number $b_j$. Polycarp performed actions strictly in this order: $b_1$, then $b_2$, ..., $b_m$.
Restore their common sequence of actions of length $n + m$ such that all actions would be correct — there should be no changes to lines that do not yet exist. Keep in mind that in the common sequence Monocarp's actions should form the subsequence $[a_1, a_2, \dots, a_n]$ and Polycarp's — subsequence $[b_1, b_2, \dots, b_m]$. They can replace each other at the computer any number of times.
Let's look at an example. Suppose $k = 3$. Monocarp first changed the line with the number $2$ and then added a new line (thus, $n = 2, \: a = [2, 0]$). Polycarp first added a new line and then changed the line with the number $5$ (thus, $m = 2, \: b = [0, 5]$).
Since the initial length of the file was $3$, in order for Polycarp to change line number $5$ two new lines must be added beforehand. Examples of correct sequences of changes, in this case, would be $[0, 2, 0, 5]$ and $[2, 0, 0, 5]$. Changes $[0, 0, 5, 2]$ (wrong order of actions) and $[0, 5, 2, 0]$ (line $5$ cannot be edited yet) are not correct.

Input
The first line contains an integer $t$ ($1 \le t \le 1000$). Then $t$ test cases follow. Before each test case, there is an empty line.
Each test case contains three lines. The first line contains three integers $k$, $n$, $m$ ($0 \le k \le 100$, $1 \le n, m \le 100$) — the initial number of lines in file and lengths of Monocarp's and Polycarp's sequences of changes respectively.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 300$).
The third line contains $m$ integers $b_1, b_2, \dots, b_m$ ($0 \le b_j \le 300$).

Output
For each test case print any correct common sequence of Monocarp's and Polycarp's actions of length $n + m$ or -1 if such sequence doesn't exist.


---

## 1557B (rating 1100)
**Title:** Moamen and k-subarrays
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Moamen has an array of $n$ distinct integers. He wants to sort that array in non-decreasing order by doing the following operations in order exactly once:
Split the array into exactly $k$ non-empty subarrays such that each element belongs to exactly one subarray.
Reorder these subarrays arbitrary.
Merge the subarrays in their new order.

A sequence $a$ is a subarray of a sequence $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.
Can you tell Moamen if there is a way to sort the array in non-decreasing order using the operations written above?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le |a_i| \le 10^9$). It is guaranteed that all numbers are distinct.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3\cdot10^5$.

Output
For each test case, you should output a single string.
If Moamen can sort the array in non-decreasing order, output "YES" (without quotes). Otherwise, output "NO" (without quotes).
You can print each letter of "YES" and "NO" in any case (upper or lower).

Note
In the first test case, $a = [6, 3, 4, 2, 1]$, and $k = 4$, so we can do the operations as follows:
Split $a$ into $\{ [6], [3, 4], [2], [1] \}$.
Reorder them: $\{ [1], [2], [3,4], [6] \}$.
Merge them: $[1, 2, 3, 4, 6]$, so now the array is sorted.

In the second test case, there is no way to sort the array by splitting it into only $2$ subarrays.
As an example, if we split it into $\{ [1, -4], [0, -2] \}$, we can reorder them into $\{ [1, -4], [0, -2] \}$ or $\{ [0, -2], [1, -4] \}$. However, after merging the subarrays, it is impossible to get a sorted array.


---

## 1566D1 (rating 1100)
**Title:** Seating Arrangements (easy version) 
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

It is the easy version of the problem. The only difference is that in this version $n = 1$.
In the cinema seats can be represented as the table with $n$ rows and $m$ columns. The rows are numbered with integers from $1$ to $n$. The seats in each row are numbered with consecutive integers from left to right: in the $k$-th row from $m (k - 1) + 1$ to $m k$ for all rows $1 \le k \le n$.
$1$$2$$\cdots$$m - 1$$m$$m + 1$$m + 2$$\cdots$$2 m - 1$$2 m$$2m + 1$$2m + 2$$\cdots$$3 m - 1$$3 m$$\vdots$$\vdots$$\ddots$$\vdots$$\vdots$$m (n - 1) + 1$$m (n - 1) + 2$$\cdots$$n m - 1$$n m$ The table with seats indices There are $nm$ people who want to go to the cinema to watch a new film. They are numbered with integers from $1$ to $nm$. You should give exactly one seat to each person.
It is known, that in this cinema as lower seat index you have as better you can see everything happening on the screen. $i$-th person has the level of sight $a_i$. Let's define $s_i$ as the seat index, that will be given to $i$-th person. You want to give better places for people with lower sight levels, so for any two people $i$, $j$ such that $a_i \lt a_j$ it should be satisfied that $s_i \lt s_j$.
After you will give seats to all people they will start coming to their seats. In the order from $1$ to $nm$, each person will enter the hall and sit in their seat. To get to their place, the person will go to their seat's row and start moving from the first seat in this row to theirs from left to right. While moving some places will be free, some will be occupied with people already seated. The inconvenience of the person is equal to the number of occupied seats he or she will go through.
Let's consider an example: $m = 5$, the person has the seat $4$ in the first row, the seats $1$, $3$, $5$ in the first row are already occupied, the seats $2$ and $4$ are free. The inconvenience of this person will be $2$, because he will go through occupied seats $1$ and $3$.
Find the minimal total inconvenience (the sum of inconveniences of all people), that is possible to have by giving places for all people (all conditions should be satisfied).

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($n = 1$, $1 \le m \le 300$) — the number of rows and places in each row respectively.
The second line of each test case contains $n \cdot m$ integers $a_1, a_2, \ldots, a_{n \cdot m}$ ($1 \le a_i \le 10^9$), where $a_i$ is the sight level of $i$-th person.
It's guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $10^5$.

Output
For each test case print a single integer — the minimal total inconvenience that can be achieved.

Note
In the first test case, there is a single way to arrange people, because all sight levels are distinct. The first person will sit on the first seat, the second person will sit on the second place, the third person will sit on the third place. So inconvenience of the first person will be $0$, inconvenience of the second person will be $1$ and inconvenience of the third person will be $2$. The total inconvenience is $0 + 1 + 2 = 3$.
In the second test case, people should sit as follows: $s_1 = 2$, $s_2 = 1$, $s_3 = 5$, $s_4 = 4$, $s_5 = 3$. The total inconvenience will be $6$.


---

## 1574B (rating 1100)
**Title:** Combinatorics Homework
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given four integer values $a$, $b$, $c$ and $m$.
Check if there exists a string that contains:
$a$ letters 'A';
$b$ letters 'B';
$c$ letters 'C';
no other letters;
exactly $m$ pairs of adjacent equal letters (exactly $m$ such positions $i$ that the $i$-th letter is equal to the $(i+1)$-th one).

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
Each of the next $t$ lines contains the description of the testcase — four integers $a$, $b$, $c$ and $m$ ($1 \le a, b, c \le 10^8$; $0 \le m \le 10^8$).

Output
For each testcase print "YES" if there exists a string that satisfies all the requirements. Print "NO" if there are no such strings.
You may print every letter in any case you want (so, for example, the strings yEs, yes, Yes and YES will all be recognized as positive answer).

Note
In the first testcase strings "ABCAB" or "BCABA" satisfy the requirements. There exist other possible strings.
In the second testcase there's no way to put adjacent equal letters if there's no letter that appears at least twice.
In the third testcase string "CABBCC" satisfies the requirements. There exist other possible strings.


---

## 1575A (rating 1100)
**Title:** Another Sorting Problem
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Andi and Budi were given an assignment to tidy up their bookshelf of $n$ books. Each book is represented by the book title — a string $s_i$ numbered from $1$ to $n$, each with length $m$. Andi really wants to sort the book lexicographically ascending, while Budi wants to sort it lexicographically descending.
Settling their fight, they decided to combine their idea and sort it asc-desc-endingly, where the odd-indexed characters will be compared ascendingly, and the even-indexed characters will be compared descendingly.
A string $a$ occurs before a string $b$ in asc-desc-ending order if and only if in the first position where $a$ and $b$ differ, the following holds:
if it is an odd position, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$;
if it is an even position, the string $a$ has a letter that appears later in the alphabet than the corresponding letter in $b$.

Input
The first line contains two integers $n$ and $m$ ($1 \leq n \cdot m \leq 10^6$).
The $i$-th of the next $n$ lines contains a string $s_i$ consisting of $m$ uppercase Latin letters — the book title. The strings are pairwise distinct.

Output
Output $n$ integers — the indices of the strings after they are sorted asc-desc-endingly.

Note
The following illustrates the first example.
[img]


---

## 1579B (rating 1100)
**Title:** Shifting Sort
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The new generation external memory contains an array of integers $a[1 \ldots n] = [a_1, a_2, \ldots, a_n]$.
This type of memory does not support changing the value of an arbitrary element. Instead, it allows you to cut out any segment of the given array, cyclically shift (rotate) it by any offset and insert it back into the same place.
Technically, each cyclic shift consists of two consecutive actions:
You may select arbitrary indices $l$ and $r$ ($1 \le l \lt r \le n$) as the boundaries of the segment.
Then you replace the segment $a[l \ldots r]$ with it's cyclic shift to the left by an arbitrary offset $d$. The concept of a cyclic shift can be also explained by following relations: the sequence $[1, 4, 1, 3]$ is a cyclic shift of the sequence $[3, 1, 4, 1]$ to the left by the offset $1$ and the sequence $[4, 1, 3, 1]$ is a cyclic shift of the sequence $[3, 1, 4, 1]$ to the left by the offset $2$.

For example, if $a = [1, \color{blue}{3, 2, 8}, 5]$, then choosing $l = 2$, $r = 4$ and $d = 2$ yields a segment $a[2 \ldots 4] = [3, 2, 8]$. This segment is then shifted by the offset $d = 2$ to the left, and you get a segment $[8, 3, 2]$ which then takes the place of of the original elements of the segment. In the end you get $a = [1, \color{blue}{8, 3, 2}, 5]$.
Sort the given array $a$ using no more than $n$ cyclic shifts of any of its segments. Note that you don't need to minimize the number of cyclic shifts. Any method that requires $n$ or less cyclic shifts will be accepted.

Input
The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The next $2t$ lines contain the descriptions of the test cases.
The first line of each test case description contains an integer $n$ ($2 \leq n \leq 50$) — the length of the array. The second line consists of space-separated elements of the array $a_i$ ($-10^9 \leq a_i \leq 10^9$). Elements of array $a$ may repeat and don't have to be unique.

Output
Print $t$ answers to all input test cases.
The first line of the answer of each test case should contain an integer $k$ ($0 \le k \le n$) — the number of actions to sort the array. The next $k$ lines should contain descriptions of the actions formatted as "$l$ $r$ $d$" (without quotes) where $l$ and $r$ ($1 \le l \lt r \le n$) are the boundaries of the segment being shifted, while $d$ ($1 \le d \le r - l$) is the offset value. Please remember that only the cyclic shifts to the left are considered so the chosen segment will be shifted by the offset $d$ to the to the left.
Note that you are not required to find the minimum number of cyclic shifts needed for sorting. Any sorting method where the number of shifts does not exceed $n$ will be accepted.
If the given array $a$ is already sorted, one of the possible answers is $k = 0$ and an empty sequence of cyclic shifts.
If there are several possible answers, you may print any of them.

Note
Explanation of the fourth data set in the example:
The segment $a[2 \ldots 4]$ is selected and is shifted to the left by $2$: $[2, \color{blue}{5, 1, 4}, 3] \longrightarrow [2, \color{blue}{4, 5, 1}, 3]$
The segment $a[1 \ldots 5]$ is then selected and is shifted to the left by $3$: $[\color{blue}{2, 4, 5, 1, 3}] \longrightarrow [\color{blue}{1, 3, 2, 4, 5}]$
After that the segment $a[1 \ldots 2]$ is selected and is shifted to the left by $1$: $[\color{blue}{1, 3}, 2, 4, 5] \longrightarrow [\color{blue}{3, 1}, 2, 4, 5]$
And in the end the segment $a[1 \ldots 3]$ is selected and is shifted to the left by $1$: $[\color{blue}{3, 1, 2}, 4, 5] \longrightarrow [\color{blue}{1, 2, 3}, 4, 5]$


---

## 1593D1 (rating 1100)
**Title:** All are Same
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This problem is a simplified version of D2, but it has significant differences, so read the whole statement.
Polycarp has an array of $n$ ($n$ is even) integers $a_1, a_2, \dots, a_n$. Polycarp conceived of a positive integer $k$. After that, Polycarp began performing the following operations on the array: take an index $i$ ($1 \le i \le n$) and reduce the number $a_i$ by $k$.
After Polycarp performed some (possibly zero) number of such operations, it turned out that all numbers in the array became the same. Find the maximum $k$ at which such a situation is possible, or print $-1$ if such a number can be arbitrarily large.

Input
The first line contains one integer $t$ ($1 \le t \le 10$) — the number of test cases. Then $t$ test cases follow.
Each test case consists of two lines. The first line contains an even integer $n$ ($4 \le n \le 40$) ($n$ is even). The second line contains $n$ integers $a_1, a_2, \dots a_n$ ($-10^6 \le a_i \le 10^6$).
It is guaranteed that the sum of all $n$ specified in the given test cases does not exceed $100$.

Output
For each test case output on a separate line an integer $k$ ($k \ge 1$) — the maximum possible number that Polycarp used in operations on the array, or $-1$, if such a number can be arbitrarily large.


---

## 1594B (rating 1100)
**Title:** Special Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Theofanis really likes sequences of positive integers, thus his teacher (Yeltsa Kcir) gave him a problem about a sequence that consists of only special numbers.
Let's call a positive number special if it can be written as a sum of different non-negative powers of $n$. For example, for $n = 4$ number $17$ is special, because it can be written as $4^0 + 4^2 = 1 + 16 = 17$, but $9$ is not.
Theofanis asks you to help him find the $k$-th special number if they are sorted in increasing order. Since this number may be too large, output it modulo $10^9+7$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first and only line of each test case contains two integers $n$ and $k$ ($2 \le n \le 10^9$; $1 \le k \le 10^9$).

Output
For each test case, print one integer — the $k$-th special number in increasing order modulo $10^9+7$.

Note
For $n = 3$ the sequence is $[1,3,4,9...]$


---

## 1602B (rating 1100)
**Title:** Divine Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Black is gifted with a Divine array $a$ consisting of $n$ ($1 \le n \le 2000$) integers. Each position in $a$ has an initial value. After shouting a curse over the array, it becomes angry and starts an unstoppable transformation.
The transformation consists of infinite steps. Array $a$ changes at the $i$-th step in the following way: for every position $j$, $a_j$ becomes equal to the number of occurrences of $a_j$ in $a$ before starting this step.
Here is an example to help you understand the process better:
Initial array:$2$ $1$ $1$ $4$ $3$ $1$ $2$After the $1$-st step:$2$ $3$ $3$ $1$ $1$ $3$ $2$After the $2$-nd step:$2$ $3$ $3$ $2$ $2$ $3$ $2$After the $3$-rd step:$4$ $3$ $3$ $4$ $4$ $3$ $4$...... In the initial array, we had two $2$-s, three $1$-s, only one $4$ and only one $3$, so after the first step, each element became equal to the number of its occurrences in the initial array: all twos changed to $2$, all ones changed to $3$, four changed to $1$ and three changed to $1$.
The transformation steps continue forever.
You have to process $q$ queries: in each query, Black is curious to know the value of $a_x$ after the $k$-th step of transformation.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \le n \le 2000$) — the size of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$) — the initial values of array $a$.
The third line of each test case contains a single integer $q$ ($1 \le q \le 100\,000$) — the number of queries.
Next $q$ lines contain the information about queries — one query per line. The $i$-th line contains two integers $x_i$ and $k_i$ ($1 \le x_i \le n$; $0 \le k_i \le 10^9$), meaning that Black is asking for the value of $a_{x_i}$ after the $k_i$-th step of transformation. $k_i = 0$ means that Black is interested in values of the initial array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2000$ and the sum of $q$ over all test cases doesn't exceed $100\,000$.

Output
For each test case, print $q$ answers. The $i$-th of them should be the value of $a_{x_i}$ after the $k_i$-th step of transformation. It can be shown that the answer to each query is unique.

Note
The first test case was described ih the statement. It can be seen that:
$k_1 = 0$ (initial array): $a_3 = 1$;
$k_2 = 1$ (after the $1$-st step): $a_1 = 2$;
$k_3 = 2$ (after the $2$-nd step): $a_2 = 3$;
$k_4 = 1$ (after the $1$-st step): $a_6 = 3$.

For the second test case,
Initial array:$1$ $1$After the $1$-st step:$2$ $2$After the $2$-nd step:$2$ $2$......It can be seen that:
$k_1 = 0$ (initial array): $a_1 = 1$;
$k_2 = 1000000000$: $a_2 = 2$;


---

## 1604B (rating 1100)
**Title:** XOR Specia-LIS-t
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

YouKn0wWho has an integer sequence $a_1, a_2, \ldots a_n$. Now he will split the sequence $a$ into one or more consecutive subarrays so that each element of $a$ belongs to exactly one subarray. Let $k$ be the number of resulting subarrays, and $h_1, h_2, \ldots, h_k$ be the lengths of the longest increasing subsequences of corresponding subarrays.
For example, if we split $[2, 5, 3, 1, 4, 3, 2, 2, 5, 1]$ into $[2, 5, 3, 1, 4]$, $[3, 2, 2, 5]$, $[1]$, then $h = [3, 2, 1]$.
YouKn0wWho wonders if it is possible to split the sequence $a$ in such a way that the bitwise XOR of $h_1, h_2, \ldots, h_k$ is equal to $0$. You have to tell whether it is possible.
The longest increasing subsequence (LIS) of a sequence $b_1, b_2, \ldots, b_m$ is the longest sequence of valid indices $i_1, i_2, \ldots, i_k$ such that $i_1 \lt i_2 \lt \ldots \lt i_k$ and $b_{i_1} \lt b_{i_2} \lt \ldots \lt b_{i_k}$. For example, the LIS of $[2, 5, 3, 3, 5]$ is $[2, 3, 5]$, which has length $3$.
An array $c$ is a subarray of an array $b$ if $c$ can be obtained from $b$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
The first line contains a single integer $t$ ($1 \le t \le 10\,000$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $3 \cdot 10^5$.

Output
For each test case, print "YES" (without quotes) if it is possible to split into subarrays in the desired way, print "NO" (without quotes) otherwise. You can print each letter in any register (upper or lower).

Note
In the first test case, YouKn0wWho can split the sequence in the following way: $[1, 3, 4]$, $[2, 2]$, $[1, 5]$. This way, the LIS lengths are $h = [3, 1, 2]$, and the bitwise XOR of the LIS lengths is $3 \oplus 1 \oplus 2 = 0$.
In the second test case, it can be shown that it is impossible to split the sequence into subarrays that will satisfy the condition.


---

## 1606B (rating 1100)
**Title:** Update Files
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Berland State University has received a new update for the operating system. Initially it is installed only on the $1$-st computer.
Update files should be copied to all $n$ computers. The computers are not connected to the internet, so the only way to transfer update files from one computer to another is to copy them using a patch cable (a cable connecting two computers directly). Only one patch cable can be connected to a computer at a time. Thus, from any computer where the update files are installed, they can be copied to some other computer in exactly one hour.
Your task is to find the minimum number of hours required to copy the update files to all $n$ computers if there are only $k$ patch cables in Berland State University.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases.
Each test case consists of a single line that contains two integers $n$ and $k$ ($1 \le k \le n \le 10^{18}$) — the number of computers and the number of patch cables.

Output
For each test case print one integer — the minimum number of hours required to copy the update files to all $n$ computers.

Note
Let's consider the test cases of the example:
$n=8$, $k=3$: during the first hour, we copy the update files from the computer $1$ to the computer $2$;
during the second hour, we copy the update files from the computer $1$ to the computer $3$, and from the computer $2$ to the computer $4$;
during the third hour, we copy the update files from the computer $1$ to the computer $5$, from the computer $2$ to the computer $6$, and from the computer $3$ to the computer $7$;
during the fourth hour, we copy the update files from the computer $2$ to the computer $8$.

$n=6$, $k=6$: during the first hour, we copy the update files from the computer $1$ to the computer $2$;
during the second hour, we copy the update files from the computer $1$ to the computer $3$, and from the computer $2$ to the computer $4$;
during the third hour, we copy the update files from the computer $1$ to the computer $5$, and from the computer $2$ to the computer $6$.

$n=7$, $k=1$: during the first hour, we copy the update files from the computer $1$ to the computer $2$;
during the second hour, we copy the update files from the computer $1$ to the computer $3$;
during the third hour, we copy the update files from the computer $1$ to the computer $4$;
during the fourth hour, we copy the update files from the computer $4$ to the computer $5$;
during the fifth hour, we copy the update files from the computer $4$ to the computer $6$;
during the sixth hour, we copy the update files from the computer $3$ to the computer $7$.


---

## 1609B (rating 1100)
**Title:** William the Vigilant
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] Before becoming a successful trader William got a university degree. During his education an interesting situation happened, after which William started to listen to homework assignments much more attentively. What follows is the correct formal description of the homework assignment:
You are given a string $s$ of length $n$ only consisting of characters "a", "b" and "c". There are $q$ queries of format ($pos, c$), meaning replacing the element of string $s$ at position $pos$ with character $c$. After each query you must output the minimal number of characters in the string, which have to be replaced, so that the string doesn't contain string "abc" as a substring. A valid replacement of a character is replacing it with "a", "b" or "c".
A string $x$ is a substring of a string $y$ if $x$ can be obtained from $y$ by deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.

Input
The first line contains two integers $n$ and $q$ $(1 \le n, q \le 10^5)$, the length of the string and the number of queries, respectively.
The second line contains the string $s$, consisting of characters "a", "b" and "c".
Each of the next $q$ lines contains an integer $i$ and character $c$ $(1 \le i \le n)$, index and the value of the new item in the string, respectively. It is guaranteed that character's $c$ value is "a", "b" or "c".

Output
For each query output the minimal number of characters that would have to be replaced so that the string doesn't contain "abc" as a substring.

Note
Let's consider the state of the string after each query:
$s =$ "abcabcabc". In this case $3$ replacements can be performed to get, for instance, string $s =$ "bbcaccabb". This string does not contain "abc" as a substring.
$s =$ "bbcabcabc". In this case $2$ replacements can be performed to get, for instance, string $s =$ "bbcbbcbbc". This string does not contain "abc" as a substring.
$s =$ "bccabcabc". In this case $2$ replacements can be performed to get, for instance, string $s =$ "bccbbcbbc". This string does not contain "abc" as a substring.
$s =$ "bcaabcabc". In this case $2$ replacements can be performed to get, for instance, string $s =$ "bcabbcbbc". This string does not contain "abc" as a substring.
$s =$ "bcabbcabc". In this case $1$ replacements can be performed to get, for instance, string $s =$ "bcabbcabb". This string does not contain "abc" as a substring.
$s =$ "bcabccabc". In this case $2$ replacements can be performed to get, for instance, string $s =$ "bcabbcabb". This string does not contain "abc" as a substring.
$s =$ "bcabccaac". In this case $1$ replacements can be performed to get, for instance, string $s =$ "bcabbcaac". This string does not contain "abc" as a substring.
$s =$ "bcabccaab". In this case $1$ replacements can be performed to get, for instance, string $s =$ "bcabbcaab". This string does not contain "abc" as a substring.
$s =$ "ccabccaab". In this case $1$ replacements can be performed to get, for instance, string $s =$ "ccabbcaab". This string does not contain "abc" as a substring.
$s =$ "ccaaccaab". In this case the string does not contain "abc" as a substring and no replacements are needed.


---

## 1610B (rating 1100)
**Title:** Kalindrome Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

An array $[b_1, b_2, \ldots, b_m]$ is a palindrome, if $b_i = b_{m+1-i}$ for each $i$ from $1$ to $m$. Empty array is also a palindrome.
An array is called kalindrome, if the following condition holds:
It's possible to select some integer $x$ and delete some of the elements of the array equal to $x$, so that the remaining array (after gluing together the remaining parts) is a palindrome.

Note that you don't have to delete all elements equal to $x$, and you don't have to delete at least one element equal to $x$.
For example :
$[1, 2, 1]$ is kalindrome because you can simply not delete a single element.
$[3, 1, 2, 3, 1]$ is kalindrome because you can choose $x = 3$ and delete both elements equal to $3$, obtaining array $[1, 2, 1]$, which is a palindrome.
$[1, 2, 3]$ is not kalindrome.

You are given an array $[a_1, a_2, \ldots, a_n]$. Determine if $a$ is kalindrome or not.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$) — elements of the array.
It's guaranteed that the sum of $n$ over all test cases won't exceed $2 \cdot 10^5$.

Output
For each test case, print YES if $a$ is kalindrome and NO otherwise. You can print each letter in any case.

Note
In the first test case, array $[1]$ is already a palindrome, so it's a kalindrome as well.
In the second test case, we can choose $x = 2$, delete the second element, and obtain array $[1]$, which is a palindrome.
In the third test case, it's impossible to obtain a palindrome.
In the fourth test case, you can choose $x = 4$ and delete the fifth element, obtaining $[1, 4, 4, 1]$. You also can choose $x = 1$, delete the first and the fourth elements, and obtain $[4, 4, 4]$.


---

## 1616B (rating 1100)
**Title:** Mirror in the String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a string $s_1 s_2 \ldots s_n$ and you stand on the left of the string looking right. You want to choose an index $k$ ($1 \le k \le n$) and place a mirror after the $k$-th letter, so that what you see is $s_1 s_2 \ldots s_k s_k s_{k - 1} \ldots s_1$. What is the lexicographically smallest string you can see?
A string $a$ is lexicographically smaller than a string $b$ if and only if one of the following holds:
$a$ is a prefix of $b$, but $a \ne b$;
in the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

Input
The first line of input contains one integer $t$ ($1 \leq t \leq 10\,000$): the number of test cases.
The next $t$ lines contain the description of the test cases, two lines per a test case.
In the first line you are given one integer $n$ ($1 \leq n \leq 10^5$): the length of the string.
The second line contains the string $s$ consisting of $n$ lowercase English characters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print the lexicographically smallest string you can see.

Note
In the first test case choose $k = 1$ to obtain "cc".
In the second test case choose $k = 3$ to obtain "cbaabc".
In the third test case choose $k = 1$ to obtain "aa".
In the fourth test case choose $k = 1$ to obtain "bb".


---

## 1618C (rating 1100)
**Title:** Paint the Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ positive integers. You have to choose a positive integer $d$ and paint all elements into two colors. All elements which are divisible by $d$ will be painted red, and all other elements will be painted blue.
The coloring is called beautiful if there are no pairs of adjacent elements with the same color in the array. Your task is to find any value of $d$ which yields a beautiful coloring, or report that it is impossible.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of testcases.
The first line of each testcase contains one integer $n$ ($2 \le n \le 100$) — the number of elements of the array.
The second line of each testcase contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^{18}$).

Output
For each testcase print a single integer. If there is no such value of $d$ that yields a beautiful coloring, print $0$. Otherwise, print any suitable value of $d$ ($1 \le d \le 10^{18}$).


---

## 1623B (rating 1100)
**Title:** Game on Ranges
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob play the following game. Alice has a set $S$ of disjoint ranges of integers, initially containing only one range $[1, n]$. In one turn, Alice picks a range $[l, r]$ from the set $S$ and asks Bob to pick a number in the range. Bob chooses a number $d$ ($l \le d \le r$). Then Alice removes $[l, r]$ from $S$ and puts into the set $S$ the range $[l, d - 1]$ (if $l \le d - 1$) and the range $[d + 1, r]$ (if $d + 1 \le r$). The game ends when the set $S$ is empty. We can show that the number of turns in each game is exactly $n$.
After playing the game, Alice remembers all the ranges $[l, r]$ she picked from the set $S$, but Bob does not remember any of the numbers that he picked. But Bob is smart, and he knows he can find out his numbers $d$ from Alice's ranges, and so he asks you for help with your programming skill.
Given the list of ranges that Alice has picked ($[l, r]$), for each range, help Bob find the number $d$ that Bob has picked.
We can show that there is always a unique way for Bob to choose his number for a list of valid ranges picked by Alice.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 1000$).
Each of the next $n$ lines contains two integers $l$ and $r$ ($1 \le l \le r \le n$), denoting the range $[l, r]$ that Alice picked at some point.
Note that the ranges are given in no particular order.
It is guaranteed that the sum of $n$ over all test cases does not exceed $1000$, and the ranges for each test case are from a valid game.

Output
For each test case print $n$ lines. Each line should contain three integers $l$, $r$, and $d$, denoting that for Alice's range $[l, r]$ Bob picked the number $d$.
You can print the lines in any order. We can show that the answer is unique.
It is not required to print a new line after each test case. The new lines in the output of the example are for readability only.

Note
In the first test case, there is only 1 range $[1, 1]$. There was only one range $[1, 1]$ for Alice to pick, and there was only one number $1$ for Bob to pick.
In the second test case, $n = 3$. Initially, the set contains only one range $[1, 3]$.
Alice picked the range $[1, 3]$. Bob picked the number $1$. Then Alice put the range $[2, 3]$ back to the set, which after this turn is the only range in the set.
Alice picked the range $[2, 3]$. Bob picked the number $3$. Then Alice put the range $[2, 2]$ back to the set.
Alice picked the range $[2, 2]$. Bob picked the number $2$. The game ended.

In the fourth test case, the game was played with $n = 5$. Initially, the set contains only one range $[1, 5]$. The game's turn is described in the following table.
Game turnAlice's picked rangeBob's picked numberThe range set afterBefore the game start$ \{ [1, 5] \} $1$[1, 5]$$3$$ \{ [1, 2], [4, 5] \}$2$[1, 2]$$1$$ \{ [2, 2], [4, 5] \} $3$[4, 5]$$5$$ \{ [2, 2], [4, 4] \} $4$[2, 2]$$2$$ \{ [4, 4] \} $5$[4, 4]$$4$$ \{ \} $ (empty set)


---

## 1624C (rating 1100)
**Title:** Division by Two and Permutation
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ positive integers. You can perform operations on it.
In one operation you can replace any element of the array $a_i$ with $\lfloor \frac{a_i}{2} \rfloor$, that is, by an integer part of dividing $a_i$ by $2$ (rounding down).
See if you can apply the operation some number of times (possible $0$) to make the array $a$ become a permutation of numbers from $1$ to $n$ —that is, so that it contains all numbers from $1$ to $n$, each exactly once.
For example, if $a = [1, 8, 25, 2]$, $n = 4$, then the answer is yes. You could do the following:
Replace $8$ with $\lfloor \frac{8}{2} \rfloor = 4$, then $a = [1, 4, 25, 2]$.
Replace $25$ with $\lfloor \frac{25}{2} \rfloor = 12$, then $a = [1, 4, 12, 2]$.
Replace $12$ with $\lfloor \frac{12}{2} \rfloor = 6$, then $a = [1, 4, 6, 2]$.
Replace $6$ with $\lfloor \frac{6}{2} \rfloor = 3$, then $a = [1, 4, 3, 2]$.

Input
The first line of input data contains an integer $t$ ($1 \le t \le 10^4$) —the number of test cases.
Each test case contains exactly two lines. The first one contains an integer $n$ ($1 \le n \le 50$), the second one contains integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$).

Output
For each test case, output on a separate line:
YES if you can make the array $a$ become a permutation of numbers from $1$ to $n$,
NO otherwise.

You can output YES and NO in any case (for example, strings yEs, yes, Yes and YES will be recognized as a positive response).

Note
The first test case is explained in the text of the problem statement.
In the second test case, it is not possible to get a permutation.


---

## 1625B (rating 1100)
**Title:** Elementary Particles
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Martians are actively engaged in interplanetary trade. Olymp City, the Martian city known for its spaceport, has become a place where goods from all the corners of our Galaxy come. To deliver even more freight from faraway planets, Martians need fast spaceships.
A group of scientists conducts experiments to build a fast engine for the new spaceship. In the current experiment, there are $n$ elementary particles, the $i$-th of them has type $a_i$.
Denote a subsegment of the particle sequence ($a_1, a_2, \dots, a_n$) as a sequence ($a_l, a_{l+1}, \dots, a_r$) for some left bound $l$ and right bound $r$ ($1 \le l \le r \le n$). For instance, the sequence $(1\ 4\ 2\ 8\ 5\ 7)$ for $l=2$ and $r=4$ has the sequence $(4\ 2\ 8)$ as a subsegment. Two subsegments are considered different if at least one bound of those subsegments differs.
Note that the subsegments can be equal as sequences but still considered different. For example, consider the sequence $(1\ 1\ 1\ 1\ 1)$ and two of its subsegments: one with $l=1$ and $r=3$ and another with $l=2$ and $r=4$. Both subsegments are equal to $(1\ 1\ 1)$, but still considered different, as their left and right bounds differ.
The scientists want to conduct a reaction to get two different subsegments of the same length. Denote this length $k$. The resulting pair of subsegments must be harmonious, i. e. for some $i$ ($1 \le i \le k$) it must be true that the types of particles on the $i$-th position are the same for these two subsegments. For example, the pair $(1\ 7\ 3)$ and $(4\ 7\ 8)$ is harmonious, as both subsegments have $7$ on the second position. The pair $(1\ 2\ 3)$ and $(3\ 1\ 2)$ is not harmonious.
The longer are harmonious subsegments, the more chances for the scientists to design a fast engine. So, they asked you to calculate the maximal possible length of harmonious pair made of different subsegments.

Input
The first line contains an integer $t$ ($1 \le t \le 100$) — the number of test cases. The following are descriptions of the test cases.
The first line contains an integer $n$ ($2 \le n \le 150\,000$) — the amount of elementary particles in the sequence.
The second line contains $n$ integers $a_i$ ($1 \le a_i \le 150\,000$) — types of elementary particles.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3\cdot10^5$.

Output
For each test, print a single integer, maximal possible length of harmonious pair made of different subsegments. If such pair does not exist, print $-1$ instead.

Note
The first test case is shown on the picture below:
[img] As you can see from it, you may choose the subsegments $(2\ 1\ 3\ 4)$ and $(3\ 1\ 5\ 2)$, which are a harmonious pair. Their length is equal to $4$, so the answer is $4$.
In the second test case, you need to take two subsegments: one with $l=1$ and $r=5$, and one with $l=2$ and $r=6$. It's not hard to observe that these segments are a harmonious pair and considered different even though they are both equal to $(1\ 1\ 1\ 1\ 1)$.
In the third test case, you cannot make a harmonious pair, so the answer is $-1$.


---

## 1626B (rating 1100)
**Title:** Minor Reduction
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a decimal representation of an integer $x$ without leading zeros.
You have to perform the following reduction on it exactly once: take two neighboring digits in $x$ and replace them with their sum without leading zeros (if the sum is $0$, it's represented as a single $0$).
For example, if $x = 10057$, the possible reductions are:
choose the first and the second digits $1$ and $0$, replace them with $1+0=1$; the result is $1057$;
choose the second and the third digits $0$ and $0$, replace them with $0+0=0$; the result is also $1057$;
choose the third and the fourth digits $0$ and $5$, replace them with $0+5=5$; the result is still $1057$;
choose the fourth and the fifth digits $5$ and $7$, replace them with $5+7=12$; the result is $10012$.

What's the largest number that can be obtained?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
Each testcase consists of a single integer $x$ ($10 \le x \lt 10^{200000}$). $x$ doesn't contain leading zeros.
The total length of the decimal representations of $x$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print a single integer — the largest number that can be obtained after the reduction is applied exactly once. The number should not contain leading zeros.

Note
The first testcase of the example is already explained in the statement.
In the second testcase, there is only one possible reduction: the first and the second digits.


---

## 1631B (rating 1100)
**Title:** Fun with Even Subarrays
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ elements. You can apply the following operation to it any number of times:
Select some subarray from $a$ of even size $2k$ that begins at position $l$ ($1\le l \le l+2\cdot{k}-1\le n$, $k \ge 1$) and for each $i$ between $0$ and $k-1$ (inclusive), assign the value $a_{l+k+i}$ to $a_{l+i}$.

For example, if $a = [2, 1, 3, 4, 5, 3]$, then choose $l = 1$ and $k = 2$, applying this operation the array will become $a = [3, 4, 3, 4, 5, 3]$.
Find the minimum number of operations (possibly zero) needed to make all the elements of the array equal.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 2 \cdot 10^4$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of the array.
The second line of each test case consists of $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq n$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
Print $t$ lines, each line containing the answer to the corresponding test case — the minimum number of operations needed to make equal all the elements of the array with the given operation.

Note
In the first test, all elements are equal, therefore no operations are needed.
In the second test, you can apply one operation with $k=1$ and $l=1$, set $a_1 := a_2$, and the array becomes $[1, 1]$ with $1$ operation.
In the third test, you can apply one operation with $k=1$ and $l=4$, set $a_4 := a_5$, and the array becomes $[4, 4, 4, 4, 4]$.
In the fourth test, you can apply one operation with $k=1$ and $l=3$, set $a_3 := a_4$, and the array becomes $[4, 2, 3, 3]$, then you can apply another operation with $k=2$ and $l=1$, set $a_1 := a_3$, $a_2 := a_4$, and the array becomes $[3, 3, 3, 3]$.
In the fifth test, there is only one element, therefore no operations are needed.


---

## 1633C (rating 1100)
**Title:** Kill the Monster
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp is playing a computer game. In this game, his character fights different monsters.
A fight between a character and a monster goes as follows. Suppose the character initially has health $h_C$ and attack $d_C$; the monster initially has health $h_M$ and attack $d_M$. The fight consists of several steps:
the character attacks the monster, decreasing the monster's health by $d_C$;
the monster attacks the character, decreasing the character's health by $d_M$;
the character attacks the monster, decreasing the monster's health by $d_C$;
the monster attacks the character, decreasing the character's health by $d_M$;
and so on, until the end of the fight.

The fight ends when someone's health becomes non-positive (i. e. $0$ or less). If the monster's health becomes non-positive, the character wins, otherwise the monster wins.
Monocarp's character currently has health equal to $h_C$ and attack equal to $d_C$. He wants to slay a monster with health equal to $h_M$ and attack equal to $d_M$. Before the fight, Monocarp can spend up to $k$ coins to upgrade his character's weapon and/or armor; each upgrade costs exactly one coin, each weapon upgrade increases the character's attack by $w$, and each armor upgrade increases the character's health by $a$.
Can Monocarp's character slay the monster if Monocarp spends coins on upgrades optimally?

Input
The first line contains one integer $t$ ($1 \le t \le 5 \cdot 10^4$) — the number of test cases. Each test case consists of three lines:
The first line contains two integers $h_C$ and $d_C$ ($1 \le h_C \le 10^{15}$; $1 \le d_C \le 10^9$) — the character's health and attack;
The second line contains two integers $h_M$ and $d_M$ ($1 \le h_M \le 10^{15}$; $1 \le d_M \le 10^9$) — the monster's health and attack;
The third line contains three integers $k$, $w$ and $a$ ($0 \le k \le 2 \cdot 10^5$; $0 \le w \le 10^4$; $0 \le a \le 10^{10}$) — the maximum number of coins that Monocarp can spend, the amount added to the character's attack with each weapon upgrade, and the amount added to the character's health with each armor upgrade, respectively.
The sum of $k$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print YES if it is possible to slay the monster by optimally choosing the upgrades. Otherwise, print NO.

Note
In the first example, Monocarp can spend one coin to upgrade weapon (damage will be equal to $5$), then health during battle will change as follows: $(h_C, h_M) = (25, 9) \rightarrow (25, 4) \rightarrow (5, 4) \rightarrow (5, -1)$. The battle ended with Monocarp's victory.
In the second example, Monocarp has no way to defeat the monster.
In the third example, Monocarp has no coins, so he can't buy upgrades. However, the initial characteristics are enough for Monocarp to win.
In the fourth example, Monocarp has $4$ coins. To defeat the monster, he has to spend $2$ coins to upgrade weapon and $2$ coins to upgrade armor.


---

## 1637B (rating 1100)
**Title:** MEX and Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let there be an array $b_1, b_2, \ldots, b_k$. Let there be a partition of this array into segments $[l_1; r_1], [l_2; r_2], \ldots, [l_c; r_c]$, where $l_1 = 1$, $r_c = k$, and for any $2 \leq i \leq c$ holds that $r_{i-1} + 1 = l_i$. In other words, each element of the array belongs to exactly one segment.
Let's define the cost of a partition as $$c + \sum_{i = 1}^{c} \operatorname{mex}(\{b_{l_i}, b_{l_i + 1}, \ldots, b_{r_i}\}),$$ where $\operatorname{mex}$ of a set of numbers $S$ is the smallest non-negative integer that does not occur in the set $S$. In other words, the cost of a partition is the number of segments plus the sum of MEX over all segments. Let's define the value of an array $b_1, b_2, \ldots, b_k$ as the maximum possible cost over all partitions of this array.
You are given an array $a$ of size $n$. Find the sum of values of all its subsegments.
An array $x$ is a subsegment of an array $y$ if $x$ can be obtained from $y$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
The input contains several test cases. The first line contains one integer $t$ ($1 \leq t \leq 30$) — the number of test cases.
The first line for each test case contains one integer $n$ ($1 \leq n \leq 100$) — the length of the array.
The second line contains a sequence of integers $a_1, a_2, \ldots, a_n$ ($0 \leq a_i \leq 10^9$) — the array elements.
It is guaranteed that the sum of the values $n$ over all test cases does not exceed $100$.

Output
For each test case print a single integer — the answer to the problem.

Note
In the second test case:
The best partition for the subsegment $[2, 0, 1]$: $[2], [0, 1]$. The cost of this partition equals to $2 + \operatorname{mex}(\{2\}) + \operatorname{mex}(\{0, 1\}) = 2 + 0 + 2 = 4$.
The best partition for the subsegment $[2, 0]$: $[2], [0]$. The cost of this partition equals to $2 + \operatorname{mex}(\{2\}) + \operatorname{mex}(\{0\}) = 2 + 0 + 1 = 3$
The best partition for the subsegment $[2]$: $[2]$. The cost of this partition equals to $1 + \operatorname{mex}(\{2\}) = 1 + 0 = 1$.
The best partition for the subsegment $[0, 1]$: $[0, 1]$. The cost of this partition equals to $1 + \operatorname{mex}(\{0, 1\}) = 1 + 2 = 3$.
The best partition for the subsegment $[0]$: $[0]$. The cost of this partition equals to $1 + \operatorname{mex}(\{0\}) = 1 + 1 = 2$.
The best partition for the subsegment $[1]$: $[1]$. The cost of this partition equals to $1 + \operatorname{mex}(\{1\}) = 1 + 0 = 1$.

The sum of values over all subsegments equals to $4 + 3 + 1 + 3 + 2 + 1 = 14$.


---

## 1638B (rating 1100)
**Title:** Odd Swap Sort
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$. You can perform operations on the array. In each operation you can choose an integer $i$ ($1 \le i \lt n$), and swap elements $a_i$ and $a_{i+1}$ of the array, if $a_i + a_{i+1}$ is odd.
Determine whether it can be sorted in non-decreasing order using this operation any number of times.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1,a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print "Yes" or "No" depending on whether you can or can not sort the given array.
You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as positive answer).

Note
In the first test case, we can simply swap $31$ and $14$ ($31 + 14 = 45$ which is odd) and obtain the non-decreasing array $[1,6,14,31]$.
In the second test case, the only way we could sort the array is by swapping $4$ and $2$, but this is impossible, since their sum $4 + 2 = 6$ is even.
In the third test case, there is no way to make the array non-decreasing.
In the fourth test case, the array is already non-decreasing.


---

## 1656B (rating 1100)
**Title:** Subtract Operation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a list of $n$ integers. You can perform the following operation: you choose an element $x$ from the list, erase $x$ from the list, and subtract the value of $x$ from all the remaining elements. Thus, in one operation, the length of the list is decreased by exactly $1$.
Given an integer $k$ ($k \gt 0$), find if there is some sequence of $n-1$ operations such that, after applying the operations, the only remaining element of the list is equal to $k$.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($2 \leq n \leq 2\cdot 10^5$, $1 \leq k \leq 10^9$), the number of integers in the list, and the target value, respectively.
The second line of each test case contains the $n$ integers of the list $a_1, a_2, \ldots, a_n$ ($-10^9 \leq a_i \leq 10^9$).
It is guaranteed that the sum of $n$ over all test cases is not greater that $2 \cdot 10^5$.

Output
For each test case, print YES if you can achieve $k$ with a sequence of $n-1$ operations. Otherwise, print NO.
You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as a positive answer).

Note
In the first example we have the list $\{4, 2, 2, 7\}$, and we have the target $k = 5$. One way to achieve it is the following: first we choose the third element, obtaining the list $\{2, 0, 5\}$. Next we choose the first element, obtaining the list $\{-2, 3\}$. Finally, we choose the first element, obtaining the list $\{5\}$.


---

## 1669D (rating 1100)
**Title:** Colorful Stamp
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A row of $n$ cells is given, all initially white. Using a stamp, you can stamp any two neighboring cells such that one becomes red and the other becomes blue. A stamp can be rotated, i.e. it can be used in both ways: as $\color{blue}{\texttt{B}}\color{red}{\texttt{R}}$ and as $\color{red}{\texttt{R}}\color{blue}{\texttt{B}}$.
During use, the stamp must completely fit on the given $n$ cells (it cannot be partially outside the cells). The stamp can be applied multiple times to the same cell. Each usage of the stamp recolors both cells that are under the stamp.
For example, one possible sequence of stamps to make the picture $\color{blue}{\texttt{B}}\color{red}{\texttt{R}}\color{blue}{\texttt{B}}\color{blue}{\texttt{B}}\texttt{W}$ could be $\texttt{WWWWW} \to \texttt{WW}\color{brown}{\underline{\color{red}{\texttt{R}}\color{blue}{\texttt{B}}}}\texttt{W} \to \color{brown}{\underline{\color{blue}{\texttt{B}}\color{red}{\texttt{R}}}}\color{red}{\texttt{R}}\color{blue}{\texttt{B}}\texttt{W} \to \color{blue}{\texttt{B}}\color{brown}{\underline{\color{red}{\texttt{R}}\color{blue}{\texttt{B}}}}\color{blue}{\texttt{B}}\texttt{W}$. Here $\texttt{W}$, $\color{red}{\texttt{R}}$, and $\color{blue}{\texttt{B}}$ represent a white, red, or blue cell, respectively, and the cells that the stamp is used on are marked with an underline.
Given a final picture, is it possible to make it using the stamp zero or more times?

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^5$) — the length of the picture.
The second line of each test case contains a string $s$ — the picture you need to make. It is guaranteed that the length of $s$ is $n$ and that $s$ only consists of the characters $\texttt{W}$, $\texttt{R}$, and $\texttt{B}$, representing a white, red, or blue cell, respectively.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
Output $t$ lines, each of which contains the answer to the corresponding test case. As an answer, output "YES" if it possible to make the picture using the stamp zero or more times, and "NO" otherwise.
You can output the answer in any case (for example, the strings "yEs", "yes", "Yes" and "YES" will be recognized as a positive answer).

Note
The first test case is explained in the statement.
For the second, third, and fourth test cases, it is not possible to stamp a single cell, so the answer is "NO".
For the fifth test case, you can use the stamp as follows: $\texttt{WWW} \to \texttt{W}\color{brown}{\underline{\color{red}{\texttt{R}}\color{blue}{\texttt{B}}}} \to \color{brown}{\underline{\color{blue}{\texttt{B}}\color{red}{\texttt{R}}}}\color{blue}{\texttt{B}}$.
For the sixth test case, you can use the stamp as follows: $\texttt{WWW} \to \texttt{W}\color{brown}{\underline{\color{red}{\texttt{R}}\color{blue}{\texttt{B}}}} \to \color{brown}{\underline{\color{red}{\texttt{R}}\color{blue}{\texttt{B}}}}\color{blue}{\texttt{B}}$.
For the seventh test case, you don't need to use the stamp at all.


---

## 1669F (rating 1100)
**Title:** Eating Candies
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ candies put from left to right on a table. The candies are numbered from left to right. The $i$-th candy has weight $w_i$. Alice and Bob eat candies.
Alice can eat any number of candies from the left (she can't skip candies, she eats them in a row).
Bob can eat any number of candies from the right (he can't skip candies, he eats them in a row).
Of course, if Alice ate a candy, Bob can't eat it (and vice versa).
They want to be fair. Their goal is to eat the same total weight of candies. What is the most number of candies they can eat in total?

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2\cdot10^5$) — the number of candies on the table.
The second line of each test case contains $n$ integers $w_1, w_2, \dots, w_n$ ($1 \leq w_i \leq 10^4$) — the weights of candies from left to right.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, print a single integer — the maximum number of candies Alice and Bob can eat in total while satisfying the condition.

Note
For the first test case, Alice will eat one candy from the left and Bob will eat one candy from the right. There is no better way for them to eat the same total amount of weight. The answer is $2$ because they eat two candies in total.
For the second test case, Alice will eat the first three candies from the left (with total weight $7$) and Bob will eat the first three candies from the right (with total weight $7$). They cannot eat more candies since all the candies have been eaten, so the answer is $6$ (because they eat six candies in total).
For the third test case, there is no way Alice and Bob will eat the same non-zero weight so the answer is $0$.
For the fourth test case, Alice will eat candies with weights $[7, 3, 20]$ and Bob will eat candies with weights $[10, 8, 11, 1]$, they each eat $30$ weight. There is no better partition so the answer is $7$.


---

## 1670B (rating 1100)
**Title:** Dorms War
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Hosssam decided to sneak into Hemose's room while he is sleeping and change his laptop's password. He already knows the password, which is a string $s$ of length $n$. He also knows that there are $k$ special letters of the alphabet: $c_1,c_2,\ldots, c_k$.
Hosssam made a program that can do the following.
The program considers the current password $s$ of some length $m$.
Then it finds all positions $i$ ($1\le i \lt m$) such that $s_{i+1}$ is one of the $k$ special letters.
Then it deletes all of those positions from the password $s$ even if $s_{i}$ is a special character. If there are no positions to delete, then the program displays an error message which has a very loud sound.

For example, suppose the string $s$ is "abcdef" and the special characters are 'b' and 'd'. If he runs the program once, the positions $1$ and $3$ will be deleted as they come before special characters, so the password becomes "bdef". If he runs the program again, it deletes position $1$, and the password becomes "def". If he is wise, he won't run it a third time.
Hosssam wants to know how many times he can run the program on Hemose's laptop without waking him up from the sound of the error message. Can you help him?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$) — the initial length of the password.
The next line contains a string $s$ consisting of $n$ lowercase English letters — the initial password.
The next line contains an integer $k$ ($1 \le k \le 26$), followed by $k$ distinct lowercase letters $c_1,c_2,\ldots,c_k$ — the special letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print the maximum number of times Hosssam can run the program without displaying the error message, on a new line.

Note
In the first test case, the program can run $5$ times as follows: $\text{iloveslim} \to \text{ilovslim} \to \text{iloslim} \to \text{ilslim} \to \text{islim} \to \text{slim}$
In the second test case, the program can run $2$ times as follows: $\text{joobeel} \to \text{oel} \to \text{el}$
In the third test case, the program can run $3$ times as follows: $\text{basiozi} \to \text{bioi} \to \text{ii} \to \text{i}$.
In the fourth test case, the program can run $5$ times as follows: $\text{khater} \to \text{khatr} \to \text{khar} \to \text{khr} \to \text{kr} \to \text{r}$
In the fifth test case, the program can run only once as follows: $\text{abobeih} \to \text{h}$
In the sixth test case, the program cannot run as none of the characters in the password is a special character.


---

## 1672C (rating 1100)
**Title:** Unequal Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$. We define the equality of the array as the number of indices $1 \le i \le n - 1$ such that $a_i = a_{i + 1}$. We are allowed to do the following operation:
Select two integers $i$ and $x$ such that $1 \le i \le n - 1$ and $1 \le x \le 10^9$. Then, set $a_i$ and $a_{i + 1}$ to be equal to $x$.

Find the minimum number of operations needed such that the equality of the array is less than or equal to $1$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \le n \le 2 \cdot 10 ^ 5$) — the length of array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10 ^ 5$

Output
For each test case, print the minimum number of operations needed.

Note
In the first test case, we can select $i=2$ and $x=2$ to form $[1, 2, 2, 1, 1]$. Then, we can select $i=3$ and $x=3$ to form $[1, 2, 3, 3, 1]$.
In the second test case, we can select $i=3$ and $x=100$ to form $[2, 1, 100, 100, 2]$.


---

## 1673B (rating 1100)
**Title:** A Perfectly Balanced String?
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call a string $s$ perfectly balanced if for all possible triplets $(t,u,v)$ such that $t$ is a non-empty substring of $s$ and $u$ and $v$ are characters present in $s$, the difference between the frequencies of $u$ and $v$ in $t$ is not more than $1$.
For example, the strings "aba" and "abc" are perfectly balanced but "abb" is not because for the triplet ("bb",'a','b'), the condition is not satisfied.
You are given a string $s$ consisting of lowercase English letters only. Your task is to determine whether $s$ is perfectly balanced or not.
A string $b$ is called a substring of another string $a$ if $b$ can be obtained by deleting some characters (possibly $0$) from the start and some characters (possibly $0$) from the end of $a$.

Input
The first line of input contains a single integer $t$ ($1\leq t\leq 2\cdot 10^4$) denoting the number of testcases.
Each of the next $t$ lines contain a single string $s$ ($1\leq |s|\leq 2\cdot 10^5$), consisting of lowercase English letters.
It is guaranteed that the sum of $|s|$ over all testcases does not exceed $2\cdot 10^5$.

Output
For each test case, print "YES" if $s$ is a perfectly balanced string, and "NO" otherwise.
You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as positive answer).

Note
Let $f_t(c)$ represent the frequency of character $c$ in string $t$.
For the first testcase we have
$t$$f_t(a)$$f_t(b)$$a$$1$$0$$ab$$1$$1$$aba$$2$$1$$b$$0$$1$$ba$$1$$1$ It can be seen that for any substring $t$ of $s$, the difference between $f_t(a)$ and $f_t(b)$ is not more than $1$. Hence the string $s$ is perfectly balanced.For the second testcase we have
$t$$f_t(a)$$f_t(b)$$a$$1$$0$$ab$$1$$1$$abb$$1$$2$$b$$0$$1$$bb$$0$$2$ It can be seen that for the substring $t=bb$, the difference between $f_t(a)$ and $f_t(b)$ is $2$ which is greater than $1$. Hence the string $s$ is not perfectly balanced.For the third testcase we have
$t$$f_t(a)$$f_t(b)$$f_t(c)$$a$$1$$0$$0$$ab$$1$$1$$0$$abc$$1$$1$$1$$b$$0$$1$$0$$bc$$0$$1$$1$$c$$0$$0$$1$It can be seen that for any substring $t$ of $s$ and any two characters $u,v\in\{a,b,c\}$, the difference between $f_t(u)$ and $f_t(v)$ is not more than $1$. Hence the string $s$ is perfectly balanced.


---

## 1675C (rating 1100)
**Title:** Detective Task
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp bought a new expensive painting and decided to show it to his $n$ friends. He hung it in his room. $n$ of his friends entered and exited there one by one. At one moment there was no more than one person in the room. In other words, the first friend entered and left first, then the second, and so on.
It is known that at the beginning (before visiting friends) a picture hung in the room. At the end (after the $n$-th friend) it turned out that it disappeared. At what exact moment it disappeared — there is no information.
Polycarp asked his friends one by one. He asked each one if there was a picture when he entered the room. Each friend answered one of three:
no (response encoded with 0);
yes (response encoded as 1);
can't remember (response is encoded with ?).

Everyone except the thief either doesn't remember or told the truth. The thief can say anything (any of the three options).
Polycarp cannot understand who the thief is. He asks you to find out the number of those who can be considered a thief according to the answers.

Input
The first number $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
The following is a description of test cases.
The first line of each test case contains one string $s$ (length does not exceed $2 \cdot 10^5$) — a description of the friends' answers, where $s_i$ indicates the answer of the $i$-th friend. Each character in the string is either 0 or 1 or ?.
The given regularity is described in the actual situation. In particular, on the basis of answers, at least one friend can be suspected of stealing a painting.
It is guaranteed that the sum of string lengths over the entire input data set does not exceed $2 \cdot 10^5$.

Output
Output one positive (strictly more zero) number – the number of people who could steal the picture based on the data shown.

Note
In the first case, the answer is $1$ since we had exactly $1$ friend.
The second case is similar to the first.
In the third case, the suspects are the third and fourth friends (we count from one). It can be shown that no one else could be the thief.
In the fourth case, we know absolutely nothing, so we suspect everyone.


---

## 1676E (rating 1100)
**Title:** Eating Queries
*time limit: 3.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Timur has $n$ candies. The $i$-th candy has a quantity of sugar equal to $a_i$. So, by eating the $i$-th candy, Timur consumes a quantity of sugar equal to $a_i$.
Timur will ask you $q$ queries regarding his candies. For the $j$-th query you have to answer what is the minimum number of candies he needs to eat in order to reach a quantity of sugar greater than or equal to $x_j$ or print -1 if it's not possible to obtain such a quantity. In other words, you should print the minimum possible $k$ such that after eating $k$ candies, Timur consumes a quantity of sugar of at least $x_j$ or say that no possible $k$ exists.
Note that he can't eat the same candy twice and queries are independent of each other (Timur can use the same candy in different queries).

Input
The first line of input contains a single integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The description of test cases follows.
The first line contains $2$ integers $n$ and $q$ ($1 \leq n, q \leq 1.5\cdot10^5$) — the number of candies Timur has and the number of queries you have to print an answer for respectively.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^4$) — the quantity of sugar in each of the candies respectively.
Then $q$ lines follow.
Each of the next $q$ lines contains a single integer $x_j$ ($1 \leq x_j \leq 2 \cdot 10^9$) – the quantity Timur wants to reach for the given query.
It is guaranteed that the sum of $n$ and the sum of $q$ over all test cases do not exceed $1.5 \cdot 10^5$.

Output
For each test case output $q$ lines. For the $j$-th line output the number of candies Timur needs to eat in order to reach a quantity of sugar greater than or equal to $x_j$ or print -1 if it's not possible to obtain such a quantity.

Note
For the first test case:
For the first query, Timur can eat any candy, and he will reach the desired quantity.
For the second query, Timur can reach a quantity of at least $10$ by eating the $7$-th and the $8$-th candies, thus consuming a quantity of sugar equal to $14$.
For the third query, there is no possible answer.
For the fourth query, Timur can reach a quantity of at least $14$ by eating the $7$-th and the $8$-th candies, thus consuming a quantity of sugar equal to $14$.
For the second test case:
For the only query of the second test case, we can choose the third candy from which Timur receives exactly $3$ sugar. It's also possible to obtain the same answer by choosing the fourth candy.


---

## 1682B (rating 1100)
**Title:** AND Sorting
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation $p$ of integers from $0$ to $n-1$ (each of them occurs exactly once). Initially, the permutation is not sorted (that is, $p_i \gt p_{i+1}$ for at least one $1 \le i \le n - 1$).
The permutation is called $X$-sortable for some non-negative integer $X$ if it is possible to sort the permutation by performing the operation below some finite number of times:
Choose two indices $i$ and $j$ $(1 \le i \lt j \le n)$ such that $p_i \& p_j = X$.
Swap $p_i$ and $p_j$.

Here $\&$ denotes the bitwise AND operation.
Find the maximum value of $X$ such that $p$ is $X$-sortable. It can be shown that there always exists some value of $X$ such that $p$ is $X$-sortable.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ $(1 \le t \le 10^4)$ — the number of test cases. Description of test cases follows.
The first line of each test case contains a single integer $n$ $(2 \le n \le 2 \cdot 10^5)$ — the length of the permutation.
The second line of each test case contains $n$ integers $p_1, p_2, ..., p_n$ ($0 \le p_i \le n-1$, all $p_i$ are distinct) — the elements of $p$. It is guaranteed that $p$ is not sorted.
It is guaranteed that the sum of $n$ over all cases does not exceed $2 \cdot 10^5$.

Output
For each test case output a single integer — the maximum value of $X$ such that $p$ is $X$-sortable.

Note
In the first test case, the only $X$ for which the permutation is $X$-sortable are $X = 0$ and $X = 2$, maximum of which is $2$.
Sorting using $X = 0$:
Swap $p_1$ and $p_4$, $p = [2, 1, 3, 0]$.
Swap $p_3$ and $p_4$, $p = [2, 1, 0, 3]$.
Swap $p_1$ and $p_3$, $p = [0, 1, 2, 3]$.

Sorting using $X = 2$:
Swap $p_3$ and $p_4$, $p = [0, 1, 2, 3]$.

In the second test case, we must swap $p_1$ and $p_2$ which is possible only with $X = 0$.


---

## 1685A (rating 1100)
**Title:** Circular Local MiniMax
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ integers $a_1, a_2, \ldots, a_n$. Is it possible to arrange them on a circle so that each number is strictly greater than both its neighbors or strictly smaller than both its neighbors?
In other words, check if there exists a rearrangement $b_1, b_2, \ldots, b_n$ of the integers $a_1, a_2, \ldots, a_n$ such that for each $i$ from $1$ to $n$ at least one of the following conditions holds:
$b_{i-1} \lt b_i \gt b_{i+1}$
$b_{i-1} \gt b_i \lt b_{i+1}$

To make sense of the previous formulas for $i=1$ and $i=n$, one shall define $b_0=b_n$ and $b_{n+1}=b_1$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 3\cdot 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($3 \le n \le 10^5$) — the number of integers.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$).
The sum of $n$ over all test cases doesn't exceed $2\cdot 10^5$.

Output
For each test case, if it is not possible to arrange the numbers on the circle satisfying the conditions from the statement, output $\texttt{NO}$. You can output each letter in any case.
Otherwise, output $\texttt{YES}$. In the second line, output $n$ integers $b_1, b_2, \ldots, b_n$, which are a rearrangement of $a_1, a_2, \ldots, a_n$ and satisfy the conditions from the statement. If there are multiple valid ways to arrange the numbers, you can output any of them.

Note
It can be shown that there are no valid arrangements for the first and the third test cases.
In the second test case, the arrangement $[1, 8, 4, 9]$ works. In this arrangement, $1$ and $4$ are both smaller than their neighbors, and $8, 9$ are larger.
In the fourth test case, the arrangement $[1, 11, 1, 111, 1, 1111]$ works. In this arrangement, the three elements equal to $1$ are smaller than their neighbors, while all other elements are larger than their neighbors.


---

## 1692D (rating 1100)
**Title:** The Clock
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Victor has a 24-hour clock that shows the time in the format "HH:MM" (00 $\le$ HH $\le$ 23, 00 $\le$ MM $\le$ 59). He looks at the clock every $x$ minutes, and the clock is currently showing time $s$.
How many different palindromes will Victor see in total after looking at the clock every $x$ minutes, the first time being at time $s$?
For example, if the clock starts out as 03:12 and Victor looks at the clock every $360$ minutes (i.e. every $6$ hours), then he will see the times 03:12, 09:12, 15:12, 21:12, 03:12, and the times will continue to repeat. Here the time 21:12 is the only palindrome he will ever see, so the answer is $1$.
A palindrome is a string that reads the same backward as forward. For example, the times 12:21, 05:50, 11:11 are palindromes but 13:13, 22:10, 02:22 are not.

Input
The first line of the input contains an integer $t$ ($1 \leq t \leq 100$) — the number of test cases. The description of each test case follows.
The only line of each test case contains a string $s$ of length $5$ with the format "HH:MM" where "HH" is from "00" to "23" and "MM" is from "00" to "59" (both "HH" and "MM" have exactly two digits) and an integer $x$ ($1 \leq x \leq 1440$) — the number of minutes Victor takes to look again at the clock.

Output
For each test case, output a single integer — the number of different palindromes Victor will see if he looks at the clock every $x$ minutes starting from time $s$.

Note
The first test case is explained in the statement.


---

## 1700B (rating 1100)
**Title:** Palindromic Numbers 
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

During a daily walk Alina noticed a long number written on the ground. Now Alina wants to find some positive number of same length without leading zeroes, such that the sum of these two numbers is a palindrome.
Recall that a number is called a palindrome, if it reads the same right to left and left to right. For example, numbers $121, 66, 98989$ are palindromes, and $103, 239, 1241$ are not palindromes.
Alina understands that a valid number always exist. Help her find one!

Input
The first line of input data contains an integer $t$ ($1 \leq t \leq 100$) — the number of test cases. Next, descriptions of $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 100\,000$) — the length of the number that is written on the ground.
The second line of contains the positive $n$-digit integer without leading zeroes — the number itself.
It is guaranteed that the sum of the values $n$ over all test cases does not exceed $100\,000$.

Output
For each of $t$ test cases print an answer — a positive $n$-digit integer without leading zeros, such that the sum of the input integer and this number is a palindrome.
We can show that at least one number satisfying the constraints exists. If there are multiple solutions, you can output any of them.

Note
In the first test case $99 + 32 = 131$ is a palindrome. Note that another answer is $12$, because $99 + 12 = 111$ is also a palindrome.
In the second test case $1023 + 8646 = 9669$.
In the third test case $385 + 604 = 989$.


---

## 1702C (rating 1100)
**Title:** Train and Queries
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Along the railroad there are stations indexed from $1$ to $10^9$. An express train always travels along a route consisting of $n$ stations with indices $u_1, u_2, \dots, u_n$, where ($1 \le u_i \le 10^9$). The train travels along the route from left to right. It starts at station $u_1$, then stops at station $u_2$, then at $u_3$, and so on. Station $u_n$ — the terminus.
It is possible that the train will visit the same station more than once. That is, there may be duplicates among the values $u_1, u_2, \dots, u_n$.
You are given $k$ queries, each containing two different integers $a_j$ and $b_j$ ($1 \le a_j, b_j \le 10^9$). For each query, determine whether it is possible to travel by train from the station with index $a_j$ to the station with index $b_j$.
For example, let the train route consist of $6$ of stations with indices [$3, 7, 1, 5, 1, 4$] and give $3$ of the following queries:
$a_1 = 3$, $b_1 = 5$It is possible to travel from station $3$ to station $5$ by taking a section of the route consisting of stations [$3, 7, 1, 5$]. Answer: YES.

$a_2 = 1$, $b_2 = 7$You cannot travel from station $1$ to station $7$ because the train cannot travel in the opposite direction. Answer: NO.

$a_3 = 3$, $b_3 = 10$It is not possible to travel from station $3$ to station $10$ because station $10$ is not part of the train's route. Answer: NO.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) —the number of test cases in the test.
The descriptions of the test cases follow.
The first line of each test case is empty.
The second line of each test case contains two integers: $n$ and $k$ ($1 \le n \le 2 \cdot 10^5, 1 \le k \le 2 \cdot 10^5$) —the number of stations the train route consists of and the number of queries.
The third line of each test case contains exactly $n$ integers $u_1, u_2, \dots, u_n$ ($1 \le u_i \le 10^9$). The values $u_1, u_2, \dots, u_n$ are not necessarily different.
The following $k$ lines contain two different integers $a_j$ and $b_j$ ($1 \le a_j, b_j \le 10^9$) describing the query with index $j$.
It is guaranteed that the sum of $n$ values over all test cases in the test does not exceed $2 \cdot 10^5$. Similarly, it is guaranteed that the sum of $k$ values over all test cases in the test also does not exceed $2 \cdot 10^5$

Output
For each test case, output on a separate line:
YES, if you can travel by train from the station with index $a_j$ to the station with index $b_j$
NO otherwise.

You can output YES and NO in any case (for example, strings yEs, yes, Yes and YES will be recognized as a positive response).

Note
The first test case is explained in the problem statement.


---

## 1703D (rating 1100)
**Title:** Double Strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ strings $s_1, s_2, \dots, s_n$ of length at most $\mathbf{8}$.
For each string $s_i$, determine if there exist two strings $s_j$ and $s_k$ such that $s_i = s_j + s_k$. That is, $s_i$ is the concatenation of $s_j$ and $s_k$. Note that $j$ can be equal to $k$.
Recall that the concatenation of strings $s$ and $t$ is $s + t = s_1 s_2 \dots s_p t_1 t_2 \dots t_q$, where $p$ and $q$ are the lengths of strings $s$ and $t$ respectively. For example, concatenation of "code" and "forces" is "codeforces".

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$) — the number of strings.
Then $n$ lines follow, the $i$-th of which contains non-empty string $s_i$ of length at most $\mathbf{8}$, consisting of lowercase English letters. Among the given $n$ strings, there may be equal (duplicates).
The sum of $n$ over all test cases doesn't exceed $10^5$.

Output
For each test case, output a binary string of length $n$. The $i$-th bit should be $\texttt{1}$ if there exist two strings $s_j$ and $s_k$ where $s_i = s_j + s_k$, and $\texttt{0}$ otherwise. Note that $j$ can be equal to $k$.

Note
In the first test case, we have the following:
$s_1 = s_2 + s_2$, since $\texttt{abab} = \texttt{ab} + \texttt{ab}$. Remember that $j$ can be equal to $k$.
$s_2$ is not the concatenation of any two strings in the list.
$s_3 = s_2 + s_5$, since $\texttt{abc} = \texttt{ab} + \texttt{c}$.
$s_4$ is not the concatenation of any two strings in the list.
$s_5$ is not the concatenation of any two strings in the list.

Since only $s_1$ and $s_3$ satisfy the conditions, only the first and third bits in the answer should be $\texttt{1}$, so the answer is $\texttt{10100}$.


---

## 1706B (rating 1100)
**Title:** Making Towers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a sequence of $n$ colored blocks. The color of the $i$-th block is $c_i$, an integer between $1$ and $n$.
You will place the blocks down in sequence on an infinite coordinate grid in the following way.
Initially, you place block $1$ at $(0, 0)$.
For $2 \le i \le n$, if the $(i - 1)$-th block is placed at position $(x, y)$, then the $i$-th block can be placed at one of positions $(x + 1, y)$, $(x - 1, y)$, $(x, y + 1)$ (but not at position $(x, y - 1)$), as long no previous block was placed at that position.

A tower is formed by $s$ blocks such that they are placed at positions $(x, y), (x, y + 1), \ldots, (x, y + s - 1)$ for some position $(x, y)$ and integer $s$. The size of the tower is $s$, the number of blocks in it. A tower of color $r$ is a tower such that all blocks in it have the color $r$.
For each color $r$ from $1$ to $n$, solve the following problem independently:
Find the maximum size of a tower of color $r$ that you can form by placing down the blocks according to the rules.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$).
The second line of each test case contains $n$ integers $c_1, c_2, \ldots, c_n$ ($1 \le c_i \le n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ integers. The $r$-th of them should be the maximum size of an tower of color $r$ you can form by following the given rules. If you cannot form any tower of color $r$, the $r$-th integer should be $0$.

Note
In the first test case, one of the possible ways to form a tower of color $1$ and size $3$ is:
place block $1$ at position $(0, 0)$;
place block $2$ to the right of block $1$, at position $(1, 0)$;
place block $3$ above block $2$, at position $(1, 1)$;
place block $4$ to the left of block $3$, at position $(0, 1)$;
place block $5$ to the left of block $4$, at position $(-1, 1)$;
place block $6$ above block $5$, at position $(-1, 2)$;
place block $7$ to the right of block $6$, at position $(0, 2)$.

[img] The blocks at positions $(0, 0)$, $(0, 1)$, and $(0, 2)$ all have color $1$, forming an tower of size $3$.
In the second test case, note that the following placement is not valid, since you are not allowed to place block $6$ under block $5$:
[img] It can be shown that it is impossible to form a tower of color $4$ and size $3$.


---

## 1708B (rating 1100)
**Title:** Difference of GCDs
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three integers $n$, $l$, and $r$. You need to construct an array $a_1,a_2,\dots,a_n$ ($l\le a_i\le r$) such that $\gcd(i,a_i)$ are all distinct or report there's no solution.
Here $\gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases. The description of the test cases follows.
The first line contains three integers $n$, $l$, $r$ ($1 \le n \le 10^5$, $1\le l\le r\le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, if there is no solution, print "NO" (without quotes). You can print letters in any case (upper or lower).
Otherwise, print "YES" (without quotes). In the next line, print $n$ integers $a_1,a_2,\ldots,a_n$ — the array you construct.
If there are multiple solutions, you may output any.

Note
In the first test case, $\gcd(1,a_1),\gcd(2,a_2),\ldots,\gcd(5,a_5)$ are equal to $1$, $2$, $3$, $4$, $5$, respectively.


---

## 1712C (rating 1100)
**Title:** Sort Zero
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

An array is sorted if it has no inversions
A Young Boy

You are given an array of $n$ positive integers $a_1,a_2,\ldots,a_n$.
In one operation you do the following:
Choose any integer $x$.
For all $i$ such that $a_i = x$, do $a_i := 0$ (assign $0$ to $a_i$).

Find the minimum number of operations required to sort the array in non-decreasing order.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$).
The second line of each test case contains $n$ positive integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print one integer — the minimum number of operations required to sort the array in non-decreasing order.

Note
In the first test case, you can choose $x = 3$ for the operation, the resulting array is $[0, 0, 2]$.
In the second test case, you can choose $x = 1$ for the first operation and $x = 3$ for the second operation, the resulting array is $[0, 0, 0, 0]$.


---

## 1717B (rating 1100)
**Title:** Madoka and Underground Competitions
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Madoka decided to participate in an underground sports programming competition. And there was exactly one task in it:
A square table of size $n \times n$, where $n$ is a multiple of $k$, is called good if only the characters '.' and 'X' are written in it, as well as in any subtable of size $1 \times k$ or $k \times 1$, there is at least one character 'X'. In other words, among any $k$ consecutive vertical or horizontal cells, there must be at least one containing the character 'X'.
Output any good table that has the minimum possible number of characters 'X', and also the symbol 'X' is written in the cell $(r, c)$. Rows are numbered from $1$ to $n$ from top to bottom, columns are numbered from $1$ to $n$ from left to right.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. Description of the test cases follows.
The first and the only line of each test case contains four integers $n$, $k$, $r$, $c$ ($1 \le n \le 500, 1 \le k \le n, 1 \le r, c \le n$) — the size of the table, the integer $k$ and the coordinates of the cell, which must contain the character 'X'. It is guaranteed that $n$ is a multiple of $k$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $500$.

Output
For each test case, output $n$ lines, each consisting of $n$ characters '.' and 'X', — the desired table. If there are several answers, then you can output anyone.

Note
Let's analyze the first test case.
The following tables can be printed as the correct answer:
X....X.X. or ..XX...X. It can be proved that there cannot be less than $3$ characters 'X' in the answer.Note that the following table is invalid because cell $(3, 2)$ does not contain the character 'X':
X...X...X In the second test case, the only correct table is:
XXXX Each subtable of size $1 \times 1$ must contain a 'X' character, so all characters in the table must be equal to 'X'.


---

## 1722D (rating 1100)
**Title:** Line
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ people in a horizontal line, each looking either to the left or the right. Each person counts the number of people in the direction they are looking. The value of the line is the sum of each person's count.
For example, in the arrangement LRRLL, where L stands for a person looking left and R stands for a person looking right, the counts for each person are $[0, 3, 2, 3, 4]$, and the value is $0+3+2+3+4=12$.
You are given the initial arrangement of people in the line. For each $k$ from $1$ to $n$, determine the maximum value of the line if you can change the direction of at most $k$ people.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 100$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2\cdot10^5$) — the length of the line.
The following line contains a string consisting of $n$ characters, each of which is either L or R, representing a person facing left or right, respectively — the description of the line.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.
Please note that the answer for some test cases won't fit into 32-bit integer type, so you should use at least 64-bit integer type in your programming language (like long long for C++).

Output
For each test case, output $n$ space-separated non-negative integers — the maximum value of the line if you can change the direction of at most $k$ people for each $k$ from $1$ to $n$, inclusive.

Note
In the first test case:
$k=1$: change the direction of $1$ person to make the line RLR. The total value is $2+1+0=3$.
$k=2$: change the direction of $2$ people to make the line RLL. The total value is $2+1+2=5$.
$k=3$: change the direction of $2$ people to make the line RLL. The total value is $2+1+2=5$. Note that you have to change the direction of at most $k$ people.

In the second test case, it is optimal to only change the direction of the first person for all $k$ from $1$ to $5$ (that is, make the line RRRLL).


---

## 1726B (rating 1100)
**Title:** Mainak and Interesting Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Mainak has two positive integers $n$ and $m$.
Mainak finds a sequence $a_1, a_2, \ldots, a_n$ of $n$ positive integers interesting, if for all integers $i$ ($1 \le i \le n$), the bitwise XOR of all elements in $a$ which are strictly less than $a_i$ is $0$. Formally if $p_i$ is the bitwise XOR of all elements in $a$ which are strictly less than $a_i$, then $a$ is an interesting sequence if $p_1 = p_2 = \ldots = p_n = 0$.
For example, sequences $[1,3,2,3,1,2,3]$, $[4,4,4,4]$, $[25]$ are interesting, whereas $[1,2,3,4]$ ($p_2 = 1 \ne 0$), $[4,1,1,2,4]$ ($p_1 = 1 \oplus 1 \oplus 2 = 2 \ne 0$), $[29,30,30]$ ($p_2 = 29 \ne 0$) aren't interesting.
Here $a \oplus b$ denotes bitwise XOR of integers $a$ and $b$.
Find any interesting sequence $a_1, a_2, \ldots, a_n$ (or report that there exists no such sequence) such that the sum of the elements in the sequence $a$ is equal to $m$, i.e. $a_1 + a_2 \ldots + a_n = m$.
As a reminder, the bitwise XOR of an empty sequence is considered to be $0$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases. Description of the test cases follows.
The first line and the only line of each test case contains two integers $n$ and $m$ ($1 \le n \le 10^5$, $1 \le m \le 10^9$) — the length of the sequence and the sum of the elements.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, if there exists some interesting sequence, output "Yes" on the first line, otherwise output "No". You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as positive answer).
If the answer is "Yes", output $n$ positive integers $a_1, a_2, \ldots, a_n$ ($a_i \ge 1$), forming an interesting sequence such that $a_1 + a_2 \ldots + a_n = m$. If there are multiple solutions, output any.

Note
In the first test case, $[3]$ is the only interesting sequence of length $1$ having sum $3$.
In the third test case, there is no sequence of length $2$ having sum of elements equal to $1$, so there is no such interesting sequence.
In the fourth test case, $p_1 = p_2 = p_3 = 0$, because bitwise XOR of an empty sequence is $0$.


---

## 1729C (rating 1100)
**Title:** Jumping on Tiles
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp was given a row of tiles. Each tile contains one lowercase letter of the Latin alphabet. The entire sequence of tiles forms the string $s$.
In other words, you are given a string $s$ consisting of lowercase Latin letters.
Initially, Polycarp is on the first tile of the row and wants to get to the last tile by jumping on the tiles. Jumping from $i$-th tile to $j$-th tile has a cost equal to $|index(s_i) - index(s_j)|$, where $index(c)$ is the index of the letter $c$ in the alphabet (for example, $index($'a'$)=1$, $index($'b'$)=2$, ..., $index($'z'$)=26$) .
Polycarp wants to get to the $n$-th tile for the minimum total cost, but at the same time make maximum number of jumps.
In other words, among all possible ways to get to the last tile for the minimum total cost, he will choose the one with the maximum number of jumps.
Polycarp can visit each tile at most once.
Polycarp asks you to help — print the sequence of indices of string $s$ on which he should jump.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
Each test case is given by the string $s$ ($2 \le |s| \le 2 \cdot 10^5$), where $|s|$ — is the length of string $s$. The string $s$ consists of lowercase Latin letters.
It is guaranteed that the sum of string lengths $s$ over all test cases does not exceed $2 \cdot 10^5$.

Output
The answer to each test case consists of two lines.
In the first line print two integers $cost$, $m$, where $cost$ is the minimum total cost of the path, and $m$ is the maximum number of visited tiles Polycarp can make to get to $n$-th tiles for the minimum total cost $cost$ (i.e. the number of jumps is $m-1$).
In the next line print $m$ different numbers $j_1, j_2, \dots, j_m$ ($1 \le j_i \le |s|$) — the sequence of indices of the tiles Polycarp will jump on. The first number in the sequence must be $1$ (that is, $j_1=1$) and the last number must be the value of $|s|$ (that is, $j_m=|s|$).
If there are multiple answers, print any of them.

Note
In the first test case, the required path corresponds to the picture:
[img] In this case, the minimum possible total cost of the path is achieved. Since $index($'l'$)=12$, $index($'o'$)=15$, $index($'g'$)=7$, $index($'i'$)=9$, $index($'c'$)=3$, then the total cost of the path is $|12-9|+|9-7|+|7-3|=3+2+4=9$.


---

## 1731B (rating 1100)
**Title:** Kill Demodogs
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Demodogs from the Upside-down have attacked Hawkins again. El wants to reach Mike and also kill as many Demodogs in the way as possible.
Hawkins can be represented as an $n \times n$ grid. The number of Demodogs in a cell at the $i$-th row and the $j$-th column is $i \cdot j$. El is at position $(1, 1)$ of the grid, and she has to reach $(n, n)$ where she can find Mike.
The only directions she can move are the right (from $(i, j)$ to $(i, j + 1)$) and the down (from $(i, j)$ to $(i + 1, j)$). She can't go out of the grid, as there are doors to the Upside-down at the boundaries.
Calculate the maximum possible number of Demodogs $\mathrm{ans}$ she can kill on the way, considering that she kills all Demodogs in cells she visits (including starting and finishing cells).
Print $2022 \cdot \mathrm{ans}$ modulo $10^9 + 7$. Modulo $10^9 + 7$ because the result can be too large and multiplied by $2022$ because we are never gonna see it again!
(Note, you firstly multiply by $2022$ and only after that take the remainder.)

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 10^4$). Description of the test cases follows.
The first line of each test case contains one integer $n$ ($2 \leq n \leq 10^9$) — the size of the grid.

Output
For each test case, print a single integer — the maximum number of Demodogs that can be killed multiplied by $2022$, modulo $10^9 + 7$.

Note
In the first test case, for any path chosen by her the number of Demodogs to be killed would be $7$, so the answer would be $2022 \cdot 7 = 14154$.


---

## 1739B (rating 1100)
**Title:** Array Recovery
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For an array of non-negative integers $a$ of size $n$, we construct another array $d$ as follows: $d_1 = a_1$, $d_i = |a_i - a_{i - 1}|$ for $2 \le i \le n$.
Your task is to restore the array $a$ from a given array $d$, or to report that there are multiple possible arrays.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.
The first line of each test case contains one integer $n$ ($1 \le n \le 100$) — the size of the arrays $a$ and $d$.
The second line contains $n$ integers $d_1, d_2, \dots, d_n$ ($0 \le d_i \le 100$) — the elements of the array $d$.
It can be shown that there always exists at least one suitable array $a$ under these constraints.

Output
For each test case, print the elements of the array $a$, if there is only one possible array $a$. Otherwise, print $-1$.

Note
In the second example, there are two suitable arrays: $[2, 8, 5]$ and $[2, 8, 11]$.


---

## 1741C (rating 1100)
**Title:** Minimize the Thickness
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a=[a_1,a_2,\dots,a_n]$ consisting of $n$ positive integers.
Let's call a group of consecutive elements a segment. Each segment is characterized by two indices: the index of its left end and the index of its right end. Denote by $a[l,r]$ a segment of the sequence $a$ with the left end in $l$ and the right end in $r$, i.e. $a[l,r]=[a_l, a_{l+1}, \dots, a_r]$.
For example, if $a=[31,4,15,92,6,5]$, then $a[2,5]=[4,15,92,6]$, $a[5,5]=[6]$, $a[1,6]=[31,4,15,92,6,5]$ are segments.
We split the given sequence $a$ into segments so that:
each element is in exactly one segment;
the sums of elements for all segments are equal.

For example, if $a$ = [$55,45,30,30,40,100$], then such a sequence can be split into three segments: $a[1,2]=[55,45]$, $a[3,5]=[30, 30, 40]$, $a[6,6]=[100]$. Each element belongs to exactly segment, the sum of the elements of each segment is $100$.
Let's define thickness of split as the length of the longest segment. For example, the thickness of the split from the example above is $3$.
Find the minimum thickness among all possible splits of the given sequence of $a$ into segments in the required way.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.
Each test case is described by two lines.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2000$) — the length of the sequence $a$.
The second line of each test case contains exactly $n$ integers: $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — elements of the sequence $a$.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2000$.

Output
For each test case, output one integer — the minimum possible thickness of a split of the sequence $a$ into segments.
Note that there always exist a split, you can always consider whole sequence as one segment.

Note
The split in the first test case is explained in the statement, it can be shown that it is optimal.
In the second test case, it is possible to split into segments only by leaving a single segment. Then the thickness of this split is equal to the length of the entire sequence, that is, $4$.
In the third test case, the optimal split will be $[10, 55], [35, 30], [65]$. The thickness of the split equals to $2$.
In the fourth test case possible splits are:
$[4] + [1, 1, 1, 1] + [4]$;
$[4, 1, 1] + [1, 1, 4]$.


---

## 1742D (rating 1100)
**Title:** Coprime
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array of $n$ positive integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 1000$). Find the maximum value of $i + j$ such that $a_i$ and $a_j$ are coprime,$^{\dagger}$ or $-1$ if no such $i$, $j$ exist.
For example consider the array $[1, 3, 5, 2, 4, 7, 7]$. The maximum value of $i + j$ that can be obtained is $5 + 7$, since $a_5 = 4$ and $a_7 = 7$ are coprime.
$^{\dagger}$ Two integers $p$ and $q$ are coprime if the only positive integer that is a divisor of both of them is $1$ (that is, their greatest common divisor is $1$).

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 10$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \leq n \leq 2\cdot10^5$) — the length of the array.
The following line contains $n$ space-separated positive integers $a_1$, $a_2$,..., $a_n$ ($1 \leq a_i \leq 1000$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, output a single integer — the maximum value of $i + j$ such that $i$ and $j$ satisfy the condition that $a_i$ and $a_j$ are coprime, or output $-1$ in case no $i$, $j$ satisfy the condition.

Note
For the first test case, we can choose $i = j = 3$, with sum of indices equal to $6$, since $1$ and $1$ are coprime.
For the second test case, we can choose $i = 7$ and $j = 5$, with sum of indices equal to $7 + 5 = 12$, since $7$ and $4$ are coprime.


---

## 1743C (rating 1100)
**Title:** Save the Magazines
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp has been collecting rare magazines for quite a while, and now he has decided to sell them. He distributed the magazines between $n$ boxes, arranged in a row. The $i$-th box contains $a_i$ magazines. Some of the boxes are covered with lids, others are not.
Suddenly it started to rain, and now Monocarp has to save as many magazines from the rain as possible. To do this, he can move the lids between boxes as follows: if the $i$-th box was covered with a lid initially, he can either move the lid from the $i$-th box to the box $(i-1)$ (if it exists), or keep the lid on the $i$-th box. You may assume that Monocarp can move the lids instantly at the same moment, and no lid can be moved more than once. If a box will be covered with a lid after Monocarp moves the lids, the magazines in it will be safe from the rain; otherwise they will soak.
You have to calculate the maximum number of magazines Monocarp can save from the rain.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of the testcases.
The first line of each testcase contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of boxes.
The second line contains a string of $n$ characters 0 and/or 1. If the $i$-th character is 1, the $i$-th box is initially covered with a lid. If the $i$-th character is 0, the $i$-th box is initially not covered.
The third line contains a sequence of integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^4$), where $a_i$ is the number of magazines in the $i$-th box.
The sum of $n$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print one integer — the maximum number of magazines Monocarp can save from the rain.

Note
In the first testcase of the example, Monocarp can move the lid from the second box to the first box, so the boxes $1$, $3$ and $4$ are covered, and $10 + 8 + 9 = 27$ magazines are saved.
In the second testcase, Monocarp can move the lid from the second box to the first box, then from the third box to the second box, then from the fifth box to the fourth box, and then from the sixth box to the fifth box. The boxes $1$, $2$, $4$ and $5$ will be covered, so $20 + 10 + 30 + 20 = 80$ magazines can be saved.
There are no lids in the third testcase, so it's impossible to save even a single magazine.


---

## 1759C (rating 1100)
**Title:** Thermostat
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vlad came home and found out that someone had reconfigured the old thermostat to the temperature of $a$.
The thermostat can only be set to a temperature from $l$ to $r$ inclusive, the temperature cannot change by less than $x$. Formally, in one operation you can reconfigure the thermostat from temperature $a$ to temperature $b$ if $|a - b| \ge x$ and $l \le b \le r$.
You are given $l$, $r$, $x$, $a$ and $b$. Find the minimum number of operations required to get temperature $b$ from temperature $a$, or say that it is impossible.

Input
The first line of input data contains the single integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
The descriptions of the test cases follow.
The first line of each case contains three integers $l$, $r$ and $x$ ($-10^9 \le l \le r \le 10^9$, $1 \le x \le 10^9$) — range of temperature and minimum temperature change.
The second line of each case contains two integers $a$ and $b$ ($l \le a, b \le r$) — the initial and final temperatures.

Output
Output $t$ numbers, each of which is the answer to the corresponding test case. If it is impossible to achieve the temperature $b$, output -1, otherwise output the minimum number of operations.

Note
In the first example, the thermostat is already set up correctly.
In the second example, you can achieve the desired temperature as follows: $4 \rightarrow 10 \rightarrow 5$.
In the third example, you can achieve the desired temperature as follows: $3 \rightarrow 8 \rightarrow 2 \rightarrow 7$.
In the fourth test, it is impossible to make any operation.


---

## 1760E (rating 1100)
**Title:** Binary Inversions
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary array$^{\dagger}$ of length $n$. You are allowed to perform one operation on it at most once. In an operation, you can choose any element and flip it: turn a $0$ into a $1$ or vice-versa.
What is the maximum number of inversions$^{\ddagger}$ the array can have after performing at most one operation?
$^\dagger$ A binary array is an array that contains only zeroes and ones.
$^\ddagger$ The number of inversions in an array is the number of pairs of indices $i,j$ such that $i \lt j$ and $a_i \gt a_j$.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2\cdot10^5$) — the length of the array.
The following line contains $n$ space-separated positive integers $a_1$, $a_2$,..., $a_n$ ($0 \leq a_i \leq 1$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, output a single integer — the maximum number of inversions the array can have after performing at most one operation.

Note
For the first test case, the inversions are initially formed by the pairs of indices ($1, 2$), ($1, 4$), ($3, 4$), being a total of $3$, which already is the maximum possible.
For the second test case, the inversions are initially formed by the pairs of indices ($2, 3$), ($2, 4$), ($2, 6$), ($5, 6$), being a total of four. But, by flipping the first element, the array becomes ${1, 1, 0, 0, 1, 0}$, which has the inversions formed by the pairs of indices ($1, 3$), ($1, 4$), ($1, 6$), ($2, 3$), ($2, 4$), ($2, 6$), ($5, 6$) which total to $7$ inversions which is the maximum possible.


---

## 1762B (rating 1100)
**Title:** Make Array Good
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

An array $b$ of $m$ positive integers is good if for all pairs $i$ and $j$ ($1 \leq i,j \leq m$), $\max(b_i,b_j)$ is divisible by $\min(b_i,b_j)$.
You are given an array $a$ of $n$ positive integers. You can perform the following operation:
Select an index $i$ ($1 \leq i \leq n$) and an integer $x$ ($0 \leq x \leq a_i$) and add $x$ to $a_i$, in other words, $a_i := a_i+x$.
After this operation, $a_i \leq 10^{18}$ should be satisfied.

You have to construct a sequence of at most $n$ operations that will make $a$ good. It can be proven that under the constraints of the problem, such a sequence of operations always exists.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ space-separated integers $a_1,a_2,\ldots,a_n$ ($1 \leq a_i \leq 10^9$) — representing the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test, output a single integer $p$ ($0 \leq p \leq n$) — denoting the number of operations in your solution.
In each of the following $p$ lines, output two space-separated integers — $i$ and $x$.
You do not need to minimize the number of operations. It can be proven that a solution always exists.

Note
In the first test case, array $a$ becomes $[5,5,5,5]$ after the operations. It is easy to see that $[5,5,5,5]$ is good.
In the second test case, array $a$ is already good.
In the third test case, after performing the operations, array $a$ becomes $[10,5,350,5,10]$, which is good.
In the fourth test case, after performing the operations, array $a$ becomes $[60,10,20]$, which is good.


---

## 1780B (rating 1100)
**Title:** GCD Partition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

While at Kira's house, Josuke saw a piece of paper on the table with a task written on it.
The task sounded as follows. There is an array $a$ of length $n$. On this array, do the following:
select an integer $k \gt 1$;
split the array into $k$ subsegments $^\dagger$;
calculate the sum in each of $k$ subsegments and write these sums to another array $b$ (where the sum of the subsegment $(l, r)$ is ${\sum_{j = l}^{r}a_j}$);
the final score of such a split will be $\gcd(b_1, b_2, \ldots, b_k)^\ddagger$.

The task is to find such a partition that the score is maximum possible. Josuke is interested in this task but is not strong in computer science. Help him to find the maximum possible score.
$^\dagger$ A division of an array into $k$ subsegments is $k$ pairs of numbers $(l_1, r_1), (l_2, r_2), \ldots, (l_k, r_k)$ such that $l_i \le r_i$ and for every $1 \le j \le k - 1$ $l_{j + 1} = r_j + 1$, also $l_1 = 1$ and $r_k = n$. These pairs represent the subsegments.
$^\ddagger$ $\gcd(b_1, b_2, \ldots, b_k)$ stands for the greatest common divisor (GCD) of the array $b$.

Input
The first line contains a single number $t$ ($1 \le t \le 10^4$) — the number of test cases.
For each test case, the first line contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line contains $n$ integers $a_1, a_2, a_3, \ldots, a_n$ ($1 \le a_i \le 10^9 $) — the array $a$ itself.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print a single integer — the maximum score for the optimal partition.

Note
In the first test case, you can choose $k = 2$ and split the array into subsegments $(1, 2)$ and $(3, 4)$.
Then the score of such a partition will be equal to $\gcd(a_1 + a_2, a_3 + a_4) = \gcd(2 + 2, 1 + 3) = \gcd(4, 4) = 4$.
In the fourth test case, you can choose $k = 3$ and split the array into subsegments $(1, 2), (3, 5), (6, 6)$.
The split score is $\gcd(1 + 2, 1 + 1 + 1, 3) = 3$.


---

## 1783B (rating 1100)
**Title:** Matrix of Differences
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For a square matrix of integers of size $n \times n$, let's define its beauty as follows: for each pair of side-adjacent elements $x$ and $y$, write out the number $|x-y|$, and then find the number of different numbers among them.
For example, for the matrix $\begin{pmatrix} 1 & 3\\ 4 & 2 \end{pmatrix}$ the numbers we consider are $|1-3|=2$, $|1-4|=3$, $|3-2|=1$ and $|4-2|=2$; there are $3$ different numbers among them ($2$, $3$ and $1$), which means that its beauty is equal to $3$.
You are given an integer $n$. You have to find a matrix of size $n \times n$, where each integer from $1$ to $n^2$ occurs exactly once, such that its beauty is the maximum possible among all such matrices.

Input
The first line contains a single integer $t$ ($1 \le t \le 49$) – the number of test cases.
The first (and only) line of each test case contains a single integer $n$ ($2 \le n \le 50$).

Output
For each test case, print $n$ rows of $n$ integers — a matrix of integers of size $n \times n$, where each number from $1$ to $n^2$ occurs exactly once, such that its beauty is the maximum possible among all such matrices. If there are multiple answers, print any of them.


---

## 1787B (rating 1100)
**Title:** Number Factorization
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an integer $n$.
Consider all pairs of integer arrays $a$ and $p$ of the same length such that $n = \prod a_i^{p_i}$ (i.e. $a_1^{p_1}\cdot a_2^{p_2}\cdot\ldots$) ($a_i \gt 1;p_i \gt 0$) and $a_i$ is the product of some (possibly one) distinct prime numbers.
For example, for $n = 28 = 2^2\cdot 7^1 = 4^1 \cdot 7^1$ the array pair $a = [2, 7]$, $p = [2, 1]$ is correct, but the pair of arrays $a = [4, 7]$, $p = [1, 1]$ is not, because $4=2^2$ is a product of non-distinct prime numbers.
Your task is to find the maximum value of $\sum a_i \cdot p_i$ (i.e. $a_1\cdot p_1 + a_2\cdot p_2 + \ldots$) over all possible pairs of arrays $a$ and $p$. Note that you do not need to minimize or maximize the length of the arrays.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Each test case contains only one integer $n$ ($2 \le n \le 10^9$).

Output
For each test case, print the maximum value of $\sum a_i \cdot p_i$.

Note
In the first test case, $100 = 10^2$ so that $a = [10]$, $p = [2]$ when $\sum a_i \cdot p_i$ hits the maximum value $10\cdot 2 = 20$. Also, $a = [100]$, $p = [1]$ does not work since $100$ is not made of distinct prime factors.
In the second test case, we can consider $10$ as $10^1$, so $a = [10]$, $p = [1]$. Notice that when $10 = 2^1\cdot 5^1$, $\sum a_i \cdot p_i = 7$.


---

## 1788B (rating 1100)
**Title:** Sum of Two Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The sum of digits of a non-negative integer $a$ is the result of summing up its digits together when written in the decimal system. For example, the sum of digits of $123$ is $6$ and the sum of digits of $10$ is $1$. In a formal way, the sum of digits of $\displaystyle a=\sum_{i=0}^{\infty} a_i \cdot 10^i$, where $0 \leq a_i \leq 9$, is defined as $\displaystyle\sum_{i=0}^{\infty}{a_i}$.
Given an integer $n$, find two non-negative integers $x$ and $y$ which satisfy the following conditions.
$x+y=n$, and
the sum of digits of $x$ and the sum of digits of $y$ differ by at most $1$.

It can be shown that such $x$ and $y$ always exist.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$).
Each test case consists of a single integer $n$ ($1 \leq n \leq 10^9$)

Output
For each test case, print two integers $x$ and $y$.
If there are multiple answers, print any.

Note
In the second test case, the sum of digits of $67$ and the sum of digits of $94$ are both $13$.
In the third test case, the sum of digits of $60$ is $6$, and the sum of digits of $7$ is $7$.


---

## 1791E (rating 1100)
**Title:** Negatives and Positives
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a$ consisting of $n$ elements, find the maximum possible sum the array can have after performing the following operation any number of times:
Choose $2$ adjacent elements and flip both of their signs. In other words choose an index $i$ such that $1 \leq i \leq n - 1$ and assign $a_i = -a_i$ and $a_{i+1} = -a_{i+1}$.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The descriptions of the test cases follow.
The first line of each test case contains an integer $n$ ($2 \leq n \leq 2\cdot10^5$) — the length of the array.
The following line contains $n$ space-separated integers $a_1,a_2,\dots,a_n$ ($-10^9 \leq a_i \leq 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, output the maximum possible sum the array can have after performing the described operation any number of times.

Note
For the first test case, by performing the operation on the first two elements, we can change the array from $[-1, -1, -1]$ to $[1, 1, -1]$, and it can be proven this array obtains the maximum possible sum which is $1 + 1 + (-1) = 1$.
For the second test case, by performing the operation on $-5$ and $0$, we change the array from $[1, 5, -5, 0, 2]$ to $[1, 5, -(-5), -0, 2] = [1, 5, 5, 0, 2]$, which has the maximum sum since all elements are non-negative. So, the answer is $1 + 5 + 5 + 0 + 2 = 13$.
For the third test case, the array already contains only positive numbers, so performing operations is unnecessary. The answer is just the sum of the whole array, which is $1 + 2 + 3 = 6$.


---

## 1791G1 (rating 1100)
**Title:** Teleporters (Easy Version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between the easy and hard versions are the locations you can teleport to.
Consider the points $0, 1, \dots, n$ on the number line. There is a teleporter located on each of the points $1, 2, \dots, n$. At point $i$, you can do the following:
Move left one unit: it costs $1$ coin.
Move right one unit: it costs $1$ coin.
Use a teleporter at point $i$, if it exists: it costs $a_i$ coins. As a result, you teleport to point $0$. Once you use a teleporter, you can't use it again.

You have $c$ coins, and you start at point $0$. What's the most number of teleporters you can use?

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The descriptions of the test cases follow.
The first line of each test case contains two integers $n$ and $c$ ($1 \leq n \leq 2\cdot10^5$; $1 \leq c \leq 10^9$) — the length of the array and the number of coins you have respectively.
The following line contains $n$ space-separated integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^9$) — the costs to use the teleporters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, output the maximum number of teleporters you can use.

Note
In the first test case, you can move one unit to the right, use the teleporter at index $1$ and teleport to point $0$, move two units to the right and use the teleporter at index $2$. You are left with $6-1-1-2-1 = 1$ coins you don't have enough coins to use another teleporter. You have used two teleporters, so the answer is two.
In the second test case, you go four units to the right and use the teleporter to go to $0$, then go six units right and use the teleporter at index $6$ to go to $0$. The total cost will be $4+6+6+4 = 20$. You are left with $12$ coins, but it is not enough to reach any other teleporter and use it so the answer is $2$.
In the third test case, you don't have enough coins to use any teleporter, so the answer is zero.


---

## 1793B (rating 1100)
**Title:** Fedya and Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

For his birthday recently Fedya was given an array $a$ of $n$ integers arranged in a circle, For each pair of neighboring numbers ($a_1$ and $a_2$, $a_2$ and $a_3$, $\ldots$, $a_{n - 1}$ and $a_n$, $a_n$ and $a_1$) the absolute difference between them is equal to $1$.
Let's call a local maximum an element, which is greater than both of its neighboring elements. Also call a local minimum an element, which is less than both of its neighboring elements. Note, that elements $a_1$ and $a_n$ are neighboring elements.
Unfortunately, Fedya lost an array, but he remembered in it the sum of local maximums $x$ and the sum of local minimums $y$.
Given $x$ and $y$, help Fedya find any matching array of minimum length.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). Description of the test cases follows.
Each line of each test case contain two integers $x$ and $y$ ($-10^{9} \le y \lt x \le 10^{9}$) — the sum of local maximums and the sum of local minimums, respectively.

Output
For each test case, in the first line print one integer $n$ — the minimum length of matching arrays.
In the second line print $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^{9} \leqslant a_i \leqslant 10^{9}$) — the array elements such that the the absolute difference between each pair of neighboring is equal to $1$.
If there are multiple solutions, print any of them.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^{5}$.

Note
In the first test case, the local maximums are the numbers at $3, 7$ and $10$ positions, and the local minimums are the numbers at $1, 6$ and $8$ positions. $x = a_3 + a_7 + a_{10} = 2 + 0 + 1 = 3$, $y = a_1 + a_6 + a_8 = 0 + (-1) + (-1) = -2$.
In the second test case, the local maximums are the numbers at $2$ and $10$ positions, and the local minimums are the numbers at $1$ and $3$ positions. $x = a_2 + a_{10} = -1 + 5 = 4$, $y = a_1 + a_3 = -2 + (-2) = -4$.
In the third test case, the local maximums are the numbers at $1$ and $5$ positions, and the local minimums are the numbers at $3$ and $6$ positions.


---

## 1797B (rating 1100)
**Title:** Li Hua and Pattern
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Li Hua has a pattern of size $n\times n$, each cell is either blue or red. He can perform exactly $k$ operations. In each operation, he chooses a cell and changes its color from red to blue or from blue to red. Each cell can be chosen as many times as he wants. Is it possible to make the pattern, that matches its rotation by $180^{\circ}$?
Suppose you were Li Hua, please solve this problem.

Input
The first line contains the single integer $t$ ($1 \le t \le 100$) — the number of test cases.
The first line of each test case contains two integers $n,k$ ($1\le n\le 10^3,0\le k \le 10^9$) — the size of the pattern and the number of operations.
Each of next $n$ lines contains $n$ integers $a_{i,j}$ ($a_{i,j}\in\{0,1\}$) — the initial color of the cell, $0$ for blue and $1$ for red.
It's guaranteed that sum of $n$ over all test cases does not exceed $10^3$.

Output
For each set of input, print "YES" if it's possible to make the pattern, that matches its rotation by $180^{\circ}$ after applying exactly $k$ of operations, and "NO" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In test case 1, you can't perform any operation. The pattern after rotation is on the right.
[img][img] In test case 2, you can perform operations on $(2,1),(3,2),(3,4)$. The pattern after operations is in the middle and the pattern after rotation is on the right.
[img][img][img]


---

## 1800C2 (rating 1100)
**Title:** Powering the Hero (hard version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is a hard version of the problem. It differs from the easy one only by constraints on $n$ and $t$.
There is a deck of $n$ cards, each of which is characterized by its power. There are two types of cards:
a hero card, the power of such a card is always equal to $0$;
a bonus card, the power of such a card is always positive.

You can do the following with the deck:
take a card from the top of the deck;
if this card is a bonus card, you can put it on top of your bonus deck or discard;
if this card is a hero card, then the power of the top card from your bonus deck is added to his power (if it is not empty), after that the hero is added to your army, and the used bonus discards.

Your task is to use such actions to gather an army with the maximum possible total power.

Input
The first line of input data contains single integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of cards in the deck.
The second line of each test case contains $n$ integers $s_1, s_2, \dots, s_n$ ($0 \le s_i \le 10^9$) — card powers in top-down order.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
Output $t$ numbers, each of which is the answer to the corresponding test case — the maximum possible total power of the army that can be achieved.

Note
In the first sample, you can take bonuses $1$ and $2$. Both hero cards will receive $3$ power. If you take all the bonuses, one of them will remain unused.
In the second sample, the hero's card on top of the deck cannot be powered up, and the rest can be powered up with $2$ and $3$ bonuses and get $6$ total power.
In the fourth sample, you can take bonuses $1$, $2$, $3$, $5$ and skip the bonus $6$, then the hero $4$ will be enhanced with a bonus $3$ by $5$, and the hero $7$ with a bonus $5$ by $4$. $4+5=9$.


---

## 1807G1 (rating 1100)
**Title:** Subsequence Addition (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between the two versions is that in this version, the constraints are lower.
Initially, array $a$ contains just the number $1$. You can perform several operations in order to change the array. In an operation, you can select some subsequence$^{\dagger}$ of $a$ and add into $a$ an element equal to the sum of all elements of the subsequence.
You are given a final array $c$. Check if $c$ can be obtained from the initial array $a$ by performing some number (possibly 0) of operations on the initial array.
$^{\dagger}$ A sequence $b$ is a subsequence of a sequence $a$ if $b$ can be obtained from $a$ by the deletion of several (possibly zero, but not all) elements. In other words, select $k$ ($1 \leq k \leq |a|$) distinct indices $i_1, i_2, \dots, i_k$ and insert anywhere into $a$ a new element with the value equal to $a_{i_1} + a_{i_2} + \dots + a_{i_k}$.

Input
The first line of the input contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 5000$) — the number of elements the final array $c$ should have.
The second line of each test case contains $n$ space-separated integers $c_i$ ($1 \leq c_i \leq 5000$) — the elements of the final array $c$ that should be obtained from the initial array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each test case, output "YES" (without quotes) if such a sequence of operations exists, and "NO" (without quotes) otherwise.
You can output the answer in any case (for example, the strings "yEs", "yes", "Yes" and "YES" will be recognized as a positive answer).

Note
For the first test case, the initial array $a$ is already equal to $[1]$, so the answer is "YES".
For the second test case, performing any amount of operations will change $a$ to an array of size at least two which doesn't only have the element $2$, thus obtaining the array $[2]$ is impossible and the answer is "NO".
For the third test case, we can perform the following operations in order to obtain the final given array $c$:
Initially, $a = [1]$.
By choosing the subsequence $[1]$, and inserting $1$ in the array, $a$ changes to $[1, 1]$.
By choosing the subsequence $[1, 1]$, and inserting $1+1=2$ in the middle of the array, $a$ changes to $[1, 2, 1]$.
By choosing the subsequence $[1, 2]$, and inserting $1+2=3$ after the first $1$ of the array, $a$ changes to $[1, 3, 2, 1]$.
By choosing the subsequence $[1, 3, 1]$ and inserting $1+3+1=5$ at the beginning of the array, $a$ changes to $[5, 1, 3, 2, 1]$ (which is the array we needed to obtain).


---

## 1807G2 (rating 1100)
**Title:** Subsequence Addition (Hard Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between the two versions is that in this version, the constraints are higher.
Initially, array $a$ contains just the number $1$. You can perform several operations in order to change the array. In an operation, you can select some subsequence$^{\dagger}$ of $a$ and add into $a$ an element equal to the sum of all elements of the subsequence.
You are given a final array $c$. Check if $c$ can be obtained from the initial array $a$ by performing some number (possibly 0) of operations on the initial array.
$^{\dagger}$ A sequence $b$ is a subsequence of a sequence $a$ if $b$ can be obtained from $a$ by the deletion of several (possibly zero, but not all) elements. In other words, select $k$ ($1 \leq k \leq |a|$) distinct indices $i_1, i_2, \dots, i_k$ and insert anywhere into $a$ a new element with the value equal to $a_{i_1} + a_{i_2} + \dots + a_{i_k}$.

Input
The first line of the input contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the number of elements the final array $c$ should have.
The second line of each test case contains $n$ space-separated integers $c_i$ ($1 \leq c_i \leq 2 \cdot 10^5$) — the elements of the final array $c$ that should be obtained from the initial array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" (without quotes) if such a sequence of operations exists, and "NO" (without quotes) otherwise.
You can output the answer in any case (for example, the strings "yEs", "yes", "Yes" and "YES" will be recognized as a positive answer).

Note
For the first test case, the initial array $a$ is already equal to $[1]$, so the answer is "YES".
For the second test case, performing any amount of operations will change $a$ to an array of size at least two which doesn't only have the element $2$, thus obtaining the array $[2]$ is impossible and the answer is "NO".
For the third test case, we can perform the following operations in order to obtain the final given array $c$:
Initially, $a = [1]$.
By choosing the subsequence $[1]$, and inserting $1$ in the array, $a$ changes to $[1, 1]$.
By choosing the subsequence $[1, 1]$, and inserting $1+1=2$ in the middle of the array, $a$ changes to $[1, 2, 1]$.
By choosing the subsequence $[1, 2]$, and inserting $1+2=3$ after the first $1$ of the array, $a$ changes to $[1, 3, 2, 1]$.
By choosing the subsequence $[1, 3, 1]$ and inserting $1+3+1=5$ at the beginning of the array, $a$ changes to $[5, 1, 3, 2, 1]$ (which is the array we needed to obtain).


---

## 1811C (rating 1100)
**Title:** Restore the Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Kristina had an array $a$ of length $n$ consisting of non-negative integers.
She built a new array $b$ of length $n-1$, such that $b_i = \max(a_i, a_{i+1})$ ($1 \le i \le n-1$).
For example, suppose Kristina had an array $a$ = [$3, 0, 4, 0, 5$] of length $5$. Then she did the following:
Calculated $b_1 = \max(a_1, a_2) = \max(3, 0) = 3$;
Calculated $b_2 = \max(a_2, a_3) = \max(0, 4) = 4$;
Calculated $b_3 = \max(a_3, a_4) = \max(4, 0) = 4$;
Calculated $b_4 = \max(a_4, a_5) = \max(0, 5) = 5$.

As a result, she got an array $b$ = [$3, 4, 4, 5$] of length $4$.You only know the array $b$. Find any matching array $a$ that Kristina may have originally had.

Input
The first line of input data contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The description of the test cases follows.
The first line of each test case contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of elements in the array $a$ that Kristina originally had.
The second line of each test case contains exactly $n-1$ non-negative integer — elements of array $b$ ($0 \le b_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$, and that array $b$ was built correctly from some array $a$.

Output
For each test case on a separate line, print exactly $n$ non-negative integers — the elements of the array $a$ that Kristina originally had.
If there are several possible answers — output any of them.

Note
The first test case is explained in the problem statement.
In the second test case, we can get array $b$ = [$2, 2, 1$] from the array $a$ = [$2, 2, 1, 1$]:
$b_1 = \max(a_1, a_2) = \max(2, 2) = 2$;
$b_2 = \max(a_2, a_3) = \max(2, 1) = 2$;
$b_3 = \max(a_3, a_4) = \max(1, 1) = 1$.

In the third test case, all elements of the array $b$ are zeros. Since each $b_i$ is the maximum of two adjacent elements of array $a$, array $a$ can only consist entirely of zeros.
In the fourth test case, we can get array $b$ = [$0, 3, 4, 4, 3$] from the array $a$ = [$0, 0, 3, 4, 3, 3$] :
$b_1 = \max(a_1, a_2) = \max(0, 0) = 0$;
$b_2 = \max(a_2, a_3) = \max(0, 3) = 3$;
$b_3 = \max(a_3, a_4) = \max(3, 4) = 4$;
$b_4 = \max(a_4, a_5) = \max(4, 3) = 4$;
$b_5 = \max(a_5, a_6) = \max(3, 3) = 3$.


---

## 1820B (rating 1100)
**Title:** JoJo's Incredible Adventures
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Did you think there was going to be a JoJo legend here? But no, that was me, Dio!
Given a binary string $s$ of length $n$, consisting of characters 0 and 1. Let's build a square table of size $n \times n$, consisting of 0 and 1 characters as follows.
In the first row of the table write the original string $s$. In the second row of the table write cyclic shift of the string $s$ by one to the right. In the third row of the table, write the cyclic shift of line $s$ by two to the right. And so on. Thus, the row with number $k$ will contain a cyclic shift of string $s$ by $k$ to the right. The rows are numbered from $0$ to $n - 1$ top-to-bottom.
In the resulting table we need to find the rectangle consisting only of ones that has the largest area.
We call a rectangle the set of all cells $(i, j)$ in the table, such that $x_1 \le i \le x_2$ and $y_1 \le j \le y_2$ for some integers $0 \le x_1 \le x_2 \lt n$ and $0 \le y_1 \le y_2 \lt n$.
Recall that the cyclic shift of string $s$ by $k$ to the right is the string $s_{n-k+1} \ldots s_n s_1 s_2 \ldots s_{n-k}$. For example, the cyclic shift of the string "01011" by $0$ to the right is the string itself "01011", its cyclic shift by $3$ to the right is the string "01101".

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. The description of test cases follows.
The first and the only line of each test case contains a single binary string $s$ ($1 \le \lvert s \rvert \le 2 \cdot 10^5$), consisting of characters 0 and 1.
It is guaranteed that the sum of string lengths $|s|$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the maximum area of a rectangle consisting only of ones. If there is no such rectangle, output $0$.

Note
In the first test case, there is a table $1 \times 1$ consisting of a single character 0, so there are no rectangles consisting of ones, and the answer is $0$.
In the second test case, there is a table $1 \times 1$, consisting of a single character 1, so the answer is $1$.
In the third test case, there is a table:
101110011 In the fourth test case, there is a table:
011110001111100111110011111001111100 In the fifth test case, there is a table:
101010010101101010010101101010010101 Rectangles with maximum area are shown in bold.


---

## 1821B (rating 1100)
**Title:** Sort the Subarray
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Monocarp had an array $a$ consisting of $n$ integers. He has decided to choose two integers $l$ and $r$ such that $1 \le l \le r \le n$, and then sort the subarray $a[l..r]$ (the subarray $a[l..r]$ is the part of the array $a$ containing the elements $a_l, a_{l+1}, a_{l+2}, \dots, a_{r-1}, a_r$) in non-descending order. After sorting the subarray, Monocarp has obtained a new array, which we denote as $a'$.
For example, if $a = [6, 7, 3, 4, 4, 6, 5]$, and Monocarp has chosen $l = 2, r = 5$, then $a' = [6, 3, 4, 4, 7, 6, 5]$.
You are given the arrays $a$ and $a'$. Find the integers $l$ and $r$ that Monocarp could have chosen. If there are multiple pairs of values $(l, r)$, find the one which corresponds to the longest subarray.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of three lines:
the first line contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$);
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$);
the third line contains $n$ integers $a'_1, a'_2, \dots, a'_n$ ($1 \le a'_i \le n$).

Additional constraints on the input:
the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$;
it is possible to obtain the array $a'$ by sorting one subarray of $a$;
$a' \ne a$ (there exists at least one position in which these two arrays are different).

Output
For each test case, print two integers — the values of $l$ and $r$ ($1 \le l \le r \le n$). If there are multiple answers, print the values that correspond to the longest subarray. If there are still multiple answers, print any of them.


---

## 1826B (rating 1100)
**Title:** Lunatic Never Content
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have an array $a$ of $n$ non-negative integers. Let's define $f(a, x) = [a_1 \bmod x, a_2 \bmod x, \dots, a_n \bmod x]$ for some positive integer $x$. Find the biggest $x$, such that $f(a, x)$ is a palindrome.
Here, $a \bmod x$ is the remainder of the integer division of $a$ by $x$.
An array is a palindrome if it reads the same backward as forward. More formally, an array $a$ of length $n$ is a palindrome if for every $i$ ($1 \leq i \leq n$) $a_i = a_{n - i + 1}$.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^5$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$).
The second line of each test case contains $n$ integers $a_i$ ($0 \leq a_i \leq 10^9$).
It's guaranteed that the sum of all $n$ does not exceed $10^5$.

Output
For each test case output the biggest $x$, such that $f(a, x)$ is a palindrome. If $x$ can be infinitely large, output $0$ instead.

Note
In the first example, $f(a, x = 1) = [0, 0]$ which is a palindrome.
In the second example, $f(a, x = 2) = [1, 0, 1, 0, 0, 1, 0, 1]$ which is a palindrome.
It can be proven that in the first two examples, no larger $x$ satisfies the condition.
In the third example, $f(a, x) = [0]$ for any $x$, so we can choose it infinitely large, so the answer is $0$.


---

## 1827A (rating 1100)
**Title:** Counting Orders
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two arrays $a$ and $b$ each consisting of $n$ integers. All elements of $a$ are pairwise distinct.
Find the number of ways to reorder $a$ such that $a_i \gt b_i$ for all $1 \le i \le n$, modulo $10^9 + 7$.
Two ways of reordering are considered different if the resulting arrays are different.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^{5}$) — the length of the array $a$ and $b$.
The second line of each test case contains $n$ distinct integers $a_1$, $a_2$, $\ldots$, $a_n$ ($1 \le a_i \le 10^9$) — the array $a$. It is guaranteed that all elements of $a$ are pairwise distinct.
The second line of each test case contains $n$ integers $b_1$, $b_2$, $\ldots$, $b_n$ ($1 \le b_i \le 10^9$) — the array $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, output the number of ways to reorder array $a$ such that $a_i \gt b_i$ for all $1 \le i \le n$, modulo $10^9 + 7$.


---

## 1829E (rating 1100)
**Title:** The Lakes
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an $n \times m$ grid $a$ of non-negative integers. The value $a_{i,j}$ represents the depth of water at the $i$-th row and $j$-th column.
A lake is a set of cells such that:
each cell in the set has $a_{i,j} \gt 0$, and
there exists a path between any pair of cells in the lake by going up, down, left, or right a number of times and without stepping on a cell with $a_{i,j} = 0$.

The volume of a lake is the sum of depths of all the cells in the lake.
Find the largest volume of a lake in the grid.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two integers $n, m$ ($1 \leq n, m \leq 1000$) — the number of rows and columns of the grid, respectively.
Then $n$ lines follow each with $m$ integers $a_{i,j}$ ($0 \leq a_{i,j} \leq 1000$) — the depth of the water at each cell.
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $10^6$.

Output
For each test case, output a single integer — the largest volume of a lake in the grid.


---

## 1832B (rating 1100)
**Title:** Maximum Sum
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$, where all elements are different.
You have to perform exactly $k$ operations with it. During each operation, you do exactly one of the following two actions (you choose which to do yourself):
find two minimum elements in the array, and delete them;
find the maximum element in the array, and delete it.

You have to calculate the maximum possible sum of elements in the resulting array.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines:
the first line contains two integers $n$ and $k$ ($3 \le n \le 2 \cdot 10^5$; $1 \le k \le 99999$; $2k \lt n$) — the number of elements and operations, respectively.
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$; all $a_i$ are different) — the elements of the array.

Additional constraint on the input: the sum of $n$ does not exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the maximum possible sum of elements in the resulting array.

Note
In the first testcase, applying the first operation produces the following outcome:
two minimums are $1$ and $2$; removing them leaves the array as $[5, 10, 6]$, with sum $21$;
a maximum is $10$; removing it leaves the array as $[2, 5, 1, 6]$, with sum $14$.

$21$ is the best answer.
In the second testcase, it's optimal to first erase two minimums, then a maximum.


---

## 1836B (rating 1100)
**Title:** Astrophysicists
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In many, many years, far, far away, there will be a launch of the first flight to Mars. To celebrate the success, $n$ astrophysicists working on the project will be given bonuses of a total value of $k$ gold coins.
You have to distribute the money among the astrophysicists, and to make it easier, you have to assign bonuses in silver coins. Each gold coin is worth $g$ silver coins, so you have to distribute all $k \cdot g$ silver coins among $n$ people.
Unfortunately, the company has some financial troubles right now. Therefore, instead of paying the number of silver coins written on the bonus, they decided to round this amount to the nearest integer number of gold coins.
The rounding procedure is as follows. If an astrophysicist has bonus equal to $x$ silver coins, and we denote $r = x \bmod g$, then:
If $r \geq \lceil \frac{g}{2} \rceil$, the astrophysicist receives $x + (g - r)$ silver coins;
Otherwise, an astrophysicists receives $x - r$ silver coins.

Note that due to rounding, the total sum of actually paid money is not, in general, equal to $k \cdot g$ silver coins. The operation $a \bmod b$ denotes the remainder of the division of $a$ by $b$. Sum of values before rounding has to be equal to $k \cdot g$ silver coins, but some workers can be assigned $0$ silver coins.You aim to distribute the bonuses so that the company saves as many silver coins due to rounding as possible. Please note that there is always a distribution in which the company spends no more than $k \cdot g$ silver coins.

Input
In the first line of input, there is one integer $t$ ($1 \leq t \leq 10^4$) denoting the number of test cases.
Each of the following $t$ lines describes one test case and contains three integers $n$, $k$, $g$ ($1 \le n \le 10^9$, $0 \le k \le 10^9$, $2 \le g \le 10^9$) — respectively the number of astrophysicists in the company, total number of gold coins to assign and the number of silver coins that one gold coin corresponds to.

Output
In a separate line for each test case, output a single integer — the maximum number of silver coins that could be saved due to rounding.

Note
In the first test case, one of the optimal assignments could be the following:
First person: $x = 30$ silver coins: company pays $0$, saves $30$ silver coins,
Second person: $x = 140$ silver coins: company pays $100$, saves $40$ silver coins,
Third person: $x = 130$ silver coins: company pays $100$, saves $30$ silver coins.

In the second test case, we could have the following assignment:
First person: $x = 8$ silver coins: company pays $14$, spends extra $6$ silver coins,
Second person: $x = 6$ silver coins: company pays $0$, saves $6$ silver coins.

If the bonuses are assigned to $7$ silver coins for both astrophysicists, then the company would have to pay an additional gold coin to cover the bonuses.


---

## 1838B (rating 1100)
**Title:** Minimize Permutation Subarrays
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation $p$ of size $n$. You want to minimize the number of subarrays of $p$ that are permutations. In order to do so, you must perform the following operation exactly once:
Select integers $i$, $j$, where $1 \le i, j \le n$, then
Swap $p_i$ and $p_j$.

For example, if $p = [5, 1, 4, 2, 3]$ and we choose $i = 2$, $j = 3$, the resulting array will be $[5, 4, 1, 2, 3]$. If instead we choose $i = j = 5$, the resulting array will be $[5, 1, 4, 2, 3]$.
Which choice of $i$ and $j$ will minimize the number of subarrays that are permutations?
A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).
An array $a$ is a subarray of an array $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($3 \le n \le 2\cdot 10^5$) — the size of the permutation.
The next line of each test case contains $n$ integers $p_1, p_2, \ldots p_n$ ($1 \le p_i \le n$, all $p_i$ are distinct) — the elements of the permutation $p$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output two integers $i$ and $j$ ($1 \le i, j \le n$) — the indices to swap in $p$.
If there are multiple solutions, print any of them.

Note
For the first test case, there are four possible arrays after the swap:
If we swap $p_1$ and $p_2$, we get the array $[2, 1, 3]$, which has 3 subarrays that are permutations ($[1]$, $[2, 1]$, $[2, 1, 3]$).
If we swap $p_1$ and $p_3$, we get the array $[3, 2, 1]$, which has 3 subarrays that are permutations ($[1]$, $[2, 1]$, $[3, 2, 1]$).
If we swap $p_2$ and $p_3$, we get the array $[1, 3, 2]$, which has 2 subarrays that are permutations ($[1]$, $[1, 3, 2]$).
If we swap any element with itself, we get the array $[1, 2, 3]$, which has 3 subarrays that are permutations ($[1]$, $[1, 2]$, $[1, 2, 3]$).

So the best swap to make is positions $2$ and $3$.For the third sample case, after we swap elements at positions $2$ and $5$, the resulting array is $[1, 4, 2, 5, 3]$. The only subarrays that are permutations are $[1]$ and $[1, 4, 2, 5, 3]$. We can show that this is minimal.


---

## 1839B (rating 1100)
**Title:** Lamps
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have $n$ lamps, numbered by integers from $1$ to $n$. Each lamp $i$ has two integer parameters $a_i$ and $b_i$.
At each moment each lamp is in one of three states: it may be turned on, turned off, or broken.
Initially all lamps are turned off. In one operation you can select one lamp that is turned off and turn it on (you can't turn on broken lamps). You receive $b_i$ points for turning lamp $i$ on. The following happens after each performed operation:
Let's denote the number of lamps that are turned on as $x$ (broken lamps do not count). All lamps $i$ such that $a_i \le x$ simultaneously break, whether they were turned on or off.

Please note that broken lamps never count as turned on and that after a turned on lamp breaks, you still keep points received for turning it on.
You can perform an arbitrary number of operations.
Find the maximum number of points you can get.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of lamps.
Each of the next $n$ lines contains two integers $a_i$ and $b_i$ ($1 \le a_i \le n, 1 \le b_i \le 10^9$) — parameters of the $i$-th lamp.
It is guaranteed that sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the maximum number of points you can get.

Note
In first test case $n = 4$. One of ways to get the maximum number of points is as follows:
You turn lamp $4$ on and receive $b_4 = 13$ points.
The number of lamps that are turned on is $1$, so all lamps with $a_i \le 1$ (namely lamps $2$, $3$ and $4$) break. Lamp $4$ is no longer turned on, so the number of lamps that are turned becomes $0$.
The only lamp you can turn on is lamp $1$, as all other lamps are broken. You receive $b_1 = 2$ points for turning it on.
The number of lamps that are turned on is $1$. As $a_1 = 2$, lamp $1$ doesn't break.

Your receive $13 + 2 = 15$ points in total. It can be shown that this is the maximum number of points you can get, so the answer for the first test case is $15$.
In the second test case, one of the ways to get the maximum number of points is as follows:
On the first operation you turn on lamp $4$ and receive $2$ points. No lamps break after the first operation.
On the second operation you turn on lamp $3$ and receive $5$ points. After the second operation, there are $2$ lamps turned on. As $a_3 \le 2$, lamp $3$ breaks.
On the third operation, you turn on lamp $1$ and receive $4$ points.
On the fourth operation, you turn on lamp $5$ and receive $3$ points. After that there are $3$ lamps turned on: lamps $1$, $4$ and $5$. Lamps $1$, $2$, $4$ and $5$ simultaneously break, because for all of them $a_i \le 3$.

You receive $2 + 5 + 4 + 3 = 14$ points in total. It can be shown that this is the maximum number of points you can get.
In the third test case, one of the ways to get the maximum number of points is as follows:
Turn the lamp $3$ on and receive $4$ points. Lamps $1$ and $3$ break.
Turn the lamp $2$ on and receive $4$ points.
Turn the lamp $6$ on and receive $3$ points. Lamp $6$ breaks.
Turn the lamp $4$ on and receive $4$ points.
Turn the lamp $5$ on and receive $5$ points. Lamps $2$, $4$ and $5$ break.

You receive $4 + 4 + 3 + 4 + 5 = 20$ points in total. It can be shown that this is the maximum number of points you can get.


---

## 1840B (rating 1100)
**Title:** Binary Cafe
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Once upon a time, Toma found himself in a binary cafe. It is a very popular and unusual place.
The cafe offers visitors $k$ different delicious desserts. The desserts are numbered from $0$ to $k-1$. The cost of the $i$-th dessert is $2^i$ coins, because it is a binary cafe! Toma is willing to spend no more than $n$ coins on tasting desserts. At the same time, he is not interested in buying any dessert more than once, because one is enough to evaluate the taste.
In how many different ways can he buy several desserts (possibly zero) for tasting?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Then follows $t$ lines, each of which describes one test case.
Each test case is given on a single line and consists of two integers $n$ and $k$ ($1 \le n, k \le 10^9$) — the number of coins Toma is willing to spend and the number of desserts in the binary cafe.

Output
Output $t$ integers, the $i$-th of which should be equal to the answer for the $i$-th test case — the number of ways to buy desserts for tasting.

Note
Variants for 1st sample: {}, {1}
Variants for 2nd sample: {}, {1}
Variants for 3rd sample: {}, {1}, {2}
Variants for 4th sample: {}, {1}, {2}, {1, 2}


---

## 1842B (rating 1100)
**Title:** Tenzing and Books
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tenzing received $3n$ books from his fans. The books are arranged in $3$ stacks with $n$ books in each stack. Each book has a non-negative integer difficulty rating.
Tenzing wants to read some (possibly zero) books. At first, his knowledge is $0$.
To read the books, Tenzing will choose a non-empty stack, read the book on the top of the stack, and then discard the book. If Tenzing's knowledge is currently $u$, then his knowledge will become $u|v$ after reading a book with difficulty rating $v$. Here $|$ denotes the bitwise OR operation. Note that Tenzing can stop reading books whenever he wants.
Tenzing's favourite number is $x$. Can you help Tenzing check if it is possible for his knowledge to become $x$?

Input
Each test contains multiple test cases. The first line of input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains two integers $n$ and $x$ ($1 \leq n \leq 10^5$, $0 \leq x \leq 10^9$) — the number of books in each stack and Tenzing's favourite number.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($0 \leq a_i \leq 10^9$) — the difficulty rating of the books in the first stack, from top to bottom.
The third line of each test case contains $n$ integers $b_1,b_2,\ldots,b_n$ ($0 \leq b_i \leq 10^9$) — the difficulty rating of the books in the second stack, from top to bottom.
The fourth line of each test case contains $n$ integers $c_1,c_2,\ldots,c_n$ ($0 \leq c_i \leq 10^9$) — the difficulty rating of the books in the third stack, from top to bottom.
It is guaranteed that the sum of $n$ does not exceed $10^5$.

Output
For each test case, output "Yes" (without quotes) if Tenzing can make his knowledge equal to $x$, and "No" (without quotes) otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
For the first test case, Tenzing can read the following $4$ books:
read the book with difficulty rating $1$ on the top of the first stack. Tenzing's knowledge changes to $0|1=1$.
read the book with difficulty rating $1$ on the top of the third stack. Tenzing's knowledge changes to $1|1=1$.
read the book with difficulty rating $2$ on the top of the first stack. Tenzing's knowledge changes to $1|2=3$.
read the book with difficulty rating $5$ on the top of the second stack. Tenzing's knowledge changes to $3|5=7$.

After reading all books, Tenzing's knowledge is $7$.
For the third test case, Tenzing can read $0$ books to make his final knowledge equals to $0$.


---

## 1850E (rating 1100)
**Title:** Cardboard for Pictures
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mircea has $n$ pictures. The $i$-th picture is a square with a side length of $s_i$ centimeters.
He mounted each picture on a square piece of cardboard so that each picture has a border of $w$ centimeters of cardboard on all sides. In total, he used $c$ square centimeters of cardboard. Given the picture sizes and the value $c$, can you find the value of $w$?
[img] A picture of the first test case. Here $c = 50 = 5^2 + 4^2 + 3^2$, so $w=1$ is the answer. Please note that the piece of cardboard goes behind each picture, not just the border.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The first line of each test case contains two positive integers $n$ ($1 \leq n \leq 2 \cdot 10^5$) and $c$ ($1 \leq c \leq 10^{18}$) — the number of paintings, and the amount of used square centimeters of cardboard.
The second line of each test case contains $n$ space-separated integers $s_i$ ($1 \leq s_i \leq 10^4$) — the sizes of the paintings.
The sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.
Additional constraint on the input: Such an integer $w$ exists for each test case.
Please note, that some of the input for some test cases won't fit into 32-bit integer type, so you should use at least 64-bit integer type in your programming language (like long long for C++).

Output
For each test case, output a single integer — the value of $w$ ($w \geq 1$) which was used to use exactly $c$ squared centimeters of cardboard.

Note
The first test case is explained in the statement.
For the second test case, the chosen $w$ was $2$, thus the only cardboard covers an area of $c = (2 \cdot 2 + 6)^2 = 10^2 = 100$ squared centimeters.
For the third test case, the chosen $w$ was $4$, which obtains the covered area $c = (2 \cdot 4 + 2)^2 \times 5 = 10^2 \times 5 = 100 \times 5 = 500$ squared centimeters.


---

## 1857B (rating 1100)
**Title:** Maximum Rounding
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a natural number $x$. You can perform the following operation:
choose a positive integer $k$ and round $x$ to the $k$-th digit

Note that the positions are numbered from right to left, starting from zero. If the number has $k$ digits, it is considered that the digit at the $k$-th position is equal to $0$.
The rounding is done as follows:
if the digit at the $(k-1)$-th position is greater than or equal to $5$, then the digit at the $k$-th position is increased by $1$, otherwise the digit at the $k$-th position remains unchanged (mathematical rounding is used).

if before the operations the digit at the $k$-th position was $9$, and it should be increased by $1$, then we search for the least position $k'$ ($k' \gt k$), where the digit at the $k'$-th position is less than $9$ and add $1$ to the digit at the $k'$-th position. Then we assign $k=k'$.

after that, all digits which positions are less than $k$ are replaced with zeros.

Your task is to make $x$ as large as possible, if you can perform the operation as many times as you want.
For example, if $x$ is equal to $3451$, then if you choose consecutively:
$k=1$, then after the operation $x$ will become $3450$
$k=2$, then after the operation $x$ will become $3500$
$k=3$, then after the operation $x$ will become $4000$
$k=4$, then after the operation $x$ will become $0$

To maximize the answer, you need to choose $k=2$ first, and then $k=3$, then the number will become $4000$.
Input
The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases.
Each test case consists of positive integer $x$ with a length of up to $2 \cdot 10^5$. It is guaranteed that there are no leading zeros in the integer.
It is guaranteed that the sum of the lengths of all integers $x$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each set of input data, output the maximum possible value of $x$ after the operations. The number should not have leading zeros in its representation.

Note
In the first sample, it is better not to perform any operations.
In the second sample, you can perform one operation and obtain $10$.
In the third sample, you can choose $k=1$ or $k=2$. In both cases the answer will be $100$.


---

## 1862C (rating 1100)
**Title:** Flower City Fence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Anya lives in the Flower City. By order of the city mayor, she has to build a fence for herself.
The fence consists of $n$ planks, each with a height of $a_i$ meters. According to the order, the heights of the planks must not increase. In other words, it is true that $a_i \ge a_j$ for all $i \lt j$.
Anya became curious whether her fence is symmetrical with respect to the diagonal. In other words, will she get the same fence if she lays all the planks horizontally in the same order.
For example, for $n = 5$, $a = [5, 4, 3, 2, 1]$, the fence is symmetrical. Because if all the planks are laid horizontally, the fence will be $[5, 4, 3, 2, 1]$, as shown in the diagram.
[img] On the left is the fence $[5, 4, 3, 2, 1]$, on the right is the same fence laid horizontally
But for $n = 3$, $a = [4, 2, 1]$, the fence is not symmetrical. Because if all the planks are laid horizontally, the fence will be $[3, 2, 1, 1]$, as shown in the diagram.
[img] On the left is the fence $[4, 2, 1]$, on the right is the same fence laid horizontally
Help Anya and determine whether her fence is symmetrical.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The description of the test cases follows.
The first line of a test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the fence.
The second line of a test case contains $n$ integers $a_1 \ge a_2 \ge a_3 \ge \dots \ge a_n$ ($1 \le a_i \le 10^9$) — the heights of the planks.
The sum of the values of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" if the fence is symmetrical, otherwise output "NO".
You can output each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes" and "YES" will be accepted as a positive answer.

Note
In the first and second test cases of the example, the fence is symmetrical.
In the third test case of the example, the fence is not symmetrical. If the planks are laid horizontally, the fence will be $[3, 2, 1, 1]$.
In the fourth test case of the example, the fence is not symmetrical. If the planks are laid horizontally, the fence will be $[1, 1]$.
In the fifth and sixth test cases of the example, the fence is symmetrical.
In the seventh test case of the example, the fence is not symmetrical. If the planks are laid horizontally, the fence will be $[2, 1, 1, 1, 1, 1]$.


---

## 1863B (rating 1100)
**Title:** Split Sort
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation$^{\dagger}$ $p_1, p_2, \ldots, p_n$ of integers $1$ to $n$.
You can change the current permutation by applying the following operation several (possibly, zero) times:
choose some $x$ ($2 \le x \le n$);
create a new permutation by: first, writing down all elements of $p$ that are less than $x$, without changing their order;
second, writing down all elements of $p$ that are greater than or equal to $x$, without changing their order;

replace $p$ with the newly created permutation.

For example, if the permutation used to be $[6, 4, 3, 5, 2, 1]$ and you choose $x = 4$, then you will first write down $[3, 2, 1]$, then append this with $[6, 4, 5]$. So the initial permutation will be replaced by $[3, 2, 1, 6, 4, 5]$.
Find the minimum number of operations you need to achieve $p_i = i$ for $i = 1, 2, \ldots, n$. We can show that it is always possible to do so.
$^{\dagger}$ A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 100\,000$).
The second line of each test case contains $n$ integers $p_1, p_2, \ldots, p_n$ ($1 \le p_i \le n$). It is guaranteed that $p_1, p_2, \ldots, p_n$ is a permutation.
It is guaranteed that the sum of $n$ over all test cases does not exceed $100\,000$.

Output
For each test case, output the answer on a separate line.

Note
In the first test case, $n = 1$ and $p_1 = 1$, so there is nothing left to do.
In the second test case, we can choose $x = 2$ and we immediately obtain $p_1 = 1$, $p_2 = 2$.
In the third test case, we can achieve the minimum number of operations in the following way:
$x = 4$: $[6, 4, 3, 5, 2, 1] \rightarrow [3, 2, 1, 6, 4, 5]$;
$x = 6$: $[3, 2, 1, 6, 4, 5] \rightarrow [3, 2, 1, 4, 5, 6]$;
$x = 3$: $[3, 2, 1, 4, 5, 6] \rightarrow [2, 1, 3, 4, 5, 6]$;
$x = 2$: $[2, 1, 3, 4, 5, 6] \rightarrow [1, 2, 3, 4, 5, 6]$.


---

## 1863C (rating 1100)
**Title:** MEX Repetition
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1,a_2,\ldots, a_n$ of pairwise distinct integers from $0$ to $n$. Consider the following operation:
consecutively for each $i$ from $1$ to $n$ in this order, replace $a_i$ with $\operatorname{MEX}(a_1, a_2, \ldots, a_n)$.

Here $\operatorname{MEX}$ of a collection of integers $c_1, c_2, \ldots, c_m$ is defined as the smallest non-negative integer $x$ which does not occur in the collection $c$. For example, $\operatorname{MEX}(0, 2, 2, 1, 4) = 3$ and $\operatorname{MEX}(1, 2) = 0$.
Print the array after applying $k$ such operations.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1\le n\le 10^5$, $1\le k\le 10^9$).
The second line contains $n$ pairwise distinct integers $a_1,a_2,\ldots, a_n$ ($0\le a_i\le n$) representing the elements of the array before applying the operations.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print all $n$ elements of the array after applying $k$ operations.

Note
In the first test case, here is the entire process:
On the first operation, the array changes from $[1]$ to $[0]$, since $\operatorname{MEX}(1) = 0$.
On the second operation, the array changes from $[0]$ to $[1]$, since $\operatorname{MEX}(0) = 1$.

Thus, the array becomes $[1]$ after two operations.
In the second test case, the array changes as follows during one operation: $[{\mkern3mu\underline{\mkern-3mu {\bf 0}\mkern-3mu}\mkern3mu}, 1, 3] \rightarrow [2, {\mkern3mu\underline{\mkern-3mu {\bf 1}\mkern-3mu}\mkern3mu}, 3] \rightarrow [2, 0, {\mkern3mu\underline{\mkern-3mu {\bf 3}\mkern-3mu}\mkern3mu}] \rightarrow [2, 0, 1]$.
In the third test case, the array changes as follows during one operation: $[{\mkern3mu\underline{\mkern-3mu {\bf 0}\mkern-3mu}\mkern3mu}, 2] \rightarrow [1, {\mkern3mu\underline{\mkern-3mu {\bf 2}\mkern-3mu}\mkern3mu}] \rightarrow [1, 0]$. And during the second operation: $[{\mkern3mu\underline{\mkern-3mu {\bf 1}\mkern-3mu}\mkern3mu}, 0] \rightarrow [2, {\mkern3mu\underline{\mkern-3mu {\bf 0}\mkern-3mu}\mkern3mu}] \rightarrow [2, 1]$.


---

## 1864B (rating 1100)
**Title:** Swap and Reverse
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ of length $n$ consisting of lowercase English letters, and an integer $k$. In one step you can perform any one of the two operations below:
Pick an index $i$ ($1 \le i \le n - 2$) and swap $s_{i}$ and $s_{i+2}$.
Pick an index $i$ ($1 \le i \le n-k+1$) and reverse the order of letters formed by the range $[i,i+k-1]$ of the string. Formally, if the string currently is equal to $s_1\ldots s_{i-1}s_is_{i+1}\ldots s_{i+k-2}s_{i+k-1}s_{i+k}\ldots s_{n-1}s_n$, change it to $s_1\ldots s_{i-1}s_{i+k-1}s_{i+k-2}\ldots s_{i+1}s_is_{i+k}\ldots s_{n-1}s_n$.

You can make as many steps as you want (possibly, zero). Your task is to find the lexicographically smallest string you can obtain after some number of steps.
A string $a$ is lexicographically smaller than a string $b$ of the same length if and only if the following holds:
in the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \lt n \le 10^5$).
The second line of each test case contains the string $s$ of length $n$ consisting of lowercase English letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print the lexicographically smallest string after doing some (possibly, zero) steps.

Note
In the first test case, we can obtain the string "aimn" using the following operations:
Reverse the range $[3,4]$. The string turns into "niam".
Swap $s_1$ and $s_3$. The string turns into "ainm".
Reverse the range $[3,4]$. The string turns into "aimn".

It can be proven that we cannot obtain any string lexicographically smaller than "aimn". Therefore, "aimn" is the answer.
In the second test case, we can obtain the string "aandp" using the following operations:
Swap $s_3$ and $s_5$. The string turns into "paadn".
Swap $s_1$ and $s_3$. The string turns into "aapdn".
Swap $s_3$ and $s_5$. The string turns into "aandp".

It can be proven that we cannot obtain any string lexicographically smaller than "aandp". Therefore, "aandp" is the answer.


---

## 1867B (rating 1100)
**Title:** XOR Palindromes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary string $s$ of length $n$ (a string that consists only of $0$ and $1$). A number $x$ is good if there exists a binary string $l$ of length $n$, containing $x$ ones, such that if each symbol $s_i$ is replaced by $s_i \oplus l_i$ (where $\oplus$ denotes the bitwise XOR operation), then the string $s$ becomes a palindrome.
You need to output a binary string $t$ of length $n+1$, where $t_i$ ($0 \leq i \leq n$) is equal to $1$ if number $i$ is good, and $0$ otherwise.
A palindrome is a string that reads the same from left to right as from right to left. For example, 01010, 1111, 0110 are palindromes.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$).
The second line of each test case contains a binary string $s$ of length $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single line containing a binary string $t$ of length $n+1$ - the answer to the problem.

Note
Consider the first example.
$t_2 = 1$ because we can choose $l = $ 010100, then the string $s$ becomes 111111, which is a palindrome.
$t_4 = 1$ because we can choose $l = $ 101011.
It can be shown that for all other $i$, there is no answer, so the remaining symbols are $0$.


---

## 1869B (rating 1100)
**Title:** 2D Traveling
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Piggy lives on an infinite plane with the Cartesian coordinate system on it.
There are $n$ cities on the plane, numbered from $1$ to $n$, and the first $k$ cities are defined as major cities. The coordinates of the $i$-th city are $(x_i,y_i)$.
Piggy, as a well-experienced traveller, wants to have a relaxing trip after Zhongkao examination. Currently, he is in city $a$, and he wants to travel to city $b$ by air. You can fly between any two cities, and you can visit several cities in any order while travelling, but the final destination must be city $b$.
Because of active trade between major cities, it's possible to travel by plane between them for free. Formally, the price of an air ticket $f(i,j)$ between two cities $i$ and $j$ is defined as follows:
$$ f(i,j)= \begin{cases} 0, & \text{if cities }i \text{ and }j \text{ are both major cities} \\ |x_i-x_j|+|y_i-y_j|, & \text{otherwise} \end{cases} $$
Piggy doesn't want to save time, but he wants to save money. So you need to tell him the minimum value of the total cost of all air tickets if he can take any number of flights.

Input
The first line of input contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains four integers $n$, $k$, $a$ and $b$ ($2\le n\le 2\cdot 10^5$, $0\le k\le n$, $1\le a,b\le n$, $a\ne b$) — the number of cities, the number of major cities and the numbers of the starting and the ending cities.
Then $n$ lines follow, the $i$-th line contains two integers $x_i$ and $y_i$ ($-10^9\le x_i,y_i\le 10^9$) — the coordinates of the $i$-th city. The first $k$ lines describe major cities. It is guaranteed that all coordinates are pairwise distinct.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print a single integer — the minimum value of the total price of all air tickets.

Note
In the first test case:
[img] The major cities are marked red. The optimal way to choose the flights is: $3\rightarrow 1 \rightarrow 2 \rightarrow 5$, which will cost $3+0+1=4$. Note that the flight $1\rightarrow 2$ costs $0$, because both city $1$ and $2$ are major cities.
In the second test case, since there are only $2$ cities, the only way is to take a flight from city $1$ to $2$.
In the third test case, since city $2$ and $4$ are both major cities, Piggy can directly take a flight from city $2$ to $4$, which costs $0$.
In the fourth test case, Piggy can choose to take the following flights: $3\rightarrow 2\rightarrow 1$, and the cost is $11+11=22$.


---

## 1872C (rating 1100)
**Title:** Non-coprime Split
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $l \le r$. You need to find positive integers $a$ and $b$ such that the following conditions are simultaneously satisfied:
$l \le a + b \le r$
$\gcd(a, b) \neq 1$

or report that they do not exist.
$\gcd(a, b)$ denotes the greatest common divisor of numbers $a$ and $b$. For example, $\gcd(6, 9) = 3$, $\gcd(8, 9) = 1$, $\gcd(4, 2) = 2$.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 500$) — the number of test cases.
Then the descriptions of the test cases follow.
The only line of the description of each test case contains $2$ integers $l, r$ ($1 \le l \le r \le 10^7$).

Output
For each test case, output the integers $a, b$ that satisfy all the conditions on a separate line. If there is no answer, instead output a single number $-1$.
If there are multiple answers, you can output any of them.

Note
In the first test case, $11 \le 6 + 9 \le 15$, $\gcd(6, 9) = 3$, and all conditions are satisfied. Note that this is not the only possible answer, for example, $\{4, 10\}, \{5, 10\}, \{6, 6\}$ are also valid answers for this test case.
In the second test case, the only pairs $\{a, b\}$ that satisfy the condition $1 \le a + b \le 3$ are $\{1, 1\}, \{1, 2\}, \{2, 1\}$, but in each of these pairs $\gcd(a, b)$ equals $1$, so there is no answer.
In the third sample test, $\gcd(14, 4) = 2$.


---

## 1873E (rating 1100)
**Title:** Building an Aquarium
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You love fish, that's why you have decided to build an aquarium. You have a piece of coral made of $n$ columns, the $i$-th of which is $a_i$ units tall. Afterwards, you will build a tank around the coral as follows:
Pick an integer $h \geq 1$ — the height of the tank. Build walls of height $h$ on either side of the tank.
Then, fill the tank up with water so that the height of each column is $h$, unless the coral is taller than $h$; then no water should be added to this column.

For example, with $a=[3,1,2,4,6,2,5]$ and a height of $h=4$, you will end up using a total of $w=8$ units of water, as shown. [img] You can use at most $x$ units of water to fill up the tank, but you want to build the biggest tank possible. What is the largest value of $h$ you can select?
Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two positive integers $n$ and $x$ ($1 \leq n \leq 2 \cdot 10^5$; $1 \leq x \leq 10^9$) — the number of columns of the coral and the maximum amount of water you can use.
The second line of each test case contains $n$ space-separated integers $a_i$ ($1 \leq a_i \leq 10^9$) — the heights of the coral.
The sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output a single positive integer $h$ ($h \geq 1$) — the maximum height the tank can have, so you need at most $x$ units of water to fill up the tank.
We have a proof that under these constraints, such a value of $h$ always exists.

Note
The first test case is pictured in the statement. With $h=4$ we need $8$ units of water, but if $h$ is increased to $5$ we need $13$ units of water, which is more than $x=9$. So $h=4$ is optimal.
In the second test case, we can pick $h=4$ and add $3$ units to each column, using a total of $9$ units of water. It can be shown that this is optimal.
In the third test case, we can pick $h=2$ and use all of our water, so it is optimal.


---

## 1884B (rating 1100)
**Title:** Haunted House
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a number in binary representation consisting of exactly $n$ bits, possibly, with leading zeroes. For example, for $n = 5$ the number $6$ will be given as $00110$, and for $n = 4$ the number $9$ will be given as $1001$.
Let's fix some integer $i$ such that $1 \le i \le n$. In one operation you can swap any two adjacent bits in the binary representation. Your goal is to find the smallest number of operations you are required to perform to make the number divisible by $2^i$, or say that it is impossible.
Please note that for each $1 \le i \le n$ you are solving the problem independently.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 10^5$) — the length of the binary representation of the number.
The second line of each test case contains a string of length $n$, consisting of $0$ and $1$, — the binary representation of the number.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, for each $1 \le i \le n$ output the smallest number of operations required to make the number divisible by $2^i$, or output $-1$ if it is impossible.

Note
In the first test case, we cannot swap any elements, and the number $1$ is not divisible by $2$.
In the second test case, the initial number is $1$. It is not divisible by $2$, but if we perform the operation, then we obtain the number with binary representation $10$, which is equal to $2$ in decimal representation, thus, it is divisible by $2$. But this number is not divisible by $4$ and we cannot obtain any other number using the operations.
In the third test case, the initial number is $2$. For $i = 1$ we do not have to perform any operations since the initial number is divisible by $2$. For $i = 2$ we can perform one operation swapping the first two bits (we would obtain $100$ in binary representation, which corresponds to number $4$). There is no answer for $i = 3$.


---

## 1891B (rating 1100)
**Title:** Deja Vu
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$, consisting of positive integers, and an array $x$ of length $q$, also consisting of positive integers.
There are $q$ modification. On the $i$-th modification ($1 \leq i \leq q$), for each $j$ ($1 \leq j \leq n$), such that $a_j$ is divisible by $2^{x_i}$, you add $2^{x_i-1}$ to $a_j$. Note that $x_i$ ($1 \leq x_i \leq 30$) is a positive integer not exceeding 30.
After all modification queries, you need to output the final array.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $q$ ($1 \leq n, q \leq 10^5$) —the length of the array $a$ and the number of queries respectively.
The second line of each test case contains $n$ integers $a_1, a_2, a_3, \ldots, a_n$ — the elements of the array $a$ ($1 \leq a_i \leq 10^9$).
The third line of each test case contains $q$ integers $x_1, x_2, x_3, \ldots, x_q$ — the elements of the array $x$ ($1 \leq x_i \leq 30$), which are the modification queries.
It is guaranteed that the sum of $n$ and the sum of $q$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the array after all of the modification queries.

Note
In the first test case, the first query will add $2$ to the integers in positions $4$ and $5$. After this addition, the array would be $[1, 2, 3, 6, 6]$. Other operations will not modify the array.
In the second test case, the first modification query does not change the array. The second modification query will add $8$ to the integer in position $5$, so that the array would look like this: $[7, 8, 12, 36, 56, 6, 3]$. The third modification query will add $2$ to the integers in positions $2, 3$, $4$ and $5$. The array would then look like this: $[7, 10, 14, 38, 58, 6, 3]$.


---

## 1899B (rating 1100)
**Title:** 250 Thousand Tons of TNT
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alex is participating in the filming of another video of BrMeast, and BrMeast asked Alex to prepare 250 thousand tons of TNT, but Alex didn't hear him well, so he prepared $n$ boxes and arranged them in a row waiting for trucks. The $i$-th box from the left weighs $a_i$ tons.
All trucks that Alex is going to use hold the same number of boxes, denoted by $k$. Loading happens the following way:
The first $k$ boxes goes to the first truck,
The second $k$ boxes goes to the second truck,
$\dotsb$
The last $k$ boxes goes to the $\frac{n}{k}$-th truck.

Upon loading is completed, each truck must have exactly $k$ boxes. In other words, if at some point it is not possible to load exactly $k$ boxes into the truck, then the loading option with that $k$ is not possible.
Alex hates justice, so he wants the maximum absolute difference between the total weights of two trucks to be as great as possible. If there is only one truck, this value is $0$.
Alex has quite a lot of connections, so for every $1 \leq k \leq n$, he can find a company such that each of its trucks can hold exactly $k$ boxes. Print the maximum absolute difference between the total weights of any two trucks.

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains one integer $n$ ($1 \leq n \leq 150\,000$) — the number of boxes.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^9$) — the weights of the boxes.
It is guaranteed that the sum of $n$ for all test cases does not exceed $150\,000$.

Output
For each test case, print a single integer — the answer to the problem.

Note
In the first case, we should pick two trucks, so the first one will have only the first box, and the second one will have only the second box.
In the second case, we should pick six trucks, so the maximum will be $10$, the minimum will be $1$, and the answer is $10 - 1 = 9$.
In the third case, for any possible $k$, the trucks will have the same total weight of boxes, so the answer is $0$.


---

## 1899C (rating 1100)
**Title:** Yarik and Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A subarray is a continuous part of array.
Yarik recently found an array $a$ of $n$ elements and became very interested in finding the maximum sum of a non empty subarray. However, Yarik doesn't like consecutive integers with the same parity, so the subarray he chooses must have alternating parities for adjacent elements.
For example, $[1, 2, 3]$ is acceptable, but $[1, 2, 4]$ is not, as $2$ and $4$ are both even and adjacent.
You need to help Yarik by finding the maximum sum of such a subarray.

Input
The first line contains an integer $t$ $(1 \le t \le 10^4)$ — number of test cases. Each test case is described as follows.
The first line of each test case contains an integer $n$ $(1 \le n \le 2 \cdot 10^5)$ — length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ $(-10^3 \le a_i \le 10^3)$ — elements of the array.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the answer to the problem.


---

## 1901B (rating 1100)
**Title:** Chip and Ribbon
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a ribbon divided into $n$ cells, numbered from $1$ to $n$ from left to right. Initially, an integer $0$ is written in each cell.
Monocarp plays a game with a chip. The game consists of several turns. During the first turn, Monocarp places the chip in the $1$-st cell of the ribbon. During each turn except for the first turn, Monocarp does exactly one of the two following actions:
move the chip to the next cell (i. e. if the chip is in the cell $i$, it is moved to the cell $i+1$). This action is impossible if the chip is in the last cell;
choose any cell $x$ and teleport the chip into that cell. It is possible to choose the cell where the chip is currently located.

At the end of each turn, the integer written in the cell with the chip is increased by $1$.
Monocarp's goal is to make some turns so that the $1$-st cell contains the integer $c_1$, the $2$-nd cell contains the integer $c_2$, ..., the $n$-th cell contains the integer $c_n$. He wants to teleport the chip as few times as possible.
Help Monocarp calculate the minimum number of times he has to teleport the chip.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines:
the first line contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$);
the second line contains $n$ integers $c_1, c_2, \dots, c_n$ ($0 \le c_i \le 10^9$; $c_1 \ge 1$).

It can be shown that under these constraints, it is always possible to make a finite amount of turns so that the integers in the cells match the sequence $c_1, c_2, \dots, c_n$.
Additional constraint on the input: the sum of values of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the minimum number of times Monocarp has to teleport the chip.

Note
In the first test case of the example, Monocarp can perform the turns as follows:
place the chip in the $1$-st cell; the numbers in the cells are $[1, 0, 0, 0]$;
move the chip to the next ($2$-nd) cell; the numbers in the cells are $[1, 1, 0, 0]$;
move the chip to the next ($3$-rd) cell; the numbers in the cells are $[1, 1, 1, 0]$;
teleport the chip to the $2$-nd cell; the numbers in the cells are $[1, 2, 1, 0]$;
move the chip to the next ($3$-rd) cell; the numbers in the cells are $[1, 2, 2, 0]$;
move the chip to the next ($4$-th) cell; the numbers in the cells are $[1, 2, 2, 1]$.


---

## 1902B (rating 1100)
**Title:** Getting Points
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp is a student at Berland State University. Due to recent changes in the Berland education system, Monocarp has to study only one subject — programming.
The academic term consists of $n$ days, and in order not to get expelled, Monocarp has to earn at least $P$ points during those $n$ days. There are two ways to earn points — completing practical tasks and attending lessons. For each practical task Monocarp fulfills, he earns $t$ points, and for each lesson he attends, he earns $l$ points.
Practical tasks are unlocked "each week" as the term goes on: the first task is unlocked on day $1$ (and can be completed on any day from $1$ to $n$), the second task is unlocked on day $8$ (and can be completed on any day from $8$ to $n$), the third task is unlocked on day $15$, and so on.
Every day from $1$ to $n$, there is a lesson which can be attended by Monocarp. And every day, Monocarp chooses whether to study or to rest the whole day. When Monocarp decides to study, he attends a lesson and can complete no more than $2$ tasks, which are already unlocked and not completed yet. If Monocarp rests the whole day, he skips a lesson and ignores tasks.
Monocarp wants to have as many days off as possible, i. e. he wants to maximize the number of days he rests. Help him calculate the maximum number of days he can rest!

Input
The first line contains a single integer $tc$ ($1 \le tc \le 10^4$) — the number of test cases. The description of the test cases follows.
The only line of each test case contains four integers $n$, $P$, $l$ and $t$ ($1 \le n, l, t \le 10^9$; $1 \le P \le 10^{18}$) — the number of days, the minimum total points Monocarp has to earn, the points for attending one lesson and points for completing one task.
It's guaranteed for each test case that it's possible not to be expelled if Monocarp will attend all lessons and will complete all tasks.

Output
For each test, print one integer — the maximum number of days Monocarp can rest without being expelled from University.

Note
In the first test case, the term lasts for $1$ day, so Monocarp should attend at day $1$. Since attending one lesson already gives $5$ points ($5 \ge P$), so it doesn't matter, will Monocarp complete the task or not.
In the second test case, Monocarp can, for example, study at days $8$ and $9$: at day $8$ he will attend a lesson for $10^9$ points and complete two tasks for another $5 \cdot 10^8 + 5 \cdot 10^8$ points. And at day $9$ he only attends a lesson for another $10^9$ points.
In the third test case, Monocarp can, for example, study at day $42$: attending a lesson gives him $1$ point and solving $2$ out of $6$ available tasks gives him another $2 \cdot 10$ points.
In the fourth test case, Monocarp has to attend all lessons and complete all tasks to get $8 \cdot 10 + 2 \cdot 20 = 120$ points.
In the fifth test case, Monocarp can, for example, study at days: $8$ — one lesson and first and second tasks; $15$ — one lesson and the third task; $22$ — one lesson and the fourth task; $29$ — one lesson and the fifth task; $36$ — one lesson and the sixth task.


---

## 1904B (rating 1100)
**Title:** Collecting Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ positive integers and a score. If your score is greater than or equal to $a_i$, then you can increase your score by $a_i$ and remove $a_i$ from the array.
For each index $i$, output the maximum number of additional array elements that you can remove if you remove $a_i$ and then set your score to $a_i$. Note that the removal of $a_i$ should not be counted in the answer.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 5000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output $n$ integers, the $i$-th of which denotes the maximum number of additional array elements that you can remove if you remove $a_i$ from the array and then set your score to $a_i$.

Note
In the first test case, the answers are as follows:
If we start with $i=4$, our initial score is $a_4=4$ and $a=[20,5,1,2]$. We can remove $3$ additional elements in the following order:
Since $4 \ge 1$, we can remove $1$ and our score becomes $5$. After this, $a=[20,5,2]$.
Since $5 \ge 5$, we can remove $5$ and our score becomes $10$. After this, $a=[20,2]$.
Since $10 \ge 2$, we can remove $2$ and our score becomes $12$. After this, $a=[20]$.

If we start with $i=1$ we can remove all remaining elements in the array, so the answer is $4$.
If we start with $i=2$, we can remove $3$ additional elements in the following order: $1$, $4$, $2$.
If we start with $i=3$, we can remove no additional elements.
If we start with $i=5$, we can remove $1$ additional element: $1$.


---

## 1905B (rating 1100)
**Title:** Begginer's Zelda
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a tree$^{\dagger}$. In one zelda-operation you can do follows:
Choose two vertices of the tree $u$ and $v$;
Compress all the vertices on the path from $u$ to $v$ into one vertex. In other words, all the vertices on path from $u$ to $v$ will be erased from the tree, a new vertex $w$ will be created. Then every vertex $s$ that had an edge to some vertex on the path from $u$ to $v$ will have an edge to the vertex $w$.

[img] Illustration of a zelda-operation performed for vertices $1$ and $5$. Determine the minimum number of zelda-operations required for the tree to have only one vertex.
$^{\dagger}$A tree is a connected acyclic undirected graph.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$) — the number of vertices.
$i$-th of the next $n − 1$ lines contains two integers $u_i$ and $v_i$ ($1 \le u_i, v_i \le n, u_i \ne v_i$) — the numbers of vertices connected by the $i$-th edge.
It is guaranteed that the given edges form a tree.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the minimum number of zelda-operations required for the tree to have only one vertex.

Note
In the first test case, it's enough to perform one zelda-operation for vertices $2$ and $4$.
In the second test case, we can perform the following zelda-operations:
$u = 2, v = 1$. Let the resulting added vertex be labeled as $w = 10$;
$u = 4, v = 9$. Let the resulting added vertex be labeled as $w = 11$;
$u = 8, v = 10$. After this operation, the tree consists of a single vertex.


---

## 1910A (rating 1100)
**Title:** Username
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

On the official website of Berland, each account has two parameters: username and ID.
Username is a string consisting of lowercase Latin letters and/or digits, which contains at least one letter. For example, user0, 1fox1, zzzz are correct usernames, but 1337 and User22 are not.
The ID of the account for a given username is generated as follows: a positive integer without leading zeroes is appended to the end of the username. For example, the ID user0125 can be generated by the following usernames: user012, user01, user0; but neither by user nor us.
You are given a string $s$ — a valid ID. Your task is to determine any valid username that can generate the given ID. If there are several correct usernames, you can print any of them.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
The only line of each test case contains a string $s$ ($2 \le |s| \le 50$), consisting of lowercase Latin letters and/or digits.
Additional constraint on input: there is at least one valid username that can generate the given ID.

Output
For each test case on a separate line, print a string — any valid username that can generate the given ID. If there are multiple correct usernames, you can print any of them.


---

## 1914C (rating 1100)
**Title:** Quests
*time limit: 2.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp is playing a computer game. In order to level up his character, he can complete quests. There are $n$ quests in the game, numbered from $1$ to $n$.
Monocarp can complete quests according to the following rules:
the $1$-st quest is always available for completion;
the $i$-th quest is available for completion if all quests $j \lt i$ have been completed at least once.

Note that Monocarp can complete the same quest multiple times.
For each completion, the character gets some amount of experience points:
for the first completion of the $i$-th quest, he gets $a_i$ experience points;
for each subsequent completion of the $i$-th quest, he gets $b_i$ experience points.

Monocarp is a very busy person, so he has free time to complete no more than $k$ quests. Your task is to calculate the maximum possible total experience Monocarp can get if he can complete no more than $k$ quests.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$; $1 \le k \le 2 \cdot 10^5$) — the number of quests and the maximum number of quests Monocarp can complete, respectively.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^3$).
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^3$).
Additional constraint on the input: the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum possible total experience Monocarp can get if he can complete no more than $k$ quests.

Note
In the first test case, one of the possible quest completion sequences is as follows: $1, 1, 2, 3, 2, 4, 4$; its total experience is equal to $\underline{4} + 1 + \underline{3} + \underline{1} + 1 + \underline{2} + 1 = 13$ (the underlined numbers correspond to the instances when we complete a quest for the first time).
In the second test case, one of the possible quest completion sequences is as follows: $1, 1$; its total experience is equal to $\underline{1} + 3 = 4$.
In the third test case, one of the possible quest completion sequences is as follows: $1, 2, 2, 2, 3$; its total experience is equal to $\underline{3} + \underline{2} + 3 + 3 + \underline{4} = 15$.


---

## 1917B (rating 1100)
**Title:** Erase First or Second Letter
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ of length $n$. Let's define two operations you can apply on the string:
remove the first character of the string;
remove the second character of the string.

Your task is to find the number of distinct non-empty strings that can be generated by applying the given operations on the initial string any number of times (possibly zero), in any order.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains $n$ ($1 \leq n \leq 10^5$) — the length of the string.
The second line of each test case contains the string $s$. It is guaranteed that the string only contains lowercase letters of the English alphabet.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer: the number of distinct non-empty strings you can get.

Note
In the first test case, we can get the following strings: $a$, $aa$, $aaa$, $aaaa$, $aaaaa$.
In the third test case, for example, the word $ba$ can be reached in the following way:
remove the first character of the current string $ababa$, getting $baba$;
remove the second character of the current string $baba$, getting $bba$;
remove the second character of the current string $bba$, getting $ba$.


---

## 1920B (rating 1100)
**Title:** Summation Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. They have an array $a_1, a_2,\ldots,a_n$. The game consists of two steps:
First, Alice will remove at most $k$ elements from the array.
Second, Bob will multiply at most $x$ elements of the array by $-1$.

Alice wants to maximize the sum of elements of the array while Bob wants to minimize it. Find the sum of elements of the array after the game if both players play optimally.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains three integers $n$, $k$, and $x$ ($1 \leq n \leq 2 \cdot 10^5$, $1 \leq x,k \leq n$) — the number of elements in the array, the limit on the number of elements of the array that Alice can remove, and the limit on the number of elements of the array that Bob can multiply $-1$ to.
The second line of each test case contains $n$ integers $a_1, a_2,\ldots, a_n$ ($1 \leq a_i \leq 1000$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the sum of elements of the array after the game if both players play optimally.

Note
In the first test case, it is optimal for Alice to remove the only element of the array. Then, the sum of elements of the array is $0$ after the game is over.
In the second test case, it is optimal for Alice to not remove any elements. Bob will then multiply $4$ by $-1$. So the final sum of elements of the array is $3+1+2-4=2$.
In the fifth test case, it is optimal for Alice to remove $9, 9$. Bob will then multiply $5, 5, 3$ by $-1$. So the final sum of elements of the array is $-5-5-3+3+3+2=-5$.


---

## 1921D (rating 1100)
**Title:** Very Different Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Petya has an array $a_i$ of $n$ integers. His brother Vasya became envious and decided to make his own array of $n$ integers.
To do this, he found $m$ integers $b_i$ ($m\ge n$), and now he wants to choose some $n$ integers of them and arrange them in a certain order to obtain an array $c_i$ of length $n$.
To avoid being similar to his brother, Vasya wants to make his array as different as possible from Petya's array. Specifically, he wants the total difference $D = \sum_{i=1}^{n} |a_i - c_i|$ to be as large as possible.
Help Vasya find the maximum difference $D$ he can obtain.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. This is followed by a description of the test cases.
The first line of each test case contains two integers $n$ and $m$ ($1\le n\le m\le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_i$ ($1\le a_i\le 10^9$). The third line of each test case contains $m$ integers $b_i$ ($1\le b_i\le 10^9$).
It is guaranteed that in a test, the sum of $m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the maximum total difference $D$ that can be obtained.

Note
In the first example, Vasya can, for example, create the array $(1, 5, 7, 2)$. Then the total difference will be $D = |6-1|+|1-5|+|2-7|+|4-2| = 5+4+5+2 = 16$.
In the second example, all the integers available to Vasya are equal to 1, so he can only create the array $(1, 1, 1)$, for which the difference $D = 0$.
In the third example, Vasya can, for example, create the array $(5, 4, 3, 2, 1)$. Then the total difference will be $D = |1-5|+|2-4|+|3-3|+|4-2|+|5-1| = 4+2+0+2+4 = 12$.


---

## 1923B (rating 1100)
**Title:** Monsters Attack!
*time limit: 2.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are playing a computer game. The current level of this game can be modeled as a straight line. Your character is in point $0$ of this line. There are $n$ monsters trying to kill your character; the $i$-th monster has health equal to $a_i$ and is initially in the point $x_i$.
Every second, the following happens:
first, you fire up to $k$ bullets at monsters. Each bullet targets exactly one monster and decreases its health by $1$. For each bullet, you choose its target arbitrary (for example, you can fire all bullets at one monster, fire all bullets at different monsters, or choose any other combination). Any monster can be targeted by a bullet, regardless of its position and any other factors;
then, all alive monsters with health $0$ or less die;
then, all alive monsters move $1$ point closer to you (monsters to the left of you increase their coordinates by $1$, monsters to the right of you decrease their coordinates by $1$). If any monster reaches your character (moves to the point $0$), you lose.

Can you survive and kill all $n$ monsters without letting any of them reach your character?

Input
The first line of the input contains one integer $t$ ($1 \le t \le 3 \cdot 10^4$) — the number of test cases.
Each test case consists of three lines:
the first line contains two integers $n$ and $k$ ($1 \le n \le 3 \cdot 10^5$; $1 \le k \le 2 \cdot 10^9$);
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$);
the third line contains $n$ integers $x_1, x_2, \dots, x_n$ ($-n \le x_1 \lt x_2 \lt x_3 \lt \dots \lt x_n \le n$; $x_i \ne 0$).

Additional constraint on the input: the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, print YES if you can kill all $n$ monsters before they reach your character, or NO otherwise.
You can output each letter of the answer in any case (upper or lower). For example, the strings yEs, yes, Yes, and YES will all be recognized as positive responses.

Note
In the first example, you can act as follows:
during the $1$-st second, fire $1$ bullet at the $1$-st monster and $1$ bullet at the $3$-rd monster. Then the $1$-st monster dies, the $2$-nd and the $3$-rd monster move closer;
during the $2$-nd second, fire $2$ bullets at the $2$-nd monster. Then the $2$-nd monster dies, the $3$-rd monster moves closer;
during the $3$-rd second, fire $2$ bullets at the $3$-rd monster. Then the $3$-rd monster dies.

In the second example, you can fire only $1$ bullet, so you can kill only one of the two monsters during the $1$-st second. Then, the remaining monster moves closer and kills your character.


---

## 1932B (rating 1100)
**Title:** Chaya Calendar
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The Chaya tribe believes that there are $n$ signs of the apocalypse. Over time, it has been found out that the $i$-th sign occurs every $a_i$ years (in years $a_i$, $2 \cdot a_i$, $3 \cdot a_i$, $\dots$).
According to the legends, for the apocalypse to happen, the signs must occur sequentially. That is, first they wait for the first sign to occur, then strictly after it, the second sign will occur, and so on. That is, if the $i$-th sign occurred in the year $x$, the tribe starts waiting for the occurrence of the $(i+1)$-th sign, starting from the year $x+1$.
In which year will the $n$-th sign occur and the apocalypse will happen?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then follow the descriptions of the test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 100$) — the number of signs.
The second line of each test case contains $n$ integers $a_1, a_2, a_3, \dots, a_n$ ($1 \le a_i \le 10^6$) — the periodicities of the signs.

Output
For each test case, output a single integer — the year in which all $n$ signs will occur.

Note
In the first set of input data of the example:
The tribe will wait for the first sign in the $3$-rd year;
the tribe will wait for the second sign in the $4$-th year (since year $2$ have already passed);
the tribe will wait for the third sign in the $8$-th year (since the second sign has already occurred in the $4$-th year);
the tribe will wait for the fourth sign in the $10$-th year (since year $5$ have already passed);
the tribe will wait for the fifth sign in the $18$-th year (since year $9$ have already passed);
the tribe will wait for the sixth sign in the $36$-th year (since the fifth sign has already occurred in the $18$-th year).


---

## 1933C (rating 1100)
**Title:** Turtle Fingers: Count the Values of k
*time limit: 5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three positive integers $a$, $b$ and $l$ ($a,b,l \gt 0$).
It can be shown that there always exists a way to choose non-negative (i.e. $\ge 0$) integers $k$, $x$, and $y$ such that $l = k \cdot a^x \cdot b^y$.
Your task is to find the number of distinct possible values of $k$ across all such ways.

Input
The first line contains the integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The following $t$ lines contain three integers, $a$, $b$ and $l$ ($2 \le a, b \le 100$, $1 \le l \le 10^6$) — description of a test case.

Output
Output $t$ lines, with the $i$-th ($1 \le i \le t$) line containing an integer, the answer to the $i$-th test case.

Note
In the first test case, $a=2, b=5, l=20$. The possible values of $k$ (and corresponding $x,y$) are as follows:
Choose $k = 1, x = 2, y = 1$. Then $k \cdot a^x \cdot b^y = 1 \cdot 2^2 \cdot 5^1 = 20 = l$.
Choose $k = 2, x = 1, y = 1$. Then $k \cdot a^x \cdot b^y = 2 \cdot 2^1 \cdot 5^1 = 20 = l$.
Choose $k = 4, x = 0, y = 1$. Then $k \cdot a^x \cdot b^y = 4 \cdot 2^0 \cdot 5^1 = 20 = l$.
Choose $k = 5, x = 2, y = 0$. Then $k \cdot a^x \cdot b^y = 5 \cdot 2^2 \cdot 5^0 = 20 = l$.
Choose $k = 10, x = 1, y = 0$. Then $k \cdot a^x \cdot b^y = 10 \cdot 2^1 \cdot 5^0 = 20 = l$.
Choose $k = 20, x = 0, y = 0$. Then $k \cdot a^x \cdot b^y = 20 \cdot 2^0 \cdot 5^0 = 20 = l$.

In the second test case, $a=2, b=5, l=21$. Note that $l = 21$ is not divisible by either $a = 2$ or $b = 5$. Therefore, we can only set $x = 0, y = 0$, which corresponds to $k = 21$.
In the third test case, $a=4, b=6, l=48$. The possible values of $k$ (and corresponding $x,y$) are as follows:
Choose $k = 2, x = 1, y = 1$. Then $k \cdot a^x \cdot b^y = 2 \cdot 4^1 \cdot 6^1 = 48 = l$.
Choose $k = 3, x = 2, y = 0$. Then $k \cdot a^x \cdot b^y = 3 \cdot 4^2 \cdot 6^0 = 48 = l$.
Choose $k = 8, x = 0, y = 1$. Then $k \cdot a^x \cdot b^y = 8 \cdot 4^0 \cdot 6^1 = 48 = l$.
Choose $k = 12, x = 1, y = 0$. Then $k \cdot a^x \cdot b^y = 12 \cdot 4^1 \cdot 6^0 = 48 = l$.
Choose $k = 48, x = 0, y = 0$. Then $k \cdot a^x \cdot b^y = 48 \cdot 4^0 \cdot 6^0 = 48 = l$.


---

## 1942B (rating 1100)
**Title:** Bessie and MEX
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

MOOO! - Doja Cat
⠀

Farmer John has a permutation $p_1, p_2, \ldots, p_n$, where every integer from $0$ to $n-1$ occurs exactly once. He gives Bessie an array $a$ of length $n$ and challenges her to construct $p$ based on $a$.
The array $a$ is constructed so that $a_i$ = $\texttt{MEX}(p_1, p_2, \ldots, p_i) - p_i$, where the $\texttt{MEX}$ of an array is the minimum non-negative integer that does not appear in that array. For example, $\texttt{MEX}(1, 2, 3) = 0$ and $\texttt{MEX}(3, 1, 0) = 2$.
Help Bessie construct any valid permutation $p$ that satisfies $a$. The input is given in such a way that at least one valid $p$ exists. If there are multiple possible $p$, it is enough to print one of them.

Input
The first line contains $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the lengths of $p$ and $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-n \leq a_i \leq n$) — the elements of array $a$.
It is guaranteed that there is at least one valid $p$ for the given data.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ integers on a new line, the elements of $p$.
If there are multiple solutions, print any of them.

Note
In the first case, $p = [0, 1, 4, 2, 3]$ is one possible output.
$a$ will then be calculated as $a_1 = \texttt{MEX}(0) - 0 = 1$, $a_2 = \texttt{MEX}(0, 1) - 1 = 1$, $a_3 = \texttt{MEX}(0, 1, 4) - 4 = -2$, $a_4 = \texttt{MEX}(0, 1, 4, 2) - 2 = 1$, $a_5 = \texttt{MEX}(0, 1, 4, 2, 3) - 3 = 2$.
So, as required, $a$ will be $[1, 1, -2, 1, 2]$.


---

## 1944B (rating 1100)
**Title:** Equal XOR
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $2n$, consisting of each integer from $1$ to $n$ exactly twice.
You are also given an integer $k$ ($1 \leq k \leq \lfloor \frac{n}{2} \rfloor $).
You need to find two arrays $l$ and $r$ each of length $\mathbf{2k}$ such that:
$l$ is a subset$^\dagger$ of $[a_1, a_2, \ldots a_n]$
$r$ is a subset of $[a_{n+1}, a_{n+2}, \ldots a_{2n}]$
bitwise XOR of elements of $l$ is equal to the bitwise XOR of elements of $r$; in other words, $l_1 \oplus l_2 \oplus \ldots \oplus l_{2k} = r_1 \oplus r_2 \oplus \ldots \oplus r_{2k}$

It can be proved that at least one pair of $l$ and $r$ always exists. If there are multiple solutions, you may output any one of them.
$^\dagger$ A sequence $x$ is a subset of a sequence $y$ if $x$ can be obtained by deleting several (possibly none or all) elements of $y$ and rearranging the elements in any order. For example, $[3,1,2,1]$, $[1, 2, 3]$, $[1, 1]$ and $[3, 2]$ are subsets of $[1, 1, 2, 3]$ but $[4]$ and $[2, 2]$ are not subsets of $[1, 1, 2, 3]$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 5000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains $2$ integers $n$ and $k$ ($2 \le n \le 5 \cdot 10^4$, $1 \leq k \leq \lfloor \frac{n}{2} \rfloor $).
The second line contains $2n$ integers $a_1, a_2, \ldots, a_{2n}$ ($1 \le a_i \le n$). It is guaranteed that every integer from $1$ to $n$ occurs exactly twice in $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5 \cdot 10^4$.

Output
For each test case, output two lines.
On the first line of output, output $2k$ integers $l_1, l_2, \ldots, l_{2k}$.
On the second line of output, output $2k$ integers $r_1, r_2, \ldots r_{2k}$.
If there are multiple solutions, you may output any one of them.

Note
In the first test case, we choose $l=[2,1]$ and $r=[2,1]$. $[2, 1]$ is a subset of $[a_1, a_2]$ and $[2, 1]$ is a subset of $[a_3, a_4]$, and $2 \oplus 1 = 2 \oplus 1 = 3$.
In the second test case, $6 \oplus 4 = 1 \oplus 3 = 2$.


---

## 1946B (rating 1100)
**Title:** Maximum Sum
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have an array $a$ of $n$ integers.
You perform exactly $k$ operations on it. In one operation, you select any contiguous subarray of the array $a$ (possibly empty) and insert the sum of this subarray anywhere in the array.
Your task is to find the maximum possible sum of the array after $k$ such operations.
As this number can be very large, output the answer modulo $10^9 + 7$.
Reminder: the remainder of a number $x$ modulo $p$ is the smallest non-negative $y$ such that there exists an integer $q$ and $x = p \cdot q + y$.

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then follows the description of the test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n, k \le 2 \cdot 10^5$) — the length of the array $a$ and the number of operations, respectively.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^9 \le a_i \le 10^9$) — the array $a$ itself.
It is guaranteed that the sum of the values of $n$ and $k$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test, output a single integer — the maximum sum of the array that can be obtained after $k$ operations modulo $10^9 + 7$.

Note
In the first test case, it is advantageous to take an empty subarray of the array twice and insert the sum of the empty subarray (zero) anywhere, then the sum of the resulting array will be $(-4) + (-7) + 0 + 0 = -11$, modulo $10^9 + 7$ this is $999\,999\,996$.
In the second test case, it is advantageous to take the sum of the entire array three times and place it anywhere in the array, then one of the possible sequences of actions: [$2, 2, 8$] $\rightarrow$ [$2, 2, 8, 12$] $\rightarrow$ [$2, 2, 8, 12, 24$] $\rightarrow$ [$2, 2, 8, 12, 24, 48$], the sum of the final array is $2 + 2 + 8 + 12 + 24 + 48 = 96$.
In the fourth test case, it is advantageous to take a subarray of the array consisting of the first three numbers (i.e. consisting of the numbers $4, -2$ and $8$) and insert its sum at the beginning of the array, thereby obtaining the array [$10, 4, -2, 8, -12, 9$], the sum of this array is $17$.
In the seventh test case, it will always be advantageous for us to take an empty subarray of the array. In this case, the sum of the resulting array will not differ from the sum of the original. The answer will be the sum of the original array, taken modulo — $42$, because $(-6 \cdot (10^9 + 7) + 42 = -6\,000\,000\,000)$.


---

## 1948B (rating 1100)
**Title:** Array Fix
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer array $a$ of length $n$.
You can perform the following operation any number of times (possibly zero): take any element of the array $a$, which is at least $10$, delete it, and instead insert the digits that element consisted of in the same position, in order they appear in that element.
For example:
if we apply this operation to the $3$-rd element of the array $[12, 3, 45, 67]$, then the array becomes $[12, 3, 4, 5, 67]$.
if we apply this operation to the $2$-nd element of the array $[2, 10]$, then the array becomes $[2, 1, 0]$.

Your task is to determine whether it is possible to make $a$ sorted in non-descending order using the aforementioned operation any number of times (possibly zero). In other words, you have to determine if it is possible to transform the array $a$ in such a way that $a_1 \le a_2 \le \dots \le a_k$, where $k$ is the current length of the array $a$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
Each test case consists of two lines:
the first line contains a single integer $n$ ($2 \le n \le 50$).
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 99$).

Output
For each test case, print YES if it is possible to make $a$ sorted in non-decreasing order using the aforementioned operation; otherwise, print NO.
You can print each letter in any case. For example, yes, Yes, YeS will all be recognized as a positive answer.

Note
In the first example, you can split the first element, then the array becomes $[1, 2, 3, 45, 67]$.
In the second example, there is no way to get a sorted array.
In the third example, the array is already sorted.


---

## 1950D (rating 1100)
**Title:** Product of Binary Decimals
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call a number a binary decimal if it is a positive integer and all digits in its decimal notation are either $0$ or $1$. For example, $1\,010\,111$ is a binary decimal, while $10\,201$ and $787\,788$ are not.
Given a number $n$, you are asked whether or not it is possible to represent $n$ as a product of some (not necessarily distinct) binary decimals.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 5 \cdot 10^4$) — the number of test cases.
The only line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$).

Output
For each test case, output "YES" (without quotes) if $n$ can be represented as a product of binary decimals, and "NO" (without quotes) otherwise.
You can output "YES" and "NO" in any case (for example, strings "yES", "yes", and "Yes" will be recognized as a positive response).

Note
The first five test cases can be represented as a product of binary decimals as follows:
$121 = 11 \times 11$.
$1 = 1$ is already a binary decimal.
$14\,641 = 11 \times 11 \times 11 \times 11$.
$12\,221 = 11 \times 11 \times 101$.
$10\,110 = 10\,110$ is already a binary decimal.


---

## 1957B (rating 1100)
**Title:** A BIT of a Construction
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given integers $n$ and $k$, construct a sequence of $n$ non-negative (i.e. $\geq 0$) integers $a_1, a_2, \ldots, a_n$ such that
$\sum\limits_{i = 1}^n a_i = k$
The number of $1$s in the binary representation of $a_1 | a_2 | \ldots | a_n$ is maximized, where $|$ denotes the bitwise OR operation.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The only line of each test case contains two integers $n$ and $k$ ($1 \leq n \leq 2 \cdot 10^5$, $1 \leq k \leq 10^9$) — the number of non-negative integers to be printed and the sum respectively.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a sequence $a_1, a_2, \ldots, a_n$ on a new line that satisfies the conditions given above.
If there are multiple solutions, print any of them.

Note
In the first test case, we have to print exactly one integer, hence we can only output $5$ as the answer.
In the second test case, we output $1, 2$ which sum up to $3$, and $1 | 2 = (11)_2$ has two $1$s in its binary representation, which is the maximum we can achieve in these constraints.
In the fourth test case, we output $3, 1, 1, 32, 2, 12$ which sum up to $51$, and $3 | 1 | 1 | 32 | 2 | 12 = (101\,111)_2$ has five $1$s in its binary representation, which is the maximum we can achieve in these constraints.


---

## 1958A (rating 1100)
**Title:** 1-3-5
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

In Berland, coins of worth $1$, $3$ and $5$ burles are commonly used (burles are local currency).
Eva has to pay exactly $n$ burles in a shop. She has an infinite amount of coins of all three types. However, she doesn't like to pay using coins worth $1$ burle — she thinks they are the most convenient to use.
Help Eva to calculate the minimum number of coins worth $1$ burle she has to use, if she has to pay exactly $n$ burles. Note that she can spend any number of coins worth $3$ and/or $5$ burles.

Input
The first line contains one integer $t$ ($1 \le t \le 100$) — the number of test cases.
Each test case consists of one line, containing one integer $n$ ($1 \le n \le 100$).

Output
For each test case, print one integer — the minimum number of $1$-burle coins Eva has to use.

Note
In the first test case, Eva should use $1$ coin worth $1$ burle, and $2$ coins worth $3$ burles.
In the second test case, Eva should use $1$ coin worth $3$ burles and $1$ coin worth $5$ burles.
In the third test case, Eva should use $14$ coins worth $3$ burles.
In the fourth test case, Eva should use $2$ coins worth $1$ burle.
In the fifth test case, Eva should use $2$ coins worth $3$ burles and $1$ coin worth $5$ burles.


---

## 1966B (rating 1100)
**Title:** Rectangle Filling
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is an $n \times m$ grid of white and black squares. In one operation, you can select any two squares of the same color, and color all squares in the subrectangle between them that color.
Formally, if you select positions $(x_1, y_1)$ and $(x_2, y_2)$, both of which are currently the same color $c$, set the color of all $(x, y)$ where $\min(x_1, x_2) \le x \le \max(x_1, x_2)$ and $\min(y_1, y_2) \le y \le \max(y_1, y_2)$ to $c$.
This diagram shows a sequence of two possible operations on a grid:
[img] Is it possible for all squares in the grid to be the same color, after performing any number of operations (possibly zero)?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 500$) — the number of rows and columns in the grid, respectively.
Each of the next $n$ lines contains $m$ characters 'W' and 'B' — the initial colors of the squares of the grid.
It is guaranteed that the sum of $n\cdot m$ over all test cases does not exceed $3\cdot 10^5$.

Output
For each test case, print "YES" if it is possible to make all squares in the grid the same color, and "NO" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first example, it is impossible to ever change the color of any square with an operation, so we output NO.
The second example is the case pictured above. As shown in that diagram, it is possible for all squares to be white after two operations, so we output YES.
In the third and fourth examples, all squares are already the same color, so we output YES.
In the fifth example we can do everything in two operations. First, select positions $(2, 1)$ and $(1, 4)$ and color all squares with $1 \le x \le 2$ and $1 \le y \le 4$ to white. Then, select positions $(2, 1)$ and $(3, 4)$ and color all squares with $2 \le x \le 3$ and $1 \le y \le 4$ to white. After these two operations all squares are white.


---

## 1971D (rating 1100)
**Title:** Binary Cut
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary string$^{\dagger}$. Please find the minimum number of pieces you need to cut it into, so that the resulting pieces can be rearranged into a sorted binary string.
[img] Note that:
each character must lie in exactly one of the pieces;
the pieces must be contiguous substrings of the original string;
you must use all the pieces in the rearrangement.

$^{\dagger}$ A binary string is a string consisting of characters $\texttt{0}$ and $\texttt{1}$. A sorted binary string is a binary string such that all characters $\texttt{0}$ come before all characters $\texttt{1}$.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 500$) — the number of test cases.
The only line of each test case contains a single string $s$ ($1 \leq |s| \leq 500$) consisting of characters $\texttt{0}$ and $\texttt{1}$, where $|s|$ denotes the length of the string $s$.

Output
For each test case, output a single integer — the minimum number of pieces needed to be able to rearrange the string into a sorted binary string.

Note
The first test case is pictured in the statement. It can be proven that you can't use fewer than $3$ pieces.
In the second and third test cases, the binary string is already sorted, so only $1$ piece is needed.
In the fourth test case, you need to make a single cut between the two characters and rearrange them to make the string $\texttt{01}$.


---

## 1976B (rating 1100)
**Title:** Increase/Decrease/Copy
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integer arrays: array $a$ of length $n$ and array $b$ of length $n+1$.
You can perform the following operations any number of times in any order:
choose any element of the array $a$ and increase it by $1$;
choose any element of the array $a$ and decrease it by $1$;
choose any element of the array $a$, copy it and append the copy to the end of the array $a$.

Your task is to calculate the minimum number of aforementioned operations (possibly zero) required to transform the array $a$ into the array $b$. It can be shown that under the constraints of the problem, it is always possible.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of three lines:
the first line contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$);
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$);
the third line contains $n + 1$ integers $b_1, b_2, \dots, b_{n + 1}$ ($1 \le b_i \le 10^9$).

Additional constraint on the input: the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum number of operations (possibly zero) required to transform the array $a$ into the array $b$.

Note
In the first example, you can transform $a$ into $b$ as follows: $[2] \rightarrow [2, 2] \rightarrow [1, 2] \rightarrow [1, 3]$.


---

## 1977B (rating 1100)
**Title:** Binary Colouring
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a positive integer $x$. Find any array of integers $a_0, a_1, \ldots, a_{n-1}$ for which the following holds:
$1 \le n \le 32$,
$a_i$ is $1$, $0$, or $-1$ for all $0 \le i \le n - 1$,
$x = \displaystyle{\sum_{i=0}^{n - 1}{a_i \cdot 2^i}}$,
There does not exist an index $0 \le i \le n - 2$ such that both $a_{i} \neq 0$ and $a_{i + 1} \neq 0$.

It can be proven that under the constraints of the problem, a valid array always exists.

Input
Each test contains multiple test cases. The first line of input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The only line of each test case contains a single positive integer $x$ ($1 \le x \lt 2^{30}$).

Output
For each test case, output two lines.
On the first line, output an integer $n$ ($1 \le n \le 32$) — the length of the array $a_0, a_1, \ldots, a_{n-1}$.
On the second line, output the array $a_0, a_1, \ldots, a_{n-1}$.
If there are multiple valid arrays, you can output any of them.

Note
In the first test case, one valid array is $[1]$, since $(1) \cdot 2^0 = 1$.
In the second test case, one possible valid array is $[0,-1,0,0,1]$, since $(0) \cdot 2^0 + (-1) \cdot 2^1 + (0) \cdot 2^2 + (0) \cdot 2^3 + (1) \cdot 2^4 = -2 + 16 = 14$.


---

## 1984B (rating 1100)
**Title:** Large Addition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A digit is large if it is between $5$ and $9$, inclusive. A positive integer is large if all of its digits are large.
You are given an integer $x$. Can it be the sum of two large positive integers with the same number of digits?

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The only line of each test case contains a single integer $x$ ($10 \leq x \leq 10^{18}$).

Output
For each test case, output $\texttt{YES}$ if $x$ satisfies the condition, and $\texttt{NO}$ otherwise.
You can output $\texttt{YES}$ and $\texttt{NO}$ in any case (for example, strings $\texttt{yES}$, $\texttt{yes}$, and $\texttt{Yes}$ will be recognized as a positive response).

Note
In the first test case, we can have $658 + 679 = 1337$.
In the second test case, it can be shown that no numbers of equal length and only consisting of large digits can add to $200$.
In the third test case, we can have $696\,969 + 696\,969 = 1\,393\,938$.
In the fourth test case, we can have $777 + 657 = 1434$.


---

## 1986C (rating 1100)
**Title:** Update Queries
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's consider the following simple problem. You are given a string $s$ of length $n$, consisting of lowercase Latin letters, as well as an array of indices $ind$ of length $m$ ($1 \leq ind_i \leq n$) and a string $c$ of length $m$, consisting of lowercase Latin letters. Then, in order, you perform the update operations, namely, during the $i$-th operation, you set $s_{ind_i} = c_i$. Note that you perform all $m$ operations from the first to the last.
Of course, if you change the order of indices in the array $ind$ and/or the order of letters in the string $c$, you can get different results. Find the lexicographically smallest string $s$ that can be obtained after $m$ update operations, if you can rearrange the indices in the array $ind$ and the letters in the string $c$ as you like.
A string $a$ is lexicographically less than a string $b$ if and only if one of the following conditions is met:
$a$ is a prefix of $b$, but $a \neq b$;
in the first position where $a$ and $b$ differ, the symbol in string $a$ is earlier in the alphabet than the corresponding symbol in string $b$.

Input
Each test consists of several sets of input data. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of sets of input data. Then follows their description.
The first line of each set of input data contains two integers $n$ and $m$ ($1 \leq n, m \leq 10^5$) — the length of the string $s$ and the number of updates.
The second line of each set of input data contains a string $s$ of length $n$, consisting of lowercase Latin letters.
The third line of each set of input data contains $m$ integers $ind_1, ind_2, \ldots, ind_m$ ($1 \leq ind_i \leq n$) — the array of indices $ind$.
The fourth line of each set of input data contains a string $c$ of length $m$, consisting of lowercase Latin letters.
It is guaranteed that the sum of $n$ over all sets of input data does not exceed $2 \cdot 10^5$. Similarly, the sum of $m$ over all sets of input data does not exceed $2 \cdot 10^5$.

Output
For each set of input data, output the lexicographically smallest string $s$ that can be obtained by rearranging the indices in the array $ind$ and the letters in the string $c$ as you like.

Note
In the first set of input data, you can leave the array $ind$ and the string $c$ unchanged and simply perform all operations in that order.
In the second set of input data, you can set the array $ind = [1, 1, 4, 2]$ and $c =$ "zczw". Then the string $s$ will change as follows: $meow \rightarrow zeow \rightarrow ceow \rightarrow ceoz \rightarrow cwoz$.
In the third set of input data, you can leave the array $ind$ unchanged and set $c = $ "admn". Then the string $s$ will change as follows: $abacaba \rightarrow abacaba \rightarrow abdcaba \rightarrow abdcmba \rightarrow abdcmbn$.


---

## 1991B (rating 1100)
**Title:** AND Reconstruction
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $b$ of $n - 1$ integers.
An array $a$ of $n$ integers is called good if $b_i = a_i \, \& \, a_{i + 1}$ for $1 \le i \le n-1$, where $\&$ denotes the bitwise AND operator.
Construct a good array, or report that no good arrays exist.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$) — the length of the array $a$.
The second line of each test case contains $n - 1$ integers $b_1, b_2, \ldots, b_{n - 1}$ ($0 \le b_i \lt 2^{30}$) — the elements of the array $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer $-1$ if no good arrays exist.
Otherwise, output $n$ space-separated integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \lt 2^{30}$) — the elements of a good array $a$.
If there are multiple solutions, you may output any of them.

Note
In the first test case, $b = [1]$. A possible good array is $a=[5, 3]$, because $a_1 \, \& \, a_2 = 5 \, \& \, 3 = 1 = b_1$.
In the second test case, $b = [2, 0]$. A possible good array is $a=[3, 2, 1]$, because $a_1 \, \& \, a_2 = 3 \, \& \, 2 = 2 = b_1$ and $a_2 \, \& \, a_3 = 2 \, \& \, 1 = 0 = b_2$.
In the third test case, $b = [1, 2, 3]$. It can be shown that no good arrays exist, so the output is $-1$.
In the fourth test case, $b = [3, 5, 4, 2]$. A possible good array is $a=[3, 7, 5, 6, 3]$.


---

## 1993B (rating 1100)
**Title:** Parity and Sum
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a$ of $n$ positive integers.
In one operation, you can pick any pair of indexes $(i, j)$ such that $a_i$ and $a_j$ have distinct parity, then replace the smaller one with the sum of them. More formally:
If $a_i \lt a_j$, replace $a_i$ with $a_i + a_j$;
Otherwise, replace $a_j$ with $a_i + a_j$.

Find the minimum number of operations needed to make all elements of the array have the same parity.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the elements of array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of operations required.

Note
In the first test case, all integers already have the same parity. Therefore, no operation is needed.
In the third test case, we can perform two operations $(1, 2)$ and $(1, 3)$. The array $a$ transforms as follows: $a = [\color{red}2, \color{red}3, 4] \longrightarrow [\color{red}5, 3, \color{red}4] \longrightarrow [5, 3, 9]$.
In the fourth test case, an example of an optimal sequence of operations is $(1, 2)$, $(1, 3)$, $(1, 4)$, and $(1, 4)$. The array $a$ transforms as follows: $a = [\color{red}3, \color{red}2, 2, 8] \longrightarrow [\color{red}3, 5, \color{red}2, 8] \longrightarrow [\color{red}3, 5, 5, \color{red}8] \longrightarrow [\color{red}{11}, 5, 5, \color{red}8] \longrightarrow [11, 5, 5, 19]$.


---

## 1994B (rating 1100)
**Title:** Fun Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vova really loves the XOR operation (denoted as $\oplus$). Recently, when he was going to sleep, he came up with a fun game.
At the beginning of the game, Vova chooses two binary sequences $s$ and $t$ of length $n$ and gives them to Vanya. A binary sequence is a sequence consisting only of the numbers $0$ and $1$. Vanya can choose integers $l, r$ such that $1 \leq l \leq r \leq n$, and for all $l \leq i \leq r$ simultaneously replace $s_i$ with $s_i \oplus s_{i - l + 1}$, where $s_i$ is the $i$-th element of the sequence $s$.
In order for the game to be interesting, there must be a possibility to win. Vanya wins if, with an unlimited number of actions, he can obtain the sequence $t$ from the sequence $s$. Determine if the game will be interesting for the sequences $s$ and $t$.

Input
Each test consists of multiple test cases. The first line contains an integer $q$ ($1 \le q \le 10^{4}$) — the number of test cases. Then follows the description of the test cases.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of the sequences $s$ and $t$.
The second line of each test case contains a binary sequence $s$ of length $n$.
The third line of each test case contains a binary sequence $t$ of length $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "Yes" if the game will be interesting, otherwise output "No".
You can output each letter in any case (for example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as a positive answer).

Note
In the first test case, Vanya will not be able to change the sequence $s$ with the only possible action of choosing $l = r = 1$.
In the second test case, the sequences $s$ and $t$ are already equal.
In the third test case, Vanya can act as follows:
Choose $l = 3$ and $r = 5$, then $s$ will become $\mathtt{101101010}$.
Choose $l = 5$ and $r = 6$, then $s$ will become $\mathtt{101111010}$.
Choose $l = 7$ and $r = 7$, then $s$ will become $\mathtt{101111110}$.


---

## 1995B1 (rating 1100)
**Title:** Bouquet (Easy Version)
*time limit: 1.5 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The only difference is that in this version, the flowers are specified by enumeration.
A girl is preparing for her birthday and wants to buy the most beautiful bouquet. There are a total of $n$ flowers in the store, each of which is characterized by the number of petals, and a flower with $k$ petals costs $k$ coins. The girl has decided that the difference in the number of petals between any two flowers she will use in her bouquet should not exceed one. At the same time, the girl wants to assemble a bouquet with the maximum possible number of petals. Unfortunately, she only has $m$ coins, and she cannot spend more. What is the maximum total number of petals she can assemble in the bouquet?

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 10\,000$) — the number of test cases. This is followed by descriptions of the test cases.
The first line of each test case contains two integers $n$, $m$ ($1 \le n \le 2 \cdot 10^5, 1 \le m \le 10^{18}$) — the number of flowers in the store and the number of coins the girl possesses, respectively. The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the number of petals of the $i$-th flower in the store.
The sum of $n$ over all test cases does not exceed $2 \cdot {10}^5$.

Output
For each test case, output a single integer — the maximum possible number of petals in the bouquet that the girl can assemble while meeting all the conditions listed above.

Note
In the first test case, you can assemble a bouquet with $(1, 1, 2, 2), (2, 2, 3), (1, 1), (2, 2)$. The maximum over all valid bouquets not greater than $10$ is $7$ for $(2, 2, 3)$. In the third test case, you can assemble a bouquet with only one flower of any type, so the answer is $610$. In the fourth test case, you can assemble a bouquet with $(4, 4, 5)$, which gives you $13$ petals, and it is the maximum amount of petals that the girl can buy.


---

## 1997B (rating 1100)
**Title:** Make Three Regions
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a grid, consisting of $2$ rows and $n$ columns. Each cell of the grid is either free or blocked.
A free cell $y$ is reachable from a free cell $x$ if at least one of these conditions holds:
$x$ and $y$ share a side;
there exists a free cell $z$ such that $z$ is reachable from $x$ and $y$ is reachable from $z$.

A connected region is a set of free cells of the grid such that all cells in it are reachable from one another, but adding any other free cell to the set violates this rule.
For example, consider the following layout, where white cells are free, and dark grey cells are blocked:
[img] There are $3$ regions in it, denoted with red, green and blue color respectively:
[img] The given grid contains at most $1$ connected region. Your task is to calculate the number of free cells meeting the following constraint:
if this cell is blocked, the number of connected regions becomes exactly $3$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of columns.
The $i$-th of the next two lines contains a description of the $i$-th row of the grid — the string $s_i$, consisting of $n$ characters. Each character is either . (denoting a free cell) or x (denoting a blocked cell).
Additional constraint on the input:
the given grid contains at most $1$ connected region;
the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the number of cells such that the number of connected regions becomes $3$ if this cell is blocked.

Note
In the first test case, if the cell $(1, 3)$ is blocked, the number of connected regions becomes $3$ (as shown in the picture from the statement).


---

## 1997C (rating 1100)
**Title:** Even Positions
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp had a regular bracket sequence $s$ of length $n$ ($n$ is even). He even came up with his own way to calculate its cost.
He knows that in a regular bracket sequence (RBS), each opening bracket is paired up with the corresponding closing bracket. So he decided to calculate the cost of RBS as the sum of distances between pairs of corresponding bracket pairs.
For example, let's look at RBS (())(). It has three pairs of brackets:
(__)__: the distance between brackets at position $1$ and at $4$ is $4 - 1 = 3$;
_()___: the distance is $3 - 2 = 1$;
____(): the distance is $6 - 5 = 1$.

So the cost of (())() is $3 + 1 + 1 = 5$.Unfortunately, due to data corruption, Monocarp lost all characters on odd positions $s_1, s_3, \dots, s_{n-1}$. Only characters on even positions ($s_2, s_4, \dots, s_{n}$) remain. For example, (())() turned to _(_)_).
Monocarp wants to restore his RBS by placing brackets on the odd positions. But since the restored RBS may not be unique, he wants to choose one with minimum cost. It's too hard to do for Monocarp alone, so can you help him?
Reminder: A regular bracket sequence is a string consisting of only brackets, such that this sequence, when inserted 1-s and +-s, gives a valid mathematical expression. For example, (), (()) or (()())() are RBS, while ), ()( or ())(() are not.

Input
The first line contains a single integer $t$ ($1 \le t \le 5000$) — the number of test cases. Next $t$ cases follow.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$; $n$ is even) — the length of string $s$.
The second line of each test case contains a string $s$ of length $n$, where all characters on the odd positions are '_' and all characters on the even positions are either '(' or ')'.
Additional constraints:
$s$ can be restored to at least one regular bracket sequence;
the total sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the minimum cost of the regular bracket sequence that can be obtained from $s$ by replacing '_'-s with brackets.

Note
In the first test case, it's optimal to make $s$ equal to (())(). The cost of $s$ will be equal to $3 + 1 + 1 = 5$.
In the second test case, the only option is to make $s$ equal to () with cost $1$.
In the third test case, the only possible RBS is ()()()() with cost $1 + 1 + 1 + 1 = 4$.
In the fourth test case, it's optimal to make $s$ equal to (())(()) with cost $3 + 1 + 3 + 1 = 8$.


---

## 1999D (rating 1100)
**Title:** Slavic's Exam
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Slavic has a very tough exam and needs your help in order to pass it. Here is the question he is struggling with:
There exists a string $s$, which consists of lowercase English letters and possibly zero or more "?".
Slavic is asked to change each "?" to a lowercase English letter such that string $t$ becomes a subsequence (not necessarily continuous) of the string $s$.
Output any such string, or say that it is impossible in case no string that respects the conditions exists.

Input
The first line contains a single integer $T$ ($1 \leq T \leq 10^4$) — the number of test cases.
The first line of each test case contains a single string $s$ ($1 \leq |s| \leq 2 \cdot 10^5$, and $s$ consists only of lowercase English letters and "?"-s) – the original string you have.
The second line of each test case contains a single string $t$ ($1 \leq |t| \leq |s|$, and $t$ consists only of lowercase English letters) – the string that should be a subsequence of string $s$.
The sum of $|s|$ over all test cases doesn't exceed $2 \cdot 10^5$, where $|x|$ denotes the length of the string $x$.

Output
For each test case, if no such string exists as described in the statement, output "NO" (without quotes).
Otherwise, output "YES" (without quotes). Then, output one line — the string that respects all conditions.
You can output "YES" and "NO" in any case (for example, strings "yEs", "yes", and "Yes" will be recognized as a positive response).
If multiple answers are possible, you can output any of them.


---

## 2004C (rating 1100)
**Title:** Splitting Items
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob have $n$ items they'd like to split between them, so they decided to play a game. All items have a cost, and the $i$-th item costs $a_i$. Players move in turns starting from Alice.
In each turn, the player chooses one of the remaining items and takes it. The game goes on until no items are left.
Let's say that $A$ is the total cost of items taken by Alice and $B$ is the total cost of Bob's items. The resulting score of the game then will be equal to $A - B$.
Alice wants to maximize the score, while Bob wants to minimize it. Both Alice and Bob will play optimally.
But the game will take place tomorrow, so today Bob can modify the costs a little. He can increase the costs $a_i$ of several (possibly none or all) items by an integer value (possibly, by the same value or by different values for each item). However, the total increase must be less than or equal to $k$. Otherwise, Alice may suspect something. Note that Bob can't decrease costs, only increase.
What is the minimum possible score Bob can achieve?

Input
The first line contains a single integer $t$ ($1 \le t \le 5000$) — the number of test cases. Then $t$ cases follow.
The first line of each test case contains two integers $n$ and $k$ ($2 \le n \le 2 \cdot 10^5$; $0 \le k \le 10^9$) — the number of items and the maximum total increase Bob can make.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the initial costs of the items.
It's guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum possible score $A - B$ after Bob increases the costs of several (possibly none or all) items.

Note
In the first test case, Bob can increase $a_1$ by $5$, making costs equal to $[6, 10]$. Tomorrow, Alice will take $10$ and Bob will take $6$. The total score will be equal to $10 - 6 = 4$, and it's the minimum possible.
In the second test case, Bob can't change costs. So the score will be equal to $(15 + 10) - 12 = 13$, since Alice will take $15$, Bob will take $12$, and Alice — $10$.
In the third test case, Bob, for example, can increase $a_1$ by $1$, $a_2$ by $3$, and $a_3$ by $2$. The total change is equal to $1 + 3 + 2 \le 6$ and costs will be equal to $[4, 4, 4, 4]$. Obviously, the score will be equal to $(4 + 4) - (4 + 4) = 0$.
In the fourth test case, Bob can increase $a_1$ by $3$, making costs equal to $[9, 9]$. The score will be equal to $9 - 9 = 0$.


---

## 2008D (rating 1100)
**Title:** Sakurako's Hobby
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For a certain permutation $p$$^{\text{∗}}$ Sakurako calls an integer $j$ reachable from an integer $i$ if it is possible to make $i$ equal to $j$ by assigning $i=p_i$ a certain number of times.
If $p=[3,5,6,1,2,4]$, then, for example, $4$ is reachable from $1$, because: $i=1$ $\rightarrow$ $i=p_1=3$ $\rightarrow$ $i=p_3=6$ $\rightarrow$ $i=p_6=4$. Now $i=4$, so $4$ is reachable from $1$.
Each number in the permutation is colored either black or white.
Sakurako defines the function $F(i)$ as the number of black integers that are reachable from $i$.
Sakurako is interested in $F(i)$ for each $1\le i\le n$, but calculating all values becomes very difficult, so she asks you, as her good friend, to compute this.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation (the number $2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$, but the array contains $4$).

Input
The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 2\cdot 10^5$) — the number of elements in the array.
The second line of each test case contains $n$ integers $p_1, p_2, \dots, p_n$ ($1\le p_i\le n$) — the elements of the permutation.
The third line of each test case contains a string $s$ of length $n$, consisting of '0' and '1'. If $s_i=0$, then the number $p_i$ is colored black; if $s_i=1$, then the number $p_i$ is colored white.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output $n$ integers $F(1), F(2), \dots, F(n)$.


---

## 2009C (rating 1100)
**Title:** The Legend of Freya the Frog
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Freya the Frog is traveling on the 2D coordinate plane. She is currently at point $(0,0)$ and wants to go to point $(x,y)$. In one move, she chooses an integer $d$ such that $0 \leq d \leq k$ and jumps $d$ spots forward in the direction she is facing.
Initially, she is facing the positive $x$ direction. After every move, she will alternate between facing the positive $x$ direction and the positive $y$ direction (i.e., she will face the positive $y$ direction on her second move, the positive $x$ direction on her third move, and so on).
What is the minimum amount of moves she must perform to land on point $(x,y)$?

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
Each test case contains three integers $x$, $y$, and $k$ ($0 \leq x, y \leq 10^9, 1 \leq k \leq 10^9$).

Output
For each test case, output the number of jumps Freya needs to make on a new line.

Note
In the first sample, one optimal set of moves is if Freya jumps in the following way: ($0,0$) $\rightarrow$ ($2,0$) $\rightarrow$ ($2,2$) $\rightarrow$ ($3,2$) $\rightarrow$ ($3,5$) $\rightarrow$ ($6,5$) $\rightarrow$ ($6,8$) $\rightarrow$ ($9,8$) $\rightarrow$ ($9,11$). This takes 8 jumps.


---

## 2014C (rating 1100)
**Title:** Robin Hood in Town
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In Sherwood, we judge a man not by his wealth, but by his merit.

Look around, the rich are getting richer, and the poor are getting poorer. We need to take from the rich and give to the poor. We need Robin Hood!
There are $n$ people living in the town. Just now, the wealth of the $i$-th person was $a_i$ gold. But guess what? The richest person has found an extra pot of gold!
More formally, find an $a_j=max(a_1, a_2, \dots, a_n)$, change $a_j$ to $a_j+x$, where $x$ is a non-negative integer number of gold found in the pot. If there are multiple maxima, it can be any one of them.
A person is unhappy if their wealth is strictly less than half of the average wealth$^{\text{∗}}$.
If strictly more than half of the total population $n$ are unhappy, Robin Hood will appear by popular demand.
Determine the minimum value of $x$ for Robin Hood to appear, or output $-1$ if it is impossible.
$^{\text{∗}}$The average wealth is defined as the total wealth divided by the total population $n$, that is, $\frac{\sum a_i}{n}$, the result is a real number.

Input
The first line of input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \le n \le 2\cdot10^5$) — the total population.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^6$) — the wealth of each person.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the minimum number of gold that the richest person must find for Robin Hood to appear. If it is impossible, output $-1$ instead.

Note
In the first test case, it is impossible for a single person to be unhappy.
In the second test case, there is always $1$ happy person (the richest).
In the third test case, no additional gold are required, so the answer is $0$.
In the fourth test case, after adding $15$ gold, the average wealth becomes $\frac{25}{4}$, and half of this average is $\frac{25}{8}$, resulting in $3$ people being unhappy.
In the fifth test case, after adding $16$ gold, the average wealth becomes $\frac{31}{5}$, resulting in $3$ people being unhappy.


---

## 2024B (rating 1100)
**Title:** Buying Lemonade
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a vending machine that sells lemonade. The machine has a total of $n$ slots. You know that initially, the $i$-th slot contains $a_i$ cans of lemonade. There are also $n$ buttons on the machine, each button corresponds to a slot, with exactly one button corresponding to each slot. Unfortunately, the labels on the buttons have worn off, so you do not know which button corresponds to which slot.
When you press the button corresponding to the $i$-th slot, one of two events occurs:
If there is a can of lemonade in the $i$-th slot, it will drop out and you will take it. At this point, the number of cans in the $i$-th slot decreases by $1$.
If there are no cans of lemonade left in the $i$-th slot, nothing will drop out.

After pressing, the can drops out so quickly that it is impossible to track from which slot it fell. The contents of the slots are hidden from your view, so you cannot see how many cans are left in each slot. The only thing you know is the initial number of cans in the slots: $a_1, a_2, \ldots, a_n$.
Determine the minimum number of button presses needed to guarantee that you receive at least $k$ cans of lemonade.
Note that you can adapt your strategy during the button presses based on whether you received a can or not. It is guaranteed that there are at least $k$ cans of lemonade in total in the machine. In other words, $k \leq a_1 + a_2 + \ldots + a_n$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$, $1 \leq k \leq 10^9$) — the number of slots in the machine and the required number of cans of lemonade.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the number of cans in the slots.
It is guaranteed that $k \leq a_1 + a_2 + \ldots + a_n$, meaning there are at least $k$ cans of lemonade in the machine.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of button presses needed to guarantee that you receive at least $k$ cans of lemonade.

Note
In the first test case, we can simply press the first button and receive one can of lemonade.
In the second test case, we can press each button once and guarantee that we receive $2$ cans of lemonade. Note that if we simply press one button twice, we might not be lucky, and that button could correspond to the first slot, in which case we would only receive $1$ can of lemonade for two presses.
In the third test case, one of the optimal strategies is as follows:
Press the first button twice. After the first press, a can of lemonade will definitely drop out. Then there are two options:
If no can of lemonade drops after the second press, we know that this button must correspond to the second slot, since $a_2 = 1$ and $a_1, a_3 \gt 1$. Then we can press the second button twice and the third button once. Since $a_1, a_3 \geq 2$, we will definitely receive three cans of lemonade for these three presses. Thus, after $5$ presses, we will have $4$ cans of lemonade.
If a can of lemonade drops after the second press, we can make one press on the second button and one press on the third button. After each of these presses, we will definitely receive a can of lemonade. Thus, after $4$ presses, we will have $4$ cans of lemonade.

It can be shown that it is impossible to guarantee receiving $4$ cans of lemonade with only $4$ presses, so the answer is $5$.


---

## 2025B (rating 1100)
**Title:** Binomial Coefficients, Kind Of
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Recently, akshiM met a task that needed binomial coefficients to solve. He wrote a code he usually does that looked like this:
for (int n = 0; n < N; n++) { // loop over n from 0 to N-1 (inclusive)
C[n][0] = 1;
C[n][n] = 1;
for (int k = 1; k < n; k++) // loop over k from 1 to n-1 (inclusive)
C[n][k] = C[n][k - 1] + C[n - 1][k - 1];
}
Unfortunately, he made an error, since the right formula is the following:
C[n][k] = C[n - 1][k] + C[n - 1][k - 1]
But his team member keblidA is interested in values that were produced using the wrong formula. Please help him to calculate these coefficients for $t$ various pairs $(n_i, k_i)$. Note that they should be calculated according to the first (wrong) formula.
Since values $C[n_i][k_i]$ may be too large, print them modulo $10^9 + 7$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of pairs. Next, $t$ pairs are written in two lines.
The second line contains $t$ integers $n_1, n_2, \dots, n_t$ ($2 \le n_i \le 10^5$).
The third line contains $t$ integers $k_1, k_2, \dots, k_t$ ($1 \le k_i \lt n_i$).

Output
Print $t$ integers $C[n_i][k_i]$ modulo $10^9 + 7$.


---

## 2027B (rating 1100)
**Title:** Stalin Sort
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Stalin Sort is a humorous sorting algorithm designed to eliminate elements which are out of place instead of bothering to sort them properly, lending itself to an $\mathcal{O}(n)$ time complexity.
It goes as follows: starting from the second element in the array, if it is strictly smaller than the previous element (ignoring those which have already been deleted), then delete it. Continue iterating through the array until it is sorted in non-decreasing order. For example, the array $[1, 4, 2, 3, 6, 5, 5, 7, 7]$ becomes $[1, 4, 6, 7, 7]$ after a Stalin Sort.
We define an array as vulnerable if you can sort it in non-increasing order by repeatedly applying a Stalin Sort to any of its subarrays$^{\text{∗}}$, as many times as is needed.
Given an array $a$ of $n$ integers, determine the minimum number of integers which must be removed from the array to make it vulnerable.
$^{\text{∗}}$An array $a$ is a subarray of an array $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 500$) — the number of test cases. This is followed by descriptions of the test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2000$) — the size of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2000$.

Output
For each test case, output a single integer — the minimum number of integers which must be removed from the array to make it vulnerable.

Note
In the first test case, the optimal answer is to remove the numbers $3$ and $9$. Then we are left with $a = [6, 4, 2, 5, 2]$. To show this array is vulnerable, we can first apply a Stalin Sort on the subarray $[4, 2, 5]$ to get $a = [6, 4, 5, 2]$ and then apply a Stalin Sort on the subarray $[6, 4, 5]$ to get $a = [6, 2]$, which is non-increasing.
In the second test case, the array is already non-increasing, so we don't have to remove any integers.


---

## 2029B (rating 1100)
**Title:** Replacement
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a binary string$^{\text{∗}}$ $s$ of length $n$, and Iris gives you another binary string $r$ of length $n-1$.
Iris is going to play a game with you. During the game, you will perform $n-1$ operations on $s$. In the $i$-th operation ($1 \le i \le n-1$):
First, you choose an index $k$ such that $1\le k\le |s| - 1$ and $s_{k} \neq s_{k+1}$. If it is impossible to choose such an index, you lose;
Then, you replace $s_ks_{k+1}$ with $r_i$. Note that this decreases the length of $s$ by $1$.

If all the $n-1$ operations are performed successfully, you win.
Determine whether it is possible for you to win this game.
$^{\text{∗}}$A binary string is a string where each character is either $\mathtt{0}$ or $\mathtt{1}$.

Input
Each test contains multiple test cases. The first line of the input contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($2\le n\le 10^5$) — the length of $s$.
The second line contains the binary string $s$ of length $n$ ($s_i=\mathtt{0}$ or $\mathtt{1}$).
The third line contains the binary string $r$ of length $n-1$ ($r_i=\mathtt{0}$ or $\mathtt{1}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print "YES" (without quotes) if you can win the game, and "NO" (without quotes) otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, you cannot perform the first operation. Thus, you lose the game.
In the second test case, you can choose $k=1$ in the only operation, and after that, $s$ becomes equal to $\mathtt{1}$. Thus, you win the game.
In the third test case, you can perform the following operations: $\mathtt{1}\underline{\mathtt{10}}\mathtt{1}\xrightarrow{r_1=\mathtt{0}} \mathtt{1}\underline{\mathtt{01}} \xrightarrow{r_2=\mathtt{0}} \underline{\mathtt{10}} \xrightarrow{r_3=\mathtt{1}} \mathtt{1}$.


---

## 2030C (rating 1100)
**Title:** A TRUE Battle
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. There is a list of $n$ booleans, each of which is either true or false, given as a binary string $^{\text{∗}}$ of length $n$ (where $\texttt{1}$ represents true, and $\texttt{0}$ represents false). Initially, there are no operators between the booleans.
Alice and Bob will take alternate turns placing and or or between the booleans, with Alice going first. Thus, the game will consist of $n-1$ turns since there are $n$ booleans. Alice aims for the final statement to evaluate to true, while Bob aims for it to evaluate to false. Given the list of boolean values, determine whether Alice will win if both players play optimally.
To evaluate the final expression, repeatedly perform the following steps until the statement consists of a single true or false:
If the statement contains an and operator, choose any one and replace the subexpression surrounding it with its evaluation.
Otherwise, the statement contains an or operator. Choose any one and replace the subexpression surrounding the or with its evaluation.

For example, the expression true or false and false is evaluated as true or (false and false) $=$ true or false $=$ true. It can be shown that the result of any compound statement is unique.$^{\text{∗}}$A binary string is a string that only consists of characters $\texttt{0}$ and $\texttt{1}$

Input
The first line contains $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($2 \leq n \leq 2 \cdot 10^5$) — the length of the string.
The second line contains a binary string of length $n$, consisting of characters $\texttt{0}$ and $\texttt{1}$ — the list of boolean values.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each testcase, output "YES" (without quotes) if Alice wins, and "NO" (without quotes) otherwise.
You can output "YES" and "NO" in any case (for example, strings "yES", "yes" and "Yes" will be recognized as a positive response).

Note
In the first testcase, Alice can place and between the two booleans. The game ends as there are no other places to place operators, and Alice wins because true and true is true.
In the second testcase, Alice can place or between the middle true and the left false. Bob can place and between the middle true and the right false. The statement false or true and false is false.
Note that these examples may not be the best strategies for either Alice or Bob.


---

## 2032B (rating 1100)
**Title:** Medians
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a = [1, 2, \ldots, n]$, where $n$ is odd, and an integer $k$.
Your task is to choose an odd positive integer $m$ and to split $a$ into $m$ subarrays$^{\dagger}$ $b_1, b_2, \ldots, b_m$ such that:
Each element of the array $a$ belongs to exactly one subarray.
For all $1 \le i \le m$, $|b_i|$ is odd, i.e., the length of each subarray is odd.
$\operatorname{median}([\operatorname{median}(b_1), \operatorname{median}(b_2), \ldots, \operatorname{median}(b_m)]) = k$, i.e., the median$^{\ddagger}$ of the array of medians of all subarrays must equal $k$. $\operatorname{median}(c)$ denotes the median of the array $c$.

$^{\dagger}$A subarray of the array $a$ of length $n$ is the array $[a_l, a_{l + 1}, \ldots, a_r]$ for some integers $1 \le l \le r \le n$.
$^{\ddagger}$A median of the array of odd length is the middle element after the array is sorted in non-decreasing order. For example: $\operatorname{median}([1,2,5,4,3]) = 3$, $\operatorname{median}([3,2,1]) = 2$, $\operatorname{median}([2,1,2,1,2,2,2]) = 2$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 5000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \lt 2 \cdot 10^5$, $n$ is odd) — the length of array $a$ and the desired median of the array of medians of all subarrays.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case:
If there is no suitable partition, output $-1$ in a single line.
Otherwise, in the first line, output an odd integer $m$ ($1 \le m \le n$), and in the second line, output $m$ distinct integers $p_1, p_2 , p_3 , \ldots, p_m$ ($1 = p_1 \lt p_2 \lt p_3 \lt \ldots \lt p_m \le n$) — denoting the left borders of each subarray.

In detail, for a valid answer $[p_1, p_2, \ldots, p_m]$:
$b_1 = \left[ a_{p_1}, a_{p_1 + 1}, \ldots, a_{p_2 - 1} \right]$
$b_2 = \left[ a_{p_2}, a_{p_2 + 1}, \ldots, a_{p_3 - 1} \right]$
$\ldots$
$b_m = \left[ a_{p_m}, a_{p_m + 1}, \ldots, a_n \right]$.

If there are multiple solutions, you can output any of them.

Note
In the first test case, the given partition has $m = 1$ and $b_1 = [1]$. It is obvious that $\operatorname{median}([\operatorname{median}([1])]) = \operatorname{median}([1]) = 1$.
In the second test case, the given partition has $m = 3$ and:
$b_1 = [1]$
$b_2 = [2]$
$b_3 = [3]$

Therefore, $\operatorname{median}([\operatorname{median}([1]), \operatorname{median}([2]), \operatorname{median}([3])]) = \operatorname{median}([1, 2, 3]) = 2$.
In the third test case, there is no valid partition for $k = 3$.
In the fourth test case, the given partition has $m = 5$ and:
$b_1 = [1, 2, 3]$
$b_2 = [4, 5, 6]$
$b_3 = [7, 8, 9]$
$b_4 = [10, 11, 12]$
$b_5 = [13, 14, 15]$

Therefore, $\operatorname{median}([\operatorname{median}([1, 2, 3]), \operatorname{median}([4, 5, 6]), \operatorname{median}([7, 8, 9]), \operatorname{median}([10, 11, 12]), \operatorname{median}([13, 14, 15])]) = \operatorname{median}([2, 5, 8, 11, 14]) = 8$.


---

## 2036C (rating 1100)
**Title:** Anya and 1100
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

While rummaging through things in a distant drawer, Anya found a beautiful string $s$ consisting only of zeros and ones.
Now she wants to make it even more beautiful by performing $q$ operations on it.
Each operation is described by two integers $i$ ($1 \le i \le |s|$) and $v$ ($v \in \{0, 1\}$) and means that the $i$-th character of the string is assigned the value $v$ (that is, the assignment $s_i = v$ is performed).
But Anya loves the number $1100$, so after each query, she asks you to tell her whether the substring "1100" is present in her string (i.e. there exist such $1 \le i \le |s| - 3$ that $s_{i}s_{i + 1}s_{i + 2}s_{i + 3} = \texttt{1100}$).

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of the test case contains the string $s$ ($1 \leq |s| \leq 2 \cdot 10^5$), consisting only of the characters "0" and "1". Here $|s|$ denotes the length of the string $s$.
The next line contains an integer $q$ ($1 \leq q \leq 2 \cdot 10^5$) — the number of queries.
The following $q$ lines contain two integers $i$ ($1 \leq i \leq |s|$) and $v$ ($v \in \{0, 1\}$), describing the query.
It is guaranteed that the sum of $|s|$ across all test cases does not exceed $2 \cdot 10^5$. It is also guaranteed that the sum of $q$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each query, output "YES", if "1100" is present in Anya's string; otherwise, output "NO".
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.


---

## 2043B (rating 1100)
**Title:** Digits
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Artem wrote the digit $d$ on the board exactly $n!$ times in a row. So, he got the number $dddddd \dots ddd$ (exactly $n!$ digits).
Now he is curious about which odd digits from $1$ to $9$ divide the number written on the board.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. The next $t$ test cases follow.
Each test case consists of a single line containing two integers $n$ and $d$ ($2 \le n \le 10^9$, $1 \le d \le 9$).

Output
For each test case, output the odd digits in ascending order that divide the number written on the board.

Note
The factorial of a positive integer $n$ ($n!$) is the product of all integers from $1$ to $n$. For example, the factorial of $5$ is $1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 = 120$.


---

## 2044D (rating 1100)
**Title:** Harder Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a sequence of positive integers, a positive integer is called a mode of the sequence if it occurs the maximum number of times that any positive integer occurs. For example, the mode of $[2,2,3]$ is $2$. Any of $9$, $8$, or $7$ can be considered to be a mode of the sequence $[9,9,8,8,7,7]$.
You gave UFO an array $a$ of length $n$. To thank you, UFO decides to construct another array $b$ of length $n$ such that $a_i$ is a mode of the sequence $[b_1, b_2, \ldots, b_i]$ for all $1 \leq i \leq n$.
However, UFO doesn't know how to construct array $b$, so you must help her. Note that $1 \leq b_i \leq n$ must hold for your array for all $1 \leq i \leq n$.

Input
The first line contains $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of $a$.
The following line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ numbers $b_1, b_2, \ldots, b_n$ ($1 \leq b_i \leq n$) on a new line. It can be shown that $b$ can always be constructed. If there are multiple possible arrays, you may print any.

Note
Let's verify the correctness for our sample output in test case $2$.
At $i = 1$, $1$ is the only possible mode of $[1]$.
At $i = 2$, $1$ is the only possible mode of $[1, 1]$.
At $i = 3$, $1$ is the only possible mode of $[1, 1, 2]$.
At $i = 4$, $1$ or $2$ are both modes of $[1, 1, 2, 2]$. Since $a_i = 2$, this array is valid.


---

## 2050B (rating 1100)
**Title:** Transfusion
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$. In one operation, you can pick an index $i$ from $2$ to $n-1$ inclusive, and do one of the following actions:
Decrease $a_{i-1}$ by $1$, then increase $a_{i+1}$ by $1$.

Decrease $a_{i+1}$ by $1$, then increase $a_{i-1}$ by $1$.

After each operation, all the values must be non-negative. Can you make all the elements equal after any number of operations?

Input
First line of input consists of one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
First line of each test case consists of one integer $n$ ($3 \le n \le 2\cdot 10^5$).
Second line of each test case consists of $n$ integers $a_i$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ of all test cases doesn't exceed $2\cdot 10^5$.

Output
For each test case, print "YES" without quotation marks if it is possible to make all the elements equal after any number of operations; otherwise, print "NO" without quotation marks.
You can print answers in any register: "yes", "YeS", "nO" — will also be considered correct.


---

## 2060D (rating 1100)
**Title:** Subtract Min Sort
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a$ consisting of $n$ positive integers.
You can perform the following operation any number of times.
Select an index $i$ ($1 \le i \lt n$), and subtract $\min(a_i,a_{i+1})$ from both $a_i$ and $a_{i+1}$.

Determine if it is possible to make the sequence non-decreasing by using the operation any number of times.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$).
The second line of each test case contains $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
If it is possible to make the sequence non-decreasing, print "YES" on a new line. Otherwise, print "NO" on a new line.
You can output the answer in any case. For example, the strings "yEs", "yes", and "Yes" will also be recognized as positive responses.

Note
In the first test case, the array is already sorted.
In the second test case, we can show that it is impossible.
In the third test case, after performing an operation on $i=1$, the array becomes $[0,1,2,3]$, which is now in nondecreasing order.


---

## 2061B (rating 1100)
**Title:** Kevin and Geometry
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Kevin has $n$ sticks with length $a_1,a_2,\ldots,a_n$.
Kevin wants to select $4$ sticks from these to form an isosceles trapezoid$^{\text{∗}}$ with a positive area. Note that rectangles and squares are also considered isosceles trapezoids. Help Kevin find a solution. If no solution exists, output $-1$.
$^{\text{∗}}$An isosceles trapezoid is a convex quadrilateral with a line of symmetry bisecting one pair of opposite sides. In any isosceles trapezoid, two opposite sides (the bases) are parallel, and the two other sides (the legs) are of equal length.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($4 \le n \le 2\cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^8$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output $4$ integers — the lengths of sticks. If no solution exists, output $-1$.
If there are multiple solutions, print any of them.

Note
In the first test case, you can form an isosceles trapezoid with bases of length $5$ and $10$, and two legs of length $5$.
In the second test case, you can form an isosceles trapezoid with two bases of length $5$ and two legs of length $10$. A rectangle is considered an isosceles trapezoid here.
In the third test case, there are no sticks with the same length. It's impossible to form an isosceles trapezoid.
In the fourth test case, it's impossible to form an isosceles trapezoid with a positive area.


---

## 2063B (rating 1100)
**Title:** Subsequence Update
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

After Little John borrowed expansion screws from auntie a few hundred times, eventually she decided to come and take back the unused ones.But as they are a crucial part of home design, Little John decides to hide some in the most unreachable places — under the eco-friendly wood veneers.
You are given an integer sequence $a_1, a_2, \ldots, a_n$, and a segment $[l,r]$ ($1 \le l \le r \le n$).
You must perform the following operation on the sequence exactly once.
Choose any subsequence$^{\text{∗}}$ of the sequence $a$, and reverse it. Note that the subsequence does not have to be contiguous.

Formally, choose any number of indices $i_1,i_2,\ldots,i_k$ such that $1 \le i_1 \lt i_2 \lt \ldots \lt i_k \le n$. Then, change the $i_x$-th element to the original value of the $i_{k-x+1}$-th element simultaneously for all $1 \le x \le k$.
Find the minimum value of $a_l+a_{l+1}+\ldots+a_{r-1}+a_r$ after performing the operation.
$^{\text{∗}}$A sequence $b$ is a subsequence of a sequence $a$ if $b$ can be obtained from $a$ by the deletion of several (possibly, zero or all) element from arbitrary positions.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains three integers $n$, $l$, $r$ ($1 \le l \le r \le n \le 10^5$) — the length of $a$, and the segment $[l,r]$.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_{i} \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output the minimum value of $a_l+a_{l+1}+\ldots+a_{r-1}+a_r$ on a separate line.

Note
On the second test case, the array is $a=[1,2,3]$ and the segment is $[2,3]$.
After choosing the subsequence $a_1,a_3$ and reversing it, the sequence becomes $[3,2,1]$. Then, the sum $a_2+a_3$ becomes $3$. It can be shown that the minimum possible value of the sum is $3$.


---

## 2064B (rating 1100)
**Title:** Variety is Discouraged
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Define the score of an arbitrary array $b$ to be the length of $b$ minus the number of distinct elements in $b$. For example:
The score of $[1, 2, 2, 4]$ is $1$, as it has length $4$ and only $3$ distinct elements ($1$, $2$, $4$).
The score of $[1, 1, 1]$ is $2$, as it has length $3$ and only $1$ distinct element ($1$).
The empty array has a score of $0$.

You have an array $a$. You need to remove some non-empty contiguous subarray from $a$ at most once.
More formally, you can do the following at most once:
pick two integers $l$, $r$ where $1 \le l \le r \le n$, and
delete the contiguous subarray $[a_l,\ldots,a_r]$ from $a$ (that is, replace $a$ with $[a_1,\ldots,a_{l - 1},a_{r + 1},\ldots,a_n]$).

Output an operation such that the score of $a$ is maximum; if there are multiple answers, output one that minimises the final length of $a$ after the operation. If there are still multiple answers, you may output any of them.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains an integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each testcase contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le n$).
The sum of $n$ across all testcases does not exceed $2 \cdot 10^5$.

Output
For each testcase, if you wish to not make a move, output $0$.
Otherwise, output two integers $l$ and $r$ ($1 \le l \le r \le n$), representing the left and right bound of the removed subarray.
The removed subarray should be chosen such that the score is maximized, and over all such answers choose any of them that minimises the final length of the array.

Note
In the first testcase, we have two options:
do nothing: the score of $[1]$ is $1-1=0$.
remove the subarray with $l=1$, $r=1$: we remove the only element, and we get an empty array with score $0$.

Therefore, the maximum score possible is $0$. However, since we need to additionally minimise the final length of the array, we must output the second option with $l=r=1$. Note that the first option of doing nothing is incorrect, since it has a longer final length.In the second testcase, no subarray is selected, so after which $a$ is still $[1, 1, 1, 1, 1]$. This has length $5$ and $1$ distinct element, so it has a score of $5 - 1 = 4$. This can be proven to be a shortest array which maximises the score.
In the third testcase, the subarray selected is $[2, \color{red}1, \color{red}3, 2]$, after which $a$ becomes $[2, 2]$. This has length $2$ and $1$ distinct element, so it has a score of $2 - 1 = 1$. This can be proven to be a shortest array which maximises the score.


---

## 2065C1 (rating 1100)
**Title:** Skibidus and Fanum Tax (easy version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. In this version, $m = 1$.
Skibidus has obtained two arrays $a$ and $b$, containing $n$ and $m$ elements respectively. For each integer $i$ from $1$ to $n$, he is allowed to perform the operation at most once:
Choose an integer $j$ such that $1 \leq j \leq m$. Set $a_i := b_j - a_i$. Note that $a_i$ may become non-positive as a result of this operation.

Skibidus needs your help determining whether he can sort $a$ in non-decreasing order$^{\text{∗}}$ by performing the above operation some number of times.
$^{\text{∗}}$$a$ is sorted in non-decreasing order if $a_1 \leq a_2 \leq \ldots \leq a_n$.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n \leq 2 \cdot 10^5$, $\textbf{m = 1}$).
The following line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
The following line of each test case contains $m$ integers $b_1, b_2, \ldots, b_m$ ($1 \leq b_i \leq 10^9$).
It is guaranteed that the sum of $n$ and the sum of $m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, if it is possible to sort $a$ in non-decreasing order, print "YES" on a new line. Otherwise, print "NO" on a new line.
You can output the answer in any case. For example, the strings "yEs", "yes", and "Yes" will also be recognized as positive responses.

Note
In the first test case, $[5]$ is already sorted.
In the second test case, it can be shown that it is impossible.
In the third test case, we can set $a_3:=b_1-a_3=6-2=4$. The sequence $[1,4,4,5]$ is in nondecreasing order.
In the last case, we can apply operations on each index. The sequence becomes $[-1,0,1]$, which is in nondecreasing order.


---

## 2070B (rating 1100)
**Title:** Robot Program
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There is a robot on the coordinate line. Initially, the robot is located at the point $x$ ($x \ne 0$). The robot has a sequence of commands of length $n$ consisting of characters, where L represents a move to the left by one unit (from point $p$ to point $(p-1)$) and R represents a move to the right by one unit (from point $p$ to point $(p+1)$).
The robot starts executing this sequence of commands (one command per second, in the order they are presented). However, whenever the robot reaches the point $0$, the counter of executed commands is reset (i. e. it starts executing the entire sequence of commands from the very beginning). If the robot has completed all commands and is not at $0$, it stops.
Your task is to calculate how many times the robot will enter the point $0$ during the next $k$ seconds.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of a test case contains three integers $n$, $x$ and $k$ ($1 \le n \le 2 \cdot 10^5$; $-n \le x \le n$; $n \le k \le 10^{18}$).
The second line of a test case contains a string $s$ consisting of $n$ characters L and/or R.
Additional constraint on the input: the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the number of times the robot will enter the point $0$ during the next $k$ seconds.

Note
In the first example, the robot moves as follows: $2 \rightarrow 1 \rightarrow \underline{0} \rightarrow -1 \rightarrow -2 \rightarrow -1$. The robot has completed all instructions from the sequence and is not at $0$. So it stops after $5$ seconds and the point $0$ is entered once.
In the second example, the robot moves as follows: $-1 \rightarrow \underline{0} \rightarrow 1 \rightarrow \underline{0} \rightarrow 1 \rightarrow \underline{0} \rightarrow 1 \rightarrow \underline{0} \rightarrow 1$. The robot worked $8$ seconds and the point $0$ is entered $4$ times.
In the third example, the robot moves as follows: $-2 \rightarrow -3 \rightarrow -2 \rightarrow -1 \rightarrow \underline{0} \rightarrow -1$. The robot worked $5$ seconds and the point $0$ is entered once.
In the fourth example, the robot moves as follows: $3 \rightarrow 2 \rightarrow 3 \rightarrow 4 \rightarrow 3 \rightarrow 2$. The robot has completed all instructions from the sequence and is not at $0$. So it stops after $5$ seconds, without reaching the point $0$.


---

## 2071B (rating 1100)
**Title:** Perfecto
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A permutation $p$ of length $n$$^{\text{∗}}$ is perfect if, for each index $i$ ($1 \le i \le n$), it satisfies the following:
The sum of the first $i$ elements $p_1 + p_2 + \ldots + p_i$ is not a perfect square$^{\text{†}}$.

You would like things to be perfect. Given a positive integer $n$, find a perfect permutation of length $n$, or print $-1$ if none exists.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).
$^{\text{†}}$A perfect square is an integer that is the square of an integer, e.g., $9=3^2$ is a perfect square, but $8$ and $14$ are not.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first and only line of each test case contains a single integer $n$ ($1 \le n \le 5 \cdot 10^5$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^6$.

Output
For each test case:
If no solution exists, print a single integer $-1$.
Otherwise, print $n$ integers $p_1,p_2,\ldots,p_n$ — the perfect permutation you find.

If there are multiple solutions, print any of them.

Note
In the first test case, there is only one permutation with length $n = 1$ that is $p = [1]$, which is not perfect:
$p_1 = 1 = x^2$ for $x = 1$.

In the second test case, one possible perfect permutation with length $n = 4$ is $p = [2, 4, 1, 3]$:
$p_1 = 2 \neq x^2$;
$p_1 + p_2 = 2 + 4 = 6 \neq x^2$;
$p_1 + p_2 + p_3 = 2 + 4 + 1 = 7 \neq x^2$;
$p_1 + p_2 + p_3 + p_4 = 2 + 4 + 1 + 3 = 10 \neq x^2$.

In the third test case, one possible perfect permutation with length $n = 5$ is $p = [5, 1, 4, 3, 2]$:
$p_1 = 5 \neq x^2$;
$p_1 + p_2 = 5 + 1 = 6 \neq x^2$;
$p_1 + p_2 + p_3 = 5 + 1 + 4 = 10 \neq x^2$;
$p_1 + p_2 + p_3 + p_4 = 5 + 1 + 4 + 3 = 13 \neq x^2$;
$p_1 + p_2 + p_3 + p_4 + p_5 = 5 + 1 + 4 + 3 + 2 = 15 \neq x^2$.


---

## 2074C (rating 1100)
**Title:** XOR and Triangle
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This time, the pink soldiers have given you an integer $x$ ($x \ge 2$).
Please determine if there exists a positive integer $y$ that satisfies the following conditions.
$y$ is strictly less than $x$.
There exists a non-degenerate triangle$^{\text{∗}}$ with side lengths $x$, $y$, $x \oplus y$. Here, $\oplus$ denotes the bitwise XOR operation.

Additionally, if there exists such an integer $y$, output any.
$^{\text{∗}}$A triangle with side lengths $a$, $b$, $c$ is non-degenerate when $a+b \gt c$, $a+c \gt b$, $b+c \gt a$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 2000$). The description of the test cases follows.
The only line of each test case contains a single integer $x$ ($2 \le x \le 10^9$).

Output
For each test case, print one integer on a separate line. The integer you must output is as follows:
If there exists an integer $y$ satisfying the conditions, output the value of $y$ ($1 \le y \lt x$);
Otherwise, output $-1$.

If there exist multiple integers that satisfy the conditions, you may output any.

Note
In the first test case, there exists a non-degenerate triangle with side lengths $3$, $5$, and $3 \oplus 5 = 6$. Therefore, $y=3$ is a valid answer.
In the second test case, $1$ is the only possible candidate for $y$, but it cannot make a non-degenerate triangle. Therefore, the answer is $-1$.


---

## 2078B (rating 1100)
**Title:** Vicious Labyrinth
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Axium Crisis - ak+q

There are $n$ cells in a labyrinth, and cell $i$ ($1 \leq i \leq n$) is $n - i$ kilometers away from the exit. In particular, cell $n$ is the exit. Note also that each cell is connected to the exit but is not accessible from any other cell in any way.
In each cell, there is initially exactly one person stuck in it. You want to help everyone get as close to the exit as possible by installing a teleporter in each cell $i$ ($1 \leq i \leq n$), which translocates the person in that cell to another cell $a_i$.
The labyrinth owner caught you in the act. Amused, she let you continue, but under some conditions:
Everyone must use the teleporter exactly $k$ times.
No teleporter in any cell can lead to the same cell it is in. Formally, $i \neq a_i$ for all $1 \leq i \leq n$.

You must find a teleporter configuration that minimizes the sum of distances of all individuals from the exit after using the teleporter exactly $k$ times while still satisfying the restrictions of the labyrinth owner.
If there are many possible configurations, you can output any of them.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first and only line of each test case contains two integers $n$ and $k$ ($2 \leq n \leq 2 \cdot 10^5$, $1 \leq k \leq 10^9$) — the number of cells in the labyrinth and the value $k$.
It is guaranteed that the total sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ integers — the destinations of the teleporters $a_1, a_2, \ldots, a_n$ in order, satisfying the given conditions ($1 \leq a_i \leq n$, $a_i \neq i$).

Note
In the first test case, the position of each person is as follows.
Before teleporting: $[1, 2]$.
First teleportation: $[2, 1]$.

The distance sum is $(2-2) + (2-1) = 1$, which is the minimum possible.
In the second test case, the position of each person is as follows.
Before teleporting: $[1, 2, 3]$.
First teleportation: $[2, 3, 2]$.
Second teleportation: $[3, 2, 3]$.

The distance sum is $(3-3) + (3-2) + (3-3) = 1$, which is the minimum possible.


---

## 2084B (rating 1100)
**Title:** MIN = GCD
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a positive integer sequence $a$ of length $n$. Determine if it is possible to rearrange $a$ such that there exists an integer $i$ ($1 \le i \lt n$) satisfying $$ \min([a_1,a_2,\ldots,a_i])=\gcd([a_{i+1},a_{i+2},\ldots,a_n]). $$
Here $\gcd(c)$ denotes the greatest common divisor of $c$, which is the maximum positive integer that divides all integers in $c$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^{18}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output "Yes" if it is possible, and "No" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, rearrange $a$ to $[1,1]$ and let $i=1$, then $\min([1])=\gcd([1])$.
In the second test case, it can be shown that it is impossible.
In the third test case, rearrange $a$ to $[3,2,2]$ and let $i=2$, then $\min([3,2])=\gcd([2])$.
In the fifth test case, rearrange $a$ to $[3,4,5,6,9]$ and let $i=3$, then $\min([3,4,5])=\gcd([6,9])$.


---

## 2086B (rating 1100)
**Title:** Large Array and Segments
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There is an array $a$ consisting of $n$ positive integers, and a positive integer $k$. An array $b$ is created from array $a$ according to the following rules:
$b$ contains $n \cdot k$ numbers;
the first $n$ numbers of array $b$ are the same as the numbers of array $a$, that is, $b_{i} = a_{i}$ for $i \le n$;
for any $i \gt n$, it holds that $b_{i} = b_{i - n}$.

For example, if $a = [2, 3, 1, 4]$ and $k = 3$, then $b = [2, 3, 1, 4, 2, 3, 1, 4, 2, 3, 1, 4]$.
Given a number $x$, it is required to count the number of such positions $l$ ($1 \le l \le n \cdot k$), for which there exists a position $r \ge l$, such that the sum of the elements of array $b$ on the segment $[l, r]$ is at least $x$ (in other words, $b_{l} + b_{l+1} + \dots + b_{r} \ge x$).

Input
Each test consists of several test cases. The first line contains one integer $t$ ($1 \le t \le 10^{4}$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains three integers $n$, $k$, $x$ ($1 \le n, k \le 10^{5}$; $1 \le x \le 10^{18}$).
The second line of each test case contains $n$ integers $a_{i}$ ($1 \le a_{i} \le 10^{8}$).
Additional constraints on the input:
the sum of $n$ across all test cases does not exceed $2 \cdot 10^{5}$;
the sum of $k$ across all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, output one integer — the number of suitable positions $l$ in the array $b$.

Note
In the first test case, the array $b$ looks like this:
$$[3, 4, 2, 1, 5, 3, 4, 2, 1, 5, 3, 4, 2, 1, 5]$$
There are $12$ positions $l$ for which there exists a suitable position $r$. Here are some (not all) of them:
$l = 1$, for which there is a position $r = 6$, the sum over the segment $[1, 6]$ equals $18$;
$l = 2$, for which there is a position $r = 5$, the sum over the segment $[2, 5]$ equals $12$;
$l = 6$, for which there is a position $r = 9$, the sum over the segment $[6, 9]$ equals $10$.


---

## 2094D (rating 1100)
**Title:** Tung Tung Sahur
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have two drums in front of you: a left drum and a right drum. A hit on the left can be recorded as "L", and a hit on the right as "R".
The strange forces that rule this world are fickle: sometimes, a blow sounds once, and sometimes it sounds twice. Therefore, a hit on the left drum could have sounded as either "L" or "LL", and a hit on the right drum could have sounded as either "R" or "RR".
The sequence of hits made is recorded in the string $p$, and the sounds heard are in the string $s$. Given $p$ and $s$, determine whether it is true that the string $s$ could have been the result of the hits from the string $p$.
For example, if $p=$"LR", then the result of the hits could be any of the strings "LR", "LRR", "LLR", and "LLRR", but the strings "LLLR" or "LRL" cannot.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) – the number of independent test cases.
The first line of each test case contains the string $p$ ($1 \le |p| \le 2 \cdot 10^5$) consisting only of the characters "R" and "L", where $|p|$ denotes the length of the string $p$.
The second line of each test case contains the string $s$ ($1 \le |p| \le |s| \le 2 \cdot 10^5$) consisting only of the characters "R" and "L".
It is guaranteed that the sum of $|s|$ does not exceed $2\cdot 10^5$ across all test cases.

Output
For each set of input data, output "YES" if $s$ can be the heard sound, and "NO" otherwise. You may output in any case.


---

## 2096B (rating 1100)
**Title:** Wonderful Gloves
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are the proud owner of many colorful gloves, and you keep them in a drawer. Each glove is in one of $n$ colors numbered $1$ to $n$. Specifically, for each $i$ from $1$ to $n$, you have $l_i$ left gloves and $r_i$ right gloves with color $i$.
Unfortunately, it's late at night, so you can't see any of your gloves. In other words, you will only know the color and the type (left or right) of a glove after you take it out of the drawer.
A matching pair of gloves with color $i$ consists of exactly one left glove and one right glove with color $i$. Find the minimum number of gloves you need to take out of the drawer to guarantee that you have at least $k$ matching pairs of gloves with different colors.
Formally, find the smallest positive integer $x$ such that:
For any set of $x$ gloves you take out of the drawer, there will always be at least $k$ matching pairs of gloves with different colors.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$, $k$ ($1 \leq k \leq n \leq 2 \cdot 10^5$) — the number of different colors, and the minimum number of required matching pairs of gloves.
The second line of each test case contains $n$ integers $l_1, l_2, \ldots, l_n$ ($1 \leq l_i \leq 10^9$) — the number of left gloves with color $i$ for each $i$ from $1$ to $n$.
The third line of each test case contains $n$ integers $r_1, r_2, \ldots, r_n$ ($1 \leq r_i \leq 10^9$) — the number of right gloves with color $i$ for each $i$ from $1$ to $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of gloves you need to take out of the drawer.

Note
In the first test case, you must take out all of the gloves, so the answer is $6$.
In the second test case, the answer is $101$. If you take out $100$ gloves or fewer, then it is possible that all of them are left gloves, which means you won't have a matching pair of gloves.
In the third test case, the answer is $303$. If you only take out $302$ gloves, then one possible scenario is as follows:
Color $1$: $100$ left gloves, $200$ right gloves
Color $2$: $1$ left glove, $0$ right gloves
Color $3$: $0$ left gloves, $1$ right glove

You only have multiple matching pairs of gloves with color $1$. So you won't have at least $2$ matching pairs of gloves with different colors.


---

## 2103B (rating 1100)
**Title:** Binary Typewriter
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary string $s$ of length $n$ and a typewriter with two buttons: 0 and 1. Initially, your finger is on the button 0. You can do the following two operations:
Press the button your finger is currently on. This will type out the character that is on the button.
Move your finger to the other button. If your finger is on button 0, move it to button 1, and vice versa.

The cost of a binary string is defined as the minimum number of operations needed to type the entire string.
Before typing, you may reverse at most one substring$^{\text{∗}}$ of $s$. More formally, you can choose two indices $1\le l\le r\le n$, and reverse the substring $s_{l\ldots r}$, resulting in the new string $s_1s_2\ldots s_{l-1}s_rs_{r-1}\ldots s_ls_{r+1}\ldots s_n$.
Your task is to find the minimum possible cost among all strings obtainable by performing at most one substring reversal on $s$.
$^{\text{∗}}$A string $a$ is a substring of a string $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1\le n\le 2\cdot 10^5$) — the length of the binary string $s$.
The second line of each test case contains a binary string $s_1s_2\ldots s_n$ ($s_i = \mathtt{0}$ or $s_i = \mathtt{1}$) — the characters of the binary string $s$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the minimum cost of string $s$ after performing at most one substring reversal.

Note
In the first test case, we can choose not to reverse any substrings. We can do operation $1$ three times to type 000.
In the second test case, we can choose not to reverse any substrings. We can do operation $2$ to move our finger to button 1. Then, we do operation $1$ three times to type 111.
In the third test case, we can choose not to reverse any substring. We can do operation $1$ to type 0. Then, we do operation $2$ to move our finger to button 1. Finally, we do operation $1$ two times to type 11, resulting in the final string 011 using only $4$ operations.
In the fourth test case, we can reverse the substring $s_{1\ldots 3}$, resulting in the string 001. We can do operation $1$ two times to type 00. Then we do operation $2$ to move our finger to button 1. Finally, we do operation $1$ once to type 1, resulting in the final string 001 using only $4$ operations.
In the fifth test case, we can reverse the substring $s_{2\ldots 3}$, resulting in the string 11001. The cost of the string is $8$ as we can do the following sequence of operations:
Do operation $2$ to move our finger to button 1.
Do operation $1$ two times to type 11.
Do operation $2$ to move our finger to button 0.
Do operation $1$ two times to type 00.
Do operation $2$ to move our finger to button 1.
Do operation $1$ once to type 1.

In the sixth test case, we can reverse the substring $s_{5\ldots 17}$, resulting in the string 1101111011001001000. It can be proven that the minimum number of operations needed to type the binary string is $29$.


---

## 2104C (rating 1100)
**Title:** Card Game
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. They have $n$ cards numbered from $1$ to $n$. At the beginning of the game, some of these cards are given to Alice, and the rest are given to Bob.
Card with number $i$ beats card with number $j$ if and only if $i \gt j$, with one exception: card $1$ beats card $n$.
The game continues as long as each player has at least one card. During each turn, the following occurs:
Alice chooses one of her cards and places it face up on the table;
Bob, seeing Alice's card, chooses one of his cards and places it face up on the table;
if Alice's card beats Bob's card, both cards are taken by Alice. Otherwise, both cards are taken by Bob.

A player can use a card that they have taken during one of the previous turns.
The player who has no cards at the beginning of a turn loses. Determine who will win if both players play optimally.

Input
The first line contains a single integer $t$ ($1 \le t \le 5000$) — the number of test cases.
Each test case consists of two lines:
the first line contains a single integer $n$ ($2 \le n \le 50$) — the number of cards;
the second line contains $n$ characters, each either A or B. If the $i$-th character is A, then card number $i$ is initially given to Alice; otherwise, it is given to Bob.

Additional constraint on the input: in each test case, at least one card is initially given to Alice, and at least one card is initially given to Bob.

Output
For each test case, output Alice if Alice wins with optimal play, or Bob if Bob wins. It can be shown that if both players play optimally, the game will definitely end in a finite number of turns with one of the players winning.

Note
In the first test case, Alice has only one card, and Bob has only one card. Since Alice's card beats Bob's card, she wins after the first turn.
In the second test case, Alice has only one card, and Bob has only one card. Since Bob's card beats Alice's card, he wins after the first turn.
In the third test case, there are two possible game scenarios:
if Alice plays the card $1$ on the first turn, Bob can respond with the card $2$ and take both cards. Then, Alice has to play the card $3$ on the second turn, and Bob will respond by playing the card $4$. Then, he wins;
if Alice plays the card $3$ on the first turn, Bob can respond with the card $4$ and take both cards. Then, Alice has to play the card $1$, and Bob can respond either with the card $2$ or the card $3$. Then, he wins.

In the fourth test case, there are two possible game scenarios:
if Alice plays the card $2$ on the first turn, Bob can respond with the card $3$ and take both cards. Then, Alice has to play the card $4$ on the second turn, and Bob will respond by playing the card $1$. Then, he wins;
if Alice plays the card $4$ on the first turn, Bob can respond with the card $1$ and take both cards. Then, Alice has to play the card $2$, and Bob can respond either with the card $3$ or the card $4$. Then, he wins.


---

## 2107B (rating 1100)
**Title:** Apples in Boxes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tom and Jerry found some apples in the basement. They decided to play a game to get some apples.
There are $n$ boxes, and the $i$-th box has $a_i$ apples inside. Tom and Jerry take turns picking up apples. Tom goes first. On their turn, they have to do the following:
Choose a box $i$ ($1 \le i \le n$) with a positive number of apples, i.e. $a_i \gt 0$, and pick $1$ apple from this box. Note that this reduces $a_i$ by $1$.
If no valid box exists, the current player loses.
If after the move, $\max(a_1, a_2, \ldots, a_n) - \min(a_1, a_2, \ldots, a_n) \gt k$ holds, then the current player (who made the last move) also loses.

If both players play optimally, predict the winner of the game.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n,k$ ($2 \le n \le 10^5,1\le k \le 10^9$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print "Tom" (without quotes) if Tom will win, or "Jerry" (without quotes) otherwise.

Note
Note that neither player is necessarily playing an optimal strategy in the following games, just to give you an idea of how the game is going.
In the first test case of the example, one possible situation is shown as follows.
Tom takes an apple from the first box. The array $a$ becomes $[1, 1, 2]$. Tom does not lose because $\max(1, 1, 2) - \min(1, 1, 2) = 1 \le k$.
Jerry takes an apple from the first box as well. The array $a$ becomes $[0, 1, 2]$. Jerry loses because $\max(0, 1, 2) - \min(0, 1, 2) = 2 \gt k$.


---

## 2111B (rating 1100)
**Title:** Fibonacci Cubes
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There are $n$ Fibonacci cubes, where the side of the $i$-th cube is equal to $f_{i}$, where $f_{i}$ is the $i$-th Fibonacci number.
In this problem, the Fibonacci numbers are defined as follows:
$f_{1} = 1$
$f_{2} = 2$
$f_{i} = f_{i - 1} + f_{i - 2}$ for $i \gt 2$

There are also $m$ empty boxes, where the $i$-th box has a width of $w_{i}$, a length of $l_{i}$, and a height of $h_{i}$.
For each of the $m$ boxes, you need to determine whether all the cubes can fit inside that box. The cubes must be placed in the box following these rules:
The cubes can only be stacked in the box such that the sides of the cubes are parallel to the sides of the box;
Every cube must be placed either on the bottom of the box or on top of other cubes in such a way that all space below the cube is occupied;
A larger cube cannot be placed on top of a smaller cube.

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 10^{3}$) — the number of test cases. The description of the test cases follows.
In the first line of each test case, there are two integers $n$ and $m$ ($2 \le n \le 10, 1 \le m \le 2 \cdot 10^{5}$) — the number of cubes and the number of empty boxes.
The next $m$ lines of each test case contain $3$ integers $w_{i}$, $l_{i}$, and $h_{i}$ ($1 \le w_{i}, l_{i}, h_{i} \le 150$) — the dimensions of the $i$-th box.
Additional constraints on the input:
The sum of $m$ across all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, output a string of length $m$, where the $i$-th character is equal to "1" if all $n$ cubes can fit into the $i$-th box; otherwise, the $i$-th character is equal to "0".

Note
In the first test case, only one box is suitable. The cubes can be placed in it as follows:
[img]


---

## 2111C (rating 1100)
**Title:** Equal Values
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$, consisting of $n$ integers.
In one operation, you are allowed to perform one of the following actions:
Choose a position $i$ ($1 \lt i \le n$) and make all elements to the left of $i$ equal to $a_i$. That is, assign the value $a_i$ to all $a_j$ ($1 \le j \lt i$). The cost of such an operation is $(i - 1) \cdot a_i$.
Choose a position $i$ ($1 \le i \lt n$) and make all elements to the right of $i$ equal to $a_i$. That is, assign the value $a_i$ to all $a_j$ ($i \lt j \le n$). The cost of such an operation is $(n - i) \cdot a_i$.

Note that the elements affected by an operation may already be equal to $a_i$, but that doesn't change the cost.
You are allowed to perform any number of operations (including zero). What is the minimum total cost to make all elements of the array equal?

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 5 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$).
The sum of $n$ over all test cases does not exceed $5 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum total cost of operations to make all elements of the array equal.

Note
In the first test case, you can perform the operation twice:
choose $i = 3$ and make all elements to the left of it equal to it, the cost will be $2 \cdot 1 = 2$;
choose $i = 3$ and make all elements to the right of it equal to it, the cost will be $1 \cdot 1 = 1$.

The total cost is $2 + 1 = 3$.
In the second test case, all elements are already equal, so no operations need to be performed.


---

## 2112B (rating 1100)
**Title:** Shrinking Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call an array $b$ beautiful if it consists of at least two elements and there exists a position $i$ such that $|b_i - b_{i + 1}| \le 1$ (where $|x|$ is the absolute value of $x$).
You are given an array $a$, and as long as it consists of at least two elements, you can perform the following operation:
Choose two adjacent positions $i$ and $i + 1$ in the array $a$.
Choose an integer $x$ such that $\min(a_i, a_{i + 1}) \le x \le \max(a_i, a_{i + 1})$.
Remove the numbers $a_i$ and $a_{i + 1}$ from the array, and insert the number $x$ in their place. Obviously, the size of the array will decrease by $1$.

Calculate the minimum number of operations required to make the array beautiful, or report that it is impossible.

Input
The first line contains one integer $t$ ($1 \le t \le 200$) — the number of test cases.
The first line of each test case contains one integer $n$ ($2 \le n \le 1000$) — the size of the array $a$.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — the array $a$ itself.

Output
For each test case, output one integer — the minimum number of operations needed to make the array $a$ beautiful, or $-1$ if it is impossible to make it beautiful.

Note
In the first test case, the given array is already beautiful, as $|a_2 - a_3| = |3 - 3| = 0$.
In the second test case, it is impossible to make the array beautiful, as applying the operation would reduce its size to less than two.
In the third test case, you can, for example, choose $a_1$ and $a_2$ and replace them with the number $2$. The resulting array $[2, 3, 7]$ is beautiful.
In the fourth test case, you can, for example, choose $a_2$ and $a_3$ and replace them with the number $3$. The resulting array $[1, 3, 2]$ is beautiful.


---

## 2122B (rating 1100)
**Title:** Pile Shuffling
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ binary piles, the $i$-th of which consists of $a_i$ zeros on the top and $b_i$ ones on the bottom.
In one operation, you can take the top element of any pile and move it to any position in any pile, including the pile it was taken from.
[img] Solution of the first example test case. Calculate the minimum number of operations required to make it so that the $i$-th pile consists of $c_i$ zeros on the top and $d_i$ ones on the bottom.
Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the number of piles.
Then $n$ lines follow, the $i$-th containing four integers $a_i$, $b_i$, $c_i$, $d_i$ ($0 \leq a_i, b_i, c_i, d_i \leq 10^9$) — the original and target state of the $i$-th pile.
It is guaranteed that there exists a sequence of operations that transforms the piles into the target state.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the minimum number of operations required to achieve the target state.

Note
The solution of the first test case is shown in the statement.
In the second test case, an optimal solution is to do the following:
[img]
In the third test case, all piles are already in their target state.


---

## 2125C (rating 1100)
**Title:** Count Good Numbers
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

A prime number is a positive integer that has exactly two divisors: $1$ and itself. The first several prime numbers are $2, 3, 5, 7, 11, \dots$.
Prime factorization of a positive integer is representing it as a product of prime numbers. For example:
the prime factorization of $111$ is $3 \cdot 37$;
the prime factorization of $43$ is $43$;
the prime factorization of $12$ is $2 \cdot 2 \cdot 3$.

For every positive integer, its prime factorization is unique (if you don't consider the order of primes in the product).
We call a positive integer good if all primes in its factorization consist of at least two digits. For example:
$343 = 7 \cdot 7 \cdot 7$ is not good;
$111 = 3 \cdot 37$ is not good;
$1111 = 11 \cdot 101$ is good;
$43 = 43$ is good.

You have to calculate the number of good integers from $l$ to $r$ (endpoints included).

Input
The first line contains one integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
Each test case consists of one line containing two integers $l$ and $r$ ($2 \le l \le r \le 10^{18}$).

Output
For each test case, print one integer — the number of good integers from $l$ to $r$.


---

## 2126C (rating 1100)
**Title:** I Will Definitely Make It
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ towers, numbered from $1$ to $n$. Tower $i$ has a height of $h_i$. At time $0$, you are on the tower with index $k$, and the current water level is $1$.
Every second, the water level rises by $1$ unit. At any moment, if the water level becomes strictly greater than the height of the tower you are on, you perish.
You have a magical ability: at moment $x$, you can start teleporting from tower $i$ to tower $j$, which will take $\lvert h_i - h_j \rvert$ seconds. That is, until moment $x + \lvert h_i - h_j \rvert$, you will be on tower $i$, and at moment $x + \lvert h_i - h_j \rvert$, you will move to tower $j$. You can start a new teleportation at the same moment you just arrived at tower $j$.
For example, if $n=k=4$, $h=[4, 4, 4, 2]$, then if you start teleporting from tower $4$ to tower $1$ at moment $0$, the movement will look as follows:
[img] Note that if the height of tower $1$ were $5$, you would not be able to teleport to it immediately, as you would be submerged at moment $2$.
Your goal is to reach any tower with the maximum height before the water covers you.
Determine if this is possible.

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 10^5$) — the number of towers and the index of the tower you are initially on.
The second line contains $n$ integers $h_1, h_2, \dots, h_n$ ($1 \le h_i \le 10^9$) — the heights of the towers.
It is guaranteed that the sum of all $n$ across all test cases does not exceed $10^5$.

Output
For each test case, output one line: "YES", if you can reach the tower with the maximum height before the water covers you, or "NO" otherwise.
You may output each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes", and "YES" will be accepted as a positive answer.

Note
In the first test case, the only possible path is: $3 \rightarrow 2 \rightarrow 1 \rightarrow 4 \rightarrow 5$.
In the second test case, regardless of the order, it will not be possible to reach the tallest tower.
In the third test case, one of the possible paths is: $4 \rightarrow 1$.


---

## 2128B (rating 1100)
**Title:** Deque Process
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

We say that an array $a$ of size $n$ is bad if and only if there exists $1 \leq i \leq n - 4$ such that one of the following conditions holds:
$a_i \lt a_{i+1} \lt a_{i+2} \lt a_{i+3} \lt a_{i+4}$
$a_i \gt a_{i+1} \gt a_{i+2} \gt a_{i+3} \gt a_{i+4}$

An array is good if and only if it's not bad. For example:
$a = [3, \color{red}{1, 2, 4, 5, 6}]$ is bad because $a_2 \lt a_3 \lt a_4 \lt a_5 \lt a_6$.
$a = [\color{red}{7, 6, 5, 4, 1}, 2, 3]$ is bad because $a_1 \gt a_2 \gt a_3 \gt a_4 \gt a_5$.
$a = [7, 6, 5, 1, 2, 3, 4]$ is good.

You're given a permutation$^{\text{∗}}$ $p_1, p_2, \ldots, p_n$.
You must perform $n$ turns. At each turn, you must remove either the leftmost or the rightmost remaining element in $p$. Let $q_i$ be the element removed at the $i$-th turn.
Choose which element to remove at each turn so that the resulting array $q$ is good. We can show that under the given constraints, it's always possible.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($5 \leq n \leq 100\,000$) — the length of the array.
The second line of each test case contains $n$ integers $p_1, p_2, \ldots, p_n$ ($1 \leq p_i \leq n$, $p_i$ are pairwise distinct) — elements of the permutation.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $200\,000$.

Output
For each test case, you must output a string $s$ of length $n$. For every $1 \leq i \leq n$, at the $i$-th turn:
$s_i = \texttt{L}$ means that you removed the leftmost element of $p$
$s_i = \texttt{R}$ means that you removed the rightmost element of $p$

We can show that an answer always exists. If there are multiple solutions, print any of them.

Note
In the first test case, the sequence $\color{blue}{\texttt{RRR}}\color{red}{\texttt{LLLL}}$ results in $q = [\color{blue}{7}, \color{blue}{6}, \color{blue}{5}, \color{red}{1}, \color{red}{2}, \color{red}{3}, \color{red}{4}]$.
In the second test case, the sequence $\color{red}{\texttt{LL}}\color{blue}{\texttt{RR}}\color{red}{\texttt{LL}}\color{blue}{\texttt{RR}}\color{red}{\texttt{L}}$ results in $q = [\color{red}{1}, \color{red}{3}, \color{blue}{2}, \color{blue}{4}, \color{red}{6}, \color{red}{8}, \color{blue}{5}, \color{blue}{7}, \color{red}{9}]$.


---

## 2130B (rating 1100)
**Title:** Pathless
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is an array $a_1, a_2, \ldots, a_n$ consisting of values $0$, $1$, and $2$, and an integer $s$. It is guaranteed that $a_1, a_2, \ldots, a_n$ contains at least one $0$, one $1$, and one $2$.
Alice wants to start from index $1$ and perform steps of length $1$ to the right or to the left, and reach index $n$ at the end. While Alice moves, she calculates the sum of the values she is visiting, and she wants the sum to be exactly $s$.
Formally, Alice wants to find a sequence $[i_1, i_2, \ldots, i_m]$ of indices, such that:
$i_1 = 1$, $i_m = n$.
$1 \leq i_j \leq n$ for all $1 \le j \le m$.
$|i_{j} - i_{j+1}| = 1$ for all $1 \leq j \lt m$.
$a_{i_1} + a_{i_2} + \ldots + a_{i_m} = s$.

However, Bob wants to rearrange $a_1, a_2, \ldots, a_n$ to prevent Alice from achieving her target. Determine whether it is possible to rearrange $a_1, a_2, \ldots, a_n$ such that Alice cannot find her target sequence (even if Alice is smart enough). If it is possible, you also need to output the rearranged array $a_1, a_2, \ldots, a_n$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $s$ ($3 \le n \le 50$, $0 \le s \le 1000$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 2$).
It is guaranteed that $a$ contains at least one $0$, one $1$, and one $2$.

Output
For each test case, if it is possible to rearrange $a$ such that Alice cannot find her target sequence, output $n$ integers — such rearrangement of $a$. Otherwise, output $-1$ instead.

Note
In the first test case, any rearrangement of $a$ can prevent Alice from achieving her target.
In the second test case, regardless of rearranging $a$, Alice can always find the sequence $[1,2,3]$ as her target sequence.
In the third test case,there is no rearrangement of $a$ that can prevent Alice from achieving her target. For example, for $a=[0,2,1]$, Alice can find the sequence $[1,2,3,2,3]$ as her target sequence.


---

## 2131C (rating 1100)
**Title:** Make it Equal
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given two multisets $S$ and $T$ of size $n$ and a positive integer $k$, you may perform the following operations any number (including zero) of times on $S$:
Select an element $x$ in $S$, and remove one occurrence of $x$ in $S$. Then, either insert $x+k$ into $S$, or insert $|x-k|$ into $S$.

Determine if it is possible to make $S$ equal to $T$. Two multisets $S$ and $T$ are equal if every element appears the same number of times in $S$ and $T$.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$, $ 1 \le k \le 10^9$) — the size of $S$ and the constant, respectively.
The second line contains $n$ integers $S_1,S_2,\ldots,S_n$ ($0 \le S_i \le 10^9$) — the elements in $S$.
The third line contains $n$ integers $T_1,T_2,\ldots,T_n$ ($0 \le T_i \le 10^9$) — the elements in $T$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" if it is possible to make $S$ equal to $T$, and "NO" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, we can remove one occurrence of $1$ from $S$ and insert $|1-k|=|1-3|=2$ into $S$, making $S$ equal to $T$.
In the second test case, we can remove one occurrence of $4$ from $S$ and insert $4+k=4+8=12$ into $S$, making $S$ equal to $T$.
In the last test case, we can show that it is impossible to make $S$ equal to $T$.


---

## 2137C (rating 1100)
**Title:** Maximum Even Sum
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $a$ and $b$. You are to perform the following procedure:
First, you choose an integer $k$ such that $b$ is divisible by $k$. Then, you simultaneously multiply $a$ by $k$ and divide $b$ by $k$.
Find the greatest possible even value of $a+b$. If it is impossible to make $a+b$ even, output $-1$ instead.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $a$ and $b$ ($1 \leq a,b \leq a\cdot b \leq 10^{18})$.

Output
For each test case, output the maximum even value of $a+b$ on a new line.

Note
In the first test case, it can be shown it is impossible for $a+b$ to be even.
In the second test case, the optimal $k$ is $2$. The sum is $2+4=6$.


---

## 2138A (rating 1100)
**Title:** Cake Assignment
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Chocola and Vanilla love cakes. Today, the manager of a cake shop gave them a total of $2^{k+1}$ cakes. The cakes were distributed evenly, so each of them initially received $2^k$ cakes.
However, Chocola and Vanilla now want to redistribute the cakes such that Chocola ends up with exactly $x$ cakes and Vanilla gets the remaining $2^{k+1}-x$ cakes.
In one step, they can perform exactly one of the following two operations:
Chocola gives half of her cakes to Vanilla. This operation is only allowed if Chocola currently has an even number of cakes.
Vanilla gives half of her cakes to Chocola. This operation is only allowed if Vanilla currently has an even number of cakes.

Your task is to determine the minimum number of steps required to reach the target distribution and to output any valid sequence of operations achieving that minimum.
It can be proven that, under the given constraints, a valid solution always exists, and the minimum number of steps required is at most $120$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains two integers $k$ and $x$ ($1 \le k \le 60$, $1 \le x \le 2^{k+1}-1$) — each person initially received $2^k$ cakes, and $x$ is the number of cakes Chocola should have after redistribution.

Output
For each test case, output a single integer $n$ ($0\le n\le 120$) representing the minimum number of steps required for them to redistribute the cakes accordingly.
On the next line, output $n$ integers $o_1, o_2, \ldots, o_n$ ($o_i = \mathtt{1}$ or $o_i = \mathtt{2}$), where $o_i = \mathtt{1}$ means that in the $i$-th step, Chocola gave half of her cakes to Vanilla (operation 1), and $o_i = \mathtt{2}$ means that Vanilla gave half of her cakes to Chocola (operation 2).

Note
In the first test case, they can use the following steps so that Chocola has exactly $x = 3$ cakes and Vanilla has exactly $2 ^ {k + 1} - x = 5$ cakes. We use $\{a, b\}$ to denote that Chocola currently has $a$ cakes and Vanilla currently has $b$ cakes.
$$\{4, 4\} \xrightarrow{o_1 = \mathtt{2}} \{6, 2\} \xrightarrow{o_2 = \mathtt{1}} \{3, 5\}$$
In the second test case, Chocola already has exactly $x = 4$ cakes and Vanilla already has exactly $2 ^ {k + 1} - x = 4$ cakes, so no operations are required.
In the third test case, they can use the following steps so that Chocola has exactly $x = 7$ cakes and Vanilla has exactly $2 ^ {k + 1} - x = 9$ cakes.
$$\{8, 8\} \xrightarrow{o_1 = \mathtt{2}} \{12, 4\} \xrightarrow{o_2 = \mathtt{2}} \{14, 2\} \xrightarrow{o_3 = \mathtt{1}} \{7, 9\}$$


---

## 2146B (rating 1100)
**Title:** Merging the Sets
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ sets $S_1,S_2,\ldots,S_n$, where each element in the sets is an integer between $1$ and $m$.
You want to choose some of the sets (possibly none or all), such that every integer between $1$ and $m$ is included in at least one of the chosen sets.
You have to determine whether there exist at least three ways to choose the sets.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($2 \leq n \leq 5\cdot 10^4$, $1\le m \leq 10^5$) — the number of sets and the upper bound of the integers in the sets.
Then $n$ lines follow, the $i$-th line first containing an integer $l_i$ ($1\le l_i\le m$) — the size of set $S_i$.
Then $l_i$ integers $S_{i,1}, S_{i,2}, \ldots, S_{i, l_i}$ follow in the same line ($1\le S_{i,1} \lt S_{i,2} \lt \cdots \lt S_{i, l_i}\le m$) — the elements of set $S_i$.
Let $L=\sum\limits_{i=1}^n l_i$. It is guaranteed that:
The sum of $n$ over all test cases does not exceed $5\cdot 10^4$;
The sum of $m$ over all test cases does not exceed $10^5$;
The sum of $L$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print "YES" if there exist at least three ways to choose the sets. Otherwise, print "NO".
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, there are $5\ge 3$ possible ways to choose the sets:
$S_1$ — both $1$ and $2$ are included in $S_1$;
$S_1$ and $S_2$ — $1$ is included in $S_1$ and $S_2$, and $2$ is included in $S_1$;
$S_1$ and $S_3$ — $1$ is included in $S_1$, and $2$ is included in $S_1$ and $S_3$;
$S_2$ and $S_3$ — $1$ is included in $S_2$, and $2$ is included in $S_3$;
$S_1$, $S_2$, and $S_3$ — $1$ is included in $S_1$ and $S_2$, and $2$ is included in $S_1$ and $S_3$.

Note that it is invalid to choose $S_2$ only because $2$ is not included in $S_2$.
In the second test case, the only way is to choose all the sets.
In the third test case, $5$ does not appear in any of the sets, so there is no way to choose the sets.
In the fourth test case, choosing any non-empty collection of the sets is valid, so the number of ways is $2^5-1=31\ge3$.


---

## 2155B (rating 1100)
**Title:** Abraham's Great Escape
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Abraham is a brave explorer who goes where no other programmer has gone before. For his next expedition, he plans to investigate a peculiar maze. He knows that the maze is an $n \times n$ grid with an arrow in each cell that points in one of four directions: up, down, left and right. Abraham also knows that if he stands on an arrow, he will be forced to follow the arrows starting from that cell. Each arrow moves Abraham exactly $1$ cell in the direction that it is pointing. If he reaches an arrow that points towards the outside of the maze, Abraham will escape the maze.
Abraham doesn't know how the arrows are arranged, so he wants to plan for multiple scenarios. He tasks you with finding an arrangement of arrows in the grid such that there are exactly $k$ starting cells from which he can escape the maze.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The only line of each test case contains two integers $n$, $k$ ($2 \le n \le 100$, $0 \le k \le n^2$) — the size of the grid and the number of cells from which Abraham should be able to escape.
It is guaranteed that the sum of $n^2$ over all test cases does not exceed $10^5$.

Output
For each test case, do one of the following:
If there exists a grid satisfying the requirement, print YES and then print $n$ lines with $n$ characters in each line indicating the direction of the arrows. Each character should be one of U (up), R (right), L (left), or D (down).
Otherwise, declare that the task is impossible by printing NO.

If there are multiple solutions, print any of them.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, no matter which cell Abraham stands in initially, he will eventually exit the maze as he will move upward successively; thus, he can escape from all $4$ cells, as required.
In the second test case, Abraham eventually escapes if he stands on one of the following:
Any cell in the first row (all of which are U)
Any cell in the third column (one of which is U and the other two R)

There is no other cell where he can stand and escape. We see that Abraham can escape from exactly $5$ cells in this arrangement, as required.
In the third test case, it can be proved that there's no arrangement of arrows so that Abraham can escape from exactly $3$ cells.


---

## 2160B (rating 1100)
**Title:** Distinct Elements
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $c$, let $f(c)$ be the number of distinct elements in $c$. For example, $f([1,2,2])=2$ because there are two distinct elements in $[1,2,2]$: $1$ and $2$. Also, define $c[i,j]$ as the subarray$^{\text{∗}}$ of $c$ bounded by positions $i$ and $j$ (that is, the array $[c_i,c_{i+1},\ldots,c_j]$).
There is an array $a$ of size $n$. An array $b$ of $n$ elements is constructed such that $b_i=f(a[1,i])+f(a[2,i])+\ldots+f(a[i,i])$. You are given the array $b$. Find any possible $a$ with elements $1 \leq a_i \leq n$. It is guaranteed that at least one possible $a$ exists.
$^{\text{∗}}$An array $x$ is a subarray of an array $y$ if $x$ can be obtained from $y$ by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^5$) – the number of elements in $a$ and $b$.
The second line of each test case contains $n$ integers $b_1,b_2,\ldots,b_n$ ($1 \leq b_i \leq 10^{18}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print any possible $a$ on a new line. The array $a$ should satisfy $1\leq a_i\leq n$.
For every test case, it is guaranteed at least one $a$ that satisfies the conditions exists.

Note
Let's verify our output for the second test case is correct:
$b_1=f([2])=1$
$b_2=f([2,3])+f([3])=2+1=3$
$b_3=f([2,3,2])+f([3,2])+f([2])=2+2+1=5$


---

## 2162C (rating 1100)
**Title:** Beautiful XOR
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $a$ and $b$. You are allowed to perform the following operation any number of times (including zero):
choose any integer $x$ such that $0 \le x \le a$ (the current value of $a$, not initial),
set $a := a \oplus x$. Here, $\oplus$ represents the bitwise XOR operator.

After performing a sequence of operations, you want the value of $a$ to become exactly $b$.
Find a sequence of at most $100$ operations (values of $x$ used in each operation) that transforms $a$ into $b$, or report that it is impossible.
Note that you are not required to find the minimum number of operations, but any valid sequence of at most $100$ operations.

Input
The first line of input contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Each test case contains two integers $a$ and $b$ ($1 \le a, b \le 10^9$).

Output
For each test case, if it is impossible to obtain $b$ from $a$ using the allowed operations, print a single line containing $-1$.
Otherwise, on the first line print a single integer $k$ ($0 \le k \le 100$) — the number of operations. On the second line print $k$ integers ($x_1, x_2, \dots , x_k$) — the chosen values of $x$ in the order you apply them.
If there are multiple valid sequences, you may print any one of them.

Note
For the first test case,
choose $x = 7$, now $a$ becomes equal to $9 \oplus 7 = 14$.
choose $x = 8$, now $a$ becomes equal to $14 \oplus 8 = 6$.

Thus, we can make $a = b$.For the fourth test case, choosing $x = 5$ makes $a = b$.


---

## 2169B (rating 1100)
**Title:** Drifting Away
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There's a river flowing in front of Monocarp's house, which can be represented as a strip of cells. In some cells, there is a strong current, while in others, there is no current. It can be represented as a string $s$, consisting of the following characters:
the "less-than" sign ('<') — leftward current;
the "greater-than" sign ('>') — rightward current;
an asterisk ('*') — no current.

At first, Monocarp chooses the cell to start his journey along the river at.
If there is a current in the cell, where Monocarp is at the moment, he is carried to the neighboring cell in the direction of the current. If there is no neighboring cell (i. e., a leftward current in cell $1$ or a rightward current in cell $n$), Monocarp ends up on the shore. Each move takes one minute.
If there is no current in the cell, where Monocarp is at the moment, he rows to the neighboring cell on the left or to the neighboring cell on the right. If there is no neighboring cell in the direction where Monocarp decides to row to, he ends up on the shore. Each move also takes one minute.
Monocarp wants to sail along the river for as long as possible. If Monocarp can sail infinitely, print $-1$. Otherwise, print the maximum time Monocarp can sail along the river before ending up on the shore.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The only line of each test case contains a string $s$ ($1 \le |s| \le 3 \cdot 10^5$), consisting only of characters '<' (leftward current), '>' (rightward current), '*' (no current). The ASCII codes are $60$, $62$, and $42$, respectively.
An additional constraint on the input: the total length of strings $s$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, output a single integer:
$-1$, if Monocarp can sail along the river infinitely;
the maximum time Monocarp can sail along the river before ending up on the shore, otherwise.


---

## 2171C1 (rating 1100)
**Title:** Renako Amaori and XOR Game (easy version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yup. I couldn't do this any longer. No. Freaking. Way.
— Renako Amaori

This is the easy version of the problem. The only difference between the easy and hard versions is that in the easy version, $a_i, b_i \leq 1$.
Renako is stuck between a rock and a hard place... and by that, of course, I mean Ajisai and Mai! Both of them want to hang out with her, and she just can't decide! So Ajisai and Mai have decided to play the XOR game.
Ajisai and Mai are given arrays $a$ and $b$ of length $n$ ($0\leq a_i, b_i\leq {\color{red}{1}}$). They will play a game that lasts for $n$ turns, where Ajisai moves on odd-numbered turns and Mai moves on even-numbered turns. On the $i$-th turn, the player to move may choose to swap $a_i$ and $b_i$, or pass.
Note that if a swap occurs, the index that is being swapped must match the turn number. For example, on the first turn, Ajisai may choose to swap $a_1$ and $b_1$, or pass. On the second turn, Mai may choose to swap $a_2$ and $b_2$, or pass. This continues for $n$ turns. Thus, only Ajisai can swap odd indices, and only Mai can swap even indices.
At the end of the game, Ajisai achieves a score of $a_1 \oplus a_2 \oplus \dots \oplus a_n$, and Mai achieves a score of $b_1 \oplus b_2 \oplus \dots \oplus b_n$$^{\text{∗}}$. The player with the higher score wins. If the players have the same score, the game ends in a tie.
Determine the outcome of the game with optimal play. More formally, one player is considered to win with optimal play if there exists a strategy for them such that they always win, regardless of their opponent's choices. The game is considered a tie with optimal play if neither player has such a strategy.
$^{\text{∗}}$$\oplus$ denotes the bitwise XOR operation

Input
The first line contains a single integer $t$ ($1\leq t\leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1\leq n\leq 2\cdot 10^5$).
The second line of each test case contains $n$ integers, $a_1, a_2, \dots, a_n$ ($0\leq a_i\leq 1$).
The third line of each test case contains $n$ integers, $b_1, b_2, \dots, b_n$ ($0\leq b_i\leq 1$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output on a single line "Ajisai" if Ajisai wins with optimal play, "Mai" if Mai wins with optimal play, or "Tie" if the game ends in a tie with optimal play.
You may output the answer in any case (upper or lower). For example, the strings "mAi", "mai", "MAI", and "maI" will be recognized as "Mai".

Note
In the first example, one way the game might play out is as follows:
On turn 1, Ajisai chooses to swap $a_1$ and $b_1$. Now the arrays are $a = [1, 0, 0, 1]$ and $b = [1, 0, 1, 1]$.
On turn 2, Mai chooses to pass.
On turn 3, Ajisai chooses to swap $a_3$ and $b_3$. Now the arrays are $a = [1, 0, 1, 1]$ and $b = [1, 0, 0, 1]$.
On turn 4, Mai chooses to swap $a_4$ and $b_4$. Now the arrays are $a = [1, 0, 1, 1]$ and $b = [1, 0, 0, 1]$.
Now, Ajisai's final score is $1\oplus 0\oplus 1\oplus 1 = 1$ and Mai's final score is $1\oplus 0\oplus 0\oplus 1 = 0$. Therefore, Ajisai wins the game.
It is not guaranteed that the above description is representative of optimal play.


---

## 2173B (rating 1100)
**Title:** Niko's Tactical Cards
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Niko is playing a game. Her score is denoted by an integer $k$ which is $0$ initially.
The game has $n$ turns. On the $i$-th turn, Niko is given a red card with an integer $a_i$ on it, as well as a blue card with an integer $b_i$ on it. She must choose exactly one of the cards and update her score according to her choice:
If she chooses the red card, her score becomes $k - a_i$, where $k$ is her score before the turn.
If she chooses the blue card, her score becomes $b_i - k$, where $k$ is her score before the turn.

After this, the game proceeds to the next turn, or ends if it is the $n$-th turn.
Your task is to find the maximum possible score Niko can obtain at the end of the game.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of turns.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^9 \le a_i \le 10^9$).
The third line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($-10^9 \le b_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the maximum possible score Niko can obtain at the end of the game.

Note
In the first test case, one optimal strategy is as follows:
Turn0123Card Chosen—BlueRedRedScore$0$$-3 - 0 = -3$$-3 - (-8) = 5$$5 - (-1) = 6$ In the second test case, one optimal strategy is as follows: Turn012345Card Chosen—BlueBlueBlueBlueRedScore$0$$-5$$8$$-9$$13$$12$


---

## 2179C (rating 1100)
**Title:** Blackslex and Number Theory
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Blackslex worked too hard and started dreaming about numbers. Solve the following task from his dreams.
You are given an array $a_1, a_2, \ldots, a_n$.
In one operation you choose an index $i$ ($1 \le i \le n$) and an integer $x$ which is at least $k$ and set $$ a_i := a_i \bmod x, $$ where $u \bmod v$ denotes the remainder of dividing $u$ by $v$.
Your goal is to make all elements of the array identical. Among all positive integers $k$, determine the maximum $k$ for which there exists a finite sequence of the above operations that makes all array elements equal.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$, all values of $a$ are distinct).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum positive integer $k$ such that it is possible to make all elements of the array identical using any number of operations with moduli $x$ restricted to $k \le x$.


---

## 2183B (rating 1100)
**Title:** Yet Another MEX Problem
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$, and an integer $k$. Let $f(l,r)$ be the value of $\operatorname{mex}(a_l,a_{l+1},\ldots,a_r)$$^{\text{∗}}$. You want to perform the following operation $n-k+1$ times:
Let the current length of the sequence be $|a|$. You need to find an interval $[l, r]$ of length $k$ such that $\operatorname{max}_{i=1}^{|a|-k+1} f(i, i+k-1) = f(l, r).$ In other words, you need to select a window of size $k$ such that among all windows of size $k$, the window you selected has the maximum $\operatorname{mex}$. If multiple $[l,r]$ exist, you may select any. Then, you must select any integer $i$ such that $l \leq i \leq r$, and delete $a_i$ from $a$. That is, your new sequence will be $[a_1, a_2, \ldots, a_{i-1}, a_{i+1}, a_{i+2}, \ldots, a_n]$.

For example, in the array $[1,2,0,1,3,0]$ with $k=3$, the two possible $(l,r)$ pairs are $(1,3)$ and $(2,4)$ (since they each have $\operatorname{mex} 3$, which is the maximum among all windows of size $3$). Therefore, you can remove any one of the indices $1,2,3,4$ in your next move.
After $n - k + 1$ operations, you will have a sequence of length $k-1$. Your objective is to maximize the $\operatorname{mex}$ of the remaining elements. Please output the maximum $\operatorname{mex}$ possible.
$^{\text{∗}}$The minimum excluded (MEX) of a collection of integers $c_1, c_2, \ldots, c_k$ is defined as the smallest non-negative integer $x$ which does not occur in the collection $c$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two positive integers $n$ and $k$ ($2 \le k \le n \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($0 \le a_i \le n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
Output a single non-negative integer representing your answer.

Note
In the first test case, we can select the interval $[1,3]$. Then, delete $a_2$ to obtain $[0,0]$. The process terminates, and the $\operatorname{mex}$ of the remaining elements is $1$.
In the third test case, we can perform the following operations:
Select $i=1,j=3$. This is allowed because the $\operatorname{mex}$ of all windows of size $3$ is $3,0,3$, and the window $[1,3]$ has a $\operatorname{mex}$ of $3$, which is the largest. Then, remove $a_2$. The sequence is now $[0,2,1,0]$.
Select $i=2,j=4$. Then, remove $a_2$. The sequence is now $[0,1,0]$.
Select $i=1,j=3$. Then, remove $a_1$. The sequence is now $[1,0]$. The process terminates, and the final $\operatorname{mex}$ is $2$.


---

## 2184B (rating 1100)
**Title:** Hourglass
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vadim's hourglass measures $s$ minutes. He flipped it over, and the time started. Every $k$ minutes, Vadim will flip his hourglass again. He will do this even if the sand is still falling. Also, if the sand has already finished falling but there are still some minutes left, Vadim will wait for the required time and only then flip the hourglass. Each flip is done instantly.
However, Vadim needs to leave for errands in $m$ minutes, and he will stop flipping the hourglass (if Vadim needs to flip the hourglass in the last minute, he will do so). Determine how many minutes the sand will continue to fall after Vadim leaves.

Input
Each test consists of several test cases. The first line contains a single integer $t$ $(1 \le t \le 10^4)$ — the number of test cases. The following lines describe the test cases.
In a single line of each test case, there are three integers $s$, $k$, and $m$ — the number of minutes the hourglass measures, the number of minutes after which the hourglass flips, and the number of minutes after which Vadim will leave for errands $(1 \le s, k, m \le 10^9)$.

Output
For each test case, output how many minutes the sand will continue to fall after Vadim leaves.

Note
In the first test case, Vadim will flip the hourglass just as the sand stops falling, then $4$ minutes pass, Vadim leaves, and $4$ minutes will remain.
In the second test case, Vadim will flip the hourglass at the $10$-th minute, in the next $5$ minutes the sand will completely finish falling, and in $2$ minutes Vadim will leave, resulting in $0$ minutes remaining.
In the third test case, $2$ minutes of sand have already fallen before the first flip, so after the flip, this sand will continue to fall. After $1$ minute, $1$ minute will remain.
In the fourth test case, $7$ minutes of sand have already fallen before the first flip, Vadim will perform it and immediately leave, so $7$ minutes will remain.


---

## 2184C (rating 1100)
**Title:** Huge Pile
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrei has a huge pile of $n$ apples. He can divide the pile into two smaller piles: if there are $x$ apples in the pile, he will get piles with $\lfloor \frac{x}{2} \rfloor$$^{\text{∗}}$ and $\lceil \frac{x}{2} \rceil$$^{\text{†}}$ apples. This division takes Andrei $1$ minute.
Andrei wants to eat $k$ apples, but he doesn't want to count them at all. That is why he wants to obtain a pile that contains exactly $k$ apples. Determine whether it is possible to achieve this by performing pile divisions. If it is possible, find the minimum possible time for Andrei to obtain a pile with exactly $k$ apples.
$^{\text{∗}}$$\lfloor \frac{x}{2} \rfloor$ — the largest integer $\le \frac{x}{2}$.
$^{\text{†}}$$\lceil \frac{x}{2} \rceil$ — the smallest integer $\ge \frac{x}{2}$.

Input
Each test consists of several test cases. The first line contains a single integer $t$ $(1 \le t \le 10^4)$ — the number of test cases. The following lines describe the test cases.
In the only line of each test case, two integers $n$ and $k$ are given — the number of apples in the huge pile and the number of apples that Andrei wants to obtain in one pile $(1 \le n, k \le 10^9)$.

Output
For each test case, output $-1$ if it is impossible to obtain a pile with exactly $k$ apples. Otherwise, output the minimum possible time required to obtain such a pile.

Note
In the first test case, after the first division, two piles of $5$ apples will be created. If one of them is divided, it will result in piles with $2$ and $3$ apples, so the answer is $2$.
In the second test case, if the pile is divided into two, it will result in piles with $5$ and $6$ apples, so the answer is $1$.
In the third test case, it is only possible to obtain piles with $1$, $2$, $3$, $5$, $6$, $10$, $11$, or $21$ apples, so the answer is $-1$.


---

## 2185D (rating 1100)
**Title:** OutOfMemoryError
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Bessie has an array of $n$ integers $a_1, a_2, \ldots, a_n$. Bessie performs $m$ operations on the array. The $i$-th operation sets $a_{b_i} = a_{b_i} + c_i$.
Unfortunately, due to rising RAM costs, Bessie's computer has limited memory, and whenever any element of the array is greater than $h$, her computer crashes, and every element in the array is reset to its original value.
After all operations have been performed, output the array $a$.

Input
The first line of the input contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains three integers $n, m, h$ ($1 \le n, m \le 2 \cdot 10^5$, $1 \leq h \leq 10^9$) — the length of array $a$, the number of operations performed, and the maximum value that Bessie's computer can store without crashing.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le h$) — the array $a$.
The next $m$ lines contain two integers $b_i, c_i$ ($1 \leq b_i \leq n$, $0 \leq c_i \leq 10^9$) — the operations that Bessie performs on the array.
It is guaranteed that the sum of $n$ and the sum of $m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the array $a$ after all operations have been performed.

Note
For the first test case, the array $a$ is changed as follows:
Before all operations, $a = [1, 2, 1]$.
After the first operation, $a = [5, 2, 1]$.
After the second operation, $a = [5, 6, 1]$, but since $6 \gt h$, the computer crashes, and $a = [1, 2, 1]$.
After the third operation, $a = [1, 2, 4]$.
After the fourth operation, $a = [1, 2, 4]$.

For the third test case, each operation causes the computer to crash, so $a = [1, 0, 0, 0]$.


---

## 2193D (rating 1100)
**Title:** Monster Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have been gifted a new game called "Elatyh". In the game, you are given $n$ swords, each with its own strength. In particular, the sword numbered $i$ has a strength of $a_i$. The game consists of $n$ levels, each of which features a monster.
You start at level $1$ and progress further. To pass level $i$ and move on to level $i + 1$, you need to defeat the monster at level $i$. To defeat the monster at level $i$, you need to deal it $b_i$ sword strikes. The swords in the game are very fragile, so they can only deal one strike before breaking. If you complete level $n$ or run out of swords, you can finish the game and proceed to score calculation.
Before the game, you are allowed to choose the difficulty level. If you choose difficulty $x$, swords with a strength less than $x$ will not affect the monsters. The game score in this case is equal to $x$ multiplied by the number of levels completed. Your task is to choose the game difficulty in such a way as to maximize the game score.

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases. The following describes the test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ $(1\le a_i\le 10^9)$.
The third line of each test case contains $n$ integers $b_1, b_2, \dots, b_n$ $(1\le b_i\le n)$.
It is guaranteed that the sum of the values of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the maximum game score.

Note
Consider the first test case. Optimal difficulty to choose is $3$. If difficulty is $3$, you can deal strikes with swords number $2$ and $3$. With $2$ swords you can complete $1$ level, so the game score is $3\cdot 1 = 3$.


---

## 2195C (rating 1100)
**Title:** Dice Roll Sequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Consider the following cube $D$ where numbers $x$ and $7-x$ lie on opposite sides:
[img] Image generated by Nano Banana Pro. A sequence $b$ of integers from $1$ to $6$ is called a dice roll sequence if it satisfies the following condition:
All pairs of adjacent elements lie on adjacent$^{\text{∗}}$ sides of the cube.

For example, $[1,4,2]$ is a dice roll sequence, while $[3,4,6,3]$ is not because $3$ and $4$ are not on adjacent sides of the dice. Additionally, $[2,2,4]$ is not a dice roll sequence because $2$ and $2$ are on the same (not adjacent) side of the dice.
Given a sequence $a$ of $n$ integers from $1$ to $6$, you can perform the following operation any number of times (possibly zero).
Select an index $1 \le i \le n$ and an integer $1 \le x \le 6$. Then, change the value of $a_i$ to $x$.

Please determine the minimum number of operations required to make $a$ a dice roll sequence.
$^{\text{∗}}$Two sides of the cube $S$ and $T$ are called adjacent if they share exactly one edge of the cube. Do note that this condition implies $S \neq T$ as well.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 3 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le 6$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, output the minimum number of operations required to make $a$ a dice roll sequence.

Note
For the first test case, the sequence $a$ is $[1,4,2]$. As this is already a dice roll sequence, the answer is $0$.
For the second test case, the sequence $a$ is $[3,4,6,3]$.
Changing exactly one element, you can get $[3,\color{red}{5},6,3]$, which is a dice roll sequence.
For the third test case, the sequence $a$ is $[6,1,4,3,1,3,2,5,4,4]$.
Changing exactly $4$ elements, you can get $[\color{red}{5},1,4,\color{red}{2},1,3,2,\color{red}{1},\color{red}{5},4]$, which is a dice roll sequence.


---

## 2197B (rating 1100)
**Title:** Array and Permutation
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a permutation $p$ of length $n$$^{\text{∗}}$ and an array $a$ of length $n$.
We call the permutation $p$ generating for the array $a$ if the array $a$ can be obtained from the permutation $p$ by applying some number of operations (possibly zero) of the following type:
Choose an index $i$ ($1 \le i \lt n$) and perform one of two replacements:
$p_{i} := p_{i + 1}$;
$p_{i + 1} := p_{i}$.

In other words, in one operation, you can choose two adjacent elements of the array and copy the value of one into the other.
You are required to report whether the permutation $p$ is generating for the array $a$.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^{5}$) — the length of the array and the permutation.
The second line of each test case contains $n$ integers $p_1, p_2, \ldots, p_n$ ($1 \le p_{i} \le n$) — the elements of the permutation.
The third line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_{i} \le n$) — the elements of the array.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, output "YES" if the permutation $p$ is generating for the array $a$, otherwise output "NO".
You may output each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes", and "YES" will be accepted as a positive answer.

Note
In the first test case, the array is generated from the permutation using one operation:
$i = 2$ and $p_{i + 1} := p_{i}$.

In the second test case, it is impossible to obtain $a$ from $p$.
In the third test case, it is necessary to perform $2$ operations:
$i = 1$ and $p_{i} := p_{i + 1}$;
$i = 2$ and $p_{i + 1} := p_{i}$.


---

## 2208B (rating 1100)
**Title:** Cyclists
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Bob likes to play an interesting tower defense game on his mobile phone. In the game, he must play cards to defeat his opponents!
There are $n$ cards placed in a queue called a deck. At any moment, Bob is only able to play the cards that are currently placed in the first $k$ positions in the deck. In each turn, Bob selects a card placed in the first $k$ positions, removes it from the deck, plays it, and then places the same card back at the bottom of the deck. In other words, in each turn an element from the first $k$ elements in the queue is selected, moved to the end of the queue, and all elements placed after it are moved one index to the front.
One card is called the win-condition, and Bob wants to play it as many times as possible. However, each card also has a cost needed to play. The $i$-th card (initially placed at the $i$-th position) costs Bob $a_i$ energy every time it is played. The total cost of cards played must not exceed $m$. Initially, the win-condition card is placed at the $p$-th place in the queue.
You need to find out the maximum number of times the win-condition card can be played, ensuring that the total cost does not exceed $m$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 5000$). The description of the test cases follows.
The first line of each test case contains four integers $n,k,p,m$ ($1\le k,p\le n\le 5000$, $1\le m\le 5000$), denoting the number of cards, the number of cards that are playable at a time, the initial position of the win-condition, and the total energy available.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1\le a_i\le m$) denoting the cost of each card.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each test case, output one integer in one line, denoting the maximum times the win-condition can be played.

Note
In the first test case, we can only play the first card in the deck, and playing it will use all the energy. Since the win-condition is the second card, we can't play it before energy runs out. Therefore, the answer is $0$.
In the second test case, we can play all the cards in the deck. The optimal strategy is obviously only playing the win-condition. Since it costs $1$ energy to play and we have $6$ energy in total, we can play it $6$ times before energy runs out. Therefore, the answer is $6$.
In the third test case, we can play cards as follows: (the win condition is colored red)
The initial deck is $[2,\color{red}{1},2]$.
Play the first card: The deck becomes $[\color{red}{1},2,2]$.
Play the first card again: The deck becomes $[2,2,\color{red}{1}]$.
Play the first card once again: The deck becomes $[2,\color{red}{1},2]$.
Play the second card: The deck becomes $[2,2,\color{red}{1}]$.
In the process, we have played the win-condition for $2$ times, and we used $6$ energy in total. It can be shown that no strategy allows us to play the win-condition more than $2$ times with no more than $6$ points of energy; therefore, the answer is $2$.
In the fourth test case, it can be shown that we can play the win-condition no more than once. This is achievable by always playing the $4$-th card in the deck. Therefore, the answer is $1$.


---

## 2211B (rating 1100)
**Title:** Mickey Mouse Constructive
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a$, let $f(a)$ be the number of ways to partition $a$ into one or more subarrays$^{\text{∗}}$ such that:
Each element appears in exactly one subarray.
All subarrays have the same sum.

For example, if $a=[1,1]$, then $f(a)=2$, because there are two such ways to partition $[1,1]$:
$[1,1]$, where the only subarray has sum $2$.
$[1]+[1]$, where both subarrays have sum $1$.

You are given two integers $x$ and $y$. Find the minimum value of $f(a)$ over all arrays $a$ of length $x+y$, consisting of $x$ copies of the number $1$, and $y$ copies of the number $-1$ in some order. Since this answer may be large, output the answer modulo $676\,767\,677$. Additionally, you should construct one array that achieves this minimal value.
$^{\text{∗}}$An array $b$ is a subarray of an array $c$ if $b$ can be obtained from $c$ by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $x$ and $y$ ($0 \leq x,y \leq 2\cdot 10^5$). It is guaranteed that $x+y \geq 1$.
It is guaranteed that the sum of $x$ over all test cases does not exceed $2\cdot 10^5$, and the sum of $y$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output two lines: the minimum value of $f(a)$ over all valid arrays $a$ modulo $676\,767\,677$, and an example of an array that achieves the minimal result. Note you are minimizing $f(a)$, and taking that minimum value modulo $676\,767\,677$, not finding the minimal possible result of $f(a)$ mod $676\,767\,677$.

Note
In the first test case, $x=2$ and $y=0$. The only possible array is $a=[1,1]$, with $f(a)=2$ as explained above.
In the second case, $x=1$ and $y=1$. One possible array that minimizes $f(a)$ is $a=[1,-1]$, where $f(a)=1$ (as the only way to partition into subarrays with all subarrays having equal sum is $[[1,-1]]$).


---

## 2218D (rating 1100)
**Title:** The 67th OEIS Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Macaque, being a terrible problemsetter, decided to search for funny sequences on the OEIS$^{\text{∗}}$ one day, so he could gain inspiration for his doomed problemsetting job for the Pan-Mammalian Olympiad in Informatics (PMOI). To his delight, he found one, and thought it would be funny to make you, his loyal tester, solve it:
Construct a sequence $a$ containing $n$ integers such that $\operatorname{gcd}(a_i, a_{i+1})$ $^{\text{†}}$ is distinct over all $1 \leq i \leq n - 1$. It is guaranteed that at least one sequence $a$ exists.
$^{\text{∗}}$Online Encyclopedia of Integer Sequences, the favourite website of math nerds, overly astute testers, and insufficiently rigorous coordinators.
$^{\text{†}}$$\operatorname{gcd}(x,y)$ refers to the greatest common divisor of integers $x$ and $y$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.
The following $t$ lines contain one integer $n$ ($2 \leq n \leq 10^4$) — the desired length of the sequence.
It is guaranteed the sum of $n$ over all test cases does not exceed $10^4$.

Output
For each query, output your answer — a sequence $a$ of $n$ space-separated integers ($1 \le a_i \le 10^{18}$).

Note
In the first test case, the sequence $[1, 6, 2]$ is a possible answer. This is because $\gcd(1, 6)$ is not equal to $\gcd(6, 2)$.
In the second test case, the sequence $[134, 67, 69, 207, 414]$ is a possible answer. This is because the values of $\gcd(a_i, a_{i+1})$ for all $i$ between $1$ and $n-1$ are distinct. For reference, they are $67$, $1$, $69$ and $207$.


---

## 2222B (rating 1100)
**Title:** Artistic Balance Tree
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

After learning about the Artistic Balance Tree, Lizhous encountered the following problem.
You are given an array $a$ consisting of $n$ integers. You need to perform exactly $m$ operations on $a$ in order. Each operation consists of two steps. Specifically, in the $i$-th operation, you are given an integer $x_i$, and you will:
First, select a center index $u$ and a non-negative length $y$ such that the interval $[u-y, u+y]$ lies entirely within $[1, n]$ (i.e., $u - y \ge 1$ and $u + y \le n$). For each $1\le i\le y$, swap the elements $a_{u-i}$ and $a_{u+i}$.
Then, mark the element at index $x_i$. If this element is already marked, nothing happens. Note that the marks are on elements, not indices. That means if an element is swapped with some other element by future operations, the mark will stay on it.

After performing all $m$ operations, your task is to find the minimum possible sum of all elements that remain unmarked.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 10^5$) — the length of $a$ and the number of operations.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^9 \le a_i \le 10^9$) — the elements of $a$.
The third line contains $m$ integers $x_1, x_2, \ldots, x_m$ ($1 \le x_i \le n$) — the indices to be marked in each operation.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.
It is guaranteed that the sum of $m$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the minimum possible sum of the unmarked elements after all operations.

Note
In the first test case, one optimal operation sequence is as follows:
Choose center $u=4$ and length $y=3$, and $a$ becomes $[7,6,5,4,3,2,1]$. Then, the element $a_1=7$ is marked.
Choose center $u=1$ and length $y=0$, and $a$ remains $[7,6,5,4,3,2,1]$. Then, the element $a_2=6$ is marked.
Choose center $u=1$ and length $y=0$, and $a$ remains $[7,6,5,4,3,2,1]$. Then, the element $a_3=5$ is marked.
Choose center $u=1$ and length $y=0$, and $a$ remains $[7,6,5,4,3,2,1]$. Then, the element $a_4=4$ is marked.

The unmarked elements are $1$, $2$, and $3$, and the answer is $1+2+3=6$.
In the second test case, one optimal operation sequence is as follows:
Choose center $u=4$ and length $y=3$, and $a$ becomes $[-7,-6,-5,4,3,-2,1]$. Then, the element $a_7=1$ is marked.
Choose center $u=5$ and length $y=1$, and $a$ becomes $[-7,-6,-5,-2,3,4,1]$. Then, the element $a_6=4$ is marked.
Choose center $u=1$ and length $y=0$, and $a$ remains $[-7,-6,-5,-2,3,4,1]$. Then, the element $a_5=3$ is marked.
Choose center $u=5$ and length $y=1$, and $a$ becomes $[-7,-6,-5,4,3,-2,1]$. Then, the element $a_4=4$ is marked.

The unmarked elements are $-2$, $-5$, $-6$, and $-7$, and the answer is $(-2)+(-5)+(-6)+(-7)=-20$.


---

## 2225C (rating 1100)
**Title:** Red-Black Pairs
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There is a table of $2 \times n$ cells. Each cell of the table is colored either red or black. You want to repaint some cells of this table so that there exists at least one way to partition all cells into $n$ pairs such that the following conditions hold:
the cells in each pair have the same color;
the cells in each pair share a side.

What is the minimum number of cells that need to be repainted?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^{5}$).
The second and third lines of each test case describe the colors of the cells. Each line contains a string consisting of exactly $n$ letters "R" and/or "B".
Additional constraint on the input:
the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the minimum number of cells that need to be repainted.

Note
Consider the $3$rd example. One possible option is to color all cells in one color, which requires repainting $3$ cells.
In the $4$th example, one possible valid repainting is

RRBB
BBRR


---

## 2228B (rating 1100)
**Title:** Remilia Plays Soku
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Remilia is trying to escape, while Reimu wants to land the final hit.
The playing field consists of $n$ positions arranged in a circle. For each $1 \le i \lt n$, positions $i$ and $i+1$ are adjacent, and positions $1$ and $n$ are also adjacent.
Initially, at time $0$, Reimu is at position $x_1$ and Remilia is at position $x_2$, where $x_1 \ne x_2$.
Each second, the following happens in order:
Remilia either moves to an adjacent position or stays in place. Over the entire game, she may move to an adjacent position at most $k$ times.
After observing Remilia's action, Reimu either moves to an adjacent position or stays in place.
If they are at the same position after both actions, Reimu catches Remilia and the game ends.

Assuming both players play optimally, Reimu always tries to minimize the catching time, while Remilia tries to maximize it.
Find the number of seconds until Reimu catches Remilia.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The only line of each test case contains four integers $n$, $x_1$, $x_2$ and $k$ ($2\le n\le10^8$, $1\le x_1,x_2\le n$, $x_1\ne x_2$, $0\le k\le 10^8$).

Output
For each test case, output the number of seconds until Reimu catches Remilia, assuming both players play optimally.

Note
In the first test case, one possible sequence of actions is:
In the first second, Remilia stays in place, and then Reimu moves to $2$ and catches Remilia.

In the second test case, one possible sequence of actions is:
In the first second, Remilia moves to $1$, and then Reimu moves to $2$.
In the second second, Remilia cannot move and has to stay in place, and then Reimu moves to $1$ and catches Remilia.


---

## 2231B (rating 1100)
**Title:** Another Sorting Problem
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \ldots, a_n$. You can perform the following operation on this array at most once:
Choose a positive integer $k$, as well as a subsequence $b_1, b_2, \ldots, b_m$ of the array $a$$^{\text{∗}}$ and add $k$ to each element of this subsequence, that is, for each $i$ perform $a_{b_i} := a_{b_i} + k$.

You need to determine whether it is possible to sort the array in nondecreasing order by performing this operation at most once.
$^{\text{∗}}$A sequence $b$ is a subsequence of a sequence $a$ if $b$ can be obtained from $a$ by the deletion of several (possibly, zero or all) element from arbitrary positions.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
In the first line of each test case, one integer $n$ is given ($1 \leq n \leq 2 \cdot 10^5$) — the length of the array $a$.
In the second line of each test case, $n$ integers $a_1, a_2, \ldots, a_n$ are given ($1 \leq a_i \leq 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print "Yes" if it is possible to sort the array by performing the operation at most once. Otherwise, print "No". You may print the answer in any case. For example, "YeS", "YES", "NO", "nO" will also be accepted.

Note
In the first test case, the array is already sorted, so the operation does not need to be performed at all.
In the second test case, it can be shown that it is impossible to sort the array using such an operation.
In the third test case, choose $k = 6$ and choose the subsequence $[2, 4, 6]$ as $b$. Then after this operation, the array $a$ becomes $[8, \textbf{9}, 9, \textbf{10}, 10, \textbf{11}, 11]$ (the elements of the chosen subsequence are shown in bold).

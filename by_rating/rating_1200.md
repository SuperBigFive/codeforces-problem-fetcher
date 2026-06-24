# Codeforces Rating 1200 题目集

共 454 题



---

## 4B (rating 1200)
**Title:** Before an Exam
*time limit: 0.5 second | memory limit: 64 megabytes | input: stdin | output: stdout*

Tomorrow Peter has a Biology exam. He does not like this subject much, but d days ago he learnt that he would have to take this exam. Peter's strict parents made him prepare for the exam immediately, for this purpose he has to study not less than minTime_i and not more than maxTime_i hours per each i-th day. Moreover, they warned Peter that a day before the exam they would check how he has followed their instructions.
So, today is the day when Peter's parents ask him to show the timetable of his preparatory studies. But the boy has counted only the sum of hours sumTime spent him on preparation, and now he wants to know if he can show his parents a timetable sсhedule with d numbers, where each number sсhedule_i stands for the time in hours spent by Peter each i-th day on biology studies, and satisfying the limitations imposed by his parents, and at the same time the sum total of all schedule_i should equal to sumTime.

Input
The first input line contains two integer numbers d, sumTime (1 ≤ d ≤ 30, 0 ≤ sumTime ≤ 240) — the amount of days, during which Peter studied, and the total amount of hours, spent on preparation. Each of the following d lines contains two integer numbers minTime_i, maxTime_i (0 ≤ minTime_i ≤ maxTime_i ≤ 8), separated by a space — minimum and maximum amount of hours that Peter could spent in the i-th day.

Output
In the first line print YES, and in the second line print d numbers (separated by a space), each of the numbers — amount of hours, spent by Peter on preparation in the corresponding day, if he followed his parents' instructions; or print NO in the unique line. If there are many solutions, print any of them.


---

## 5B (rating 1200)
**Title:** Center Alignment
*time limit: 1 second | memory limit: 64 megabytes | input: stdin | output: stdout*

Almost every text editor has a built-in function of center text alignment. The developers of the popular in Berland text editor «Textpad» decided to introduce this functionality into the fourth release of the product.
You are to implement the alignment in the shortest possible time. Good luck!

Input
The input file consists of one or more lines, each of the lines contains Latin letters, digits and/or spaces. The lines cannot start or end with a space. It is guaranteed that at least one of the lines has positive length. The length of each line and the total amount of the lines do not exceed 1000.

Output
Format the given text, aligning it center. Frame the whole text with characters «*» of the minimum size. If a line cannot be aligned perfectly (for example, the line has even length, while the width of the block is uneven), you should place such lines rounding down the distance to the left or to the right edge and bringing them closer left or right alternatively (you should start with bringing left). Study the sample tests carefully to understand the output format better.


---

## 6C (rating 1200)
**Title:** Alice, Bob and Chocolate
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

Alice and Bob like games. And now they are ready to start a new game. They have placed n chocolate bars in a line. Alice starts to eat chocolate bars one by one from left to right, and Bob — from right to left. For each chocololate bar the time, needed for the player to consume it, is known (Alice and Bob eat them with equal speed). When the player consumes a chocolate bar, he immediately starts with another. It is not allowed to eat two chocolate bars at the same time, to leave the bar unfinished and to make pauses. If both players start to eat the same bar simultaneously, Bob leaves it to Alice as a true gentleman.
How many bars each of the players will consume?

Input
The first line contains one integer n (1 ≤ n ≤ 10^(5)) — the amount of bars on the table. The second line contains a sequence t_1, t_2, ..., t_n (1 ≤ t_i ≤ 1000), where t_i is the time (in seconds) needed to consume the i-th bar (in the order from left to right).

Output
Print two numbers a and b, where a is the amount of bars consumed by Alice, and b is the amount of bars consumed by Bob.


---

## 8A (rating 1200)
**Title:** Train and Peter
*time limit: 1 second | memory limit: 64 megabytes | input: stdin | output: stdout*

Peter likes to travel by train. He likes it so much that on the train he falls asleep.
Once in summer Peter was going by train from city A to city B, and as usual, was sleeping. Then he woke up, started to look through the window and noticed that every railway station has a flag of a particular colour.
The boy started to memorize the order of the flags' colours that he had seen. But soon he fell asleep again. Unfortunately, he didn't sleep long, he woke up and went on memorizing the colours. Then he fell asleep again, and that time he slept till the end of the journey.
At the station he told his parents about what he was doing, and wrote two sequences of the colours that he had seen before and after his sleep, respectively.
Peter's parents know that their son likes to fantasize. They give you the list of the flags' colours at the stations that the train passes sequentially on the way from A to B, and ask you to find out if Peter could see those sequences on the way from A to B, or from B to A. Remember, please, that Peter had two periods of wakefulness.
Peter's parents put lowercase Latin letters for colours. The same letter stands for the same colour, different letters — for different colours.

Input
The input data contains three lines. The first line contains a non-empty string, whose length does not exceed 10^(5), the string consists of lowercase Latin letters — the flags' colours at the stations on the way from A to B. On the way from B to A the train passes the same stations, but in reverse order.
The second line contains the sequence, written by Peter during the first period of wakefulness. The third line contains the sequence, written during the second period of wakefulness. Both sequences are non-empty, consist of lowercase Latin letters, and the length of each does not exceed 100 letters. Each of the sequences is written in chronological order.

Output
Output one of the four words without inverted commas:
«forward» — if Peter could see such sequences only on the way from A to B;
«backward» — if Peter could see such sequences on the way from B to A;
«both» — if Peter could see such sequences both on the way from A to B, and on the way from B to A;
«fantasy» — if Peter could not see such sequences.

Note
It is assumed that the train moves all the time, so one flag cannot be seen twice. There are no flags at stations A and B.


---

## 9B (rating 1200)
**Title:** Running Student
*time limit: 1 second | memory limit: 64 megabytes | input: stdin | output: stdout*

And again a misfortune fell on Poor Student. He is being late for an exam.
Having rushed to a bus stop that is in point (0, 0), he got on a minibus and they drove along a straight line, parallel to axis OX, in the direction of increasing x.
Poor Student knows the following:
during one run the minibus makes n stops, the i-th stop is in point (x_i, 0)
coordinates of all the stops are different
the minibus drives at a constant speed, equal to v_b
it can be assumed the passengers get on and off the minibus at a bus stop momentarily
Student can get off the minibus only at a bus stop
Student will have to get off the minibus at a terminal stop, if he does not get off earlier
the University, where the exam will be held, is in point (x_u, y_u)
Student can run from a bus stop to the University at a constant speed v_s as long as needed
a distance between two points can be calculated according to the following formula: [img]
Student is already on the minibus, so, he cannot get off at the first bus stop

Poor Student wants to get to the University as soon as possible. Help him to choose the bus stop, where he should get off. If such bus stops are multiple, choose the bus stop closest to the University.

Input
The first line contains three integer numbers: 2 ≤ n ≤ 100, 1 ≤ v_b, v_s ≤ 1000. The second line contains n non-negative integers in ascending order: coordinates x_i of the bus stop with index i. It is guaranteed that x_1 equals to zero, and x_n ≤ 10^(5). The third line contains the coordinates of the University, integers x_u and y_u, not exceeding 10^(5) in absolute value.

Output
In the only line output the answer to the problem — index of the optimum bus stop.

Note
As you know, students are a special sort of people, and minibuses usually do not hurry. That's why you should not be surprised, if Student's speed is higher than the speed of the minibus.


---

## 9C (rating 1200)
**Title:** Hexadecimal's Numbers
*time limit: 1 second | memory limit: 64 megabytes | input: stdin | output: stdout*

One beautiful July morning a terrible thing happened in Mainframe: a mean virus Megabyte somehow got access to the memory of his not less mean sister Hexadecimal. He loaded there a huge amount of n different natural numbers from 1 to n to obtain total control over her energy.
But his plan failed. The reason for this was very simple: Hexadecimal didn't perceive any information, apart from numbers written in binary format. This means that if a number in a decimal representation contained characters apart from 0 and 1, it was not stored in the memory. Now Megabyte wants to know, how many numbers were loaded successfully.

Input
Input data contains the only number n (1 ≤ n ≤ 10^(9)).

Output
Output the only number — answer to the problem.

Note
For n = 10 the answer includes numbers 1 and 10.


---

## 15A (rating 1200)
**Title:** Cottage Village
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

A new cottage village called «Flatville» is being built in Flatland. By now they have already built in «Flatville» n square houses with the centres on the Оx-axis. The houses' sides are parallel to the coordinate axes. It's known that no two houses overlap, but they can touch each other.
The architect bureau, where Peter works, was commissioned to build a new house in «Flatville». The customer wants his future house to be on the Оx-axis, to be square in shape, have a side t, and touch at least one of the already built houses. For sure, its sides should be parallel to the coordinate axes, its centre should be on the Ox-axis and it shouldn't overlap any of the houses in the village.
Peter was given a list of all the houses in «Flatville». Would you help him find the amount of possible positions of the new house?

Input
The first line of the input data contains numbers n and t (1 ≤ n, t ≤ 1000). Then there follow n lines, each of them contains two space-separated integer numbers: x_i a_i, where x_i — x-coordinate of the centre of the i-th house, and a_i — length of its side ( - 1000 ≤ x_i ≤ 1000, 1 ≤ a_i ≤ 1000).

Output
Output the amount of possible positions of the new house.

Note
It is possible for the x-coordinate of the new house to have non-integer value.


---

## 18C (rating 1200)
**Title:** Stripe
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

Once Bob took a paper stripe of n squares (the height of the stripe is 1 square). In each square he wrote an integer number, possibly negative. He became interested in how many ways exist to cut this stripe into two pieces so that the sum of numbers from one piece is equal to the sum of numbers from the other piece, and each piece contains positive integer amount of squares. Would you help Bob solve this problem?

Input
The first input line contains integer n (1 ≤ n ≤ 10^(5)) — amount of squares in the stripe. The second line contains n space-separated numbers — they are the numbers written in the squares of the stripe. These numbers are integer and do not exceed 10000 in absolute value.

Output
Output the amount of ways to cut the stripe into two non-empty pieces so that the sum of numbers from one piece is equal to the sum of numbers from the other piece. Don't forget that it's allowed to cut the stripe along the squares' borders only.


---

## 23A (rating 1200)
**Title:** You're Given a String...
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You're given a string of lower-case Latin letters. Your task is to find the length of its longest substring that can be met in the string at least twice. These occurrences can overlap (see sample test 2).

Input
The first input line contains the string. It's guaranteed, that the string is non-empty, consists of lower-case Latin letters, and its length doesn't exceed 100.

Output
Output one number — length of the longest substring that can be met in the string at least twice.


---

## 27A (rating 1200)
**Title:** Next Test
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

«Polygon» is a system which allows to create programming tasks in a simple and professional way. When you add a test to the problem, the corresponding form asks you for the test index. As in most cases it is clear which index the next test will have, the system suggests the default value of the index. It is calculated as the smallest positive integer which is not used as an index for some previously added test.
You are to implement this feature. Create a program which determines the default index of the next test, given the indexes of the previously added tests.

Input
The first line contains one integer n (1 ≤ n ≤ 3000) — the amount of previously added tests. The second line contains n distinct integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 3000) — indexes of these tests.

Output
Output the required default value for the next test index.


---

## 31A (rating 1200)
**Title:** Worms Evolution
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Professor Vasechkin is studying evolution of worms. Recently he put forward hypotheses that all worms evolve by division. There are n forms of worms. Worms of these forms have lengths a_1, a_2, ..., a_n. To prove his theory, professor needs to find 3 different forms that the length of the first form is equal to sum of lengths of the other two forms. Help him to do this.

Input
The first line contains integer n (3 ≤ n ≤ 100) — amount of worm's forms. The second line contains n space-separated integers a_i (1 ≤ a_i ≤ 1000) — lengths of worms of each form.

Output
Output 3 distinct integers i j k (1 ≤ i, j, k ≤ n) — such indexes of worm's forms that a_i = a_j + a_k. If there is no such triple, output -1. If there are several solutions, output any of them. It possible that a_j = a_k.


---

## 33A (rating 1200)
**Title:** What is for dinner?
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In one little known, but very beautiful country called Waterland, lives a lovely shark Valerie. Like all the sharks, she has several rows of teeth, and feeds on crucians. One of Valerie's distinguishing features is that while eating one crucian she uses only one row of her teeth, the rest of the teeth are "relaxing".
For a long time our heroine had been searching the sea for crucians, but a great misfortune happened. Her teeth started to ache, and she had to see the local dentist, lobster Ashot. As a professional, Ashot quickly relieved Valerie from her toothache. Moreover, he managed to determine the cause of Valerie's developing caries (for what he was later nicknamed Cap).
It turned that Valerie eats too many crucians. To help Valerie avoid further reoccurrence of toothache, Ashot found for each Valerie's tooth its residual viability. Residual viability of a tooth is a value equal to the amount of crucians that Valerie can eat with this tooth. Every time Valerie eats a crucian, viability of all the teeth used for it will decrease by one. When the viability of at least one tooth becomes negative, the shark will have to see the dentist again.
Unhappy, Valerie came back home, where a portion of crucians was waiting for her. For sure, the shark couldn't say no to her favourite meal, but she had no desire to go back to the dentist. That's why she decided to eat the maximum amount of crucians from the portion but so that the viability of no tooth becomes negative.
As Valerie is not good at mathematics, she asked you to help her to find out the total amount of crucians that she can consume for dinner.
We should remind you that while eating one crucian Valerie uses exactly one row of teeth and the viability of each tooth from this row decreases by one.

Input
The first line contains three integers n, m, k (1 ≤ m ≤ n ≤ 1000, 0 ≤ k ≤ 10^(6)) — total amount of Valerie's teeth, amount of tooth rows and amount of crucians in Valerie's portion for dinner. Then follow n lines, each containing two integers: r (1 ≤ r ≤ m) — index of the row, where belongs the corresponding tooth, and c (0 ≤ c ≤ 10^(6)) — its residual viability.
It's guaranteed that each tooth row has positive amount of teeth.

Output
In the first line output the maximum amount of crucians that Valerie can consume for dinner.


---

## 38B (rating 1200)
**Title:** Chess
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Two chess pieces, a rook and a knight, stand on a standard chessboard 8 × 8 in size. The positions in which they are situated are known. It is guaranteed that none of them beats the other one.
Your task is to find the number of ways to place another knight on the board so that none of the three pieces on the board beat another one. A new piece can only be placed on an empty square.

Input
The first input line contains the description of the rook's position on the board. This description is a line which is 2 in length. Its first symbol is a lower-case Latin letter from a to h, and its second symbol is a number from 1 to 8. The second line contains the description of the knight's position in a similar way. It is guaranteed that their positions do not coincide.

Output
Print a single number which is the required number of ways.


---

## 47B (rating 1200)
**Title:** Coins
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day Vasya came across three Berland coins. They didn't have any numbers that's why Vasya didn't understand how their denominations differ. He supposed that if one coin is heavier than the other one, then it should be worth more. Vasya weighed all the three pairs of coins on pan balance scales and told you the results. Find out how the deminations of the coins differ or if Vasya has a mistake in the weighting results. No two coins are equal.

Input
The input data contains the results of all the weighting, one result on each line. It is guaranteed that every coin pair was weighted exactly once. Vasya labelled the coins with letters «A», «B» and «C». Each result is a line that appears as (letter)(> or < sign)(letter). For example, if coin "A" proved lighter than coin "B", the result of the weighting is A<B.

Output
It the results are contradictory, print Impossible. Otherwise, print without spaces the rearrangement of letters «A», «B» and «C» which represent the coins in the increasing order of their weights.


---

## 48B (rating 1200)
**Title:** Land Lot
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has a beautiful garden where wonderful fruit trees grow and yield fantastic harvest every year. But lately thieves started to sneak into the garden at nights and steal the fruit too often. Vasya can’t spend the nights in the garden and guard the fruit because there’s no house in the garden! Vasya had been saving in for some time and finally he decided to build the house. The rest is simple: he should choose in which part of the garden to build the house. In the evening he sat at his table and drew the garden’s plan. On the plan the garden is represented as a rectangular checkered field n × m in size divided into squares whose side length is 1. In some squares Vasya marked the trees growing there (one shouldn’t plant the trees too close to each other that’s why one square contains no more than one tree). Vasya wants to find a rectangular land lot a × b squares in size to build a house on, at that the land lot border should go along the lines of the grid that separates the squares. All the trees that grow on the building lot will have to be chopped off. Vasya loves his garden very much, so help him choose the building land lot location so that the number of chopped trees would be as little as possible.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 50) which represent the garden location. The next n lines contain m numbers 0 or 1, which describe the garden on the scheme. The zero means that a tree doesn’t grow on this square and the 1 means that there is a growing tree. The last line contains two integers a and b (1 ≤ a, b ≤ 50). Note that Vasya can choose for building an a × b rectangle as well a b × a one, i.e. the side of the lot with the length of a can be located as parallel to the garden side with the length of n, as well as parallel to the garden side with the length of m.

Output
Print the minimum number of trees that needs to be chopped off to select a land lot a × b in size to build a house on. It is guaranteed that at least one lot location can always be found, i. e. either a ≤ n and b ≤ m, or a ≤ m и b ≤ n.

Note
In the second example the upper left square is (1,1) and the lower right is (3,2).


---

## 53C (rating 1200)
**Title:** Little Frog
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Once upon a time a little frog whose name was Vasya decided to travel around his home swamp. Overall there are n mounds on the swamp, located on one line. The distance between the neighboring mounds is one meter. Vasya wants to visit all the mounds in one day; besides, he wants to visit each one exactly once. For that he makes a route plan, to decide the order in which to jump on the mounds. Vasya can pick any mound as the first one. He thinks it boring to jump two times at the same distance. That's why he wants any two jumps on his route to have different lengths. Help Vasya the Frog and make the plan for him.

Input
The single line contains a number n (1 ≤ n ≤ 10^(4)) which is the number of mounds.

Output
Print n integers p_i (1 ≤ p_i ≤ n) which are the frog's route plan.
All the p_i's should be mutually different.
All the |p_i–p_i + 1|'s should be mutually different (1 ≤ i ≤ n - 1).

If there are several solutions, output any.


---

## 55A (rating 1200)
**Title:** Flea travel
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

A flea is sitting at one of the n hassocks, arranged in a circle, at the moment. After minute number k the flea jumps through k - 1 hassoсks (clockwise). For example, after the first minute the flea jumps to the neighboring hassock. You should answer: will the flea visit all the hassocks or not. We assume that flea has infinitely much time for this jumping.

Input
The only line contains single integer: 1 ≤ n ≤ 1000 — number of hassocks.

Output
Output "YES" if all the hassocks will be visited and "NO" otherwise.


---

## 59B (rating 1200)
**Title:** Fortune Telling
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Marina loves Sasha. But she keeps wondering whether Sasha loves her. Of course, the best way to know it is fortune telling. There are many ways of telling fortune, but Marina has picked the easiest one. She takes in her hand one or several camomiles and tears off the petals one by one. After each petal she pronounces alternatively "Loves" and "Doesn't love", at that Marina always starts with "Loves". There are n camomiles growing in the field, possessing the numbers of petals equal to a_1, a_2, ... a_n. Marina wants to pick a bouquet with the maximal possible total number of petals so that the result would still be "Loves". Help her do that; find the maximal number of petals possible in the bouquet.

Input
The first line contains an integer n (1 ≤ n ≤ 100), which is the number of flowers growing in the field. The second line contains n integers a_i (1 ≤ a_i ≤ 100) which represent the number of petals on a given i-th camomile.

Output
Print a single number which is the maximal number of petals in the bouquet, the fortune telling on which would result in "Loves". If there are no such bouquet, print 0 instead. The bouquet may consist of a single flower.


---

## 63B (rating 1200)
**Title:** Settlers' Training
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In a strategic computer game "Settlers II" one has to build defense structures to expand and protect the territory. Let's take one of these buildings. At the moment the defense structure accommodates exactly n soldiers. Within this task we can assume that the number of soldiers in the defense structure won't either increase or decrease.
Every soldier has a rank — some natural number from 1 to k. 1 stands for a private and k stands for a general. The higher the rank of the soldier is, the better he fights. Therefore, the player profits from having the soldiers of the highest possible rank.
To increase the ranks of soldiers they need to train. But the soldiers won't train for free, and each training session requires one golden coin. On each training session all the n soldiers are present.
At the end of each training session the soldiers' ranks increase as follows. First all the soldiers are divided into groups with the same rank, so that the least possible number of groups is formed. Then, within each of the groups where the soldiers below the rank k are present, exactly one soldier increases his rank by one.
You know the ranks of all n soldiers at the moment. Determine the number of golden coins that are needed to increase the ranks of all the soldiers to the rank k.

Input
The first line contains two integers n and k (1 ≤ n, k ≤ 100). They represent the number of soldiers and the number of different ranks correspondingly. The second line contains n numbers in the non-decreasing order. The i-th of them, a_i, represents the rank of the i-th soldier in the defense building (1 ≤ i ≤ n, 1 ≤ a_i ≤ k).

Output
Print a single integer — the number of golden coins needed to raise all the soldiers to the maximal rank.

Note
In the first example the ranks will be raised in the following manner:
1 2 2 3 → 2 2 3 4 → 2 3 4 4 → 3 4 4 4 → 4 4 4 4
Thus totals to 4 training sessions that require 4 golden coins.


---

## 69B (rating 1200)
**Title:** Bets
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In Chelyabinsk lives a much respected businessman Nikita with a strange nickname "Boss". Once Nikita decided to go with his friend Alex to the Summer Biathlon World Cup. Nikita, as a very important person, received a token which allows to place bets on each section no more than on one competitor.
To begin with friends learned the rules: in the race there are n sections of equal length and m participants. The participants numbered from 1 to m. About each participant the following is known:
l_i — the number of the starting section,
r_i — the number of the finishing section (l_i ≤ r_i),
t_i — the time a biathlete needs to complete an section of the path,
c_i — the profit in roubles. If the i-th sportsman wins on one of the sections, the profit will be given to the man who had placed a bet on that sportsman.

The i-th biathlete passes the sections from l_i to r_i inclusive. The competitor runs the whole way in (r_i - l_i + 1)·t_i time units. It takes him exactly t_i time units to pass each section. In case of the athlete's victory on k sections the man who has betted on him receives k·c_i roubles.
In each section the winner is determined independently as follows: if there is at least one biathlete running this in this section, then among all of them the winner is the one who has ran this section in minimum time (spent minimum time passing this section). In case of equality of times the athlete with the smaller index number wins. If there are no participants in this section, then the winner in this section in not determined. We have to say that in the summer biathlon all the participants are moving at a constant speed.
We should also add that Nikita can bet on each section and on any contestant running in this section.
Help the friends find the maximum possible profit.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 100). Then follow m lines, each containing 4 integers l_i, r_i, t_i, c_i (1 ≤ l_i ≤ r_i ≤ n, 1 ≤ t_i, c_i ≤ 1000).

Output
Print a single integer, the maximal profit in roubles that the friends can get. In each of n sections it is not allowed to place bets on more than one sportsman.

Note
In the first test the optimal bet is: in the 1-2 sections on biathlete 1, in section 3 on biathlete 3, in section 4 on biathlete 4. Total: profit of 5 rubles for 1 section, the profit of 5 rubles for 2 section, profit of 30 rubles for a 3 section, profit of 20 rubles for 4 section. Total profit 60 rubles.
In the second test the optimal bet is: on 1 and 5 sections on biathlete 1, in the 2-4 sections on biathlete 2, in the 6-7 sections on athlete 4. There is no winner in the 8 section. Total: profit of 10 rubles for 1 section, the profit of 15 rubles for 2,3,4 section, profit of 10 rubles for a 5 section, profit of 20 rubles for 6, 7 section. Total profit 105 rubles.


---

## 72C (rating 1200)
**Title:** Extraordinarily Nice Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The positive integer a is a divisor of the positive integer b if and only if there exists a positive integer c such that a × c = b.
King Astyages thinks a positive integer x is extraordinarily nice if the number of its even divisors is equal to the number of its odd divisors.
For example 3 has two positive divisors 3 and 1, both of which are odd, so 3 is not extraordinarily nice. On the other hand 2 is only divisible by 2 and 1, so it has one odd and one even divisor. Therefore 2 is extraordinarily nice.
Given a positive integer x determine whether it's extraordinarily nice.

Input
The input contains only a single integer x (1 ≤ x ≤ 10^(3)).

Output
Write a single yes or no. Write yes if the number is extraordinarily nice and no otherwise.
You don't need to care about capital or small letters. The output is case-insensitive.


---

## 78B (rating 1200)
**Title:** Easter Eggs
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Easter Rabbit laid n eggs in a circle and is about to paint them.
Each egg should be painted one color out of 7: red, orange, yellow, green, blue, indigo or violet. Also, the following conditions should be satisfied:
Each of the seven colors should be used to paint at least one egg.
Any four eggs lying sequentially should be painted different colors.

Help the Easter Rabbit paint the eggs in the required manner. We know that it is always possible.

Input
The only line contains an integer n — the amount of eggs (7 ≤ n ≤ 100).

Output
Print one line consisting of n characters. The i-th character should describe the color of the i-th egg in the order they lie in the circle. The colors should be represented as follows: "R" stands for red, "O" stands for orange, "Y" stands for yellow, "G" stands for green, "B" stands for blue, "I" stands for indigo, "V" stands for violet.
If there are several answers, print any of them.

Note
The way the eggs will be painted in the first sample is shown on the picture:
[img]


---

## 79A (rating 1200)
**Title:** Bus Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

After Fox Ciel won an onsite round of a programming contest, she took a bus to return to her castle. The fee of the bus was 220 yen. She met Rabbit Hanako in the bus. They decided to play the following game because they got bored in the bus.
Initially, there is a pile that contains x 100-yen coins and y 10-yen coins.
They take turns alternatively. Ciel takes the first turn.
In each turn, they must take exactly 220 yen from the pile. In Ciel's turn, if there are multiple ways to take 220 yen, she will choose the way that contains the maximal number of 100-yen coins. In Hanako's turn, if there are multiple ways to take 220 yen, she will choose the way that contains the maximal number of 10-yen coins.
If Ciel or Hanako can't take exactly 220 yen from the pile, she loses.

Determine the winner of the game.

Input
The first line contains two integers x (0 ≤ x ≤ 10^(6)) and y (0 ≤ y ≤ 10^(6)), separated by a single space.

Output
If Ciel wins, print "Ciel". Otherwise, print "Hanako".

Note
In the first turn (Ciel's turn), she will choose 2 100-yen coins and 2 10-yen coins. In the second turn (Hanako's turn), she will choose 1 100-yen coin and 12 10-yen coins. In the third turn (Ciel's turn), she can't pay exactly 220 yen, so Ciel will lose.


---

## 80B (rating 1200)
**Title:** Depression
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Do you remember a kind cartoon "Beauty and the Beast"? No, no, there was no firing from machine guns or radiation mutants time-travels!
There was a beauty named Belle. Once she had violated the Beast's order and visited the West Wing. After that she was banished from the castle...
Everybody was upset. The beautiful Belle was upset, so was the Beast, so was Lumiere the candlestick. But the worst thing was that Cogsworth was upset. Cogsworth is not a human, but is the mantel clock, which was often used as an alarm clock.
Due to Cogsworth's frustration all the inhabitants of the castle were in trouble: now they could not determine when it was time to drink morning tea, and when it was time for an evening stroll.
Fortunately, deep in the basement are lying digital clock showing the time in the format HH:MM. Now the residents of the castle face a difficult task. They should turn Cogsworth's hour and minute mustache hands in such a way, that Cogsworth began to show the correct time. Moreover they need to find turn angles in degrees for each mustache hands. The initial time showed by Cogsworth is 12:00.
You can only rotate the hands forward, that is, as is shown in the picture:
[img] As since there are many ways too select such angles because of full rotations, choose the smallest angles in the right (non-negative) direction.
Note that Cogsworth's hour and minute mustache hands move evenly and continuously. Hands are moving independently, so when turning one hand the other hand remains standing still.

Input
The only line of input contains current time according to the digital clock, formatted as HH:MM ($00 \le$HH$\le 23$, $00 \le$MM$\le 59$). The mantel clock initially shows 12:00.
Pretests contain times of the beginning of some morning TV programs of the Channel One Russia.

Output
Print two numbers $x$ and $y$ — the angles of turning the hour and minute hands, respectively ($0 \le x,y \lt 360$). The absolute or relative error in the answer should not exceed $10^{-9}$.

Note
A note to the second example: the hour hand will be positioned exactly in the middle, between 4 and 5.


---

## 88A (rating 1200)
**Title:** Chord
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya studies music.
He has learned lots of interesting stuff. For example, he knows that there are 12 notes: C, C#, D, D#, E, F, F#, G, G#, A, B, H. He also knows that the notes are repeated cyclically: after H goes C again, and before C stands H. We will consider the C note in the row's beginning and the C note after the H similar and we will identify them with each other. The distance between the notes along the musical scale is measured in tones: between two consecutive notes there's exactly one semitone, that is, 0.5 tone. The distance is taken from the lowest tone to the uppest one, that is, the distance between C and E is 4 semitones and between E and C is 8 semitones
Vasya also knows what a chord is. A chord is an unordered set of no less than three notes. However, for now Vasya only works with triads, that is with the chords that consist of exactly three notes. He can already distinguish between two types of triads — major and minor.
Let's define a major triad. Let the triad consist of notes X, Y and Z. If we can order the notes so as the distance along the musical scale between X and Y equals 4 semitones and the distance between Y and Z is 3 semitones, then the triad is major. The distance between X and Z, accordingly, equals 7 semitones.
A minor triad is different in that the distance between X and Y should be 3 semitones and between Y and Z — 4 semitones.
For example, the triad "C E G" is major: between C and E are 4 semitones, and between E and G are 3 semitones. And the triplet "C# B F" is minor, because if we order the notes as "B C# F", than between B and C# will be 3 semitones, and between C# and F — 4 semitones.
Help Vasya classify the triad the teacher has given to him.

Input
The only line contains 3 space-separated notes in the above-given notation.

Output
Print "major" if the chord is major, "minor" if it is minor, and "strange" if the teacher gave Vasya some weird chord which is neither major nor minor. Vasya promises you that the answer will always be unambiguous. That is, there are no chords that are both major and minor simultaneously.


---

## 101A (rating 1200)
**Title:** Homework
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Once when Gerald studied in the first year at school, his teacher gave the class the following homework. She offered the students a string consisting of n small Latin letters; the task was to learn the way the letters that the string contains are written. However, as Gerald is too lazy, he has no desire whatsoever to learn those letters. That's why he decided to lose some part of the string (not necessarily a connected part). The lost part can consist of any number of segments of any length, at any distance from each other. However, Gerald knows that if he loses more than k characters, it will be very suspicious.
Find the least number of distinct characters that can remain in the string after no more than k characters are deleted. You also have to find any possible way to delete the characters.

Input
The first input data line contains a string whose length is equal to n (1 ≤ n ≤ 10^(5)). The string consists of lowercase Latin letters. The second line contains the number k (0 ≤ k ≤ 10^(5)).

Output
Print on the first line the only number m — the least possible number of different characters that could remain in the given string after it loses no more than k characters.
Print on the second line the string that Gerald can get after some characters are lost. The string should have exactly m distinct characters. The final string should be the subsequence of the initial string. If Gerald can get several different strings with exactly m distinct characters, print any of them.

Note
In the first sample the string consists of five identical letters but you are only allowed to delete 4 of them so that there was at least one letter left. Thus, the right answer is 1 and any string consisting of characters "a" from 1 to 5 in length.
In the second sample you are allowed to delete 4 characters. You cannot delete all the characters, because the string has length equal to 7. However, you can delete all characters apart from "a" (as they are no more than four), which will result in the "aaaa" string.
In the third sample you are given a line whose length is equal to 8, and k = 10, so that the whole line can be deleted. The correct answer is 0 and an empty string.


---

## 102A (rating 1200)
**Title:** Clothes
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A little boy Gerald entered a clothes shop and found out something very unpleasant: not all clothes turns out to match. For example, Gerald noticed that he looks rather ridiculous in a smoking suit and a baseball cap.
Overall the shop sells n clothing items, and exactly m pairs of clothing items match. Each item has its price, represented by an integer number of rubles. Gerald wants to buy three clothing items so that they matched each other. Besides, he wants to spend as little money as possible. Find the least possible sum he can spend.

Input
The first input file line contains integers n and m — the total number of clothing items in the shop and the total number of matching pairs of clothing items ([img]).
Next line contains n integers a_i (1 ≤ a_i ≤ 10^(6)) — the prices of the clothing items in rubles.
Next m lines each contain a pair of space-separated integers u_i and v_i (1 ≤ u_i, v_i ≤ n, u_i ≠ v_i). Each such pair of numbers means that the u_i-th and the v_i-th clothing items match each other. It is guaranteed that in each pair u_i and v_i are distinct and all the unordered pairs (u_i, v_i) are different.

Output
Print the only number — the least possible sum in rubles that Gerald will have to pay in the shop. If the shop has no three clothing items that would match each other, print "-1" (without the quotes).

Note
In the first test there only are three pieces of clothing and they all match each other. Thus, there is only one way — to buy the 3 pieces of clothing; in this case he spends 6 roubles.
The second test only has three pieces of clothing as well, yet Gerald can't buy them because the first piece of clothing does not match the third one. Thus, there are no three matching pieces of clothing. The answer is -1.
In the third example there are 4 pieces of clothing, but Gerald can't buy any 3 of them simultaneously. The answer is -1.


---

## 112B (rating 1200)
**Title:** Petya and Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya loves playing with squares. Mum bought him a square 2n × 2n in size. Petya marked a cell inside the square and now he is solving the following task.
The task is to draw a broken line that would go along the grid lines and that would cut the square into two equal parts. The cutting line should not have any common points with the marked cell and the resulting two parts should be equal up to rotation.
Petya wants to determine whether it is possible to cut the square in the required manner given the sizes of the square side and the coordinates of the marked cell. Help him.

Input
The first line contains three space-separated integers 2n, x and y (2 ≤ 2n ≤ 100, 1 ≤ x, y ≤ 2n), representing the length of a square's side and the coordinates of the marked cell. It is guaranteed that 2n is even.
The coordinates of the marked cell are represented by a pair of numbers x y, where x represents the number of the row and y represents the number of the column. The rows and columns are numbered by consecutive integers from 1 to 2n. The rows are numbered from top to bottom and the columns are numbered from the left to the right.

Output
If the square is possible to cut, print "YES", otherwise print "NO" (without the quotes).

Note
A sample test from the statement and one of the possible ways of cutting the square are shown in the picture:
[img]


---

## 129B (rating 1200)
**Title:** Students and Shoelaces
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Anna and Maria are in charge of the math club for junior students. When the club gathers together, the students behave badly. They've brought lots of shoe laces to the club and got tied with each other. Specifically, each string ties together two students. Besides, if two students are tied, then the lace connects the first student with the second one as well as the second student with the first one.
To restore order, Anna and Maria do the following. First, for each student Anna finds out what other students he is tied to. If a student is tied to exactly one other student, Anna reprimands him. Then Maria gathers in a single group all the students who have been just reprimanded. She kicks them out from the club. This group of students immediately leaves the club. These students takes with them the laces that used to tie them. Then again for every student Anna finds out how many other students he is tied to and so on. And they do so until Anna can reprimand at least one student.
Determine how many groups of students will be kicked out of the club.

Input
The first line contains two integers n and m — the initial number of students and laces ([img]). The students are numbered from 1 to n, and the laces are numbered from 1 to m. Next m lines each contain two integers a and b — the numbers of students tied by the i-th lace (1 ≤ a, b ≤ n, a ≠ b). It is guaranteed that no two students are tied with more than one lace. No lace ties a student to himself.

Output
Print the single number — the number of groups of students that will be kicked out from the club.

Note
In the first sample Anna and Maria won't kick out any group of students — in the initial position every student is tied to two other students and Anna won't be able to reprimand anyone.
In the second sample four students are tied in a chain and two more are running by themselves. First Anna and Maria kick out the two students from both ends of the chain (1 and 4), then — two other students from the chain (2 and 3). At that the students who are running by themselves will stay in the club.
In the third sample Anna and Maria will momentarily kick out all students except for the fourth one and the process stops at that point. The correct answer is one.


---

## 131B (rating 1200)
**Title:** Opposites Attract
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Everybody knows that opposites attract. That is the key principle of the "Perfect Matching" dating agency. The "Perfect Matching" matchmakers have classified each registered customer by his interests and assigned to the i-th client number t_i ( - 10 ≤ t_i ≤ 10). Of course, one number can be assigned to any number of customers.
"Perfect Matching" wants to advertise its services and publish the number of opposite couples, that is, the couples who have opposite values of t. Each couple consists of exactly two clients. The customer can be included in a couple an arbitrary number of times. Help the agency and write the program that will find the sought number by the given sequence t_1, t_2, ..., t_n. For example, if t = (1, - 1, 1, - 1), then any two elements t_i and t_j form a couple if i and j have different parity. Consequently, in this case the sought number equals 4.
Of course, a client can't form a couple with him/herself.

Input
The first line of the input data contains an integer n (1 ≤ n ≤ 10^(5)) which represents the number of registered clients of the "Couple Matching". The second line contains a sequence of integers t_1, t_2, ..., t_n ( - 10 ≤ t_i ≤ 10), t_i — is the parameter of the i-th customer that has been assigned to the customer by the result of the analysis of his interests.

Output
Print the number of couples of customs with opposite t. The opposite number for x is number - x (0 is opposite to itself). Couples that only differ in the clients' order are considered the same.
Note that the answer to the problem can be large enough, so you must use the 64-bit integer type for calculations. Please, do not use the %lld specificator to read or write 64-bit integers in С++. It is preferred to use cin, cout streams or the %I64d specificator.

Note
In the first sample the couples of opposite clients are: (1,2), (1,5) и (3,4).
In the second sample any couple of clients is opposite.


---

## 133B (rating 1200)
**Title:** Unary
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Unary is a minimalistic Brainfuck dialect in which programs are written using only one token.
Brainfuck programs use 8 commands: "+", "-", "[", "]", "<", ">", "." and "," (their meaning is not important for the purposes of this problem). Unary programs are created from Brainfuck programs using the following algorithm. First, replace each command with a corresponding binary code, using the following conversion table:
">" → 1000,
"<" → 1001,
"+" → 1010,
"-" → 1011,
"." → 1100,
"," → 1101,
"[" → 1110,
"]" → 1111.

Next, concatenate the resulting binary codes into one binary number in the same order as in the program. Finally, write this number using unary numeral system — this is the Unary program equivalent to the original Brainfuck one.
You are given a Brainfuck program. Your task is to calculate the size of the equivalent Unary program, and print it modulo 1000003 (10^(6) + 3).

Input
The input will consist of a single line p which gives a Brainfuck program. String p will contain between 1 and 100 characters, inclusive. Each character of p will be "+", "-", "[", "]", "<", ">", "." or ",".

Output
Output the size of the equivalent Unary program modulo 1000003 (10^(6) + 3).

Note
To write a number n in unary numeral system, one simply has to write 1 n times. For example, 5 written in unary system will be 11111.
In the first example replacing Brainfuck commands with binary code will give us 1101 1100. After we concatenate the codes, we'll get 11011100 in binary system, or 220 in decimal. That's exactly the number of tokens in the equivalent Unary program.


---

## 134A (rating 1200)
**Title:** Average Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given a sequence of positive integers a_1, a_2, ..., a_n. Find all such indices i, that the i-th element equals the arithmetic mean of all other elements (that is all elements except for this one).

Input
The first line contains the integer n (2 ≤ n ≤ 2·10^(5)). The second line contains elements of the sequence a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000). All the elements are positive integers.

Output
Print on the first line the number of the sought indices. Print on the second line the sought indices in the increasing order. All indices are integers from 1 to n.
If the sought elements do not exist, then the first output line should contain number 0. In this case you may either not print the second line or print an empty line.


---

## 143B (rating 1200)
**Title:** Help Kingdom of Far Far Away 2
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

For some time the program of rounding numbers that had been developed by the Codeforces participants during one of the previous rounds, helped the citizens of Far Far Away to convert numbers into a more easily readable format. However, as time went by, the economy of the Far Far Away developed and the scale of operations grew. So the King ordered to found the Bank of Far Far Away and very soon even the rounding didn't help to quickly determine even the order of the numbers involved in operations. Besides, rounding a number to an integer wasn't very convenient as a bank needed to operate with all numbers with accuracy of up to 0.01, and not up to an integer.
The King issued yet another order: to introduce financial format to represent numbers denoting amounts of money. The formal rules of storing a number in the financial format are as follows:
A number contains the integer part and the fractional part. The two parts are separated with a character "." (decimal point).
To make digits in the integer part of a number easier to read, they are split into groups of three digits, starting from the least significant ones. The groups are separated with the character "," (comma). For example, if the integer part of a number equals 12345678, then it will be stored in the financial format as 12,345,678
In the financial format a number's fractional part should contain exactly two digits. So, if the initial number (the number that is converted into the financial format) contains less than two digits in the fractional part (or contains no digits at all), it is complemented with zeros until its length equals 2. If the fractional part contains more than two digits, the extra digits are simply discarded (they are not rounded: see sample tests).
When a number is stored in the financial format, the minus sign is not written. Instead, if the initial number had the minus sign, the result is written in round brackets.
Please keep in mind that the bank of Far Far Away operates using an exotic foreign currency — snakes ($), that's why right before the number in the financial format we should put the sign "$". If the number should be written in the brackets, then the snake sign should also be inside the brackets.

For example, by the above given rules number 2012 will be stored in the financial format as "$2,012.00" and number -12345678.9 will be stored as "($12,345,678.90)".
The merchants of Far Far Away visited you again and expressed much hope that you supply them with the program that can convert arbitrary numbers to the financial format. Can you help them?

Input
The input contains a number that needs to be converted into financial format. The number's notation length does not exceed 100 characters, including (possible) signs "-" (minus) and "." (decimal point). The number's notation is correct, that is:
The number's notation only contains characters from the set {"0" – "9", "-", "."}.
The decimal point (if it is present) is unique and is preceded and followed by a non-zero quantity on decimal digits
A number cannot start with digit 0, except for a case when its whole integer part equals zero (in this case the integer parts is guaranteed to be a single zero: "0").
The minus sign (if it is present) is unique and stands in the very beginning of the number's notation
If a number is identically equal to 0 (that is, if it is written as, for example, "0" or "0.000"), than it is not preceded by the minus sign.
The input data contains no spaces.
The number's notation contains at least one decimal digit.

Output
Print the number given in the input in the financial format by the rules described in the problem statement.

Note
Pay attention to the second and third sample tests. They show that the sign of a number in the financial format (and consequently, the presence or absence of brackets) is determined solely by the sign of the initial number. It does not depend on the sign of the number you got after translating the number to the financial format.


---

## 145A (rating 1200)
**Title:** Lucky Conversion
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Petya loves lucky numbers very much. Everybody knows that lucky numbers are positive integers whose decimal record contains only the lucky digits 4 and 7. For example, numbers 47, 744, 4 are lucky and 5, 17, 467 are not.
Petya has two strings a and b of the same length n. The strings consist only of lucky digits. Petya can perform operations of two types:
replace any one digit from string a by its opposite (i.e., replace 4 by 7 and 7 by 4);
swap any pair of digits in string a.

Petya is interested in the minimum number of operations that are needed to make string a equal to string b. Help him with the task.

Input
The first and the second line contains strings a and b, correspondingly. Strings a and b have equal lengths and contain only lucky digits. The strings are not empty, their length does not exceed 10^(5).

Output
Print on the single line the single number — the minimum number of operations needed to convert string a into string b.

Note
In the first sample it is enough simply to swap the first and the second digit.
In the second sample we should replace the second digit with its opposite.
In the third number we should replace all three digits with their opposites.


---

## 151B (rating 1200)
**Title:** Phone Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Winters are just damn freezing cold in Nvodsk! That's why a group of n friends prefers to take a taxi, order a pizza and call girls. The phone numbers in the city consist of three pairs of digits (for example, 12-34-56). Each friend has a phonebook of size s_i (that's the number of phone numbers). We know that taxi numbers consist of six identical digits (for example, 22-22-22), the numbers of pizza deliveries should necessarily be decreasing sequences of six different digits (for example, 98-73-21), all other numbers are the girls' numbers.
You are given your friends' phone books. Calculate which friend is best to go to when you are interested in each of those things (who has maximal number of phone numbers of each type).
If the phone book of one person contains some number two times, you should count it twice. That is, each number should be taken into consideration the number of times it occurs in the phone book.

Input
The first line contains an integer n (1 ≤ n ≤ 100) — the number of friends.
Then follow n data blocks that describe each friend's phone books. Each block is presented in the following form: first goes the line that contains integer s_i and string name_i (0 ≤ s_i ≤ 100) — the number of phone numbers in the phone book of the i-th friend and the name of the i-th friend. The name is a non-empty sequence of uppercase and lowercase Latin letters, containing no more than 20 characters. Next s_i lines contain numbers as "XX-XX-XX", where X is arbitrary digits from 0 to 9.

Output
In the first line print the phrase "If you want to call a taxi, you should call: ". Then print names of all friends whose phone books contain maximal number of taxi phone numbers.
In the second line print the phrase "If you want to order a pizza, you should call: ". Then print names of all friends who have maximal number of pizza phone numbers.
In the third line print the phrase "If you want to go to a cafe with a wonderful girl, you should call: ". Then print names of all friends who have maximal number of girls' phone numbers.
Print the names in the order in which they are given in the input data. Separate two consecutive names with a comma and a space. Each line should end with exactly one point. For clarifications concerning the output form, see sample tests. It is necessary that you follow the output form strictly. Extra spaces are not allowed.

Note
In the first sample you are given four friends. Fedorov's phone book contains one taxi number and one pizza delivery number, Melnikov's phone book only has 3 numbers of girls, Rogulenko's one has 6 taxi numbers and one pizza delivery number, Kaluzhin's one contains 2 taxi numbers and one pizza delivery number.
Thus, if you need to order a taxi, you should obviously call Rogulenko, if you need to order a pizza you should call anybody of the following: Rogulenko, Fedorov, Kaluzhin (each of them has one number). Melnikov has maximal number of phone numbers of girls.


---

## 171A (rating 1200)
**Title:** Mysterious numbers - 1
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Input
The input contains two integers a_1, a_2 (0 ≤ a_i ≤ 10^(9)), separated by a single space.

Output
Output a single integer.


---

## 172B (rating 1200)
**Title:** Pseudorandom Sequence Period
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarpus has recently got interested in sequences of pseudorandom numbers. He learned that many programming languages generate such sequences in a similar way: [img] (for i ≥ 1). Here a, b, m are constants, fixed for the given realization of the pseudorandom numbers generator, r_0 is the so-called randseed (this value can be set from the program using functions like RandSeed(r) or srand(n)), and [img] denotes the operation of taking the remainder of division.
For example, if a = 2, b = 6, m = 12, r_0 = 11, the generated sequence will be: 4, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10, ....
Polycarpus realized that any such sequence will sooner or later form a cycle, but the cycle may occur not in the beginning, so there exist a preperiod and a period. The example above shows a preperiod equal to 1 and a period equal to 2.
Your task is to find the period of a sequence defined by the given values of a, b, m and r_0. Formally, you have to find such minimum positive integer t, for which exists such positive integer k, that for any i ≥ k: r_i = r_i + t.

Input
The single line of the input contains four integers a, b, m and r_0 (1 ≤ m ≤ 10^(5), 0 ≤ a, b ≤ 1000, 0 ≤ r_0 < m), separated by single spaces.

Output
Print a single integer — the period of the sequence.

Note
The first sample is described above.
In the second sample the sequence is (starting from the first element): 0, 3, 4, 1, 0, 3, 4, 1, 0, ...
In the third sample the sequence is (starting from the first element): 33, 24, 78, 78, 78, 78, ...


---

## 176A (rating 1200)
**Title:** Trading Business
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

To get money for a new aeonic blaster, ranger Qwerty decided to engage in trade for a while. He wants to buy some number of items (or probably not to buy anything at all) on one of the planets, and then sell the bought items on another planet. Note that this operation is not repeated, that is, the buying and the selling are made only once. To carry out his plan, Qwerty is going to take a bank loan that covers all expenses and to return the loaned money at the end of the operation (the money is returned without the interest). At the same time, Querty wants to get as much profit as possible.
The system has n planets in total. On each of them Qwerty can buy or sell items of m types (such as food, medicine, weapons, alcohol, and so on). For each planet i and each type of items j Qwerty knows the following:
a_ij — the cost of buying an item;
b_ij — the cost of selling an item;
c_ij — the number of remaining items.

It is not allowed to buy more than c_ij items of type j on planet i, but it is allowed to sell any number of items of any kind.
Knowing that the hold of Qwerty's ship has room for no more than k items, determine the maximum profit which Qwerty can get.

Input
The first line contains three space-separated integers n, m and k (2 ≤ n ≤ 10, 1 ≤ m, k ≤ 100) — the number of planets, the number of question types and the capacity of Qwerty's ship hold, correspondingly.
Then follow n blocks describing each planet.
The first line of the i-th block has the planet's name as a string with length from 1 to 10 Latin letters. The first letter of the name is uppercase, the rest are lowercase. Then in the i-th block follow m lines, the j-th of them contains three integers a_ij, b_ij and c_ij (1 ≤ b_ij < a_ij ≤ 1000, 0 ≤ c_ij ≤ 100) — the numbers that describe money operations with the j-th item on the i-th planet. The numbers in the lines are separated by spaces.
It is guaranteed that the names of all planets are different.

Output
Print a single number — the maximum profit Qwerty can get.

Note
In the first test case you should fly to planet Venus, take a loan on 74 units of money and buy three items of the first type and 7 items of the third type (3·6 + 7·8 = 74). Then the ranger should fly to planet Earth and sell there all the items he has bought. He gets 3·9 + 7·9 = 90 units of money for the items, he should give 74 of them for the loan. The resulting profit equals 16 units of money. We cannot get more profit in this case.


---

## 177B2 (rating 1200)
**Title:** Rectangular Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Smart Beaver from ABBYY decided to have a day off. But doing nothing the whole day turned out to be too boring, and he decided to play a game with pebbles. Initially, the Beaver has n pebbles. He arranges them in a equal rows, each row has b pebbles (a > 1). Note that the Beaver must use all the pebbles he has, i. e. n = a·b.
[img] 10 pebbles are arranged in two rows, each row has 5 pebbles Once the Smart Beaver has arranged the pebbles, he takes back any of the resulting rows (that is, b pebbles) and discards all other pebbles. Then he arranges all his pebbles again (possibly choosing other values of a and b) and takes back one row, and so on. The game continues until at some point the Beaver ends up with exactly one pebble.
The game process can be represented as a finite sequence of integers c_1, ..., c_k, where:
c_1 = n
c_i + 1 is the number of pebbles that the Beaver ends up with after the i-th move, that is, the number of pebbles in a row after some arrangement of c_i pebbles (1 ≤ i < k). Note that c_i > c_i + 1.
c_k = 1

The result of the game is the sum of numbers c_i. You are given n. Find the maximum possible result of the game.

Input
The single line of the input contains a single integer n — the initial number of pebbles the Smart Beaver has.
The input limitations for getting 30 points are:
2 ≤ n ≤ 50

The input limitations for getting 100 points are:
2 ≤ n ≤ 10^(9)

Output
Print a single number — the maximum possible result of the game.

Note
Consider the first example (c_1 = 10). The possible options for the game development are:
Arrange the pebbles in 10 rows, one pebble per row. Then c_2 = 1, and the game ends after the first move with the result of 11.
Arrange the pebbles in 5 rows, two pebbles per row. Then c_2 = 2, and the game continues. During the second move we have two pebbles which can be arranged in a unique way (remember that you are not allowed to put all the pebbles in the same row!) — 2 rows, one pebble per row. c_3 = 1, and the game ends with the result of 13.
Finally, arrange the pebbles in two rows, five pebbles per row. The same logic leads us to c_2 = 5, c_3 = 1, and the game ends with the result of 16 — the maximum possible result.


---

## 177D1 (rating 1200)
**Title:** Encrypting Messages
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Smart Beaver from ABBYY invented a new message encryption method and now wants to check its performance. Checking it manually is long and tiresome, so he decided to ask the ABBYY Cup contestants for help.
A message is a sequence of n integers a_1, a_2, ..., a_n. Encryption uses a key which is a sequence of m integers b_1, b_2, ..., b_m (m ≤ n). All numbers from the message and from the key belong to the interval from 0 to c - 1, inclusive, and all the calculations are performed modulo c.
Encryption is performed in n - m + 1 steps. On the first step we add to each number a_1, a_2, ..., a_m a corresponding number b_1, b_2, ..., b_m. On the second step we add to each number a_2, a_3, ..., a_m + 1 (changed on the previous step) a corresponding number b_1, b_2, ..., b_m. And so on: on step number i we add to each number a_i, a_i + 1, ..., a_i + m - 1 a corresponding number b_1, b_2, ..., b_m. The result of the encryption is the sequence a_1, a_2, ..., a_n after n - m + 1 steps.
Help the Beaver to write a program that will encrypt messages in the described manner.

Input
The first input line contains three integers n, m and c, separated by single spaces.
The second input line contains n integers a_i (0 ≤ a_i < c), separated by single spaces — the original message.
The third input line contains m integers b_i (0 ≤ b_i < c), separated by single spaces — the encryption key.
The input limitations for getting 30 points are:
1 ≤ m ≤ n ≤ 10^(3)
1 ≤ c ≤ 10^(3)

The input limitations for getting 100 points are:
1 ≤ m ≤ n ≤ 10^(5)
1 ≤ c ≤ 10^(3)

Output
Print n space-separated integers — the result of encrypting the original message.

Note
In the first sample the encryption is performed in two steps: after the first step a = (0, 0, 0, 1) (remember that the calculations are performed modulo 2), after the second step a = (0, 1, 1, 0), and that is the answer.


---

## 180F (rating 1200)
**Title:** Mathematical Analysis Rocks!
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Students of group 199 have written their lectures dismally. Now an exam on Mathematical Analysis is approaching and something has to be done asap (that is, quickly). Let's number the students of the group from 1 to n. Each student i (1 ≤ i ≤ n) has a best friend p[i] (1 ≤ p[i] ≤ n). In fact, each student is a best friend of exactly one student. In other words, all p[i] are different. It is possible that the group also has some really "special individuals" for who i = p[i].
Each student wrote exactly one notebook of lecture notes. We know that the students agreed to act by the following algorithm:
on the first day of revising each student studies his own Mathematical Analysis notes,
in the morning of each following day each student gives the notebook to his best friend and takes a notebook from the student who calls him the best friend.

Thus, on the second day the student p[i] (1 ≤ i ≤ n) studies the i-th student's notes, on the third day the notes go to student p[p[i]] and so on. Due to some characteristics of the boys' friendship (see paragraph 1), each day each student has exactly one notebook to study.
You are given two sequences that describe the situation on the third and fourth days of revising:
a_1, a_2, ..., a_n, where a_i means the student who gets the i-th student's notebook on the third day of revising;
b_1, b_2, ..., b_n, where b_i means the student who gets the i-th student's notebook on the fourth day of revising.

You do not know array p, that is you do not know who is the best friend to who. Write a program that finds p by the given sequences a and b.

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the number of students in the group. The second line contains sequence of different integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ n). The third line contains the sequence of different integers b_1, b_2, ..., b_n (1 ≤ b_i ≤ n).

Output
Print sequence n of different integers p[1], p[2], ..., p[n] (1 ≤ p[i] ≤ n). It is guaranteed that the solution exists and that it is unique.


---

## 186B (rating 1200)
**Title:** Growing Mushrooms
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Each year in the castle of Dwarven King there is a competition in growing mushrooms among the dwarves. The competition is one of the most prestigious ones, and the winner gets a wooden salad bowl. This year's event brought together the best mushroom growers from around the world, so we had to slightly change the rules so that the event gets more interesting to watch.
Each mushroom grower has a mushroom that he will grow on the competition. Under the new rules, the competition consists of two parts. The first part lasts t_1 seconds and the second part lasts t_2 seconds. The first and the second part are separated by a little break.
After the starting whistle the first part of the contest starts, and all mushroom growers start growing mushrooms at once, each at his individual speed of v_i meters per second. After t_1 seconds, the mushroom growers stop growing mushrooms and go to have a break. During the break, for unexplained reasons, the growth of all mushrooms is reduced by k percent. After the break the second part of the contest starts and all mushrooms growers at the same time continue to grow mushrooms, each at his individual speed of u_i meters per second. After a t_2 seconds after the end of the break, the competition ends. Note that the speeds before and after the break may vary.
Before the match dwarf Pasha learned from all participants, what two speeds they have chosen. However, the participants did not want to disclose to him all their strategy and therefore, did not say in what order they will be using these speeds. That is, if a participant chose speeds a_i and b_i, then there are two strategies: he either uses speed a_i before the break and speed b_i after it, or vice versa.
Dwarf Pasha really wants to win the totalizer. He knows that each participant chooses the strategy that maximizes the height of the mushroom. Help Dwarf Pasha make the final table of competition results.
The participants are sorted in the result table by the mushroom height (the participants with higher mushrooms follow earlier in the table). In case of equal mushroom heights, the participants are sorted by their numbers (the participants with a smaller number follow earlier).

Input
The first input line contains four integer numbers n, t_1, t_2, k (1 ≤ n, t_1, t_2 ≤ 1000; 1 ≤ k ≤ 100) — the number of participants, the time before the break, the time after the break and the percentage, by which the mushroom growth drops during the break, correspondingly.
Each of the following n lines contains two integers. The i-th (1 ≤ i ≤ n) line contains space-separated integers a_i, b_i (1 ≤ a_i, b_i ≤ 1000) — the speeds which the participant number i chose.

Output
Print the final results' table: n lines, each line should contain the number of the corresponding dwarf and the final maximum height of his mushroom with exactly two digits after the decimal point. The answer will be considered correct if it is absolutely accurate.

Note
First example: for each contestant it is optimal to use firstly speed 2 and afterwards speed 4, because 2·3·0.5 + 4·3 > 4·3·0.5 + 2·3.


---

## 194B (rating 1200)
**Title:** Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

There is a square painted on a piece of paper, the square's side equals n meters. John Doe draws crosses on the square's perimeter. John paints the first cross in the lower left corner of the square. Then John moves along the square's perimeter in the clockwise direction (first upwards, then to the right, then downwards, then to the left and so on). Every time he walks (n + 1) meters, he draws a cross (see picture for clarifications).
John Doe stops only when the lower left corner of the square has two crosses. How many crosses will John draw?
[img] The figure shows the order in which John draws crosses for a square with side 4. The lower left square has two crosses. Overall John paints 17 crosses.
Input
The first line contains integer t (1 ≤ t ≤ 10^(4)) — the number of test cases.
The second line contains t space-separated integers n_i (1 ≤ n_i ≤ 10^(9)) — the sides of the square for each test sample.

Output
For each test sample print on a single line the answer to it, that is, the number of crosses John will draw as he will move along the square of the corresponding size. Print the answers to the samples in the order in which the samples are given in the input.
Please do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specifier.


---

## 203A (rating 1200)
**Title:** Two Problems
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A boy Valera registered on site Codeforces as Valera, and wrote his first Codeforces Round #300. He boasted to a friend Arkady about winning as much as x points for his first contest. But Arkady did not believe his friend's words and decided to check whether Valera could have shown such a result.
He knows that the contest number 300 was unusual because there were only two problems. The contest lasted for t minutes, the minutes are numbered starting from zero. The first problem had the initial cost of a points, and every minute its cost reduced by d_a points. The second problem had the initial cost of b points, and every minute this cost reduced by d_b points. Thus, as soon as the zero minute of the contest is over, the first problem will cost a - d_a points, and the second problem will cost b - d_b points. It is guaranteed that at any moment of the contest each problem has a non-negative cost.
Arkady asks you to find out whether Valera could have got exactly x points for this contest. You should assume that Valera could have solved any number of the offered problems. You should also assume that for each problem Valera made no more than one attempt, besides, he could have submitted both problems at the same minute of the contest, starting with minute 0 and ending with minute number t - 1. Please note that Valera can't submit a solution exactly t minutes after the start of the contest or later.

Input
The single line of the input contains six integers x, t, a, b, d_a, d_b (0 ≤ x ≤ 600; 1 ≤ t, a, b, d_a, d_b ≤ 300) — Valera's result, the contest's duration, the initial cost of the first problem, the initial cost of the second problem, the number of points that the first and the second problem lose per minute, correspondingly.
It is guaranteed that at each minute of the contest each problem has a non-negative cost, that is, a - i·d_a ≥ 0 and b - i·d_b ≥ 0 for all 0 ≤ i ≤ t - 1.

Output
If Valera could have earned exactly x points at a contest, print "YES", otherwise print "NO" (without the quotes).

Note
In the first sample Valera could have acted like this: he could have submitted the first problem at minute 0 and the second problem — at minute 2. Then the first problem brings him 20 points and the second problem brings him 10 points, that in total gives the required 30 points.


---

## 208D (rating 1200)
**Title:** Prizes, Prizes, more Prizes
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya, like many others, likes to participate in a variety of sweepstakes and lotteries. Now he collects wrappings from a famous chocolate bar "Jupiter". According to the sweepstake rules, each wrapping has an integer written on it — the number of points that the participant adds to his score as he buys the bar. After a participant earns a certain number of points, he can come to the prize distribution center and exchange the points for prizes. When somebody takes a prize, the prize's cost is simply subtracted from the number of his points.
Vasya didn't only bought the bars, he also kept a record of how many points each wrapping cost. Also, he remembers that he always stucks to the greedy strategy — as soon as he could take at least one prize, he went to the prize distribution centre and exchanged the points for prizes. Moreover, if he could choose between multiple prizes, he chose the most expensive one. If after an exchange Vasya had enough points left to get at least one more prize, then he continued to exchange points.
The sweepstake has the following prizes (the prizes are sorted by increasing of their cost):
a mug (costs a points),
a towel (costs b points),
a bag (costs c points),
a bicycle (costs d points),
a car (costs e points).

Now Vasya wants to recollect what prizes he has received. You know sequence p_1, p_2, ..., p_n, where p_i is the number of points Vasya got for the i-th bar. The sequence of points is given in the chronological order. You also know numbers a, b, c, d, e. Your task is to find, how many prizes Vasya received, what prizes they are and how many points he's got left after all operations are completed.

Input
The first line contains a single integer n (1 ≤ n ≤ 50) — the number of chocolate bar wrappings that brought points to Vasya. The second line contains space-separated integers p_1, p_2, ..., p_n (1 ≤ p_i ≤ 10^(9)). The third line contains 5 integers a, b, c, d, e (1 ≤ a < b < c < d < e ≤ 10^(9)) — the prizes' costs.

Output
Print on the first line 5 integers, separated by a space — the number of mugs, towels, bags, bicycles and cars that Vasya has got, respectively. On the second line print a single integer — the number of points Vasya will have left after all operations of exchange are completed.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specifier.

Note
In the first sample Vasya gets 3 points after eating the first chocolate bar. Then he exchanges 2 points and gets a mug. Vasya wins a bag after eating the second chocolate bar. Then he wins a towel after eating the third chocolate bar. After all chocolate bars 3 - 2 + 10 - 10 + 4 - 4 = 1 points remains.


---

## 216A (rating 1200)
**Title:** Tiling with Hexagons
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Several ages ago Berland was a kingdom. The King of Berland adored math. That's why, when he first visited one of his many palaces, he first of all paid attention to the floor in one hall. The floor was tiled with hexagonal tiles.
The hall also turned out hexagonal in its shape. The King walked along the perimeter of the hall and concluded that each of the six sides has a, b, c, a, b and c adjacent tiles, correspondingly.
To better visualize the situation, look at the picture showing a similar hexagon for a = 2, b = 3 and c = 4.
[img] According to the legend, as the King of Berland obtained the values a, b and c, he almost immediately calculated the total number of tiles on the hall floor. Can you do the same?

Input
The first line contains three integers: a, b and c (2 ≤ a, b, c ≤ 1000).

Output
Print a single number — the total number of tiles on the hall floor.


---

## 217A (rating 1200)
**Title:** Ice Skating
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Bajtek is learning to skate on ice. He's a beginner, so his only mode of transportation is pushing off from a snow drift to the north, east, south or west and sliding until he lands in another snow drift. He has noticed that in this way it's impossible to get from some snow drifts to some other by any sequence of moves. He now wants to heap up some additional snow drifts, so that he can get from any snow drift to any other one. He asked you to find the minimal number of snow drifts that need to be created.
We assume that Bajtek can only heap up snow drifts at integer coordinates.

Input
The first line of input contains a single integer n (1 ≤ n ≤ 100) — the number of snow drifts. Each of the following n lines contains two integers x_i and y_i (1 ≤ x_i, y_i ≤ 1000) — the coordinates of the i-th snow drift.
Note that the north direction coinсides with the direction of Oy axis, so the east direction coinсides with the direction of the Ox axis. All snow drift's locations are distinct.

Output
Output the minimal number of snow drifts that need to be created in order for Bajtek to be able to reach any snow drift from any other one.


---

## 222A (rating 1200)
**Title:** Shooshuns and Sequence 
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day shooshuns found a sequence of n integers, written on a blackboard. The shooshuns can perform one operation with it, the operation consists of two steps:
Find the number that goes k-th in the current sequence and add the same number to the end of the sequence;
Delete the first number of the current sequence.

The shooshuns wonder after how many operations all numbers on the board will be the same and whether all numbers will ever be the same.

Input
The first line contains two space-separated integers n and k (1 ≤ k ≤ n ≤ 10^(5)).
The second line contains n space-separated integers: a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)) — the sequence that the shooshuns found.

Output
Print the minimum number of operations, required for all numbers on the blackboard to become the same. If it is impossible to achieve, print -1.

Note
In the first test case after the first operation the blackboard will have sequence [1, 1, 1]. So, one operation is enough to make all numbers the same. Thus, the answer equals one.
In the second test case the sequence will never consist of the same numbers. It will always contain at least two distinct numbers 3 and 1. Thus, the answer equals -1.


---

## 234A (rating 1200)
**Title:** Lefthanders and Righthanders 
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

One fine October day a mathematics teacher Vasily Petrov went to a class and saw there n pupils who sat at the [img] desks, two people at each desk. Vasily quickly realized that number n is even. Like all true mathematicians, Vasily has all students numbered from 1 to n.
But Vasily Petrov did not like the way the children were seated at the desks. According to him, the students whose numbers differ by 1, can not sit together, as they talk to each other all the time, distract others and misbehave.
On the other hand, if a righthanded student sits at the left end of the desk and a lefthanded student sits at the right end of the desk, they hit elbows all the time and distract each other. In other cases, the students who sit at the same desk, do not interfere with each other.
Vasily knows very well which students are lefthanders and which ones are righthanders, and he asks you to come up with any order that meets these two uncomplicated conditions (students do not talk to each other and do not bump their elbows). It is guaranteed that the input is such that at least one way to seat the students always exists.

Input
The first input line contains a single even integer n (4 ≤ n ≤ 100) — the number of students in the class. The second line contains exactly n capital English letters "L" and "R". If the i-th letter at the second line equals "L", then the student number i is a lefthander, otherwise he is a righthander.

Output
Print [img] integer pairs, one pair per line. In the i-th line print the numbers of students that will sit at the i-th desk. The first number in the pair stands for the student who is sitting to the left, and the second number stands for the student who is sitting to the right. Separate the numbers in the pairs by spaces. If there are multiple solutions, print any of them.


---

## 239A (rating 1200)
**Title:** Two Bags of Potatoes
*time limit: 0.5 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera had two bags of potatoes, the first of these bags contains $x$ $(x \ge 1)$ potatoes, and the second — $y$ $(y \ge 1)$ potatoes. Valera — a very scattered boy, so the first bag of potatoes (it contains $x$ potatoes) Valera lost. Valera remembers that the total amount of potatoes $(x + y)$ in the two bags, firstly, was not greater than $n$, and, secondly, was divisible by $k$.
Help Valera to determine how many potatoes could be in the first bag. Print all such possible numbers in ascending order.

Input
The first line of input contains three integers $y$, $k$, $n$ ($1 \le y, k, n \le 10^9;$ $\frac{n}{k}$ $\le 10^5$).

Output
Print the list of whitespace-separated integers — all possible values of $x$ in ascending order. You should print each possible value of $x$ exactly once.
If there are no such values of $x$, print a single integer $-1$.


---

## 254A (rating 1200)
**Title:** Cards with Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

Petya has got 2n cards, each card contains some integer. The numbers on the cards can be the same. Let's index all cards by consecutive integers from 1 to 2n. We'll denote the number that is written on a card with number i, as a_i. In order to play one entertaining game with his friends, Petya needs to split the cards into pairs so that each pair had equal numbers on the cards. Help Petya do that.

Input
The first line contains integer n (1 ≤ n ≤ 3·10^(5)). The second line contains the sequence of 2n positive integers a_1, a_2, ..., a_2n (1 ≤ a_i ≤ 5000) — the numbers that are written on the cards. The numbers on the line are separated by single spaces.

Output
If it is impossible to divide the cards into pairs so that cards in each pair had the same numbers, print on a single line integer -1. But if the required partition exists, then print n pairs of integers, a pair per line — the indices of the cards that form the pairs.
Separate the numbers on the lines by spaces. You can print the pairs and the numbers in the pairs in any order. If there are multiple solutions, print any of them.


---

## 255B (rating 1200)
**Title:** Code Parsing
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Vitaly loves different algorithms. Today he has invented a new algorithm just for you. Vitaly's algorithm works with string s, consisting of characters "x" and "y", and uses two following operations at runtime:
Find two consecutive characters in the string, such that the first of them equals "y", and the second one equals "x" and swap them. If there are several suitable pairs of characters, we choose the pair of characters that is located closer to the beginning of the string.
Find in the string two consecutive characters, such that the first of them equals "x" and the second one equals "y". Remove these characters from the string. If there are several suitable pairs of characters, we choose the pair of characters that is located closer to the beginning of the string.

The input for the new algorithm is string s, and the algorithm works as follows:
If you can apply at least one of the described operations to the string, go to step 2 of the algorithm. Otherwise, stop executing the algorithm and print the current string.
If you can apply operation 1, then apply it. Otherwise, apply operation 2. After you apply the operation, go to step 1 of the algorithm.

Now Vitaly wonders, what is going to be printed as the result of the algorithm's work, if the input receives string s.

Input
The first line contains a non-empty string s.
It is guaranteed that the string only consists of characters "x" and "y". It is guaranteed that the string consists of at most 10^(6) characters. It is guaranteed that as the result of the algorithm's execution won't be an empty string.

Output
In the only line print the string that is printed as the result of the algorithm's work, if the input of the algorithm input receives string s.

Note
In the first test the algorithm will end after the first step of the algorithm, as it is impossible to apply any operation. Thus, the string won't change.
In the second test the transformation will be like this:
string "yxyxy" transforms into string "xyyxy";
string "xyyxy" transforms into string "xyxyy";
string "xyxyy" transforms into string "xxyyy";
string "xxyyy" transforms into string "xyy";
string "xyy" transforms into string "y".

As a result, we've got string "y".
In the third test case only one transformation will take place: string "xxxxxy" transforms into string "xxxx". Thus, the answer will be string "xxxx".


---

## 262B (rating 1200)
**Title:** Roma and Changing Signs
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Roma works in a company that sells TVs. Now he has to prepare a report for the last year.
Roma has got a list of the company's incomes. The list is a sequence that consists of n integers. The total income of the company is the sum of all integers in sequence. Roma decided to perform exactly k changes of signs of several numbers in the sequence. He can also change the sign of a number one, two or more times.
The operation of changing a number's sign is the operation of multiplying this number by -1.
Help Roma perform the changes so as to make the total income of the company (the sum of numbers in the resulting sequence) maximum. Note that Roma should perform exactly k changes.

Input
The first line contains two integers n and k (1 ≤ n, k ≤ 10^(5)), showing, how many numbers are in the sequence and how many swaps are to be made.
The second line contains a non-decreasing sequence, consisting of n integers a_i (|a_i| ≤ 10^(4)).
The numbers in the lines are separated by single spaces. Please note that the given sequence is sorted in non-decreasing order.

Output
In the single line print the answer to the problem — the maximum total income that we can obtain after exactly k changes.

Note
In the first sample we can get sequence [1, 1, 1], thus the total income equals 3.
In the second test, the optimal strategy is to get sequence [-1, 1, 1], thus the total income equals 1.


---

## 264A (rating 1200)
**Title:** Escape from Stones
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Squirrel Liss lived in a forest peacefully, but unexpected trouble happens. Stones fall from a mountain. Initially Squirrel Liss occupies an interval [0, 1]. Next, n stones will fall and Liss will escape from the stones. The stones are numbered from 1 to n in order.
The stones always fall to the center of Liss's interval. When Liss occupies the interval [k - d, k + d] and a stone falls to k, she will escape to the left or to the right. If she escapes to the left, her new interval will be [k - d, k]. If she escapes to the right, her new interval will be [k, k + d].
You are given a string s of length n. If the i-th character of s is "l" or "r", when the i-th stone falls Liss will escape to the left or to the right, respectively. Find the sequence of stones' numbers from left to right after all the n stones falls.

Input
The input consists of only one line. The only line contains the string s (1 ≤ |s| ≤ 10^(6)). Each character in s will be either "l" or "r".

Output
Output n lines — on the i-th line you should print the i-th stone's number from the left.

Note
In the first example, the positions of stones 1, 2, 3, 4, 5 will be [img], respectively. So you should print the sequence: 3, 5, 4, 2, 1.


---

## 285B (rating 1200)
**Title:** Find Marble
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Petya and Vasya are playing a game. Petya's got n non-transparent glasses, standing in a row. The glasses' positions are indexed with integers from 1 to n from left to right. Note that the positions are indexed but the glasses are not.
First Petya puts a marble under the glass in position s. Then he performs some (possibly zero) shuffling operations. One shuffling operation means moving the glass from the first position to position p_1, the glass from the second position to position p_2 and so on. That is, a glass goes from position i to position p_i. Consider all glasses are moving simultaneously during one shuffling operation. When the glasses are shuffled, the marble doesn't travel from one glass to another: it moves together with the glass it was initially been put in.
After all shuffling operations Petya shows Vasya that the ball has moved to position t. Vasya's task is to say what minimum number of shuffling operations Petya has performed or determine that Petya has made a mistake and the marble could not have got from position s to position t.

Input
The first line contains three integers: n, s, t (1 ≤ n ≤ 10^(5); 1 ≤ s, t ≤ n) — the number of glasses, the ball's initial and final position. The second line contains n space-separated integers: p_1, p_2, ..., p_n (1 ≤ p_i ≤ n) — the shuffling operation parameters. It is guaranteed that all p_i's are distinct.
Note that s can equal t.

Output
If the marble can move from position s to position t, then print on a single line a non-negative integer — the minimum number of shuffling operations, needed to get the marble to position t. If it is impossible, print number -1.


---

## 285C (rating 1200)
**Title:** Building Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Permutation p is an ordered set of integers p_1, p_2, ..., p_n, consisting of n distinct positive integers, each of them doesn't exceed n. We'll denote the i-th element of permutation p as p_i. We'll call number n the size or the length of permutation p_1, p_2, ..., p_n.
You have a sequence of integers a_1, a_2, ..., a_n. In one move, you are allowed to decrease or increase any number by one. Count the minimum number of moves, needed to build a permutation from this sequence.

Input
The first line contains integer n (1 ≤ n ≤ 3·10^(5)) — the size of the sought permutation. The second line contains n integers a_1, a_2, ..., a_n ( - 10^(9) ≤ a_i ≤ 10^(9)).

Output
Print a single number — the minimum number of moves.
Please, do not use the %lld specifier to read or write 64-bit integers in C++. It is preferred to use the cin, cout streams or the %I64d specifier.

Note
In the first sample you should decrease the first number by one and then increase the second number by one. The resulting permutation is (2, 1).
In the second sample you need 6 moves to build permutation (1, 3, 2).


---

## 292B (rating 1200)
**Title:** Network Topology
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

This problem uses a simplified network topology model, please read the problem statement carefully and use it as a formal document as you develop the solution.
Polycarpus continues working as a system administrator in a large corporation. The computer network of this corporation consists of n computers, some of them are connected by a cable. The computers are indexed by integers from 1 to n. It's known that any two computers connected by cable directly or through other computers
Polycarpus decided to find out the network's topology. A network topology is the way of describing the network configuration, the scheme that shows the location and the connections of network devices.
Polycarpus knows three main network topologies: bus, ring and star. A bus is the topology that represents a shared cable with all computers connected with it. In the ring topology the cable connects each computer only with two other ones. A star is the topology where all computers of a network are connected to the single central node.
Let's represent each of these network topologies as a connected non-directed graph. A bus is a connected graph that is the only path, that is, the graph where all nodes are connected with two other ones except for some two nodes that are the beginning and the end of the path. A ring is a connected graph, where all nodes are connected with two other ones. A star is a connected graph, where a single central node is singled out and connected with all other nodes. For clarifications, see the picture.
[img] (1) — bus, (2) — ring, (3) — star You've got a connected non-directed graph that characterizes the computer network in Polycarpus' corporation. Help him find out, which topology type the given network is. If that is impossible to do, say that the network's topology is unknown.

Input
The first line contains two space-separated integers n and m (4 ≤ n ≤ 10^(5); 3 ≤ m ≤ 10^(5)) — the number of nodes and edges in the graph, correspondingly. Next m lines contain the description of the graph's edges. The i-th line contains a space-separated pair of integers x_i, y_i (1 ≤ x_i, y_i ≤ n) — the numbers of nodes that are connected by the i-the edge.
It is guaranteed that the given graph is connected. There is at most one edge between any two nodes. No edge connects a node with itself.

Output
In a single line print the network topology name of the given graph. If the answer is the bus, print "bus topology" (without the quotes), if the answer is the ring, print "ring topology" (without the quotes), if the answer is the star, print "star topology" (without the quotes). If no answer fits, print "unknown topology" (without the quotes).


---

## 298B (rating 1200)
**Title:** Sail
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The polar bears are going fishing. They plan to sail from (s_x, s_y) to (e_x, e_y). However, the boat can only sail by wind. At each second, the wind blows in one of these directions: east, south, west or north. Assume the boat is currently at (x, y).
If the wind blows to the east, the boat will move to (x + 1, y).
If the wind blows to the south, the boat will move to (x, y - 1).
If the wind blows to the west, the boat will move to (x - 1, y).
If the wind blows to the north, the boat will move to (x, y + 1).

Alternatively, they can hold the boat by the anchor. In this case, the boat stays at (x, y). Given the wind direction for t seconds, what is the earliest time they sail to (e_x, e_y)?

Input
The first line contains five integers t, s_x, s_y, e_x, e_y (1 ≤ t ≤ 10^(5), - 10^(9) ≤ s_x, s_y, e_x, e_y ≤ 10^(9)). The starting location and the ending location will be different.
The second line contains t characters, the i-th character is the wind blowing direction at the i-th second. It will be one of the four possibilities: "E" (east), "S" (south), "W" (west) and "N" (north).

Output
If they can reach (e_x, e_y) within t seconds, print the earliest time they can achieve it. Otherwise, print "-1" (without quotes).

Note
In the first sample, they can stay at seconds 1, 3, and move at seconds 2, 4.
In the second sample, they cannot sail to the destination.


---

## 302B (rating 1200)
**Title:** Eugeny and Play List
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Eugeny loves listening to music. He has n songs in his play list. We know that song number i has the duration of t_i minutes. Eugeny listens to each song, perhaps more than once. He listens to song number i c_i times. Eugeny's play list is organized as follows: first song number 1 plays c_1 times, then song number 2 plays c_2 times, ..., in the end the song number n plays c_n times.
Eugeny took a piece of paper and wrote out m moments of time when he liked a song. Now for each such moment he wants to know the number of the song that played at that moment. The moment x means that Eugeny wants to know which song was playing during the x-th minute of his listening to the play list.
Help Eugeny and calculate the required numbers of songs.

Input
The first line contains two integers n, m (1 ≤ n, m ≤ 10^(5)). The next n lines contain pairs of integers. The i-th line contains integers c_i, t_i (1 ≤ c_i, t_i ≤ 10^(9)) — the description of the play list. It is guaranteed that the play list's total duration doesn't exceed 10^(9) [img].
The next line contains m positive integers v_1, v_2, ..., v_m, that describe the moments Eugeny has written out. It is guaranteed that there isn't such moment of time v_i, when the music doesn't play any longer. It is guaranteed that v_i < v_i + 1 (i < m).
The moment of time v_i means that Eugeny wants to know which song was playing during the v_i-th munite from the start of listening to the playlist.

Output
Print m integers — the i-th number must equal the number of the song that was playing during the v_i-th minute after Eugeny started listening to the play list.


---

## 304A (rating 1200)
**Title:** Pythagorean Theorem II
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

In mathematics, the Pythagorean theorem — is a relation in Euclidean geometry among the three sides of a right-angled triangle. In terms of areas, it states:
In any right-angled triangle, the area of the square whose side is the hypotenuse (the side opposite the right angle) is equal to the sum of the areas of the squares whose sides are the two legs (the two sides that meet at a right angle).
The theorem can be written as an equation relating the lengths of the sides a, b and c, often called the Pythagorean equation:
a^(2) + b^(2) = c^(2)where c represents the length of the hypotenuse, and a and b represent the lengths of the other two sides.
[img] Given n, your task is to count how many right-angled triangles with side-lengths a, b and c that satisfied an inequality 1 ≤ a ≤ b ≤ c ≤ n.

Input
The only line contains one integer n (1 ≤ n ≤ 10^(4)) as we mentioned above.

Output
Print a single integer — the answer to the problem.


---

## 315B (rating 1200)
**Title:** Sereja and Array
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Sereja has got an array, consisting of n integers, a_1, a_2, ..., a_n. Sereja is an active boy, so he is now going to complete m operations. Each operation will have one of the three forms:
Make v_i-th array element equal to x_i. In other words, perform the assignment a_v_i = x_i.
Increase each array element by y_i. In other words, perform n assignments a_i = a_i + y_i (1 ≤ i ≤ n).
Take a piece of paper and write out the q_i-th array element. That is, the element a_q_i.

Help Sereja, complete all his operations.

Input
The first line contains integers n, m (1 ≤ n, m ≤ 10^(5)). The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)) — the original array.
Next m lines describe operations, the i-th line describes the i-th operation. The first number in the i-th line is integer t_i (1 ≤ t_i ≤ 3) that represents the operation type. If t_i = 1, then it is followed by two integers v_i and x_i, (1 ≤ v_i ≤ n, 1 ≤ x_i ≤ 10^(9)). If t_i = 2, then it is followed by integer y_i (1 ≤ y_i ≤ 10^(4)). And if t_i = 3, then it is followed by integer q_i (1 ≤ q_i ≤ n).

Output
For each third type operation print value a_q_i. Print the values in the order, in which the corresponding queries follow in the input.


---

## 327A (rating 1200)
**Title:** Flipping Game
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Iahub got bored, so he invented a game to be played on paper.
He writes n integers a_1, a_2, ..., a_n. Each of those integers can be either 0 or 1. He's allowed to do exactly one move: he chooses two indices i and j (1 ≤ i ≤ j ≤ n) and flips all values a_k for which their positions are in range [i, j] (that is i ≤ k ≤ j). Flip the value of x means to apply operation x = 1 - x.
The goal of the game is that after exactly one move to obtain the maximum number of ones. Write a program to solve the little game of Iahub.

Input
The first line of the input contains an integer n (1 ≤ n ≤ 100). In the second line of the input there are n integers: a_1, a_2, ..., a_n. It is guaranteed that each of those n values is either 0 or 1.

Output
Print an integer — the maximal number of 1s that can be obtained after exactly one move.

Note
In the first case, flip the segment from 2 to 5 (i = 2, j = 5). That flip changes the sequence, it becomes: [1 1 1 0 1]. So, it contains four ones. There is no way to make the whole sequence equal to [1 1 1 1 1].
In the second case, flipping only the second and the third element (i = 2, j = 3) will turn all numbers into 1.


---

## 327B (rating 1200)
**Title:** Hungry Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Iahub and Iahubina went to a date at a luxury restaurant. Everything went fine until paying for the food. Instead of money, the waiter wants Iahub to write a Hungry sequence consisting of n integers.
A sequence a_1, a_2, ..., a_n, consisting of n integers, is Hungry if and only if:
Its elements are in increasing order. That is an inequality a_i < a_j holds for any two indices i, j (i < j).
For any two indices i and j (i < j), a_j must not be divisible by a_i.

Iahub is in trouble, so he asks you for help. Find a Hungry sequence with n elements.

Input
The input contains a single integer: n (1 ≤ n ≤ 10^(5)).

Output
Output a line that contains n space-separated integers a_1 a_2, ..., a_n (1 ≤ a_i ≤ 10^(7)), representing a possible Hungry sequence. Note, that each a_i must not be greater than 10000000 (10^(7)) and less than 1.
If there are multiple solutions you can output any one.


---

## 340A (rating 1200)
**Title:** The Wall
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Iahub and his friend Floyd have started painting a wall. Iahub is painting the wall red and Floyd is painting it pink. You can consider the wall being made of a very large number of bricks, numbered 1, 2, 3 and so on.
Iahub has the following scheme of painting: he skips x - 1 consecutive bricks, then he paints the x-th one. That is, he'll paint bricks x, 2·x, 3·x and so on red. Similarly, Floyd skips y - 1 consecutive bricks, then he paints the y-th one. Hence he'll paint bricks y, 2·y, 3·y and so on pink.
After painting the wall all day, the boys observed that some bricks are painted both red and pink. Iahub has a lucky number a and Floyd has a lucky number b. Boys wonder how many bricks numbered no less than a and no greater than b are painted both red and pink. This is exactly your task: compute and print the answer to the question.

Input
The input will have a single line containing four integers in this order: x, y, a, b. (1 ≤ x, y ≤ 1000, 1 ≤ a, b ≤ 2·10^(9), a ≤ b).

Output
Output a single integer — the number of bricks numbered no less than a and no greater than b that are painted both red and pink.

Note
Let's look at the bricks from a to b (a = 6, b = 18). The bricks colored in red are numbered 6, 8, 10, 12, 14, 16, 18. The bricks colored in pink are numbered 6, 9, 12, 15, 18. The bricks colored in both red and pink are numbered with 6, 12 and 18.


---

## 342A (rating 1200)
**Title:** Xenia and Divisors
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Xenia the mathematician has a sequence consisting of n (n is divisible by 3) positive integers, each of them is at most 7. She wants to split the sequence into groups of three so that for each group of three a, b, c the following conditions held:
a < b < c;
a divides b, b divides c.

Naturally, Xenia wants each element of the sequence to belong to exactly one group of three. Thus, if the required partition exists, then it has [img] groups of three.
Help Xenia, find the required partition or else say that it doesn't exist.

Input
The first line contains integer n (3 ≤ n ≤ 99999) — the number of elements in the sequence. The next line contains n positive integers, each of them is at most 7.
It is guaranteed that n is divisible by 3.

Output
If the required partition exists, print [img] groups of three. Print each group as values of the elements it contains. You should print values in increasing order. Separate the groups and integers in groups by whitespaces. If there are multiple solutions, you can print any of them.
If there is no solution, print -1.


---

## 344B (rating 1200)
**Title:** Simple Molecules
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Mad scientist Mike is busy carrying out experiments in chemistry. Today he will attempt to join three atoms into one molecule.
A molecule consists of atoms, with some pairs of atoms connected by atomic bonds. Each atom has a valence number — the number of bonds the atom must form with other atoms. An atom can form one or multiple bonds with any other atom, but it cannot form a bond with itself. The number of bonds of an atom in the molecule must be equal to its valence number.
[img] Mike knows valence numbers of the three atoms. Find a molecule that can be built from these atoms according to the stated rules, or determine that it is impossible.

Input
The single line of the input contains three space-separated integers a, b and c (1 ≤ a, b, c ≤ 10^(6)) — the valence numbers of the given atoms.

Output
If such a molecule can be built, print three space-separated integers — the number of bonds between the 1-st and the 2-nd, the 2-nd and the 3-rd, the 3-rd and the 1-st atoms, correspondingly. If there are multiple solutions, output any of them. If there is no solution, print "Impossible" (without the quotes).

Note
The first sample corresponds to the first figure. There are no bonds between atoms 1 and 2 in this case.
The second sample corresponds to the second figure. There is one or more bonds between each pair of atoms.
The third sample corresponds to the third figure. There is no solution, because an atom cannot form bonds with itself.
The configuration in the fourth figure is impossible as each atom must have at least one atomic bond.


---

## 350A (rating 1200)
**Title:** TL
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera wanted to prepare a Codesecrof round. He's already got one problem and he wants to set a time limit (TL) on it.
Valera has written n correct solutions. For each correct solution, he knows its running time (in seconds). Valera has also wrote m wrong solutions and for each wrong solution he knows its running time (in seconds).
Let's suppose that Valera will set v seconds TL in the problem. Then we can say that a solution passes the system testing if its running time is at most v seconds. We can also say that a solution passes the system testing with some "extra" time if for its running time, a seconds, an inequality 2a ≤ v holds.
As a result, Valera decided to set v seconds TL, that the following conditions are met:
v is a positive integer;
all correct solutions pass the system testing;
at least one correct solution passes the system testing with some "extra" time;
all wrong solutions do not pass the system testing;
value v is minimum among all TLs, for which points 1, 2, 3, 4 hold.

Help Valera and find the most suitable TL or else state that such TL doesn't exist.

Input
The first line contains two integers n, m (1 ≤ n, m ≤ 100). The second line contains n space-separated positive integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100) — the running time of each of the n correct solutions in seconds. The third line contains m space-separated positive integers b_1, b_2, ..., b_m (1 ≤ b_i ≤ 100) — the running time of each of m wrong solutions in seconds.

Output
If there is a valid TL value, print it. Otherwise, print -1.


---

## 353A (rating 1200)
**Title:** Domino
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera has got n domino pieces in a row. Each piece consists of two halves — the upper one and the lower one. Each of the halves contains a number from 1 to 6. Valera loves even integers very much, so he wants the sum of the numbers on the upper halves and the sum of the numbers on the lower halves to be even.
To do that, Valera can rotate the dominoes by 180 degrees. After the rotation the upper and the lower halves swap places. This action takes one second. Help Valera find out the minimum time he must spend rotating dominoes to make his wish come true.

Input
The first line contains integer n (1 ≤ n ≤ 100), denoting the number of dominoes Valera has. Next n lines contain two space-separated integers x_i, y_i (1 ≤ x_i, y_i ≤ 6). Number x_i is initially written on the upper half of the i-th domino, y_i is initially written on the lower half.

Output
Print a single number — the minimum required number of seconds. If Valera can't do the task in any time, print - 1.

Note
In the first test case the sum of the numbers on the upper halves equals 10 and the sum of the numbers on the lower halves equals 6. Both numbers are even, so Valera doesn't required to do anything.
In the second sample Valera has only one piece of domino. It is written 3 on the one of its halves, therefore one of the sums will always be odd.
In the third case Valera can rotate the first piece, and after that the sum on the upper halves will be equal to 10, and the sum on the lower halves will be equal to 8.


---

## 361B (rating 1200)
**Title:** Levko and Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Levko loves permutations very much. A permutation of length n is a sequence of distinct positive integers, each is at most n.
Let’s assume that value gcd(a, b) shows the greatest common divisor of numbers a and b. Levko assumes that element p_i of permutation p_1, p_2, ... , p_n is good if gcd(i, p_i) > 1. Levko considers a permutation beautiful, if it has exactly k good elements. Unfortunately, he doesn’t know any beautiful permutation. Your task is to help him to find at least one of them.

Input
The single line contains two integers n and k (1 ≤ n ≤ 10^(5), 0 ≤ k ≤ n).

Output
In a single line print either any beautiful permutation or -1, if such permutation doesn’t exist.
If there are multiple suitable permutations, you are allowed to print any of them.

Note
In the first sample elements 4 and 3 are good because gcd(2, 4) = 2 > 1 and gcd(3, 3) = 3 > 1. Elements 2 and 1 are not good because gcd(1, 2) = 1 and gcd(4, 1) = 1. As there are exactly 2 good elements, the permutation is beautiful.
The second sample has no beautiful permutations.


---

## 366B (rating 1200)
**Title:** Dima and To-do List
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You helped Dima to have a great weekend, but it's time to work. Naturally, Dima, as all other men who have girlfriends, does everything wrong.
Inna and Dima are now in one room. Inna tells Dima off for everything he does in her presence. After Inna tells him off for something, she goes to another room, walks there in circles muttering about how useless her sweetheart is. During that time Dima has time to peacefully complete k - 1 tasks. Then Inna returns and tells Dima off for the next task he does in her presence and goes to another room again. It continues until Dima is through with his tasks.
Overall, Dima has n tasks to do, each task has a unique number from 1 to n. Dima loves order, so he does tasks consecutively, starting from some task. For example, if Dima has 6 tasks to do in total, then, if he starts from the 5-th task, the order is like that: first Dima does the 5-th task, then the 6-th one, then the 1-st one, then the 2-nd one, then the 3-rd one, then the 4-th one.
Inna tells Dima off (only lovingly and appropriately!) so often and systematically that he's very well learned the power with which she tells him off for each task. Help Dima choose the first task so that in total he gets told off with as little power as possible.

Input
The first line of the input contains two integers n, k (1 ≤ k ≤ n ≤ 10^(5)). The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(3)), where a_i is the power Inna tells Dima off with if she is present in the room while he is doing the i-th task.
It is guaranteed that n is divisible by k.

Output
In a single line print the number of the task Dima should start with to get told off with as little power as possible. If there are multiple solutions, print the one with the minimum number of the first task to do.

Note
Explanation of the first example.
If Dima starts from the first task, Inna tells him off with power 3, then Dima can do one more task (as k = 2), then Inna tells him off for the third task with power 1, then she tells him off for the fifth task with power 5. Thus, Dima gets told off with total power 3 + 1 + 5 = 9. If Dima started from the second task, for example, then Inna would tell him off for tasks 2, 4 and 6 with power 2 + 6 + 4 = 12.
Explanation of the second example.
In the second example k = 5, thus, Dima manages to complete 4 tasks in-between the telling off sessions. Thus, Inna tells Dima off for tasks number 1 and 6 (if he starts from 1 or 6), 2 and 7 (if he starts from 2 or 7) and so on. The optimal answer is to start from task 3 or 8, 3 has a smaller number, so the answer is 3.


---

## 379B (rating 1200)
**Title:** New Year Present
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The New Year is coming! That's why many people today are busy preparing New Year presents. Vasily the Programmer is no exception.
Vasily knows that the best present is (no, it's not a contest) money. He's put n empty wallets from left to right in a row and decided how much money to put in what wallet. Vasily decided to put a_i coins to the i-th wallet from the left.
Vasily is a very busy man, so the money are sorted into the bags by his robot. Initially, the robot stands by the leftmost wallet in the row. The robot can follow instructions of three types: go to the wallet that is to the left of the current one (if such wallet exists), go to the wallet that is to the right of the current one (if such wallet exists), put a coin to the current wallet. Due to some technical malfunctions the robot cannot follow two "put a coin" instructions in a row.
Vasily doesn't want to wait for long, so he wants to write a program for the robot that contains at most 10^(6) operations (not necessarily minimum in length) the robot can use to put coins into the wallets. Help him.

Input
The first line contains integer n (2 ≤ n ≤ 300) — the number of wallets. The next line contains n integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 300).
It is guaranteed that at least one a_i is positive.

Output
Print the sequence that consists of k (1 ≤ k ≤ 10^(6)) characters, each of them equals: "L", "R" or "P". Each character of the sequence is an instruction to the robot. Character "L" orders to move to the left, character "R" orders to move to the right, character "P" orders the robot to put a coin in the wallet. The robot is not allowed to go beyond the wallet line. In other words, you cannot give instructions "L" if the robot is at wallet 1, or "R" at wallet n.
As a result of the performed operations, the i-th wallet from the left must contain exactly a_i coins. If there are multiple answers, you can print any of them.


---

## 385B (rating 1200)
**Title:** Bear and Strings
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The bear has a string s = s_1s_2... s_|s| (record |s| is the string's length), consisting of lowercase English letters. The bear wants to count the number of such pairs of indices i, j (1 ≤ i ≤ j ≤ |s|), that string x(i, j) = s_is_i + 1... s_j contains at least one string "bear" as a substring.
String x(i, j) contains string "bear", if there is such index k (i ≤ k ≤ j - 3), that s_k = b, s_k + 1 = e, s_k + 2 = a, s_k + 3 = r.
Help the bear cope with the given problem.

Input
The first line contains a non-empty string s (1 ≤ |s| ≤ 5000). It is guaranteed that the string only consists of lowercase English letters.

Output
Print a single number — the answer to the problem.

Note
In the first sample, the following pairs (i, j) match: (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9).
In the second sample, the following pairs (i, j) match: (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9), (1, 10), (1, 11), (2, 10), (2, 11), (3, 10), (3, 11), (4, 10), (4, 11), (5, 10), (5, 11), (6, 10), (6, 11), (7, 10), (7, 11).


---

## 387B (rating 1200)
**Title:** George and Round
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

George decided to prepare a Codesecrof round, so he has prepared m problems for the round. Let's number the problems with integers 1 through m. George estimates the i-th problem's complexity by integer b_i.
To make the round good, he needs to put at least n problems there. Besides, he needs to have at least one problem with complexity exactly a_1, at least one with complexity exactly a_2, ..., and at least one with complexity exactly a_n. Of course, the round can also have problems with other complexities.
George has a poor imagination. It's easier for him to make some already prepared problem simpler than to come up with a new one and prepare it. George is magnificent at simplifying problems. He can simplify any already prepared problem with complexity c to any positive integer complexity d (c ≥ d), by changing limits on the input data.
However, nothing is so simple. George understood that even if he simplifies some problems, he can run out of problems for a good round. That's why he decided to find out the minimum number of problems he needs to come up with in addition to the m he's prepared in order to make a good round. Note that George can come up with a new problem of any complexity.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 3000) — the minimal number of problems in a good round and the number of problems George's prepared. The second line contains space-separated integers a_1, a_2, ..., a_n (1 ≤ a_1 < a_2 < ... < a_n ≤ 10^(6)) — the requirements for the complexity of the problems in a good round. The third line contains space-separated integers b_1, b_2, ..., b_m (1 ≤ b_1 ≤ b_2... ≤ b_m ≤ 10^(6)) — the complexities of the problems prepared by George.

Output
Print a single integer — the answer to the problem.

Note
In the first sample the set of the prepared problems meets the requirements for a good round.
In the second sample, it is enough to come up with and prepare two problems with complexities 2 and 3 to get a good round.
In the third sample it is very easy to get a good round if come up with and prepare extra problems with complexities: 2, 3, 4.


---

## 400B (rating 1200)
**Title:** Inna and New Matrix of Candies
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Inna likes sweets and a game called the "Candy Matrix". Today, she came up with the new game "Candy Matrix 2: Reload".
The field for the new game is a rectangle table of size n × m. Each line of the table contains one cell with a dwarf figurine, one cell with a candy, the other cells of the line are empty. The game lasts for several moves. During each move the player should choose all lines of the matrix where dwarf is not on the cell with candy and shout "Let's go!". After that, all the dwarves from the chosen lines start to simultaneously move to the right. During each second, each dwarf goes to the adjacent cell that is located to the right of its current cell. The movement continues until one of the following events occurs:
some dwarf in one of the chosen lines is located in the rightmost cell of his row;
some dwarf in the chosen lines is located in the cell with the candy.

The point of the game is to transport all the dwarves to the candy cells.
Inna is fabulous, as she came up with such an interesting game. But what about you? Your task is to play this game optimally well. Specifically, you should say by the given game field what minimum number of moves the player needs to reach the goal of the game.

Input
The first line of the input contains two integers n and m (1 ≤ n ≤ 1000; 2 ≤ m ≤ 1000).
Next n lines each contain m characters — the game field for the "Candy Martix 2: Reload". Character "*" represents an empty cell of the field, character "G" represents a dwarf and character "S" represents a candy. The matrix doesn't contain other characters. It is guaranteed that each line contains exactly one character "G" and one character "S".

Output
In a single line print a single integer — either the minimum number of moves needed to achieve the aim of the game, or -1, if the aim cannot be achieved on the given game field.


---

## 401B (rating 1200)
**Title:** Sereja and Contests
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Sereja is a coder and he likes to take part in Codesorfes rounds. However, Uzhland doesn't have good internet connection, so Sereja sometimes skips rounds.
Codesorfes has rounds of two types: Div1 (for advanced coders) and Div2 (for beginner coders). Two rounds, Div1 and Div2, can go simultaneously, (Div1 round cannot be held without Div2) in all other cases the rounds don't overlap in time. Each round has a unique identifier — a positive integer. The rounds are sequentially (without gaps) numbered with identifiers by the starting time of the round. The identifiers of rounds that are run simultaneously are different by one, also the identifier of the Div1 round is always greater.
Sereja is a beginner coder, so he can take part only in rounds of Div2 type. At the moment he is taking part in a Div2 round, its identifier equals to x. Sereja remembers very well that he has taken part in exactly k rounds before this round. Also, he remembers all identifiers of the rounds he has taken part in and all identifiers of the rounds that went simultaneously with them. Sereja doesn't remember anything about the rounds he missed.
Sereja is wondering: what minimum and what maximum number of Div2 rounds could he have missed? Help him find these two numbers.

Input
The first line contains two integers: x (1 ≤ x ≤ 4000) — the round Sereja is taking part in today, and k (0 ≤ k < 4000) — the number of rounds he took part in.
Next k lines contain the descriptions of the rounds that Sereja took part in before. If Sereja took part in one of two simultaneous rounds, the corresponding line looks like: "1 num_2 num_1" (where num_2 is the identifier of this Div2 round, num_1 is the identifier of the Div1 round). It is guaranteed that num_1 - num_2 = 1. If Sereja took part in a usual Div2 round, then the corresponding line looks like: "2 num" (where num is the identifier of this Div2 round). It is guaranteed that the identifiers of all given rounds are less than x.

Output
Print in a single line two integers — the minimum and the maximum number of rounds that Sereja could have missed.

Note
In the second sample we have unused identifiers of rounds 1, 6, 7. The minimum number of rounds Sereja could have missed equals to 2. In this case, the round with the identifier 1 will be a usual Div2 round and the round with identifier 6 will be synchronous with the Div1 round.
The maximum number of rounds equals 3. In this case all unused identifiers belong to usual Div2 rounds.


---

## 408B (rating 1200)
**Title:** Garland
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Once little Vasya read an article in a magazine on how to make beautiful handmade garland from colored paper. Vasya immediately went to the store and bought n colored sheets of paper, the area of each sheet is 1 square meter.
The garland must consist of exactly m pieces of colored paper of arbitrary area, each piece should be of a certain color. To make the garland, Vasya can arbitrarily cut his existing colored sheets into pieces. Vasya is not obliged to use all the sheets to make the garland.
Vasya wants the garland to be as attractive as possible, so he wants to maximize the total area of ​​m pieces of paper in the garland. Calculate what the maximum total area of ​​the pieces of paper in the garland Vasya can get.

Input
The first line contains a non-empty sequence of n (1 ≤ n ≤ 1000) small English letters ("a"..."z"). Each letter means that Vasya has a sheet of paper of the corresponding color.
The second line contains a non-empty sequence of m (1 ≤ m ≤ 1000) small English letters that correspond to the colors of the pieces of paper in the garland that Vasya wants to make.

Output
Print an integer that is the maximum possible total area of the pieces of paper in the garland Vasya wants to get or -1, if it is impossible to make the garland from the sheets he's got. It is guaranteed that the answer is always an integer.

Note
In the first test sample Vasya can make an garland of area 6: he can use both sheets of color b, three (but not four) sheets of color a and cut a single sheet of color c in three, for example, equal pieces. Vasya can use the resulting pieces to make a garland of area 6.
In the second test sample Vasya cannot make a garland at all — he doesn't have a sheet of color z.


---

## 412C (rating 1200)
**Title:** Pattern
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Developers often face with regular expression patterns. A pattern is usually defined as a string consisting of characters and metacharacters that sets the rules for your search. These patterns are most often used to check whether a particular string meets the certain rules.
In this task, a pattern will be a string consisting of small English letters and question marks ('?'). The question mark in the pattern is a metacharacter that denotes an arbitrary small letter of the English alphabet. We will assume that a string matches the pattern if we can transform the string into the pattern by replacing the question marks by the appropriate characters. For example, string aba matches patterns: ???, ??a, a?a, aba.
Programmers that work for the R1 company love puzzling each other (and themselves) with riddles. One of them is as follows: you are given n patterns of the same length, you need to find a pattern that contains as few question marks as possible, and intersects with each of the given patterns. Two patterns intersect if there is a string that matches both the first and the second pattern. Can you solve this riddle?

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(5)) — the number of patterns. Next n lines contain the patterns.
It is guaranteed that the patterns can only consist of small English letters and symbols '?'. All patterns are non-empty and have the same length. The total length of all the patterns does not exceed 10^(5) characters.

Output
In a single line print the answer to the problem — the pattern with the minimal number of signs '?', which intersects with each of the given ones. If there are several answers, print any of them.

Note
Consider the first example. Pattern xab intersects with each of the given patterns. Pattern ??? also intersects with each of the given patterns, but it contains more question signs, hence it is not an optimal answer. Clearly, xab is the optimal answer, because it doesn't contain any question sign. There are a lot of other optimal answers, for example: aab, bab, cab, dab and so on.


---

## 413A (rating 1200)
**Title:** Data Recovery
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Not so long ago company R2 bought company R1 and consequently, all its developments in the field of multicore processors. Now the R2 laboratory is testing one of the R1 processors.
The testing goes in n steps, at each step the processor gets some instructions, and then its temperature is measured. The head engineer in R2 is keeping a report record on the work of the processor: he writes down the minimum and the maximum measured temperature in his notebook. His assistant had to write down all temperatures into his notebook, but (for unknown reasons) he recorded only m.
The next day, the engineer's assistant filed in a report with all the m temperatures. However, the chief engineer doubts that the assistant wrote down everything correctly (naturally, the chief engineer doesn't doubt his notes). So he asked you to help him. Given numbers n, m, min, max and the list of m temperatures determine whether you can upgrade the set of m temperatures to the set of n temperatures (that is add n - m temperatures), so that the minimum temperature was min and the maximum one was max.

Input
The first line contains four integers n, m, min, max (1 ≤ m < n ≤ 100; 1 ≤ min < max ≤ 100). The second line contains m space-separated integers t_i (1 ≤ t_i ≤ 100) — the temperatures reported by the assistant.
Note, that the reported temperatures, and the temperatures you want to add can contain equal temperatures.

Output
If the data is consistent, print 'Correct' (without the quotes). Otherwise, print 'Incorrect' (without the quotes).

Note
In the first test sample one of the possible initial configurations of temperatures is [1, 2].
In the second test sample one of the possible initial configurations of temperatures is [2, 1, 3].
In the third test sample it is impossible to add one temperature to obtain the minimum equal to 1 and the maximum equal to 3.


---

## 424B (rating 1200)
**Title:** Megacity
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The administration of the Tomsk Region firmly believes that it's time to become a megacity (that is, get population of one million). Instead of improving the demographic situation, they decided to achieve its goal by expanding the boundaries of the city.
The city of Tomsk can be represented as point on the plane with coordinates (0; 0). The city is surrounded with n other locations, the i-th one has coordinates (x_i, y_i) with the population of k_i people. You can widen the city boundaries to a circle of radius r. In such case all locations inside the circle and on its border are included into the city.
Your goal is to write a program that will determine the minimum radius r, to which is necessary to expand the boundaries of Tomsk, so that it becomes a megacity.

Input
The first line of the input contains two integers n and s (1 ≤ n ≤ 10^(3); 1 ≤ s < 10^(6)) — the number of locatons around Tomsk city and the population of the city. Then n lines follow. The i-th line contains three integers — the x_i and y_i coordinate values of the i-th location and the number k_i of people in it (1 ≤ k_i < 10^(6)). Each coordinate is an integer and doesn't exceed 10^(4) in its absolute value.
It is guaranteed that no two locations are at the same point and no location is at point (0; 0).

Output
In the output, print "-1" (without the quotes), if Tomsk won't be able to become a megacity. Otherwise, in the first line print a single real number — the minimum radius of the circle that the city needs to expand to in order to become a megacity.
The answer is considered correct if the absolute or relative error don't exceed 10^( - 6).


---

## 431B (rating 1200)
**Title:** Shower Line
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Many students live in a dormitory. A dormitory is a whole new world of funny amusements and possibilities but it does have its drawbacks.
There is only one shower and there are multiple students who wish to have a shower in the morning. That's why every morning there is a line of five people in front of the dormitory shower door. As soon as the shower opens, the first person from the line enters the shower. After a while the first person leaves the shower and the next person enters the shower. The process continues until everybody in the line has a shower.
Having a shower takes some time, so the students in the line talk as they wait. At each moment of time the students talk in pairs: the (2i - 1)-th man in the line (for the current moment) talks with the (2i)-th one.
Let's look at this process in more detail. Let's number the people from 1 to 5. Let's assume that the line initially looks as 23154 (person number 2 stands at the beginning of the line). Then, before the shower opens, 2 talks with 3, 1 talks with 5, 4 doesn't talk with anyone. Then 2 enters the shower. While 2 has a shower, 3 and 1 talk, 5 and 4 talk too. Then, 3 enters the shower. While 3 has a shower, 1 and 5 talk, 4 doesn't talk to anyone. Then 1 enters the shower and while he is there, 5 and 4 talk. Then 5 enters the shower, and then 4 enters the shower.
We know that if students i and j talk, then the i-th student's happiness increases by g_ij and the j-th student's happiness increases by g_ji. Your task is to find such initial order of students in the line that the total happiness of all students will be maximum in the end. Please note that some pair of students may have a talk several times. In the example above students 1 and 5 talk while they wait for the shower to open and while 3 has a shower.

Input
The input consists of five lines, each line contains five space-separated integers: the j-th number in the i-th line shows g_ij (0 ≤ g_ij ≤ 10^(5)). It is guaranteed that g_ii = 0 for all i.
Assume that the students are numbered from 1 to 5.

Output
Print a single integer — the maximum possible total happiness of the students.

Note
In the first sample, the optimal arrangement of the line is 23154. In this case, the total happiness equals:
(g_23 + g_32 + g_15 + g_51) + (g_13 + g_31 + g_54 + g_45) + (g_15 + g_51) + (g_54 + g_45) = 32.


---

## 432B (rating 1200)
**Title:** Football Kit
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Consider a football tournament where n teams participate. Each team has two football kits: for home games, and for away games. The kit for home games of the i-th team has color x_i and the kit for away games of this team has color y_i (x_i ≠ y_i).
In the tournament, each team plays exactly one home game and exactly one away game with each other team (n(n - 1) games in total). The team, that plays the home game, traditionally plays in its home kit. The team that plays an away game plays in its away kit. However, if two teams has the kits of the same color, they cannot be distinguished. In this case the away team plays in its home kit.
Calculate how many games in the described tournament each team plays in its home kit and how many games it plays in its away kit.

Input
The first line contains a single integer n (2 ≤ n ≤ 10^(5)) — the number of teams. Next n lines contain the description of the teams. The i-th line contains two space-separated numbers x_i, y_i (1 ≤ x_i, y_i ≤ 10^(5); x_i ≠ y_i) — the color numbers for the home and away kits of the i-th team.

Output
For each team, print on a single line two space-separated integers — the number of games this team is going to play in home and away kits, correspondingly. Print the answers for the teams in the order they appeared in the input.


---

## 433B (rating 1200)
**Title:** Kuriyama Mirai's Stones
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Kuriyama Mirai has killed many monsters and got many (namely n) stones. She numbers the stones from 1 to n. The cost of the i-th stone is v_i. Kuriyama Mirai wants to know something about these stones so she will ask you two kinds of questions:
She will tell you two numbers, l and r (1 ≤ l ≤ r ≤ n), and you should tell her [img].
Let u_i be the cost of the i-th cheapest stone (the cost that will be on the i-th place if we arrange all the stone costs in non-decreasing order). This time she will tell you two numbers, l and r (1 ≤ l ≤ r ≤ n), and you should tell her [img].

For every question you should give the correct answer, or Kuriyama Mirai will say "fuyukai desu" and then become unhappy.

Input
The first line contains an integer n (1 ≤ n ≤ 10^(5)). The second line contains n integers: v_1, v_2, ..., v_n (1 ≤ v_i ≤ 10^(9)) — costs of the stones.
The third line contains an integer m (1 ≤ m ≤ 10^(5)) — the number of Kuriyama Mirai's questions. Then follow m lines, each line contains three integers type, l and r (1 ≤ l ≤ r ≤ n; 1 ≤ type ≤ 2), describing a question. If type equal to 1, then you should output the answer for the first question, else you should output the answer for the second one.

Output
Print m lines. Each line must contain an integer — the answer to Kuriyama Mirai's question. Print the answers to the questions in the order of input.

Note
Please note that the answers to the questions may overflow 32-bit integer type.


---

## 439B (rating 1200)
**Title:** Devu, the Dumb Guy
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Devu is a dumb guy, his learning curve is very slow. You are supposed to teach him n subjects, the i^(th) subject has c_i chapters. When you teach him, you are supposed to teach all the chapters of a subject continuously.
Let us say that his initial per chapter learning power of a subject is x hours. In other words he can learn a chapter of a particular subject in x hours.
Well Devu is not complete dumb, there is a good thing about him too. If you teach him a subject, then time required to teach any chapter of the next subject will require exactly 1 hour less than previously required (see the examples to understand it more clearly). Note that his per chapter learning power can not be less than 1 hour.
You can teach him the n subjects in any possible order. Find out minimum amount of time (in hours) Devu will take to understand all the subjects and you will be free to do some enjoying task rather than teaching a dumb guy.
Please be careful that answer might not fit in 32 bit data type.

Input
The first line will contain two space separated integers n, x (1 ≤ n, x ≤ 10^(5)). The next line will contain n space separated integers: c_1, c_2, ..., c_n (1 ≤ c_i ≤ 10^(5)).

Output
Output a single integer representing the answer to the problem.

Note
Look at the first example. Consider the order of subjects: 1, 2. When you teach Devu the first subject, it will take him 3 hours per chapter, so it will take 12 hours to teach first subject. After teaching first subject, his per chapter learning time will be 2 hours. Now teaching him second subject will take 2 × 1 = 2 hours. Hence you will need to spend 12 + 2 = 14 hours.
Consider the order of subjects: 2, 1. When you teach Devu the second subject, then it will take him 3 hours per chapter, so it will take 3 × 1 = 3 hours to teach the second subject. After teaching the second subject, his per chapter learning time will be 2 hours. Now teaching him the first subject will take 2 × 4 = 8 hours. Hence you will need to spend 11 hours.
So overall, minimum of both the cases is 11 hours.
Look at the third example. The order in this example doesn't matter. When you teach Devu the first subject, it will take him 3 hours per chapter. When you teach Devu the second subject, it will take him 2 hours per chapter. When you teach Devu the third subject, it will take him 1 hours per chapter. In total it takes 6 hours.


---

## 445A (rating 1200)
**Title:** DZY Loves Chessboard
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

DZY loves chessboard, and he enjoys playing with it.
He has a chessboard of n rows and m columns. Some cells of the chessboard are bad, others are good. For every good cell, DZY wants to put a chessman on it. Each chessman is either white or black. After putting all chessmen, DZY wants that no two chessmen with the same color are on two adjacent cells. Two cells are adjacent if and only if they share a common edge.
You task is to find any suitable placement of chessmen on the given chessboard.

Input
The first line contains two space-separated integers n and m (1 ≤ n, m ≤ 100).
Each of the next n lines contains a string of m characters: the j-th character of the i-th string is either "." or "-". A "." means that the corresponding cell (in the i-th row and the j-th column) is good, while a "-" means it is bad.

Output
Output must contain n lines, each line must contain a string of m characters. The j-th character of the i-th string should be either "W", "B" or "-". Character "W" means the chessman on the cell is white, "B" means it is black, "-" means the cell is a bad cell.
If multiple answers exist, print any of them. It is guaranteed that at least one answer exists.

Note
In the first sample, DZY puts a single black chessman. Of course putting a white one is also OK.
In the second sample, all 4 cells are good. No two same chessmen share an edge in the sample output.
In the third sample, no good cells are adjacent. So you can just put 3 chessmen, no matter what their colors are.


---

## 454B (rating 1200)
**Title:** Little Pony and Sort by Shift
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

One day, Twilight Sparkle is interested in how to sort a sequence of integers a_1, a_2, ..., a_n in non-decreasing order. Being a young unicorn, the only operation she can perform is a unit shift. That is, she can move the last element of the sequence to its beginning:
a_1, a_2, ..., a_n → a_n, a_1, a_2, ..., a_n - 1. Help Twilight Sparkle to calculate: what is the minimum number of operations that she needs to sort the sequence?

Input
The first line contains an integer n (2 ≤ n ≤ 10^(5)). The second line contains n integer numbers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)).

Output
If it's impossible to sort the sequence output -1. Otherwise output the minimum number of operations Twilight Sparkle needs to sort it.


---

## 456B (rating 1200)
**Title:** Fedya and Maths
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Fedya studies in a gymnasium. Fedya's maths hometask is to calculate the following expression:
(1^(n) + 2^(n) + 3^(n) + 4^(n)) mod 5for given value of n. Fedya managed to complete the task. Can you? Note that given number n can be extremely large (e.g. it can exceed any integer type of your programming language).

Input
The single line contains a single integer n (0 ≤ n ≤ 10^(10^(5))). The number doesn't contain any leading zeroes.

Output
Print the value of the expression without leading zeros.

Note
Operation x mod y means taking remainder after division x by y.
Note to the first sample:
[img]


---

## 459A (rating 1200)
**Title:** Pashmak and Garden
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Pashmak has fallen in love with an attractive girl called Parmida since one year ago...
Today, Pashmak set up a meeting with his partner in a romantic garden. Unfortunately, Pashmak has forgotten where the garden is. But he remembers that the garden looks like a square with sides parallel to the coordinate axes. He also remembers that there is exactly one tree on each vertex of the square. Now, Pashmak knows the position of only two of the trees. Help him to find the position of two remaining ones.

Input
The first line contains four space-separated x_1, y_1, x_2, y_2 ( - 100 ≤ x_1, y_1, x_2, y_2 ≤ 100) integers, where x_1 and y_1 are coordinates of the first tree and x_2 and y_2 are coordinates of the second tree. It's guaranteed that the given points are distinct.

Output
If there is no solution to the problem, print -1. Otherwise print four space-separated integers x_3, y_3, x_4, y_4 that correspond to the coordinates of the two other trees. If there are several solutions you can output any of them.
Note that x_3, y_3, x_4, y_4 must be in the range ( - 1000 ≤ x_3, y_3, x_4, y_4 ≤ 1000).


---

## 461A (rating 1200)
**Title:** Appleman and Toastman
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Appleman and Toastman play a game. Initially Appleman gives one group of n numbers to the Toastman, then they start to complete the following tasks:
Each time Toastman gets a group of numbers, he sums up all the numbers and adds this sum to the score. Then he gives the group to the Appleman.
Each time Appleman gets a group consisting of a single number, he throws this group out. Each time Appleman gets a group consisting of more than one number, he splits the group into two non-empty groups (he can do it in any way) and gives each of them to Toastman.

After guys complete all the tasks they look at the score value. What is the maximum possible value of score they can get?

Input
The first line contains a single integer n (1 ≤ n ≤ 3·10^(5)). The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(6)) — the initial group that is given to Toastman.

Output
Print a single integer — the largest possible score.

Note
Consider the following situation in the first example. Initially Toastman gets group [3, 1, 5] and adds 9 to the score, then he give the group to Appleman. Appleman splits group [3, 1, 5] into two groups: [3, 5] and [1]. Both of them should be given to Toastman. When Toastman receives group [1], he adds 1 to score and gives the group to Appleman (he will throw it out). When Toastman receives group [3, 5], he adds 8 to the score and gives the group to Appleman. Appleman splits [3, 5] in the only possible way: [5] and [3]. Then he gives both groups to Toastman. When Toastman receives [5], he adds 5 to the score and gives the group to Appleman (he will throws it out). When Toastman receives [3], he adds 3 to the score and gives the group to Appleman (he will throws it out). Finally Toastman have added 9 + 1 + 8 + 5 + 3 = 26 to the score. This is the optimal sequence of actions.


---

## 463A (rating 1200)
**Title:** Caisa and Sugar
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Caisa is going to have a party and he needs to buy the ingredients for a big chocolate cake. For that he is going to the biggest supermarket in town.
Unfortunately, he has just s dollars for sugar. But that's not a reason to be sad, because there are n types of sugar in the supermarket, maybe he able to buy one. But that's not all. The supermarket has very unusual exchange politics: instead of cents the sellers give sweets to a buyer as a change. Of course, the number of given sweets always doesn't exceed 99, because each seller maximizes the number of dollars in the change (100 cents can be replaced with a dollar).
Caisa wants to buy only one type of sugar, also he wants to maximize the number of sweets in the change. What is the maximum number of sweets he can get? Note, that Caisa doesn't want to minimize the cost of the sugar, he only wants to get maximum number of sweets as change.

Input
The first line contains two space-separated integers n, s (1 ≤ n, s ≤ 100).
The i-th of the next n lines contains two integers x_i, y_i (1 ≤ x_i ≤ 100; 0 ≤ y_i < 100), where x_i represents the number of dollars and y_i the number of cents needed in order to buy the i-th type of sugar.

Output
Print a single integer representing the maximum number of sweets he can buy, or -1 if he can't buy any type of sugar.

Note
In the first test sample Caisa can buy the fourth type of sugar, in such a case he will take 50 sweets as a change.


---

## 466A (rating 1200)
**Title:** Cheap Travel
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Ann has recently started commuting by subway. We know that a one ride subway ticket costs a rubles. Besides, Ann found out that she can buy a special ticket for m rides (she can buy it several times). It costs b rubles. Ann did the math; she will need to use subway n times. Help Ann, tell her what is the minimum sum of money she will have to spend to make n rides?

Input
The single line contains four space-separated integers n, m, a, b (1 ≤ n, m, a, b ≤ 1000) — the number of rides Ann has planned, the number of rides covered by the m ride ticket, the price of a one ride ticket and the price of an m ride ticket.

Output
Print a single integer — the minimum sum in rubles that Ann will need to spend.

Note
In the first sample one of the optimal solutions is: each time buy a one ride ticket. There are other optimal solutions. For example, buy three m ride tickets.


---

## 474B (rating 1200)
**Title:** Worms
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

It is lunch time for Mole. His friend, Marmot, prepared him a nice game for lunch.
Marmot brought Mole n ordered piles of worms such that i-th pile contains a_i worms. He labeled all these worms with consecutive integers: worms in first pile are labeled with numbers 1 to a_1, worms in second pile are labeled with numbers a_1 + 1 to a_1 + a_2 and so on. See the example for a better understanding.
Mole can't eat all the worms (Marmot brought a lot) and, as we all know, Mole is blind, so Marmot tells him the labels of the best juicy worms. Marmot will only give Mole a worm if Mole says correctly in which pile this worm is contained.
Poor Mole asks for your help. For all juicy worms said by Marmot, tell Mole the correct answers.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(5)), the number of piles.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(3), a_1 + a_2 + ... + a_n ≤ 10^(6)), where a_i is the number of worms in the i-th pile.
The third line contains single integer m (1 ≤ m ≤ 10^(5)), the number of juicy worms said by Marmot.
The fourth line contains m integers q_1, q_2, ..., q_m (1 ≤ q_i ≤ a_1 + a_2 + ... + a_n), the labels of the juicy worms.

Output
Print m lines to the standard output. The i-th line should contain an integer, representing the number of the pile where the worm labeled with the number q_i is.

Note
For the sample input:
The worms with labels from [1, 2] are in the first pile.
The worms with labels from [3, 9] are in the second pile.
The worms with labels from [10, 12] are in the third pile.
The worms with labels from [13, 16] are in the fourth pile.
The worms with labels from [17, 25] are in the fifth pile.


---

## 482A (rating 1200)
**Title:** Diverse Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Permutation p is an ordered set of integers p_1, p_2, ..., p_n, consisting of n distinct positive integers not larger than n. We'll denote as n the length of permutation p_1, p_2, ..., p_n.
Your task is to find such permutation p of length n, that the group of numbers |p_1 - p_2|, |p_2 - p_3|, ..., |p_n - 1 - p_n| has exactly k distinct elements.

Input
The single line of the input contains two space-separated positive integers n, k (1 ≤ k < n ≤ 10^(5)).

Output
Print n integers forming the permutation. If there are multiple answers, print any of them.

Note
By |x| we denote the absolute value of number x.


---

## 489A (rating 1200)
**Title:** SwapSort
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

In this problem your goal is to sort an array consisting of n integers in at most n swaps. For the given array find the sequence of swaps that makes the array sorted in the non-descending order. Swaps are performed consecutively, one after another.
Note that in this problem you do not have to minimize the number of swaps — your task is to find any sequence that is no longer than n.

Input
The first line of the input contains integer n (1 ≤ n ≤ 3000) — the number of array elements. The second line contains elements of array: a_0, a_1, ..., a_n - 1 ( - 10^(9) ≤ a_i ≤ 10^(9)), where a_i is the i-th element of the array. The elements are numerated from 0 to n - 1 from left to right. Some integers may appear in the array more than once.

Output
In the first line print k (0 ≤ k ≤ n) — the number of swaps. Next k lines must contain the descriptions of the k swaps, one per line. Each swap should be printed as a pair of integers i, j (0 ≤ i, j ≤ n - 1), representing the swap of elements a_i and a_j. You can print indices in the pairs in any order. The swaps are performed in the order they appear in the output, from the first to the last. It is allowed to print i = j and swap the same pair of elements multiple times.
If there are multiple answers, print any of them. It is guaranteed that at least one answer exists.


---

## 489B (rating 1200)
**Title:** BerSU Ball
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The Berland State University is hosting a ballroom dance in celebration of its 100500-th anniversary! n boys and m girls are already busy rehearsing waltz, minuet, polonaise and quadrille moves.
We know that several boy&girl pairs are going to be invited to the ball. However, the partners' dancing skill in each pair must differ by at most one.
For each boy, we know his dancing skills. Similarly, for each girl we know her dancing skills. Write a code that can determine the largest possible number of pairs that can be formed from n boys and m girls.

Input
The first line contains an integer n (1 ≤ n ≤ 100) — the number of boys. The second line contains sequence a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100), where a_i is the i-th boy's dancing skill.
Similarly, the third line contains an integer m (1 ≤ m ≤ 100) — the number of girls. The fourth line contains sequence b_1, b_2, ..., b_m (1 ≤ b_j ≤ 100), where b_j is the j-th girl's dancing skill.

Output
Print a single number — the required maximum possible number of pairs.


---

## 492B (rating 1200)
**Title:** Vanya and Lanterns
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Vanya walks late at night along a straight street of length l, lit by n lanterns. Consider the coordinate system with the beginning of the street corresponding to the point 0, and its end corresponding to the point l. Then the i-th lantern is at the point a_i. The lantern lights all points of the street that are at the distance of at most d from it, where d is some positive number, common for all lanterns.
Vanya wonders: what is the minimum light radius d should the lanterns have to light the whole street?

Input
The first line contains two integers n, l (1 ≤ n ≤ 1000, 1 ≤ l ≤ 10^(9)) — the number of lanterns and the length of the street respectively.
The next line contains n integers a_i (0 ≤ a_i ≤ l). Multiple lanterns can be located at the same point. The lanterns may be located at the ends of the street.

Output
Print the minimum light radius d, needed to light the whole street. The answer will be considered correct if its absolute or relative error doesn't exceed 10^( - 9).

Note
Consider the second sample. At d = 2 the first lantern will light the segment [0, 4] of the street, and the second lantern will light segment [3, 5]. Thus, the whole street will be lit.


---

## 514A (rating 1200)
**Title:** Chewbaсca and Number
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Luke Skywalker gave Chewbacca an integer number x. Chewbacca isn't good at numbers but he loves inverting digits in them. Inverting digit t means replacing it with digit 9 - t.
Help Chewbacca to transform the initial number x to the minimum possible positive number by inverting some (possibly, zero) digits. The decimal representation of the final number shouldn't start with a zero.

Input
The first line contains a single integer x (1 ≤ x ≤ 10^(18)) — the number that Luke Skywalker gave to Chewbacca.

Output
Print the minimum possible positive number that Chewbacca can obtain after inverting some digits. The number shouldn't contain leading zeroes.


---

## 522A (rating 1200)
**Title:** Reposts
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

One day Polycarp published a funny picture in a social network making a poll about the color of his handle. Many of his friends started reposting Polycarp's joke to their news feed. Some of them reposted the reposts and so on.
These events are given as a sequence of strings "name1 reposted name2", where name1 is the name of the person who reposted the joke, and name2 is the name of the person from whose news feed the joke was reposted. It is guaranteed that for each string "name1 reposted name2" user "name1" didn't have the joke in his feed yet, and "name2" already had it in his feed by the moment of repost. Polycarp was registered as "Polycarp" and initially the joke was only in his feed.
Polycarp measures the popularity of the joke as the length of the largest repost chain. Print the popularity of Polycarp's joke.

Input
The first line of the input contains integer n (1 ≤ n ≤ 200) — the number of reposts. Next follow the reposts in the order they were made. Each of them is written on a single line and looks as "name1 reposted name2". All the names in the input consist of lowercase or uppercase English letters and/or digits and have lengths from 2 to 24 characters, inclusive.
We know that the user names are case-insensitive, that is, two names that only differ in the letter case correspond to the same social network user.

Output
Print a single integer — the maximum length of a repost chain.


---

## 523A (rating 1200)
**Title:** Rotate, Flip and Zoom
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is writing the prototype of a graphic editor. He has already made up his mind that the basic image transformations in his editor will be: rotate the image 90 degrees clockwise, flip the image horizontally (symmetry relative to the vertical line, that is, the right part of the image moves to the left, and vice versa) and zooming on the image. He is sure that that there is a large number of transformations that can be expressed through these three.
He has recently stopped implementing all three transformations for monochrome images. To test this feature, he asked you to write a code that will consecutively perform three actions with a monochrome image: first it will rotate the image 90 degrees clockwise, then it will flip the image horizontally and finally, it will zoom in twice on the image (that is, it will double all the linear sizes).
Implement this feature to help Polycarp test his editor.

Input
The first line contains two integers, w and h (1 ≤ w, h ≤ 100) — the width and height of an image in pixels. The picture is given in h lines, each line contains w characters — each character encodes the color of the corresponding pixel of the image. The line consists only of characters "." and "*", as the image is monochrome.

Output
Print 2w lines, each containing 2h characters — the result of consecutive implementing of the three transformations, described above.


---

## 546B (rating 1200)
**Title:** Soldier and Badges
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Colonel has n badges. He wants to give one badge to every of his n soldiers. Each badge has a coolness factor, which shows how much it's owner reached. Coolness factor can be increased by one for the cost of one coin.
For every pair of soldiers one of them should get a badge with strictly higher factor than the second one. Exact values of their factors aren't important, they just need to have distinct factors.
Colonel knows, which soldier is supposed to get which badge initially, but there is a problem. Some of badges may have the same factor of coolness. Help him and calculate how much money has to be paid for making all badges have different factors of coolness.

Input
First line of input consists of one integer n (1 ≤ n ≤ 3000).
Next line consists of n integers a_i (1 ≤ a_i ≤ n), which stand for coolness factor of each badge.

Output
Output single integer — minimum amount of coins the colonel has to pay.

Note
In first sample test we can increase factor of first badge by 1.
In second sample test we can increase factors of the second and the third badge by 1.


---

## 552B (rating 1200)
**Title:** Vanya and Books
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vanya got an important task — he should enumerate books in the library and label each book with its number. Each of the n books should be assigned with a number from 1 to n. Naturally, distinct books should be assigned distinct numbers.
Vanya wants to know how many digits he will have to write down as he labels the books.

Input
The first line contains integer n (1 ≤ n ≤ 10^(9)) — the number of books in the library.

Output
Print the number of digits needed to number all the books.

Note
Note to the first test. The books get numbers 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, which totals to 17 digits.
Note to the second sample. The books get numbers 1, 2, 3, 4, which totals to 4 digits.


---

## 554B (rating 1200)
**Title:** Ohana Cleans Up
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ohana Matsumae is trying to clean a room, which is divided up into an n by n grid of squares. Each square is initially either clean or dirty. Ohana can sweep her broom over columns of the grid. Her broom is very strange: if she sweeps over a clean square, it will become dirty, and if she sweeps over a dirty square, it will become clean. She wants to sweep some columns of the room to maximize the number of rows that are completely clean. It is not allowed to sweep over the part of the column, Ohana can only sweep the whole column.
Return the maximum number of rows that she can make completely clean.

Input
The first line of input will be a single integer n (1 ≤ n ≤ 100).
The next n lines will describe the state of the room. The i-th line will contain a binary string with n characters denoting the state of the i-th row of the room. The j-th character on this line is '1' if the j-th square in the i-th row is clean, and '0' if it is dirty.

Output
The output should be a single line containing an integer equal to a maximum possible number of rows that are completely clean.

Note
In the first sample, Ohana can sweep the 1st and 3rd columns. This will make the 1st and 4th row be completely clean.
In the second sample, everything is already clean, so Ohana doesn't need to do anything.


---

## 560B (rating 1200)
**Title:** Gerald is into Art
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Gerald bought two very rare paintings at the Sotheby's auction and he now wants to hang them on the wall. For that he bought a special board to attach it to the wall and place the paintings on the board. The board has shape of an a_1 × b_1 rectangle, the paintings have shape of a a_2 × b_2 and a_3 × b_3 rectangles.
Since the paintings are painted in the style of abstract art, it does not matter exactly how they will be rotated, but still, one side of both the board, and each of the paintings must be parallel to the floor. The paintings can touch each other and the edges of the board, but can not overlap or go beyond the edge of the board. Gerald asks whether it is possible to place the paintings on the board, or is the board he bought not large enough?

Input
The first line contains two space-separated numbers a_1 and b_1 — the sides of the board. Next two lines contain numbers a_2, b_2, a_3 and b_3 — the sides of the paintings. All numbers a_i, b_i in the input are integers and fit into the range from 1 to 1000.

Output
If the paintings can be placed on the wall, print "YES" (without the quotes), and if they cannot, print "NO" (without the quotes).

Note
That's how we can place the pictures in the first test:
[img]
And that's how we can do it in the third one.
[img]


---

## 569B (rating 1200)
**Title:** Inventory
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Companies always have a lot of equipment, furniture and other things. All of them should be tracked. To do this, there is an inventory number assigned with each item. It is much easier to create a database by using those numbers and keep the track of everything.
During an audit, you were surprised to find out that the items are not numbered sequentially, and some items even share the same inventory number! There is an urgent need to fix it. You have chosen to make the numbers of the items sequential, starting with 1. Changing a number is quite a time-consuming process, and you would like to make maximum use of the current numbering.
You have been given information on current inventory numbers for n items in the company. Renumber items so that their inventory numbers form a permutation of numbers from 1 to n by changing the number of as few items as possible. Let us remind you that a set of n numbers forms a permutation if all the numbers are in the range from 1 to n, and no two numbers are equal.

Input
The first line contains a single integer n — the number of items (1 ≤ n ≤ 10^(5)).
The second line contains n numbers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)) — the initial inventory numbers of the items.

Output
Print n numbers — the final inventory numbers of the items in the order they occur in the input. If there are multiple possible answers, you may print any of them.

Note
In the first test the numeration is already a permutation, so there is no need to change anything.
In the second test there are two pairs of equal numbers, in each pair you need to replace one number.
In the third test you need to replace 2 by 1, as the numbering should start from one.


---

## 574A (rating 1200)
**Title:** Bear and Elections
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Limak is a grizzly bear who desires power and adoration. He wants to win in upcoming elections and rule over the Bearland.
There are n candidates, including Limak. We know how many citizens are going to vote for each candidate. Now i-th candidate would get a_i votes. Limak is candidate number 1. To win in elections, he must get strictly more votes than any other candidate.
Victory is more important than everything else so Limak decided to cheat. He will steal votes from his opponents by bribing some citizens. To bribe a citizen, Limak must give him or her one candy - citizens are bears and bears like candies. Limak doesn't have many candies and wonders - how many citizens does he have to bribe?

Input
The first line contains single integer n (2 ≤ n ≤ 100) - number of candidates.
The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000) - number of votes for each candidate. Limak is candidate number 1.
Note that after bribing number of votes for some candidate might be zero or might be greater than 1000.

Output
Print the minimum number of citizens Limak must bribe to have strictly more votes than any other candidate.

Note
In the first sample Limak has 5 votes. One of the ways to achieve victory is to bribe 4 citizens who want to vote for the third candidate. Then numbers of votes would be 9, 1, 7, 2, 8 (Limak would have 9 votes). Alternatively, Limak could steal only 3 votes from the third candidate and 1 vote from the second candidate to get situation 9, 0, 8, 2, 8.
In the second sample Limak will steal 2 votes from each candidate. Situation will be 7, 6, 6, 6.
In the third sample Limak is a winner without bribing any citizen.


---

## 583B (rating 1200)
**Title:** Robot's Task
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Robot Doc is located in the hall, with n computers stand in a line, numbered from left to right from 1 to n. Each computer contains exactly one piece of information, each of which Doc wants to get eventually. The computers are equipped with a security system, so to crack the i-th of them, the robot needs to collect at least a_i any pieces of information from the other computers. Doc can hack the computer only if he is right next to it.
The robot is assembled using modern technologies and can move along the line of computers in either of the two possible directions, but the change of direction requires a large amount of resources from Doc. Tell the minimum number of changes of direction, which the robot will have to make to collect all n parts of information if initially it is next to computer with number 1.
It is guaranteed that there exists at least one sequence of the robot's actions, which leads to the collection of all information. Initially Doc doesn't have any pieces of information.

Input
The first line contains number n (1 ≤ n ≤ 1000). The second line contains n non-negative integers a_1, a_2, ..., a_n (0 ≤ a_i < n), separated by a space. It is guaranteed that there exists a way for robot to collect all pieces of the information.

Output
Print a single number — the minimum number of changes in direction that the robot will have to make in order to collect all n parts of information.

Note
In the first sample you can assemble all the pieces of information in the optimal manner by assembling first the piece of information in the first computer, then in the third one, then change direction and move to the second one, and then, having 2 pieces of information, collect the last piece.
In the second sample to collect all the pieces of information in the optimal manner, Doc can go to the fourth computer and get the piece of information, then go to the fifth computer with one piece and get another one, then go to the second computer in the same manner, then to the third one and finally, to the first one. Changes of direction will take place before moving from the fifth to the second computer, then from the second to the third computer, then from the third to the first computer.
In the third sample the optimal order of collecting parts from computers can look like that: 1->3->4->6->2->5->7.


---

## 591B (rating 1200)
**Title:** Rebranding
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The name of one small but proud corporation consists of n lowercase English letters. The Corporation has decided to try rebranding — an active marketing strategy, that includes a set of measures to change either the brand (both for the company and the goods it produces) or its components: the name, the logo, the slogan. They decided to start with the name.
For this purpose the corporation has consecutively hired m designers. Once a company hires the i-th designer, he immediately contributes to the creation of a new corporation name as follows: he takes the newest version of the name and replaces all the letters x_i by y_i, and all the letters y_i by x_i. This results in the new version. It is possible that some of these letters do no occur in the string. It may also happen that x_i coincides with y_i. The version of the name received after the work of the last designer becomes the new name of the corporation.
Manager Arkady has recently got a job in this company, but is already soaked in the spirit of teamwork and is very worried about the success of the rebranding. Naturally, he can't wait to find out what is the new name the Corporation will receive.
Satisfy Arkady's curiosity and tell him the final version of the name.

Input
The first line of the input contains two integers n and m (1 ≤ n, m ≤ 200 000) — the length of the initial name and the number of designers hired, respectively.
The second line consists of n lowercase English letters and represents the original name of the corporation.
Next m lines contain the descriptions of the designers' actions: the i-th of them contains two space-separated lowercase English letters x_i and y_i.

Output
Print the new name of the corporation.

Note
In the second sample the name of the corporation consecutively changes as follows:
[img][img]
[img]
[img]
[img]
[img]


---

## 592A (rating 1200)
**Title:** PawnChess
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Galois is one of the strongest chess players of Byteforces. He has even invented a new variant of chess, which he named «PawnChess».
This new game is played on a board consisting of 8 rows and 8 columns. At the beginning of every game some black and white pawns are placed on the board. The number of black pawns placed is not necessarily equal to the number of white pawns placed.
[img] Lets enumerate rows and columns with integers from 1 to 8. Rows are numbered from top to bottom, while columns are numbered from left to right. Now we denote as (r, c) the cell located at the row r and at the column c.
There are always two players A and B playing the game. Player A plays with white pawns, while player B plays with black ones. The goal of player A is to put any of his pawns to the row 1, while player B tries to put any of his pawns to the row 8. As soon as any of the players completes his goal the game finishes immediately and the succeeded player is declared a winner.
Player A moves first and then they alternate turns. On his move player A must choose exactly one white pawn and move it one step upward and player B (at his turn) must choose exactly one black pawn and move it one step down. Any move is possible only if the targeted cell is empty. It's guaranteed that for any scenario of the game there will always be at least one move available for any of the players.
Moving upward means that the pawn located in (r, c) will go to the cell (r - 1, c), while moving down means the pawn located in (r, c) will go to the cell (r + 1, c). Again, the corresponding cell must be empty, i.e. not occupied by any other pawn of any color.
Given the initial disposition of the board, determine who wins the game if both players play optimally. Note that there will always be a winner due to the restriction that for any game scenario both players will have some moves available.

Input
The input consists of the board description given in eight lines, each line contains eight characters. Character 'B' is used to denote a black pawn, and character 'W' represents a white pawn. Empty cell is marked with '.'.
It's guaranteed that there will not be white pawns on the first row neither black pawns on the last row.

Output
Print 'A' if player A wins the game on the given board, and 'B' if player B will claim the victory. Again, it's guaranteed that there will always be a winner on the given board.

Note
In the first sample player A is able to complete his goal in 3 steps by always moving a pawn initially located at (4, 5). Player B needs at least 5 steps for any of his pawns to reach the row 8. Hence, player A will be the winner.


---

## 593A (rating 1200)
**Title:** 2Char
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrew often reads articles in his favorite magazine 2Char. The main feature of these articles is that each of them uses at most two distinct letters. Andrew decided to send an article to the magazine, but as he hasn't written any article, he just decided to take a random one from magazine 26Char. However, before sending it to the magazine 2Char, he needs to adapt the text to the format of the journal. To do so, he removes some words from the chosen article, in such a way that the remaining text can be written using no more than two distinct letters.
Since the payment depends from the number of non-space characters in the article, Andrew wants to keep the words with the maximum total length.

Input
The first line of the input contains number n (1 ≤ n ≤ 100) — the number of words in the article chosen by Andrew. Following are n lines, each of them contains one word. All the words consist only of small English letters and their total length doesn't exceed 1000. The words are not guaranteed to be distinct, in this case you are allowed to use a word in the article as many times as it appears in the input.

Output
Print a single integer — the maximum possible total length of words in Andrew's article.

Note
In the first sample the optimal way to choose words is {'abb', 'aaa', 'bbb'}.
In the second sample the word 'cdecdecdecdecdecde' consists of three distinct letters, and thus cannot be used in the article. The optimal answer is {'a', 'a', 'aaaa'}.


---

## 606A (rating 1200)
**Title:** Magic Spheres
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Carl is a beginner magician. He has a blue, b violet and c orange magic spheres. In one move he can transform two spheres of the same color into one sphere of any other color. To make a spell that has never been seen before, he needs at least x blue, y violet and z orange spheres. Can he get them (possible, in multiple actions)?

Input
The first line of the input contains three integers a, b and c (0 ≤ a, b, c ≤ 1 000 000) — the number of blue, violet and orange spheres that are in the magician's disposal.
The second line of the input contains three integers, x, y and z (0 ≤ x, y, z ≤ 1 000 000) — the number of blue, violet and orange spheres that he needs to get.

Output
If the wizard is able to obtain the required numbers of spheres, print "Yes". Otherwise, print "No".

Note
In the first sample the wizard has 4 blue and 4 violet spheres. In his first action he can turn two blue spheres into one violet one. After that he will have 2 blue and 5 violet spheres. Then he turns 4 violet spheres into 2 orange spheres and he ends up with 2 blue, 1 violet and 2 orange spheres, which is exactly what he needs.


---

## 612B (rating 1200)
**Title:** HDD is Outdated Technology
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

HDD hard drives group data by sectors. All files are split to fragments and each of them are written in some sector of hard drive. Note the fragments can be written in sectors in arbitrary order.
One of the problems of HDD hard drives is the following: the magnetic head should move from one sector to another to read some file.
Find the time need to read file split to n fragments. The i-th sector contains the f_i-th fragment of the file (1 ≤ f_i ≤ n). Note different sectors contains the different fragments. At the start the magnetic head is in the position that contains the first fragment. The file are reading in the following manner: at first the first fragment is read, then the magnetic head moves to the sector that contains the second fragment, then the second fragment is read and so on until the n-th fragment is read. The fragments are read in the order from the first to the n-th.
It takes |a - b| time units to move the magnetic head from the sector a to the sector b. Reading a fragment takes no time.

Input
The first line contains a positive integer n (1 ≤ n ≤ 2·10^(5)) — the number of fragments.
The second line contains n different integers f_i (1 ≤ f_i ≤ n) — the number of the fragment written in the i-th sector.

Output
Print the only integer — the number of time units needed to read the file.

Note
In the second example the head moves in the following way:
1->2 means movement from the sector 1 to the sector 5, i.e. it takes 4 time units
2->3 means movement from the sector 5 to the sector 2, i.e. it takes 3 time units
3->4 means movement from the sector 2 to the sector 4, i.e. it takes 2 time units
4->5 means movement from the sector 4 to the sector 3, i.e. it takes 1 time units

So the answer to the second example is 4 + 3 + 2 + 1 = 10.


---

## 625B (rating 1200)
**Title:** War of the Corporations
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A long time ago, in a galaxy far far away two giant IT-corporations Pineapple and Gogol continue their fierce competition. Crucial moment is just around the corner: Gogol is ready to release it's new tablet Lastus 3000.
This new device is equipped with specially designed artificial intelligence (AI). Employees of Pineapple did their best to postpone the release of Lastus 3000 as long as possible. Finally, they found out, that the name of the new artificial intelligence is similar to the name of the phone, that Pineapple released 200 years ago. As all rights on its name belong to Pineapple, they stand on changing the name of Gogol's artificial intelligence.
Pineapple insists, that the name of their phone occurs in the name of AI as a substring. Because the name of technology was already printed on all devices, the Gogol's director decided to replace some characters in AI name with "#". As this operation is pretty expensive, you should find the minimum number of characters to replace with "#", such that the name of AI doesn't contain the name of the phone as a substring.
Substring is a continuous subsequence of a string.

Input
The first line of the input contains the name of AI designed by Gogol, its length doesn't exceed 100 000 characters. Second line contains the name of the phone released by Pineapple 200 years ago, its length doesn't exceed 30. Both string are non-empty and consist of only small English letters.

Output
Print the minimum number of characters that must be replaced with "#" in order to obtain that the name of the phone doesn't occur in the name of AI as a substring.

Note
In the first sample AI's name may be replaced with "int#llect".
In the second sample Gogol can just keep things as they are.
In the third sample one of the new possible names of AI may be "s#ris#ri".


---

## 630B (rating 1200)
**Title:** Moore's Law
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

The city administration of IT City decided to fix up a symbol of scientific and technical progress in the city's main square, namely an indicator board that shows the effect of Moore's law in real time.
Moore's law is the observation that the number of transistors in a dense integrated circuit doubles approximately every 24 months. The implication of Moore's law is that computer performance as function of time increases exponentially as well.
You are to prepare information that will change every second to display on the indicator board. Let's assume that every second the number of transistors increases exactly 1.000000011 times.

Input
The only line of the input contains a pair of integers n (1000 ≤ n ≤ 10 000) and t (0 ≤ t ≤ 2 000 000 000) — the number of transistors in the initial time and the number of seconds passed since the initial time.

Output
Output one number — the estimate of the number of transistors in a dence integrated circuit in t seconds since the initial time. The relative error of your answer should not be greater than 10^( - 6).


---

## 630R (rating 1200)
**Title:** Game
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

There is a legend in the IT City college. A student that failed to answer all questions on the game theory exam is given one more chance by his professor. The student has to play a game with the professor.
The game is played on a square field consisting of n × n cells. Initially all cells are empty. On each turn a player chooses and paint an empty cell that has no common sides with previously painted cells. Adjacent corner of painted cells is allowed. On the next turn another player does the same, then the first one and so on. The player with no cells to paint on his turn loses.
The professor have chosen the field size n and allowed the student to choose to be the first or the second player in the game. What should the student choose to win the game? Both players play optimally.

Input
The only line of the input contains one integer n (1 ≤ n ≤ 10^(18)) — the size of the field.

Output
Output number 1, if the player making the first turn wins when both players play optimally, otherwise print number 2.


---

## 631B (rating 1200)
**Title:** Print Check
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Kris works in a large company "Blake Technologies". As a best engineer of the company he was assigned a task to develop a printer that will be able to print horizontal and vertical strips. First prototype is already built and Kris wants to tests it. He wants you to implement the program that checks the result of the printing.
Printer works with a rectangular sheet of paper of size n × m. Consider the list as a table consisting of n rows and m columns. Rows are numbered from top to bottom with integers from 1 to n, while columns are numbered from left to right with integers from 1 to m. Initially, all cells are painted in color 0.
Your program has to support two operations:
Paint all cells in row r_i in color a_i;
Paint all cells in column c_i in color a_i.

If during some operation i there is a cell that have already been painted, the color of this cell also changes to a_i.
Your program has to print the resulting table after k operation.

Input
The first line of the input contains three integers n, m and k (1 ≤ n, m ≤ 5000, n·m ≤ 100 000, 1 ≤ k ≤ 100 000) — the dimensions of the sheet and the number of operations, respectively.
Each of the next k lines contains the description of exactly one query:
1 r_i a_i (1 ≤ r_i ≤ n, 1 ≤ a_i ≤ 10^(9)), means that row r_i is painted in color a_i;
2 c_i a_i (1 ≤ c_i ≤ m, 1 ≤ a_i ≤ 10^(9)), means that column c_i is painted in color a_i.

Output
Print n lines containing m integers each — the resulting table after all operations are applied.

Note
The figure below shows all three operations for the first sample step by step. The cells that were painted on the corresponding step are marked gray.
[img]


---

## 632A (rating 1200)
**Title:** Grandma Laura and Apples
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Grandma Laura came to the market to sell some apples. During the day she sold all the apples she had. But grandma is old, so she forgot how many apples she had brought to the market.
She precisely remembers she had n buyers and each of them bought exactly half of the apples she had at the moment of the purchase and also she gave a half of an apple to some of them as a gift (if the number of apples at the moment of purchase was odd), until she sold all the apples she had.
So each buyer took some integral positive number of apples, but maybe he didn't pay for a half of an apple (if the number of apples at the moment of the purchase was odd).
For each buyer grandma remembers if she gave a half of an apple as a gift or not. The cost of an apple is p (the number p is even).
Print the total money grandma should have at the end of the day to check if some buyers cheated her.

Input
The first line contains two integers n and p (1 ≤ n ≤ 40, 2 ≤ p ≤ 1000) — the number of the buyers and the cost of one apple. It is guaranteed that the number p is even.
The next n lines contains the description of buyers. Each buyer is described with the string half if he simply bought half of the apples and with the string halfplus if grandma also gave him a half of an apple as a gift.
It is guaranteed that grandma has at least one apple at the start of the day and she has no apples at the end of the day.

Output
Print the only integer a — the total money grandma should have at the end of the day.
Note that the answer can be too large, so you should use 64-bit integer type to store it. In C++ you can use the long long integer type and in Java you can use long integer type.

Note
In the first sample at the start of the day the grandma had two apples. First she sold one apple and then she sold a half of the second apple and gave a half of the second apple as a present to the second buyer.


---

## 637B (rating 1200)
**Title:** Chat Order
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is a big lover of killing time in social networks. A page with a chatlist in his favourite network is made so that when a message is sent to some friend, his friend's chat rises to the very top of the page. The relative order of the other chats doesn't change. If there was no chat with this friend before, then a new chat is simply inserted to the top of the list.
Assuming that the chat list is initially empty, given the sequence of Polycaprus' messages make a list of chats after all of his messages are processed. Assume that no friend wrote any message to Polycarpus.

Input
The first line contains integer n (1 ≤ n ≤ 200 000) — the number of Polycarpus' messages. Next n lines enlist the message recipients in the order in which the messages were sent. The name of each participant is a non-empty sequence of lowercase English letters of length at most 10.

Output
Print all the recipients to who Polycarp talked to in the order of chats with them, from top to bottom.

Note
In the first test case Polycarpus first writes to friend by name "alex", and the list looks as follows:
alex

Then Polycarpus writes to friend by name "ivan" and the list looks as follows:
ivan
alex

Polycarpus writes the third message to friend by name "roman" and the list looks as follows:
roman
ivan
alex

Polycarpus writes the fourth message to friend by name "ivan", to who he has already sent a message, so the list of chats changes as follows:
ivan
roman
alex


---

## 639A (rating 1200)
**Title:** Bear and Displayed Friends
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Limak is a little polar bear. He loves connecting with other bears via social networks. He has n friends and his relation with the i-th of them is described by a unique integer t_i. The bigger this value is, the better the friendship is. No two friends have the same value t_i.
Spring is starting and the Winter sleep is over for bears. Limak has just woken up and logged in. All his friends still sleep and thus none of them is online. Some (maybe all) of them will appear online in the next hours, one at a time.
The system displays friends who are online. On the screen there is space to display at most k friends. If there are more than k friends online then the system displays only k best of them — those with biggest t_i.
Your task is to handle queries of two types:
"1 id" — Friend id becomes online. It's guaranteed that he wasn't online before.
"2 id" — Check whether friend id is displayed by the system. Print "YES" or "NO" in a separate line.

Are you able to help Limak and answer all queries of the second type?

Input
The first line contains three integers n, k and q (1 ≤ n, q ≤ 150 000, 1 ≤ k ≤ min(6, n)) — the number of friends, the maximum number of displayed online friends and the number of queries, respectively.
The second line contains n integers t_1, t_2, ..., t_n (1 ≤ t_i ≤ 10^(9)) where t_i describes how good is Limak's relation with the i-th friend.
The i-th of the following q lines contains two integers type_i and id_i (1 ≤ type_i ≤ 2, 1 ≤ id_i ≤ n) — the i-th query. If type_i = 1 then a friend id_i becomes online. If type_i = 2 then you should check whether a friend id_i is displayed.
It's guaranteed that no two queries of the first type will have the same id_i becuase one friend can't become online twice. Also, it's guaranteed that at least one query will be of the second type (type_i = 2) so the output won't be empty.

Output
For each query of the second type print one line with the answer — "YES" (without quotes) if the given friend is displayed and "NO" (without quotes) otherwise.

Note
In the first sample, Limak has 4 friends who all sleep initially. At first, the system displays nobody because nobody is online. There are the following 8 queries:
"1 3" — Friend 3 becomes online.
"2 4" — We should check if friend 4 is displayed. He isn't even online and thus we print "NO".
"2 3" — We should check if friend 3 is displayed. Right now he is the only friend online and the system displays him. We should print "YES".
"1 1" — Friend 1 becomes online. The system now displays both friend 1 and friend 3.
"1 2" — Friend 2 becomes online. There are 3 friends online now but we were given k = 2 so only two friends can be displayed. Limak has worse relation with friend 1 than with other two online friends (t_1 < t_2, t_3) so friend 1 won't be displayed
"2 1" — Print "NO".
"2 2" — Print "YES".
"2 3" — Print "YES".


---

## 645A (rating 1200)
**Title:** Amity Assessment
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Bessie the cow and her best friend Elsie each received a sliding puzzle on Pi Day. Their puzzles consist of a 2 × 2 grid and three tiles labeled 'A', 'B', and 'C'. The three tiles sit on top of the grid, leaving one grid cell empty. To make a move, Bessie or Elsie can slide a tile adjacent to the empty cell into the empty cell as shown below:
[img] In order to determine if they are truly Best Friends For Life (BFFLs), Bessie and Elsie would like to know if there exists a sequence of moves that takes their puzzles to the same configuration (moves can be performed in both puzzles). Two puzzles are considered to be in the same configuration if each tile is on top of the same grid cell in both puzzles. Since the tiles are labeled with letters, rotations and reflections are not allowed.

Input
The first two lines of the input consist of a 2 × 2 grid describing the initial configuration of Bessie's puzzle. The next two lines contain a 2 × 2 grid describing the initial configuration of Elsie's puzzle. The positions of the tiles are labeled 'A', 'B', and 'C', while the empty cell is labeled 'X'. It's guaranteed that both puzzles contain exactly one tile with each letter and exactly one empty position.

Output
Output "YES"(without quotes) if the puzzles can reach the same configuration (and Bessie and Elsie are truly BFFLs). Otherwise, print "NO" (without quotes).

Note
The solution to the first sample is described by the image. All Bessie needs to do is slide her 'A' tile down.
In the second sample, the two puzzles can never be in the same configuration. Perhaps Bessie and Elsie are not meant to be friends after all...


---

## 645B (rating 1200)
**Title:** Mischievous Mess Makers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

It is a balmy spring afternoon, and Farmer John's n cows are ruminating about link-cut cacti in their stalls. The cows, labeled 1 through n, are arranged so that the i-th cow occupies the i-th stall from the left. However, Elsie, after realizing that she will forever live in the shadows beyond Bessie's limelight, has formed the Mischievous Mess Makers and is plotting to disrupt this beautiful pastoral rhythm. While Farmer John takes his k minute long nap, Elsie and the Mess Makers plan to repeatedly choose two distinct stalls and swap the cows occupying those stalls, making no more than one swap each minute.
Being the meticulous pranksters that they are, the Mischievous Mess Makers would like to know the maximum messiness attainable in the k minutes that they have. We denote as p_i the label of the cow in the i-th stall. The messiness of an arrangement of cows is defined as the number of pairs (i, j) such that i < j and p_i > p_j.

Input
The first line of the input contains two integers n and k (1 ≤ n, k ≤ 100 000) — the number of cows and the length of Farmer John's nap, respectively.

Output
Output a single integer, the maximum messiness that the Mischievous Mess Makers can achieve by performing no more than k swaps.

Note
In the first sample, the Mischievous Mess Makers can swap the cows in the stalls 1 and 5 during the first minute, then the cows in stalls 2 and 4 during the second minute. This reverses the arrangement of cows, giving us a total messiness of 10.
In the second sample, there is only one cow, so the maximum possible messiness is 0.


---

## 651B (rating 1200)
**Title:** Beautiful Paintings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are n pictures delivered for the new exhibition. The i-th painting has beauty a_i. We know that a visitor becomes happy every time he passes from a painting to a more beautiful one.
We are allowed to arranged pictures in any order. What is the maximum possible number of times the visitor may become happy while passing all pictures from first to last? In other words, we are allowed to rearrange elements of a in any order. What is the maximum possible number of indices i (1 ≤ i ≤ n - 1), such that a_i + 1 > a_i.

Input
The first line of the input contains integer n (1 ≤ n ≤ 1000) — the number of painting.
The second line contains the sequence a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000), where a_i means the beauty of the i-th painting.

Output
Print one integer — the maximum possible number of neighbouring pairs, such that a_i + 1 > a_i, after the optimal rearrangement.

Note
In the first sample, the optimal order is: 10, 20, 30, 40, 50.
In the second sample, the optimal order is: 100, 200, 100, 200.


---

## 659C (rating 1200)
**Title:** Tanya and Toys
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In Berland recently a new collection of toys went on sale. This collection consists of 10^(9) types of toys, numbered with integers from 1 to 10^(9). A toy from the new collection of the i-th type costs i bourles.
Tania has managed to collect n different types of toys a_1, a_2, ..., a_n from the new collection. Today is Tanya's birthday, and her mother decided to spend no more than m bourles on the gift to the daughter. Tanya will choose several different types of toys from the new collection as a gift. Of course, she does not want to get a type of toy which she already has.
Tanya wants to have as many distinct types of toys in her collection as possible as the result. The new collection is too diverse, and Tanya is too little, so she asks you to help her in this.

Input
The first line contains two integers n (1 ≤ n ≤ 100 000) and m (1 ≤ m ≤ 10^(9)) — the number of types of toys that Tanya already has and the number of bourles that her mom is willing to spend on buying new toys.
The next line contains n distinct integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)) — the types of toys that Tanya already has.

Output
In the first line print a single integer k — the number of different types of toys that Tanya should choose so that the number of different types of toys in her collection is maximum possible. Of course, the total cost of the selected toys should not exceed m.
In the second line print k distinct space-separated integers t_1, t_2, ..., t_k (1 ≤ t_i ≤ 10^(9)) — the types of toys that Tanya should choose.
If there are multiple answers, you may print any of them. Values of t_i can be printed in any order.

Note
In the first sample mom should buy two toys: one toy of the 2-nd type and one toy of the 5-th type. At any other purchase for 7 bourles (assuming that the toys of types 1, 3 and 4 have already been bought), it is impossible to buy two and more toys.


---

## 660A (rating 1200)
**Title:** Co-prime Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of n elements, you must make it a co-prime array in as few moves as possible.
In each move you can insert any positive integral number you want not greater than 10^(9) in any place in the array.
An array is co-prime if any two adjacent numbers of it are co-prime.
In the number theory, two integers a and b are said to be co-prime if the only positive integer that divides both of them is 1.

Input
The first line contains integer n (1 ≤ n ≤ 1000) — the number of elements in the given array.
The second line contains n integers a_i (1 ≤ a_i ≤ 10^(9)) — the elements of the array a.

Output
Print integer k on the first line — the least number of elements needed to add to the array a to make it co-prime.
The second line should contain n + k integers a_j — the elements of the array a after adding k elements to it. Note that the new array should be co-prime, so any two adjacent values should be co-prime. Also the new array should be got from the original array a by adding k elements to it.
If there are multiple answers you can print any one of them.


---

## 682B (rating 1200)
**Title:** Alyona and Mex
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Someone gave Alyona an array containing n positive integers a_1, a_2, ..., a_n. In one operation, Alyona can choose any element of the array and decrease it, i.e. replace with any positive integer that is smaller than the current one. Alyona can repeat this operation as many times as she wants. In particular, she may not apply any operation to the array at all.
Formally, after applying some operations Alyona will get an array of n positive integers b_1, b_2, ..., b_n such that 1 ≤ b_i ≤ a_i for every 1 ≤ i ≤ n. Your task is to determine the maximum possible value of mex of this array.
Mex of an array in this problem is the minimum positive integer that doesn't appear in this array. For example, mex of the array containing 1, 3 and 4 is equal to 2, while mex of the array containing 2, 3 and 2 is equal to 1.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 100 000) — the number of elements in the Alyona's array.
The second line of the input contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)) — the elements of the array.

Output
Print one positive integer — the maximum possible value of mex of the array after Alyona applies some (possibly none) operations.

Note
In the first sample case if one will decrease the second element value to 2 and the fifth element value to 4 then the mex value of resulting array 1 2 3 3 4 will be equal to 5.
To reach the answer to the second sample case one must not decrease any of the array elements.


---

## 683A (rating 1200)
**Title:** The Check of the Point
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

On the coordinate plane there is a square with sides parallel to the coordinate axes. The length of the square side is equal to a. The lower left corner of the square coincides with the point (0, 0) (the point of the origin). The upper right corner of the square has positive coordinates.
You are given a point with coordinates (x, y). Your task is to determine whether this point is located strictly inside the square, on its side, or strictly outside the square.

Input
The first line contains three integers a, x and y (1 ≤ a ≤ 1000, - 1000 ≤ x, y ≤ 1000) — the length of the square side and the coordinates of the point which should be checked.

Output
Print one integer:
0, if the point is located strictly inside the square;
1, if the point is located on the side of the square;
2, if the point is located strictly outside the square.


---

## 690D1 (rating 1200)
**Title:** The Wall (easy)
*time limit: 0.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

"The zombies are lurking outside. Waiting. Moaning. And when they come..."
"When they come?"
"I hope the Wall is high enough."
Zombie attacks have hit the Wall, our line of defense in the North. Its protection is failing, and cracks are showing. In places, gaps have appeared, splitting the wall into multiple segments. We call on you for help. Go forth and explore the wall! Report how many disconnected segments there are.
The wall is a two-dimensional structure made of bricks. Each brick is one unit wide and one unit high. Bricks are stacked on top of each other to form columns that are up to R bricks high. Each brick is placed either on the ground or directly on top of another brick. Consecutive non-empty columns form a wall segment. The entire wall, all the segments and empty columns in-between, is C columns wide.

Input
The first line of the input consists of two space-separated integers R and C, 1 ≤ R, C ≤ 100. The next R lines provide a description of the columns as follows:
each of the R lines contains a string of length C,
the c-th character of line r is B if there is a brick in column c and row R - r + 1, and . otherwise.

The input will contain at least one character B and it will be valid.
Output
The number of wall segments in the input configuration.

Note
In the first sample case, the 2nd and 3rd columns define the first wall segment, and the 5th column defines the second.


---

## 701B (rating 1200)
**Title:** Cells Not Under Attack
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has the square chessboard of size n × n and m rooks. Initially the chessboard is empty. Vasya will consequently put the rooks on the board one after another.
The cell of the field is under rook's attack, if there is at least one rook located in the same row or in the same column with this cell. If there is a rook located in the cell, this cell is also under attack.
You are given the positions of the board where Vasya will put rooks. For each rook you have to determine the number of cells which are not under attack after Vasya puts it on the board.

Input
The first line of the input contains two integers n and m (1 ≤ n ≤ 100 000, 1 ≤ m ≤ min(100 000, n^(2))) — the size of the board and the number of rooks.
Each of the next m lines contains integers x_i and y_i (1 ≤ x_i, y_i ≤ n) — the number of the row and the number of the column where Vasya will put the i-th rook. Vasya puts rooks on the board in the order they appear in the input. It is guaranteed that any cell will contain no more than one rook.

Output
Print m integer, the i-th of them should be equal to the number of cells that are not under attack after first i rooks are put.

Note
On the picture below show the state of the board after put each of the three rooks. The cells which painted with grey color is not under the attack.
[img]


---

## 708A (rating 1200)
**Title:** Letters Cyclic Shift
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a non-empty string s consisting of lowercase English letters. You have to pick exactly one non-empty substring of s and shift all its letters 'z' [img] 'y' [img] 'x' [img] 'b' [img] 'a' [img] 'z'. In other words, each character is replaced with the previous character of English alphabet and 'a' is replaced with 'z'.
What is the lexicographically minimum string that can be obtained from s by performing this shift exactly once?

Input
The only line of the input contains the string s (1 ≤ |s| ≤ 100 000) consisting of lowercase English letters.

Output
Print the lexicographically minimum string that can be obtained from s by shifting letters of exactly one non-empty substring.

Note
String s is lexicographically smaller than some other string t of the same length if there exists some 1 ≤ i ≤ |s|, such that s_1 = t_1, s_2 = t_2, ..., s_i - 1 = t_i - 1, and s_i < t_i.


---

## 714B (rating 1200)
**Title:** Filya and Homework
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Today, hedgehog Filya went to school for the very first time! Teacher gave him a homework which Filya was unable to complete without your help.
Filya is given an array of non-negative integers a_1, a_2, ..., a_n. First, he pick an integer x and then he adds x to some elements of the array (no more than once), subtract x from some other elements (also, no more than once) and do no change other elements. He wants all elements of the array to be equal.
Now he wonders if it's possible to pick such integer x and change some elements of the array using this x in order to make all elements equal.

Input
The first line of the input contains an integer n (1 ≤ n ≤ 100 000) — the number of integers in the Filya's array. The second line contains n integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 10^(9)) — elements of the array.

Output
If it's impossible to make all elements of the array equal using the process given in the problem statement, then print "NO" (without quotes) in the only line of the output. Otherwise print "YES" (without quotes).

Note
In the first sample Filya should select x = 1, then add it to the first and the last elements of the array and subtract from the second and the third elements.


---

## 717C (rating 1200)
**Title:** Potions Homework
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Harry Water, Ronaldo, Her-my-oh-knee and their friends have started a new school year at their MDCS School of Speechcraft and Misery. At the time, they are very happy to have seen each other after a long time. The sun is shining, birds are singing, flowers are blooming, and their Potions class teacher, professor Snipe is sulky as usual. Due to his angst fueled by disappointment in his own life, he has given them a lot of homework in Potions class.
Each of the n students has been assigned a single task. Some students do certain tasks faster than others. Thus, they want to redistribute the tasks so that each student still does exactly one task, and that all tasks are finished. Each student has their own laziness level, and each task has its own difficulty level. Professor Snipe is trying hard to improve their work ethics, so each student’s laziness level is equal to their task’s difficulty level. Both sets of values are given by the sequence a, where a_i represents both the laziness level of the i-th student and the difficulty of his task.
The time a student needs to finish a task is equal to the product of their laziness level and the task’s difficulty. They are wondering, what is the minimum possible total time they must spend to finish all tasks if they distribute them in the optimal way. Each person should receive one task and each task should be given to one person. Print the answer modulo 10 007.

Input
The first line of input contains integer n (1 ≤ n ≤ 100 000) — the number of tasks. The next n lines contain exactly one integer number a_i (1 ≤ a_i ≤ 100 000) — both the difficulty of the initial task and the laziness of the i-th students.

Output
Print the minimum total time to finish all tasks modulo 10 007.

Note
In the first sample, if the students switch their tasks, they will be able to finish them in 3 + 3 = 6 time units.


---

## 722B (rating 1200)
**Title:** Verse Pattern
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a text consisting of n lines. Each line contains some space-separated words, consisting of lowercase English letters.
We define a syllable as a string that contains exactly one vowel and any arbitrary number (possibly none) of consonants. In English alphabet following letters are considered to be vowels: 'a', 'e', 'i', 'o', 'u' and 'y'.
Each word of the text that contains at least one vowel can be divided into syllables. Each character should be a part of exactly one syllable. For example, the word "mamma" can be divided into syllables as "ma" and "mma", "mam" and "ma", and "mamm" and "a". Words that consist of only consonants should be ignored.
The verse patterns for the given text is a sequence of n integers p_1, p_2, ..., p_n. Text matches the given verse pattern if for each i from 1 to n one can divide words of the i-th line in syllables in such a way that the total number of syllables is equal to p_i.
You are given the text and the verse pattern. Check, if the given text matches the given verse pattern.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 100) — the number of lines in the text.
The second line contains integers p_1, ..., p_n (0 ≤ p_i ≤ 100) — the verse pattern.
Next n lines contain the text itself. Text consists of lowercase English letters and spaces. It's guaranteed that all lines are non-empty, each line starts and ends with a letter and words are separated by exactly one space. The length of each line doesn't exceed 100 characters.

Output
If the given text matches the given verse pattern, then print "YES" (without quotes) in the only line of the output. Otherwise, print "NO" (without quotes).

Note
In the first sample, one can split words into syllables in the following way:
in-tel
co-de
ch al-len-ge
Since the word "ch" in the third line doesn't contain vowels, we can ignore it. As the result we get 2 syllabels in first two lines and 3 syllables in the third one.


---

## 725B (rating 1200)
**Title:** Food on the Plane
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A new airplane SuperPuperJet has an infinite number of rows, numbered with positive integers starting with 1 from cockpit to tail. There are six seats in each row, denoted with letters from 'a' to 'f'. Seats 'a', 'b' and 'c' are located to the left of an aisle (if one looks in the direction of the cockpit), while seats 'd', 'e' and 'f' are located to the right. Seats 'a' and 'f' are located near the windows, while seats 'c' and 'd' are located near the aisle.
[img]
It's lunch time and two flight attendants have just started to serve food. They move from the first rows to the tail, always maintaining a distance of two rows from each other because of the food trolley. Thus, at the beginning the first attendant serves row 1 while the second attendant serves row 3. When both rows are done they move one row forward: the first attendant serves row 2 while the second attendant serves row 4. Then they move three rows forward and the first attendant serves row 5 while the second attendant serves row 7. Then they move one row forward again and so on.
Flight attendants work with the same speed: it takes exactly 1 second to serve one passenger and 1 second to move one row forward. Each attendant first serves the passengers on the seats to the right of the aisle and then serves passengers on the seats to the left of the aisle (if one looks in the direction of the cockpit). Moreover, they always serve passengers in order from the window to the aisle. Thus, the first passenger to receive food in each row is located in seat 'f', and the last one — in seat 'c'. Assume that all seats are occupied.
Vasya has seat s in row n and wants to know how many seconds will pass before he gets his lunch.

Input
The only line of input contains a description of Vasya's seat in the format ns, where n (1 ≤ n ≤ 10^(18)) is the index of the row and s is the seat in this row, denoted as letter from 'a' to 'f'. The index of the row and the seat are not separated by a space.

Output
Print one integer — the number of seconds Vasya has to wait until he gets his lunch.

Note
In the first sample, the first flight attendant serves Vasya first, so Vasya gets his lunch after 1 second.
In the second sample, the flight attendants will spend 6 seconds to serve everyone in the rows 1 and 3, then they will move one row forward in 1 second. As they first serve seats located to the right of the aisle in order from window to aisle, Vasya has to wait 3 more seconds. The total is 6 + 1 + 3 = 10.


---

## 729B (rating 1200)
**Title:** Spotlights
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Theater stage is a rectangular field of size n × m. The director gave you the stage's plan which actors will follow. For each cell it is stated in the plan if there would be an actor in this cell or not.
You are to place a spotlight on the stage in some good position. The spotlight will project light in one of the four directions (if you look at the stage from above) — left, right, up or down. Thus, the spotlight's position is a cell it is placed to and a direction it shines.
A position is good if two conditions hold:
there is no actor in the cell the spotlight is placed to;
there is at least one actor in the direction the spotlight projects.

Count the number of good positions for placing the spotlight. Two positions of spotlight are considered to be different if the location cells or projection direction differ.

Input
The first line contains two positive integers n and m (1 ≤ n, m ≤ 1000) — the number of rows and the number of columns in the plan.
The next n lines contain m integers, 0 or 1 each — the description of the plan. Integer 1, means there will be an actor in the corresponding cell, while 0 means the cell will remain empty. It is guaranteed that there is at least one actor in the plan.

Output
Print one integer — the number of good positions for placing the spotlight.

Note
In the first example the following positions are good:
the (1, 1) cell and right direction;
the (1, 1) cell and down direction;
the (1, 3) cell and left direction;
the (1, 3) cell and down direction;
the (1, 4) cell and left direction;
the (2, 2) cell and left direction;
the (2, 2) cell and up direction;
the (2, 2) and right direction;
the (2, 4) cell and left direction.

Therefore, there are 9 good positions in this example.


---

## 732C (rating 1200)
**Title:** Sanatorium
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasiliy spent his vacation in a sanatorium, came back and found that he completely forgot details of his vacation!
Every day there was a breakfast, a dinner and a supper in a dining room of the sanatorium (of course, in this order). The only thing that Vasiliy has now is a card from the dining room contaning notes how many times he had a breakfast, a dinner and a supper (thus, the card contains three integers). Vasiliy could sometimes have missed some meal, for example, he could have had a breakfast and a supper, but a dinner, or, probably, at some days he haven't been at the dining room at all.
Vasiliy doesn't remember what was the time of the day when he arrived to sanatorium (before breakfast, before dinner, before supper or after supper), and the time when he left it (before breakfast, before dinner, before supper or after supper). So he considers any of these options. After Vasiliy arrived to the sanatorium, he was there all the time until he left. Please note, that it's possible that Vasiliy left the sanatorium on the same day he arrived.
According to the notes in the card, help Vasiliy determine the minimum number of meals in the dining room that he could have missed. We shouldn't count as missed meals on the arrival day before Vasiliy's arrival and meals on the departure day after he left.

Input
The only line contains three integers b, d and s (0 ≤ b, d, s ≤ 10^(18), b + d + s ≥ 1) — the number of breakfasts, dinners and suppers which Vasiliy had during his vacation in the sanatorium.

Output
Print single integer — the minimum possible number of meals which Vasiliy could have missed during his vacation.

Note
In the first sample, Vasiliy could have missed one supper, for example, in case he have arrived before breakfast, have been in the sanatorium for two days (including the day of arrival) and then have left after breakfast on the third day.
In the second sample, Vasiliy could have arrived before breakfast, have had it, and immediately have left the sanatorium, not missing any meal.
In the third sample, Vasiliy could have been in the sanatorium for one day, not missing any meal.


---

## 740B (rating 1200)
**Title:** Alyona and flowers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Alyona is celebrating Happy Birthday! Her mother has an array of n flowers. Each flower has some mood, the mood of i-th flower is a_i. The mood can be positive, zero or negative.
Let's define a subarray as a segment of consecutive flowers. The mother suggested some set of subarrays. Alyona wants to choose several of the subarrays suggested by her mother. After that, each of the flowers will add to the girl's happiness its mood multiplied by the number of chosen subarrays the flower is in.
For example, consider the case when the mother has 5 flowers, and their moods are equal to 1, - 2, 1, 3, - 4. Suppose the mother suggested subarrays (1, - 2), (3, - 4), (1, 3), (1, - 2, 1, 3). Then if the girl chooses the third and the fourth subarrays then:
the first flower adds 1·1 = 1 to the girl's happiness, because he is in one of chosen subarrays,
the second flower adds ( - 2)·1 = - 2, because he is in one of chosen subarrays,
the third flower adds 1·2 = 2, because he is in two of chosen subarrays,
the fourth flower adds 3·2 = 6, because he is in two of chosen subarrays,
the fifth flower adds ( - 4)·0 = 0, because he is in no chosen subarrays.

Thus, in total 1 + ( - 2) + 2 + 6 + 0 = 7 is added to the girl's happiness. Alyona wants to choose such subarrays from those suggested by the mother that the value added to her happiness would be as large as possible. Help her do this!
Alyona can choose any number of the subarrays, even 0 or all suggested by her mother.

Input
The first line contains two integers n and m (1 ≤ n, m ≤ 100) — the number of flowers and the number of subarrays suggested by the mother.
The second line contains the flowers moods — n integers a_1, a_2, ..., a_n ( - 100 ≤ a_i ≤ 100).
The next m lines contain the description of the subarrays suggested by the mother. The i-th of these lines contain two integers l_i and r_i (1 ≤ l_i ≤ r_i ≤ n) denoting the subarray a[l_i], a[l_i + 1], ..., a[r_i].
Each subarray can encounter more than once.

Output
Print single integer — the maximum possible value added to the Alyona's happiness.

Note
The first example is the situation described in the statements.
In the second example Alyona should choose all subarrays.
The third example has answer 0 because Alyona can choose none of the subarrays.


---

## 743A (rating 1200)
**Title:** Vladik and flights
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vladik is a competitive programmer. This year he is going to win the International Olympiad in Informatics. But it is not as easy as it sounds: the question Vladik face now is to find the cheapest way to get to the olympiad.
Vladik knows n airports. All the airports are located on a straight line. Each airport has unique id from 1 to n, Vladik's house is situated next to the airport with id a, and the place of the olympiad is situated next to the airport with id b. It is possible that Vladik's house and the place of the olympiad are located near the same airport.
To get to the olympiad, Vladik can fly between any pair of airports any number of times, but he has to start his route at the airport a and finish it at the airport b.
Each airport belongs to one of two companies. The cost of flight from the airport i to the airport j is zero if both airports belong to the same company, and |i - j| if they belong to different companies.
Print the minimum cost Vladik has to pay to get to the olympiad.

Input
The first line contains three integers n, a, and b (1 ≤ n ≤ 10^(5), 1 ≤ a, b ≤ n) — the number of airports, the id of the airport from which Vladik starts his route and the id of the airport which he has to reach.
The second line contains a string with length n, which consists only of characters 0 and 1. If the i-th character in this string is 0, then i-th airport belongs to first company, otherwise it belongs to the second.

Output
Print single integer — the minimum cost Vladik has to pay to get to the olympiad.

Note
In the first example Vladik can fly to the airport 2 at first and pay |1 - 2| = 1 (because the airports belong to different companies), and then fly from the airport 2 to the airport 4 for free (because the airports belong to the same company). So the cost of the whole flight is equal to 1. It's impossible to get to the olympiad for free, so the answer is equal to 1.
In the second example Vladik can fly directly from the airport 5 to the airport 2, because they belong to the same company.


---

## 743B (rating 1200)
**Title:** Chloe and the sequence 
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Chloe, the same as Vladik, is a competitive programmer. She didn't have any problems to get to the olympiad like Vladik, but she was confused by the task proposed on the olympiad.
Let's consider the following algorithm of generating a sequence of integers. Initially we have a sequence consisting of a single element equal to 1. Then we perform (n - 1) steps. On each step we take the sequence we've got on the previous step, append it to the end of itself and insert in the middle the minimum positive integer we haven't used before. For example, we get the sequence [1, 2, 1] after the first step, the sequence [1, 2, 1, 3, 1, 2, 1] after the second step.
The task is to find the value of the element with index k (the elements are numbered from 1) in the obtained sequence, i. e. after (n - 1) steps.
Please help Chloe to solve the problem!

Input
The only line contains two integers n and k (1 ≤ n ≤ 50, 1 ≤ k ≤ 2^(n) - 1).

Output
Print single integer — the integer at the k-th position in the obtained sequence.

Note
In the first sample the obtained sequence is [1, 2, 1, 3, 1, 2, 1]. The number on the second position is 2.
In the second sample the obtained sequence is [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1]. The number on the eighth position is 4.


---

## 749B (rating 1200)
**Title:** Parallelogram is Back
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Long time ago Alex created an interesting problem about parallelogram. The input data for this problem contained four integer points on the Cartesian plane, that defined the set of vertices of some non-degenerate (positive area) parallelogram. Points not necessary were given in the order of clockwise or counterclockwise traversal.
Alex had very nice test for this problem, but is somehow happened that the last line of the input was lost and now he has only three out of four points of the original parallelogram. He remembers that test was so good that he asks you to restore it given only these three points.

Input
The input consists of three lines, each containing a pair of integer coordinates x_i and y_i ( - 1000 ≤ x_i, y_i ≤ 1000). It's guaranteed that these three points do not lie on the same line and no two of them coincide.

Output
First print integer k — the number of ways to add one new integer point such that the obtained set defines some parallelogram of positive area. There is no requirement for the points to be arranged in any special order (like traversal), they just define the set of vertices.
Then print k lines, each containing a pair of integer — possible coordinates of the fourth point.

Note
If you need clarification of what parallelogram is, please check Wikipedia page:
https://en.wikipedia.org/wiki/Parallelogram


---

## 754A (rating 1200)
**Title:** Lesha and array splitting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One spring day on his way to university Lesha found an array A. Lesha likes to split arrays into several parts. This time Lesha decided to split the array A into several, possibly one, new arrays so that the sum of elements in each of the new arrays is not zero. One more condition is that if we place the new arrays one after another they will form the old array A.
Lesha is tired now so he asked you to split the array. Help Lesha!

Input
The first line contains single integer n (1 ≤ n ≤ 100) — the number of elements in the array A.
The next line contains n integers a_1, a_2, ..., a_n ( - 10^(3) ≤ a_i ≤ 10^(3)) — the elements of the array A.

Output
If it is not possible to split the array A and satisfy all the constraints, print single line containing "NO" (without quotes).
Otherwise in the first line print "YES" (without quotes). In the next line print single integer k — the number of new arrays. In each of the next k lines print two integers l_i and r_i which denote the subarray A[l_i... r_i] of the initial array A being the i-th new array. Integers l_i, r_i should satisfy the following conditions:
l_1 = 1
r_k = n
r_i + 1 = l_i + 1 for each 1 ≤ i < k.

If there are multiple answers, print any of them.


---

## 765C (rating 1200)
**Title:** Table Tennis Game 2
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Misha and Vanya have played several table tennis sets. Each set consists of several serves, each serve is won by one of the players, he receives one point and the loser receives nothing. Once one of the players scores exactly k points, the score is reset and a new set begins.
Across all the sets Misha scored a points in total, and Vanya scored b points. Given this information, determine the maximum number of sets they could have played, or that the situation is impossible.
Note that the game consisted of several complete sets.

Input
The first line contains three space-separated integers k, a and b (1 ≤ k ≤ 10^(9), 0 ≤ a, b ≤ 10^(9), a + b > 0).

Output
If the situation is impossible, print a single number -1. Otherwise, print the maximum possible number of sets.

Note
Note that the rules of the game in this problem differ from the real table tennis game, for example, the rule of "balance" (the winning player has to be at least two points ahead to win a set) has no power within the present problem.


---

## 769B (rating 1200)
**Title:** News About Credit
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp studies at the university in the group which consists of n students (including himself). All they are registrated in the social net "TheContacnt!".
Not all students are equally sociable. About each student you know the value a_i — the maximum number of messages which the i-th student is agree to send per day. The student can't send messages to himself.
In early morning Polycarp knew important news that the programming credit will be tomorrow. For this reason it is necessary to urgently inform all groupmates about this news using private messages.
Your task is to make a plan of using private messages, so that:
the student i sends no more than a_i messages (for all i from 1 to n);
all students knew the news about the credit (initially only Polycarp knew it);
the student can inform the other student only if he knows it himself.

Let's consider that all students are numerated by distinct numbers from 1 to n, and Polycarp always has the number 1.
In that task you shouldn't minimize the number of messages, the moment of time, when all knew about credit or some other parameters. Find any way how to use private messages which satisfies requirements above.

Input
The first line contains the positive integer n (2 ≤ n ≤ 100) — the number of students.
The second line contains the sequence a_1, a_2, ..., a_n (0 ≤ a_i ≤ 100), where a_i equals to the maximum number of messages which can the i-th student agree to send. Consider that Polycarp always has the number 1.

Output
Print -1 to the first line if it is impossible to inform all students about credit.
Otherwise, in the first line print the integer k — the number of messages which will be sent. In each of the next k lines print two distinct integers f and t, meaning that the student number f sent the message with news to the student number t. All messages should be printed in chronological order. It means that the student, who is sending the message, must already know this news. It is assumed that students can receive repeated messages with news of the credit.
If there are several answers, it is acceptable to print any of them.

Note
In the first test Polycarp (the student number 1) can send the message to the student number 2, who after that can send the message to students number 3 and 4. Thus, all students knew about the credit.


---

## 774C (rating 1200)
**Title:** Maximum Number
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Stepan has the newest electronic device with a display. Different digits can be shown on it. Each digit is shown on a seven-section indicator like it is shown on the picture below.
[img] So, for example, to show the digit 3 on the display, 5 sections must be highlighted; and for the digit 6, 6 sections must be highlighted.
The battery of the newest device allows to highlight at most n sections on the display.
Stepan wants to know the maximum possible integer number which can be shown on the display of his newest device. Your task is to determine this number. Note that this number must not contain leading zeros. Assume that the size of the display is enough to show any integer.

Input
The first line contains the integer n (2 ≤ n ≤ 100 000) — the maximum number of sections which can be highlighted on the display.

Output
Print the maximum integer which can be shown on the display of Stepan's newest device.


---

## 776B (rating 1200)
**Title:** Sherlock and his girlfriend
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Sherlock has a new girlfriend (so unlike him!). Valentine's day is coming and he wants to gift her some jewelry.
He bought n pieces of jewelry. The i-th piece has price equal to i + 1, that is, the prices of the jewelry are 2, 3, 4, ... n + 1.
Watson gave Sherlock a challenge to color these jewelry pieces such that two pieces don't have the same color if the price of one piece is a prime divisor of the price of the other piece. Also, Watson asked him to minimize the number of different colors used.
Help Sherlock complete this trivial task.

Input
The only line contains single integer n (1 ≤ n ≤ 100000) — the number of jewelry pieces.

Output
The first line of output should contain a single integer k, the minimum number of colors that can be used to color the pieces of jewelry with the given constraints.
The next line should consist of n space-separated integers (between 1 and k) that specify the color of each piece in the order of increasing price.
If there are multiple ways to color the pieces using k colors, you can output any of them.

Note
In the first input, the colors for first, second and third pieces of jewelry having respective prices 2, 3 and 4 are 1, 1 and 2 respectively.
In this case, as 2 is a prime divisor of 4, colors of jewelry having prices 2 and 4 must be distinct.


---

## 779C (rating 1200)
**Title:** Dishonest Sellers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Igor found out discounts in a shop and decided to buy n items. Discounts at the store will last for a week and Igor knows about each item that its price now is a_i, and after a week of discounts its price will be b_i.
Not all of sellers are honest, so now some products could be more expensive than after a week of discounts.
Igor decided that buy at least k of items now, but wait with the rest of the week in order to save money as much as possible. Your task is to determine the minimum money that Igor can spend to buy all n items.

Input
In the first line there are two positive integer numbers n and k (1 ≤ n ≤ 2·10^(5), 0 ≤ k ≤ n) — total number of items to buy and minimal number of items Igor wants to by right now.
The second line contains sequence of integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(4)) — prices of items during discounts (i.e. right now).
The third line contains sequence of integers b_1, b_2, ..., b_n (1 ≤ b_i ≤ 10^(4)) — prices of items after discounts (i.e. after a week).

Output
Print the minimal amount of money Igor will spend to buy all n items. Remember, he should buy at least k items right now.

Note
In the first example Igor should buy item 3 paying 6. But items 1 and 2 he should buy after a week. He will pay 3 and 1 for them. So in total he will pay 6 + 3 + 1 = 10.
In the second example Igor should buy right now items 1, 2, 4 and 5, paying for them 3, 4, 10 and 3, respectively. Item 3 he should buy after a week of discounts, he will pay 5 for it. In total he will spend 3 + 4 + 10 + 3 + 5 = 25.


---

## 787A (rating 1200)
**Title:** The Monster
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A monster is chasing after Rick and Morty on another planet. They're so frightened that sometimes they scream. More accurately, Rick screams at times b, b + a, b + 2a, b + 3a, ... and Morty screams at times d, d + c, d + 2c, d + 3c, ....
[img] The Monster will catch them if at any point they scream at the same time, so it wants to know when it will catch them (the first time they scream at the same time) or that they will never scream at the same time.

Input
The first line of input contains two integers a and b (1 ≤ a, b ≤ 100).
The second line contains two integers c and d (1 ≤ c, d ≤ 100).

Output
Print the first time Rick and Morty will scream at the same time, or - 1 if they will never scream at the same time.

Note
In the first sample testcase, Rick's 5th scream and Morty's 8th time are at time 82.
In the second sample testcase, all Rick's screams will be at odd times and Morty's will be at even times, so they will never scream at the same time.


---

## 794B (rating 1200)
**Title:** Cutting Carrot
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Igor the analyst has adopted n little bunnies. As we all know, bunnies love carrots. Thus, Igor has bought a carrot to be shared between his bunnies. Igor wants to treat all the bunnies equally, and thus he wants to cut the carrot into n pieces of equal area.
Formally, the carrot can be viewed as an isosceles triangle with base length equal to 1 and height equal to h. Igor wants to make n - 1 cuts parallel to the base to cut the carrot into n pieces. He wants to make sure that all n pieces have the same area. Can you help Igor determine where to cut the carrot so that each piece have equal area?
[img] Illustration to the first example.
Input
The first and only line of input contains two space-separated integers, n and h (2 ≤ n ≤ 1000, 1 ≤ h ≤ 10^(5)).

Output
The output should contain n - 1 real numbers x_1, x_2, ..., x_n - 1. The number x_i denotes that the i-th cut must be made x_i units away from the apex of the carrot. In addition, 0 < x_1 < x_2 < ... < x_n - 1 < h must hold.
Your output will be considered correct if absolute or relative error of every number in your output doesn't exceed 10^( - 6).
Formally, let your answer be a, and the jury's answer be b. Your answer is considered correct if [img].

Note
Definition of isosceles triangle: https://en.wikipedia.org/wiki/Isosceles_triangle.


---

## 802M1 (rating 1200)
**Title:** April Fools' Problem (easy)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The marmots have prepared a very easy problem for this year's HC^(2) – this one. It involves numbers n, k and a sequence of n positive integers a_1, a_2, ..., a_n. They also came up with a beautiful and riveting story for the problem statement. It explains what the input means, what the program should output, and it also reads like a good criminal.
However I, Heidi, will have none of that. As my joke for today, I am removing the story from the statement and replacing it with these two unhelpful paragraphs. Now solve the problem, fools!

Input
The first line of the input contains two space-separated integers n and k (1 ≤ k ≤ n ≤ 2200). The second line contains n space-separated integers a_1, ..., a_n (1 ≤ a_i ≤ 10^(4)).

Output
Output one number.


---

## 803B (rating 1200)
**Title:** Distances to Zero
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given the array of integer numbers a_0, a_1, ..., a_n - 1. For each element find the distance to the nearest zero (to the element which equals to zero). There is at least one zero element in the given array.

Input
The first line contains integer n (1 ≤ n ≤ 2·10^(5)) — length of the array a. The second line contains integer elements of the array separated by single spaces ( - 10^(9) ≤ a_i ≤ 10^(9)).

Output
Print the sequence d_0, d_1, ..., d_n - 1, where d_i is the difference of indices between i and nearest j such that a_j = 0. It is possible that i = j.


---

## 811B (rating 1200)
**Title:** Vladik and Complicated Book
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vladik had started reading a complicated book about algorithms containing n pages. To improve understanding of what is written, his friends advised him to read pages in some order given by permutation P = [p_1, p_2, ..., p_n], where p_i denotes the number of page that should be read i-th in turn.
Sometimes Vladik’s mom sorted some subsegment of permutation P from position l to position r inclusive, because she loves the order. For every of such sorting Vladik knows number x — what index of page in permutation he should read. He is wondered if the page, which he will read after sorting, has changed. In other words, has p_x changed? After every sorting Vladik return permutation to initial state, so you can assume that each sorting is independent from each other.

Input
First line contains two space-separated integers n, m (1 ≤ n, m ≤ 10^(4)) — length of permutation and number of times Vladik's mom sorted some subsegment of the book.
Second line contains n space-separated integers p_1, p_2, ..., p_n (1 ≤ p_i ≤ n) — permutation P. Note that elements in permutation are distinct.
Each of the next m lines contains three space-separated integers l_i, r_i, x_i (1 ≤ l_i ≤ x_i ≤ r_i ≤ n) — left and right borders of sorted subsegment in i-th sorting and position that is interesting to Vladik.

Output
For each mom’s sorting on it’s own line print "Yes", if page which is interesting to Vladik hasn't changed, or "No" otherwise.

Note
Explanation of first test case:
[1, 2, 3, 4, 5] — permutation after sorting, 3-rd element hasn’t changed, so answer is "Yes".
[3, 4, 5, 2, 1] — permutation after sorting, 1-st element has changed, so answer is "No".
[5, 2, 3, 4, 1] — permutation after sorting, 3-rd element hasn’t changed, so answer is "Yes".
[5, 4, 3, 2, 1] — permutation after sorting, 4-th element hasn’t changed, so answer is "Yes".
[5, 1, 2, 3, 4] — permutation after sorting, 3-rd element has changed, so answer is "No".


---

## 812A (rating 1200)
**Title:** Sagheer and Crossroads
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Sagheer is walking in the street when he comes to an intersection of two roads. Each road can be represented as two parts where each part has 3 lanes getting into the intersection (one for each direction) and 3 lanes getting out of the intersection, so we have 4 parts in total. Each part has 4 lights, one for each lane getting into the intersection (l — left, s — straight, r — right) and a light p for a pedestrian crossing.
[img] An accident is possible if a car can hit a pedestrian. This can happen if the light of a pedestrian crossing of some part and the light of a lane that can get to or from that same part are green at the same time.
Now, Sagheer is monitoring the configuration of the traffic lights. Your task is to help him detect whether an accident is possible.

Input
The input consists of four lines with each line describing a road part given in a counter-clockwise order.
Each line contains four integers l, s, r, p — for the left, straight, right and pedestrian lights, respectively. The possible values are 0 for red light and 1 for green light.

Output
On a single line, print "YES" if an accident is possible, and "NO" otherwise.

Note
In the first example, some accidents are possible because cars of part 1 can hit pedestrians of parts 1 and 4. Also, cars of parts 2 and 3 can hit pedestrians of part 4.
In the second example, no car can pass the pedestrian crossing of part 4 which is the only green pedestrian light. So, no accident can occur.


---

## 817A (rating 1200)
**Title:** Treasure Hunt
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Captain Bill the Hummingbird and his crew recieved an interesting challenge offer. Some stranger gave them a map, potion of teleportation and said that only this potion might help them to reach the treasure.
Bottle with potion has two values x and y written on it. These values define four moves which can be performed using the potion:
[img]
[img]
[img]
[img]

Map shows that the position of Captain Bill the Hummingbird is (x_1, y_1) and the position of the treasure is (x_2, y_2).
You task is to tell Captain Bill the Hummingbird whether he should accept this challenge or decline. If it is possible for Captain to reach the treasure using the potion then output "YES", otherwise "NO" (without quotes).
The potion can be used infinite amount of times.

Input
The first line contains four integer numbers x_1, y_1, x_2, y_2 ( - 10^(5) ≤ x_1, y_1, x_2, y_2 ≤ 10^(5)) — positions of Captain Bill the Hummingbird and treasure respectively.
The second line contains two integer numbers x, y (1 ≤ x, y ≤ 10^(5)) — values on the potion bottle.

Output
Print "YES" if it is possible for Captain to reach the treasure using the potion, otherwise print "NO" (without quotes).

Note
In the first example there exists such sequence of moves:
[img] — the first type of move
[img] — the third type of move


---

## 828A (rating 1200)
**Title:** Restaurant Tables
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In a small restaurant there are a tables for one person and b tables for two persons.
It it known that n groups of people come today, each consisting of one or two people.
If a group consist of one person, it is seated at a vacant one-seater table. If there are none of them, it is seated at a vacant two-seater table. If there are none of them, it is seated at a two-seater table occupied by single person. If there are still none of them, the restaurant denies service to this group.
If a group consist of two people, it is seated at a vacant two-seater table. If there are none of them, the restaurant denies service to this group.
You are given a chronological order of groups coming. You are to determine the total number of people the restaurant denies service to.

Input
The first line contains three integers n, a and b (1 ≤ n ≤ 2·10^(5), 1 ≤ a, b ≤ 2·10^(5)) — the number of groups coming to the restaurant, the number of one-seater and the number of two-seater tables.
The second line contains a sequence of integers t_1, t_2, ..., t_n (1 ≤ t_i ≤ 2) — the description of clients in chronological order. If t_i is equal to one, then the i-th group consists of one person, otherwise the i-th group consists of two people.

Output
Print the total number of people the restaurant denies service to.

Note
In the first example the first group consists of one person, it is seated at a vacant one-seater table. The next group occupies a whole two-seater table. The third group consists of one person, it occupies one place at the remaining two-seater table. The fourth group consists of one person, he is seated at the remaining seat at the two-seater table. Thus, all clients are served.
In the second example the first group consists of one person, it is seated at the vacant one-seater table. The next group consists of one person, it occupies one place at the two-seater table. It's impossible to seat the next group of two people, so the restaurant denies service to them. The fourth group consists of one person, he is seated at the remaining seat at the two-seater table. Thus, the restaurant denies service to 2 clients.


---

## 842A (rating 1200)
**Title:** Kirill And The Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Kirill plays a new computer game. He came to the potion store where he can buy any potion. Each potion is characterized by two integers — amount of experience and cost. The efficiency of a potion is the ratio of the amount of experience to the cost. Efficiency may be a non-integer number.
For each two integer numbers a and b such that l ≤ a ≤ r and x ≤ b ≤ y there is a potion with experience a and cost b in the store (that is, there are (r - l + 1)·(y - x + 1) potions).
Kirill wants to buy a potion which has efficiency k. Will he be able to do this?

Input
First string contains five integer numbers l, r, x, y, k (1 ≤ l ≤ r ≤ 10^(7), 1 ≤ x ≤ y ≤ 10^(7), 1 ≤ k ≤ 10^(7)).

Output
Print "YES" without quotes if a potion with efficiency exactly k can be bought in the store and "NO" without quotes otherwise.
You can output each of the letters in any register.


---

## 854B (rating 1200)
**Title:** Maxim Buys an Apartment
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Maxim wants to buy an apartment in a new house at Line Avenue of Metropolis. The house has n apartments that are numbered from 1 to n and are arranged in a row. Two apartments are adjacent if their indices differ by 1. Some of the apartments can already be inhabited, others are available for sale.
Maxim often visits his neighbors, so apartment is good for him if it is available for sale and there is at least one already inhabited apartment adjacent to it. Maxim knows that there are exactly k already inhabited apartments, but he doesn't know their indices yet.
Find out what could be the minimum possible and the maximum possible number of apartments that are good for Maxim.

Input
The only line of the input contains two integers: n and k (1 ≤ n ≤ 10^(9), 0 ≤ k ≤ n).

Output
Print the minimum possible and the maximum possible number of apartments good for Maxim.

Note
In the sample test, the number of good apartments could be minimum possible if, for example, apartments with indices 1, 2 and 3 were inhabited. In this case only apartment 4 is good. The maximum possible number could be, for example, if apartments with indices 1, 3 and 5 were inhabited. In this case all other apartments: 2, 4 and 6 are good.


---

## 870B (rating 1200)
**Title:** Maximum of Maximums of Minimums
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array a_1, a_2, ..., a_n consisting of n integers, and an integer k. You have to split the array into exactly k non-empty subsegments. You'll then compute the minimum integer on each subsegment, and take the maximum integer over the k obtained minimums. What is the maximum possible integer you can get?
Definitions of subsegment and array splitting are given in notes.

Input
The first line contains two integers n and k (1 ≤ k ≤ n ≤ 10^(5)) — the size of the array a and the number of subsegments you have to split the array to.
The second line contains n integers a_1, a_2, ..., a_n ( - 10^(9) ≤ a_i ≤ 10^(9)).

Output
Print single integer — the maximum possible integer you can get if you split the array into k non-empty subsegments and take maximum of minimums on the subsegments.

Note
A subsegment [l, r] (l ≤ r) of array a is the sequence a_l, a_l + 1, ..., a_r.
Splitting of array a of n elements into k subsegments [l_1, r_1], [l_2, r_2], ..., [l_k, r_k] (l_1 = 1, r_k = n, l_i = r_i - 1 + 1 for all i > 1) is k sequences (a_l_1, ..., a_r_1), ..., (a_l_k, ..., a_r_k).
In the first example you should split the array into subsegments [1, 4] and [5, 5] that results in sequences (1, 2, 3, 4) and (5). The minimums are min(1, 2, 3, 4) = 1 and min(5) = 5. The resulting maximum is max(1, 5) = 5. It is obvious that you can't reach greater result.
In the second example the only option you have is to split the array into one subsegment [1, 5], that results in one sequence ( - 4, - 5, - 3, - 2, - 1). The only minimum is min( - 4, - 5, - 3, - 2, - 1) = - 5. The resulting maximum is - 5.


---

## 875A (rating 1200)
**Title:** Classroom Watch
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Eighth-grader Vova is on duty today in the class. After classes, he went into the office to wash the board, and found on it the number n. He asked what is this number and the teacher of mathematics Inna Petrovna answered Vova that n is the answer to the arithmetic task for first-graders. In the textbook, a certain positive integer x was given. The task was to add x to the sum of the digits of the number x written in decimal numeral system.
Since the number n on the board was small, Vova quickly guessed which x could be in the textbook. Now he wants to get a program which will search for arbitrary values of the number n for all suitable values of x or determine that such x does not exist. Write such a program for Vova.

Input
The first line contains integer n (1 ≤ n ≤ 10^(9)).

Output
In the first line print one integer k — number of different values of x satisfying the condition.
In next k lines print these values in ascending order.

Note
In the first test case x = 15 there is only one variant: 15 + 1 + 5 = 21.
In the second test case there are no such x.


---

## 879B (rating 1200)
**Title:** Table Tennis
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

n people are standing in a line to play table tennis. At first, the first two players in the line play a game. Then the loser goes to the end of the line, and the winner plays with the next person from the line, and so on. They play until someone wins k games in a row. This player becomes the winner.
For each of the participants, you know the power to play table tennis, and for all players these values are different. In a game the player with greater power always wins. Determine who will be the winner.

Input
The first line contains two integers: n and k (2 ≤ n ≤ 500, 2 ≤ k ≤ 10^(12)) — the number of people and the number of wins.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ n) — powers of the player. It's guaranteed that this line contains a valid permutation, i.e. all a_i are distinct.

Output
Output a single integer — power of the winner.

Note
Games in the second sample:
3 plays with 1. 3 wins. 1 goes to the end of the line.
3 plays with 2. 3 wins. He wins twice in a row. He becomes the winner.


---

## 892B (rating 1200)
**Title:** Wrath
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Hands that shed innocent blood!
There are n guilty people in a line, the i-th of them holds a claw with length L_i. The bell rings and every person kills some of people in front of him. All people kill others at the same time. Namely, the i-th person kills the j-th person if and only if j < i and j ≥ i - L_i.
You are given lengths of the claws. You need to find the total number of alive people after the bell rings.

Input
The first line contains one integer n (1 ≤ n ≤ 10^(6)) — the number of guilty people.
Second line contains n space-separated integers L_1, L_2, ..., L_n (0 ≤ L_i ≤ 10^(9)), where L_i is the length of the i-th person's claw.

Output
Print one integer — the total number of alive people after the bell rings.

Note
In first sample the last person kills everyone in front of him.


---

## 895A (rating 1200)
**Title:** Pizza Separation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Students Vasya and Petya are studying at the BSU (Byteland State University). At one of the breaks they decided to order a pizza. In this problem pizza is a circle of some radius. The pizza was delivered already cut into n pieces. The i-th piece is a sector of angle equal to a_i. Vasya and Petya want to divide all pieces of pizza into two continuous sectors in such way that the difference between angles of these sectors is minimal. Sector angle is sum of angles of all pieces in it. Pay attention, that one of sectors can be empty.

Input
The first line contains one integer n (1 ≤ n ≤ 360) — the number of pieces into which the delivered pizza was cut.
The second line contains n integers a_i (1 ≤ a_i ≤ 360) — the angles of the sectors into which the pizza was cut. The sum of all a_i is 360.

Output
Print one integer — the minimal difference between angles of sectors that will go to Vasya and Petya.

Note
In first sample Vasya can take 1 and 2 pieces, Petya can take 3 and 4 pieces. Then the answer is |(90 + 90) - (90 + 90)| = 0.
In third sample there is only one piece of pizza that can be taken by only one from Vasya and Petya. So the answer is |360 - 0| = 360.
In fourth sample Vasya can take 1 and 4 pieces, then Petya will take 2 and 3 pieces. So the answer is |(170 + 10) - (30 + 150)| = 0.
Picture explaning fourth sample:
[img]
Both red and green sectors consist of two adjacent pieces of pizza. So Vasya can take green sector, then Petya will take red sector.


---

## 899B (rating 1200)
**Title:** Months and Years
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Everybody in Russia uses Gregorian calendar. In this calendar there are 31 days in January, 28 or 29 days in February (depending on whether the year is leap or not), 31 days in March, 30 days in April, 31 days in May, 30 in June, 31 in July, 31 in August, 30 in September, 31 in October, 30 in November, 31 in December.
A year is leap in one of two cases: either its number is divisible by 4, but not divisible by 100, or is divisible by 400. For example, the following years are leap: 2000, 2004, but years 1900 and 2018 are not leap.
In this problem you are given n (1 ≤ n ≤ 24) integers a_1, a_2, ..., a_n, and you have to check if these integers could be durations in days of n consecutive months, according to Gregorian calendar. Note that these months could belong to several consecutive years. In other words, check if there is a month in some year, such that its duration is a_1 days, duration of the next month is a_2 days, and so on.

Input
The first line contains single integer n (1 ≤ n ≤ 24) — the number of integers.
The second line contains n integers a_1, a_2, ..., a_n (28 ≤ a_i ≤ 31) — the numbers you are to check.

Output
If there are several consecutive months that fit the sequence, print "YES" (without quotes). Otherwise, print "NO" (without quotes).
You can print each letter in arbitrary case (small or large).

Note
In the first example the integers can denote months July, August, September and October.
In the second example the answer is no, because there are no two consecutive months each having 30 days.
In the third example the months are: February (leap year) — March — April – May — June.
In the fourth example the number of days in the second month is 28, so this is February. March follows February and has 31 days, but not 30, so the answer is NO.
In the fifth example the months are: December — January — February (non-leap year).


---

## 902B (rating 1200)
**Title:** Coloring a Tree
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a rooted tree with n vertices. The vertices are numbered from 1 to n, the root is the vertex number 1.
Each vertex has a color, let's denote the color of vertex v by c_v. Initially c_v = 0.
You have to color the tree into the given colors using the smallest possible number of steps. On each step you can choose a vertex v and a color x, and then color all vectices in the subtree of v (including v itself) in color x. In other words, for every vertex u, such that the path from root to u passes through v, set c_u = x.
It is guaranteed that you have to color each vertex in a color different from 0.
You can learn what a rooted tree is using the link: https://en.wikipedia.org/wiki/Tree_(graph_theory).

Input
The first line contains a single integer n (2 ≤ n ≤ 10^(4)) — the number of vertices in the tree.
The second line contains n - 1 integers p_2, p_3, ..., p_n (1 ≤ p_i < i), where p_i means that there is an edge between vertices i and p_i.
The third line contains n integers c_1, c_2, ..., c_n (1 ≤ c_i ≤ n), where c_i is the color you should color the i-th vertex into.
It is guaranteed that the given graph is a tree.

Output
Print a single integer — the minimum number of steps you have to perform to color the tree into given colors.

Note
The tree from the first sample is shown on the picture (numbers are vetices' indices):
[img]
On first step we color all vertices in the subtree of vertex 1 into color 2 (numbers are colors):
[img]
On seond step we color all vertices in the subtree of vertex 5 into color 1:
[img]
On third step we color all vertices in the subtree of vertex 2 into color 1:
[img]
The tree from the second sample is shown on the picture (numbers are vetices' indices):
[img]
On first step we color all vertices in the subtree of vertex 1 into color 3 (numbers are colors):
[img]
On second step we color all vertices in the subtree of vertex 3 into color 1:
[img]
On third step we color all vertices in the subtree of vertex 6 into color 2:
[img]
On fourth step we color all vertices in the subtree of vertex 4 into color 1:
[img]
On fith step we color all vertices in the subtree of vertex 7 into color 3:
[img]


---

## 903B (rating 1200)
**Title:** The Modcrab
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vova is again playing some computer game, now an RPG. In the game Vova's character received a quest: to slay the fearsome monster called Modcrab.
After two hours of playing the game Vova has tracked the monster and analyzed its tactics. The Modcrab has h_2 health points and an attack power of a_2. Knowing that, Vova has decided to buy a lot of strong healing potions and to prepare for battle.
Vova's character has h_1 health points and an attack power of a_1. Also he has a large supply of healing potions, each of which increases his current amount of health points by c_1 when Vova drinks a potion. All potions are identical to each other. It is guaranteed that c_1 > a_2.
The battle consists of multiple phases. In the beginning of each phase, Vova can either attack the monster (thus reducing its health by a_1) or drink a healing potion (it increases Vova's health by c_1; Vova's health can exceed h_1). Then, if the battle is not over yet, the Modcrab attacks Vova, reducing his health by a_2. The battle ends when Vova's (or Modcrab's) health drops to 0 or lower. It is possible that the battle ends in a middle of a phase after Vova's attack.
Of course, Vova wants to win the fight. But also he wants to do it as fast as possible. So he wants to make up a strategy that will allow him to win the fight after the minimum possible number of phases.
Help Vova to make up a strategy! You may assume that Vova never runs out of healing potions, and that he can always win.

Input
The first line contains three integers h_1, a_1, c_1 (1 ≤ h_1, a_1 ≤ 100, 2 ≤ c_1 ≤ 100) — Vova's health, Vova's attack power and the healing power of a potion.
The second line contains two integers h_2, a_2 (1 ≤ h_2 ≤ 100, 1 ≤ a_2 < c_1) — the Modcrab's health and his attack power.

Output
In the first line print one integer n denoting the minimum number of phases required to win the battle.
Then print n lines. i-th line must be equal to HEAL if Vova drinks a potion in i-th phase, or STRIKE if he attacks the Modcrab.
The strategy must be valid: Vova's character must not be defeated before slaying the Modcrab, and the monster's health must be 0 or lower after Vova's last action.
If there are multiple optimal solutions, print any of them.

Note
In the first example Vova's character must heal before or after his first attack. Otherwise his health will drop to zero in 2 phases while he needs 3 strikes to win.
In the second example no healing needed, two strikes are enough to get monster to zero health and win with 6 health left.


---

## 903C (rating 1200)
**Title:** Boxes Packing
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Mishka has got n empty boxes. For every i (1 ≤ i ≤ n), i-th box is a cube with side length a_i.
Mishka can put a box i into another box j if the following conditions are met:
i-th box is not put into another box;
j-th box doesn't contain any other boxes;
box i is smaller than box j (a_i < a_j).

Mishka can put boxes into each other an arbitrary number of times. He wants to minimize the number of visible boxes. A box is called visible iff it is not put into some another box.
Help Mishka to determine the minimum possible number of visible boxes!

Input
The first line contains one integer n (1 ≤ n ≤ 5000) — the number of boxes Mishka has got.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)), where a_i is the side length of i-th box.

Output
Print the minimum possible number of visible boxes.

Note
In the first example it is possible to put box 1 into box 2, and 2 into 3.
In the second example Mishka can put box 2 into box 3, and box 4 into box 1.


---

## 908B (rating 1200)
**Title:** New Year and Buggy Bot
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Bob programmed a robot to navigate through a 2d maze.
The maze has some obstacles. Empty cells are denoted by the character '.', where obstacles are denoted by '#'.
There is a single robot in the maze. Its start position is denoted with the character 'S'. This position has no obstacle in it. There is also a single exit in the maze. Its position is denoted with the character 'E'. This position has no obstacle in it.
The robot can only move up, left, right, or down.
When Bob programmed the robot, he wrote down a string of digits consisting of the digits 0 to 3, inclusive. He intended for each digit to correspond to a distinct direction, and the robot would follow the directions in order to reach the exit. Unfortunately, he forgot to actually assign the directions to digits.
The robot will choose some random mapping of digits to distinct directions. The robot will map distinct digits to distinct directions. The robot will then follow the instructions according to the given string in order and chosen mapping. If an instruction would lead the robot to go off the edge of the maze or hit an obstacle, the robot will crash and break down. If the robot reaches the exit at any point, then the robot will stop following any further instructions.
Bob is having trouble debugging his robot, so he would like to determine the number of mappings of digits to directions that would lead the robot to the exit.

Input
The first line of input will contain two integers n and m (2 ≤ n, m ≤ 50), denoting the dimensions of the maze.
The next n lines will contain exactly m characters each, denoting the maze.
Each character of the maze will be '.', '#', 'S', or 'E'.
There will be exactly one 'S' and exactly one 'E' in the maze.
The last line will contain a single string s (1 ≤ |s| ≤ 100) — the instructions given to the robot. Each character of s is a digit from 0 to 3.

Output
Print a single integer, the number of mappings of digits to directions that will lead the robot to the exit.

Note
For the first sample, the only valid mapping is [img], where D is down, L is left, U is up, R is right.


---

## 911B (rating 1200)
**Title:** Two Cakes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

It's New Year's Eve soon, so Ivan decided it's high time he started setting the table. Ivan has bought two cakes and cut them into pieces: the first cake has been cut into a pieces, and the second one — into b pieces.
Ivan knows that there will be n people at the celebration (including himself), so Ivan has set n plates for the cakes. Now he is thinking about how to distribute the cakes between the plates. Ivan wants to do it in such a way that all following conditions are met:
Each piece of each cake is put on some plate;
Each plate contains at least one piece of cake;
No plate contains pieces of both cakes.

To make his guests happy, Ivan wants to distribute the cakes in such a way that the minimum number of pieces on the plate is maximized. Formally, Ivan wants to know the maximum possible number x such that he can distribute the cakes according to the aforementioned conditions, and each plate will contain at least x pieces of cake.
Help Ivan to calculate this number x!

Input
The first line contains three integers n, a and b (1 ≤ a, b ≤ 100, 2 ≤ n ≤ a + b) — the number of plates, the number of pieces of the first cake, and the number of pieces of the second cake, respectively.

Output
Print the maximum possible number x such that Ivan can distribute the cake in such a way that each plate will contain at least x pieces of cake.

Note
In the first example there is only one way to distribute cakes to plates, all of them will have 1 cake on it.
In the second example you can have two plates with 3 and 4 pieces of the first cake and two plates both with 5 pieces of the second cake. Minimal number of pieces is 3.


---

## 913B (rating 1200)
**Title:** Christmas Spruce
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Consider a rooted tree. A rooted tree has one special vertex called the root. All edges are directed from the root. Vertex u is called a child of vertex v and vertex v is called a parent of vertex u if there exists a directed edge from v to u. A vertex is called a leaf if it doesn't have children and has a parent.
Let's call a rooted tree a spruce if its every non-leaf vertex has at least 3 leaf children. You are given a rooted tree, check whether it's a spruce.
The definition of a rooted tree can be found here.

Input
The first line contains one integer n — the number of vertices in the tree (3 ≤ n ≤ 1 000). Each of the next n - 1 lines contains one integer p_i (1 ≤ i ≤ n - 1) — the index of the parent of the i + 1-th vertex (1 ≤ p_i ≤ i).
Vertex 1 is the root. It's guaranteed that the root has at least 2 children.

Output
Print "Yes" if the tree is a spruce and "No" otherwise.

Note
The first example:
[img]
The second example:
[img]
It is not a spruce, because the non-leaf vertex 1 has only 2 leaf children.
The third example:
[img]


---

## 914B (rating 1200)
**Title:** Conan and Agasa play a Card Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Edogawa Conan got tired of solving cases, and invited his friend, Professor Agasa, over. They decided to play a game of cards. Conan has n cards, and the i-th card has a number a_i written on it.
They take turns playing, starting with Conan. In each turn, the player chooses a card and removes it. Also, he removes all cards having a number strictly lesser than the number on the chosen card. Formally, if the player chooses the i-th card, he removes that card and removes the j-th card for all j such that a_j < a_i.
A player loses if he cannot make a move on his turn, that is, he loses if there are no cards left. Predict the outcome of the game, assuming both players play optimally.

Input
The first line contains an integer n (1 ≤ n ≤ 10^(5)) — the number of cards Conan has.
The next line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)), where a_i is the number on the i-th card.

Output
If Conan wins, print "Conan" (without quotes), otherwise print "Agasa" (without quotes).

Note
In the first example, Conan can just choose the card having number 7 on it and hence remove all the cards. After that, there are no cards left on Agasa's turn.
In the second example, no matter which card Conan chooses, there will be one one card left, which Agasa can choose. After that, there are no cards left when it becomes Conan's turn again.


---

## 920B (rating 1200)
**Title:** Tea Queue
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently n students from city S moved to city P to attend a programming camp.
They moved there by train. In the evening, all students in the train decided that they want to drink some tea. Of course, no two people can use the same teapot simultaneously, so the students had to form a queue to get their tea.
i-th student comes to the end of the queue at the beginning of l_i-th second. If there are multiple students coming to the queue in the same moment, then the student with greater index comes after the student with lesser index. Students in the queue behave as follows: if there is nobody in the queue before the student, then he uses the teapot for exactly one second and leaves the queue with his tea; otherwise the student waits for the people before him to get their tea. If at the beginning of r_i-th second student i still cannot get his tea (there is someone before him in the queue), then he leaves the queue without getting any tea.
For each student determine the second he will use the teapot and get his tea (if he actually gets it).

Input
The first line contains one integer t — the number of test cases to solve (1 ≤ t ≤ 1000).
Then t test cases follow. The first line of each test case contains one integer n (1 ≤ n ≤ 1000) — the number of students.
Then n lines follow. Each line contains two integer l_i, r_i (1 ≤ l_i ≤ r_i ≤ 5000) — the second i-th student comes to the end of the queue, and the second he leaves the queue if he still cannot get his tea.
It is guaranteed that for every [img] condition l_i - 1 ≤ l_i holds.
The sum of n over all test cases doesn't exceed 1000.
Note that in hacks you have to set t = 1.

Output
For each test case print n integers. i-th of them must be equal to the second when i-th student gets his tea, or 0 if he leaves without tea.

Note
The example contains 2 tests:
During 1-st second, students 1 and 2 come to the queue, and student 1 gets his tea. Student 2 gets his tea during 2-nd second.
During 1-st second, students 1 and 2 come to the queue, student 1 gets his tea, and student 2 leaves without tea. During 2-nd second, student 3 comes and gets his tea.


---

## 928A (rating 1200)
**Title:** Login Verification
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

When registering in a social network, users are allowed to create their own convenient login to make it easier to share contacts, print it on business cards, etc.
Login is an arbitrary sequence of lower and uppercase latin letters, digits and underline symbols («_»). However, in order to decrease the number of frauds and user-inattention related issues, it is prohibited to register a login if it is similar with an already existing login. More precisely, two logins s and t are considered similar if we can transform s to t via a sequence of operations of the following types:
transform lowercase letters to uppercase and vice versa;
change letter «O» (uppercase latin letter) to digit «0» and vice versa;
change digit «1» (one) to any letter among «l» (lowercase latin «L»), «I» (uppercase latin «i») and vice versa, or change one of these letters to other.

For example, logins «Codeforces» and «codef0rces» as well as «OO0OOO00O0OOO0O00OOO0OO_lol» and «OO0OOO0O00OOO0O00OO0OOO_1oI» are considered similar whereas «Codeforces» and «Code_forces» are not.
You're given a list of existing logins with no two similar amonst and a newly created user login. Check whether this new login is similar with any of the existing ones.

Input
The first line contains a non-empty string s consisting of lower and uppercase latin letters, digits and underline symbols («_») with length not exceeding 50 — the login itself.
The second line contains a single integer n (1 ≤ n ≤ 1 000) — the number of existing logins.
The next n lines describe the existing logins, following the same constraints as the user login (refer to the first line of the input). It's guaranteed that no two existing logins are similar.

Output
Print «Yes» (without quotes), if user can register via this login, i.e. none of the existing logins is similar with it.
Otherwise print «No» (without quotes).

Note
In the second sample case the user wants to create a login consisting of three zeros. It's impossible due to collision with the third among the existing.
In the third sample case the new login is similar with the second one.


---

## 931B (rating 1200)
**Title:** World Cup
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The last stage of Football World Cup is played using the play-off system.
There are n teams left in this stage, they are enumerated from 1 to n. Several rounds are held, in each round the remaining teams are sorted in the order of their ids, then the first in this order plays with the second, the third — with the fourth, the fifth — with the sixth, and so on. It is guaranteed that in each round there is even number of teams. The winner of each game advances to the next round, the loser is eliminated from the tournament, there are no draws. In the last round there is the only game with two remaining teams: the round is called the Final, the winner is called the champion, and the tournament is over.
Arkady wants his two favorite teams to play in the Final. Unfortunately, the team ids are already determined, and it may happen that it is impossible for teams to meet in the Final, because they are to meet in some earlier stage, if they are strong enough. Determine, in which round the teams with ids a and b can meet.

Input
The only line contains three integers n, a and b (2 ≤ n ≤ 256, 1 ≤ a, b ≤ n) — the total number of teams, and the ids of the teams that Arkady is interested in.
It is guaranteed that n is such that in each round an even number of team advance, and that a and b are not equal.

Output
In the only line print "Final!" (without quotes), if teams a and b can meet in the Final.
Otherwise, print a single integer — the number of the round in which teams a and b can meet. The round are enumerated from 1.

Note
In the first example teams 1 and 2 meet in the first round.
In the second example teams 2 and 6 can only meet in the third round, which is the Final, if they win all their opponents in earlier rounds.
In the third example the teams with ids 7 and 5 can meet in the second round, if they win their opponents in the first round.


---

## 934B (rating 1200)
**Title:** A Prosperous Lot
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Apart from Nian, there is a daemon named Sui, which terrifies children and causes them to become sick. Parents give their children money wrapped in red packets and put them under the pillow, so that when Sui tries to approach them, it will be driven away by the fairies inside.
Big Banban is hesitating over the amount of money to give out. He considers loops to be lucky since it symbolizes unity and harmony.
He would like to find a positive integer n not greater than 10^(18), such that there are exactly k loops in the decimal representation of n, or determine that such n does not exist.
A loop is a planar area enclosed by lines in the digits' decimal representation written in Arabic numerals. For example, there is one loop in digit 4, two loops in 8 and no loops in 5. Refer to the figure below for all exact forms.
[img]
Input
The first and only line contains an integer k (1 ≤ k ≤ 10^(6)) — the desired number of loops.

Output
Output an integer — if no such n exists, output -1; otherwise output any such n. In the latter case, your output should be a positive decimal integer not exceeding 10^(18).


---

## 940A (rating 1200)
**Title:** Points on the line
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

We've got no test cases. A big olympiad is coming up. But the problemsetters' number one priority should be adding another problem to the round.
The diameter of a multiset of points on the line is the largest distance between two points from this set. For example, the diameter of the multiset {1, 3, 2, 1} is 2.
Diameter of multiset consisting of one point is 0.
You are given n points on the line. What is the minimum number of points you have to remove, so that the diameter of the multiset of the remaining points will not exceed d?

Input
The first line contains two integers n and d (1 ≤ n ≤ 100, 0 ≤ d ≤ 100) — the amount of points and the maximum allowed diameter respectively.
The second line contains n space separated integers (1 ≤ x_i ≤ 100) — the coordinates of the points.

Output
Output a single integer — the minimum number of points you have to remove.

Note
In the first test case the optimal strategy is to remove the point with coordinate 4. The remaining points will have coordinates 1 and 2, so the diameter will be equal to 2 - 1 = 1.
In the second test case the diameter is equal to 0, so its is unnecessary to remove any points.
In the third test case the optimal strategy is to remove points with coordinates 1, 9 and 10. The remaining points will have coordinates 3, 4 and 6, so the diameter will be equal to 6 - 3 = 3.


---

## 958C1 (rating 1200)
**Title:** Encryption (easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Rebel spy Heidi has just obtained the plans for the Death Star from the Empire and, now on her way to safety, she is trying to break the encryption of the plans (of course they are encrypted – the Empire may be evil, but it is not stupid!). The encryption has several levels of security, and here is how the first one looks.
Heidi is presented with a screen that shows her a sequence of integers A and a positive integer p. She knows that the encryption code is a single number S, which is defined as follows:
Define the score of X to be the sum of the elements of X modulo p.
Heidi is given a sequence A that consists of N integers, and also given an integer p. She needs to split A into 2 parts such that:
Each part contains at least 1 element of A, and each part consists of contiguous elements of A.
The two parts do not overlap.
The total sum S of the scores of those two parts is maximized. This is the encryption code.

Output the sum S, which is the encryption code.

Input
The first line of the input contains two space-separated integer N and p (2 ≤ N ≤ 100 000, 2 ≤ p ≤ 10 000) – the number of elements in A, and the modulo for computing scores, respectively.
The second line contains N space-separated integers which are the elements of A. Each integer is from the interval [1, 1 000 000].

Output
Output the number S as described in the problem statement.

Note
In the first example, the score is maximized if the input sequence is split into two parts as (3, 4), (7, 2). It gives the total score of [img].
In the second example, the score is maximized if the first part consists of the first three elements, and the second part consists of the rest. Then, the score is [img].


---

## 959B (rating 1200)
**Title:** Mahmoud and Ehab and the message
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mahmoud wants to send a message to his friend Ehab. Their language consists of n words numbered from 1 to n. Some words have the same meaning so there are k groups of words such that all the words in some group have the same meaning.
Mahmoud knows that the i-th word can be sent with cost a_i. For each word in his message, Mahmoud can either replace it with another word of the same meaning or leave it as it is. Can you help Mahmoud determine the minimum cost of sending the message?
The cost of sending the message is the sum of the costs of sending every word in it.

Input
The first line of input contains integers n, k and m (1 ≤ k ≤ n ≤ 10^(5), 1 ≤ m ≤ 10^(5)) — the number of words in their language, the number of groups of words, and the number of words in Mahmoud's message respectively.
The second line contains n strings consisting of lowercase English letters of length not exceeding 20 which represent the words. It's guaranteed that the words are distinct.
The third line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)) where a_i is the cost of sending the i-th word.
The next k lines describe the groups of words of same meaning. The next k lines each start with an integer x (1 ≤ x ≤ n) which means that there are x words in this group, followed by x integers which represent the indices of words in this group. It's guaranteed that each word appears in exactly one group.
The next line contains m space-separated words which represent Mahmoud's message. Each of these words appears in the list of language's words.

Output
The only line should contain the minimum cost to send the message after replacing some words (maybe none) with some words of the same meaning.

Note
In the first sample, Mahmoud should replace the word "second" with the word "loser" because it has less cost so the cost will be 100+1+5+1=107.
In the second sample, Mahmoud shouldn't do any replacement so the cost will be 100+1+5+10=116.


---

## 960A (rating 1200)
**Title:** Check the string
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A has a string consisting of some number of lowercase English letters 'a'. He gives it to his friend B who appends some number of letters 'b' to the end of this string. Since both A and B like the characters 'a' and 'b', they have made sure that at this point, at least one 'a' and one 'b' exist in the string.
B now gives this string to C and he appends some number of letters 'c' to the end of the string. However, since C is a good friend of A and B, the number of letters 'c' he appends is equal to the number of 'a' or to the number of 'b' in the string. It is also possible that the number of letters 'c' equals both to the number of letters 'a' and to the number of letters 'b' at the same time.
You have a string in your hands, and you want to check if it is possible to obtain the string in this way or not. If it is possible to obtain the string, print "YES", otherwise print "NO" (without the quotes).

Input
The first and only line consists of a string $S$ ($ 1 \le |S| \le 5\,000 $). It is guaranteed that the string will only consist of the lowercase English letters 'a', 'b', 'c'.

Output
Print "YES" or "NO", according to the condition.

Note
Consider first example: the number of 'c' is equal to the number of 'a'.
Consider second example: although the number of 'c' is equal to the number of the 'b', the order is not correct.
Consider third example: the number of 'c' is equal to the number of 'b'.


---

## 961B (rating 1200)
**Title:** Lecture Sleep
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Your friend Mishka and you attend a calculus lecture. Lecture lasts n minutes. Lecturer tells a_i theorems during the i-th minute.
Mishka is really interested in calculus, though it is so hard to stay awake for all the time of lecture. You are given an array t of Mishka's behavior. If Mishka is asleep during the i-th minute of the lecture then t_i will be equal to 0, otherwise it will be equal to 1. When Mishka is awake he writes down all the theorems he is being told — a_i during the i-th minute. Otherwise he writes nothing.
You know some secret technique to keep Mishka awake for k minutes straight. However you can use it only once. You can start using it at the beginning of any minute between 1 and n - k + 1. If you use it on some minute i then Mishka will be awake during minutes j such that [img] and will write down all the theorems lecturer tells.
You task is to calculate the maximum number of theorems Mishka will be able to write down if you use your technique only once to wake him up.

Input
The first line of the input contains two integer numbers n and k (1 ≤ k ≤ n ≤ 10^(5)) — the duration of the lecture in minutes and the number of minutes you can keep Mishka awake.
The second line of the input contains n integer numbers a_1, a_2, ... a_n (1 ≤ a_i ≤ 10^(4)) — the number of theorems lecturer tells during the i-th minute.
The third line of the input contains n integer numbers t_1, t_2, ... t_n (0 ≤ t_i ≤ 1) — type of Mishka's behavior at the i-th minute of the lecture.

Output
Print only one integer — the maximum number of theorems Mishka will be able to write down if you use your technique only once to wake him up.

Note
In the sample case the better way is to use the secret technique at the beginning of the third minute. Then the number of theorems Mishka will be able to write down will be equal to 16.


---

## 977C (rating 1200)
**Title:** Less or Equal
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence of integers of length $n$ and integer number $k$. You should print any integer number $x$ in the range of $[1; 10^9]$ (i.e. $1 \le x \le 10^9$) such that exactly $k$ elements of given sequence are less than or equal to $x$.
Note that the sequence can contain equal elements.
If there is no such $x$, print "-1" (without quotes).

Input
The first line of the input contains integer numbers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$, $0 \le k \le n$). The second line of the input contains $n$ integer numbers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the sequence itself.

Output
Print any integer number $x$ from range $[1; 10^9]$ such that exactly $k$ elements of given sequence is less or equal to $x$.
If there is no such $x$, print "-1" (without quotes).

Note
In the first example $5$ is also a valid answer because the elements with indices $[1, 3, 4, 6]$ is less than or equal to $5$ and obviously less than or equal to $6$.
In the second example you cannot choose any number that only $2$ elements of the given sequence will be less than or equal to this number because $3$ elements of the given sequence will be also less than or equal to this number.


---

## 982A (rating 1200)
**Title:** Row
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You're given a row with $n$ chairs. We call a seating of people "maximal" if the two following conditions hold:
There are no neighbors adjacent to anyone seated.
It's impossible to seat one more person without violating the first rule.

The seating is given as a string consisting of zeros and ones ($0$ means that the corresponding seat is empty, $1$ — occupied). The goal is to determine whether this seating is "maximal".
Note that the first and last seats are not adjacent (if $n \ne 2$).

Input
The first line contains a single integer $n$ ($1 \leq n \leq 1000$) — the number of chairs.
The next line contains a string of $n$ characters, each of them is either zero or one, describing the seating.

Output
Output "Yes" (without quotation marks) if the seating is "maximal". Otherwise print "No".
You are allowed to print letters in whatever case you'd like (uppercase or lowercase).

Note
In sample case one the given seating is maximal.
In sample case two the person at chair three has a neighbour to the right.
In sample case three it is possible to seat yet another person into chair three.


---

## 985B (rating 1200)
**Title:** Switches and Lamps
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given n switches and m lamps. The i-th switch turns on some subset of the lamps. This information is given as the matrix a consisting of n rows and m columns where a_i, j = 1 if the i-th switch turns on the j-th lamp and a_i, j = 0 if the i-th switch is not connected to the j-th lamp.
Initially all m lamps are turned off.
Switches change state only from "off" to "on". It means that if you press two or more switches connected to the same lamp then the lamp will be turned on after any of this switches is pressed and will remain its state even if any switch connected to this lamp is pressed afterwards.
It is guaranteed that if you push all n switches then all m lamps will be turned on.
Your think that you have too many switches and you would like to ignore one of them.
Your task is to say if there exists such a switch that if you will ignore (not use) it but press all the other n - 1 switches then all the m lamps will be turned on.

Input
The first line of the input contains two integers n and m (1 ≤ n, m ≤ 2000) — the number of the switches and the number of the lamps.
The following n lines contain m characters each. The character a_i, j is equal to '1' if the i-th switch turns on the j-th lamp and '0' otherwise.
It is guaranteed that if you press all n switches all m lamps will be turned on.

Output
Print "YES" if there is a switch that if you will ignore it and press all the other n - 1 switches then all m lamps will be turned on. Print "NO" if there is no such switch.


---

## 989B (rating 1200)
**Title:** A Tide of Riverscape
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Walking along a riverside, Mino silently takes a note of something."Time," Mino thinks aloud.
"What?"
"Time and tide wait for no man," explains Mino. "My name, taken from the river, always reminds me of this."
"And what are you recording?"
"You see it, tide. Everything has its own period, and I think I've figured out this one," says Mino with confidence.
Doubtfully, Kanno peeks at Mino's records.

The records are expressed as a string $s$ of characters '0', '1' and '.', where '0' denotes a low tide, '1' denotes a high tide, and '.' denotes an unknown one (either high or low).
You are to help Mino determine whether it's possible that after replacing each '.' independently with '0' or '1', a given integer $p$ is not a period of the resulting string. In case the answer is yes, please also show such a replacement to Mino.
In this problem, a positive integer $p$ is considered a period of string $s$, if for all $1 \leq i \leq \lvert s \rvert - p$, the $i$-th and $(i + p)$-th characters of $s$ are the same. Here $\lvert s \rvert$ is the length of $s$.

Input
The first line contains two space-separated integers $n$ and $p$ ($1 \leq p \leq n \leq 2000$) — the length of the given string and the supposed period, respectively.
The second line contains a string $s$ of $n$ characters — Mino's records. $s$ only contains characters '0', '1' and '.', and contains at least one '.' character.

Output
Output one line — if it's possible that $p$ is not a period of the resulting string, output any one of such strings; otherwise output "No" (without quotes, you can print letters in any case (upper or lower)).

Note
In the first example, $7$ is not a period of the resulting string because the $1$-st and $8$-th characters of it are different.
In the second example, $6$ is not a period of the resulting string because the $4$-th and $10$-th characters of it are different.
In the third example, $9$ is always a period because the only constraint that the first and last characters are the same is already satisfied.
Note that there are multiple acceptable answers for the first two examples, you can print any of them.


---

## 990B (rating 1200)
**Title:** Micro-World
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a Petri dish with bacteria and you are preparing to dive into the harsh micro-world. But, unfortunately, you don't have any microscope nearby, so you can't watch them.
You know that you have $n$ bacteria in the Petri dish and size of the $i$-th bacteria is $a_i$. Also you know intergalactic positive integer constant $K$.
The $i$-th bacteria can swallow the $j$-th bacteria if and only if $a_i \gt a_j$ and $a_i \le a_j + K$. The $j$-th bacteria disappear, but the $i$-th bacteria doesn't change its size. The bacteria can perform multiple swallows. On each swallow operation any bacteria $i$ can swallow any bacteria $j$ if $a_i \gt a_j$ and $a_i \le a_j + K$. The swallow operations go one after another.
For example, the sequence of bacteria sizes $a=[101, 53, 42, 102, 101, 55, 54]$ and $K=1$. The one of possible sequences of swallows is: $[101, 53, 42, 102, \underline{101}, 55, 54]$ $\to$ $[101, \underline{53}, 42, 102, 55, 54]$ $\to$ $[\underline{101}, 42, 102, 55, 54]$ $\to$ $[42, 102, 55, \underline{54}]$ $\to$ $[42, 102, 55]$. In total there are $3$ bacteria remained in the Petri dish.
Since you don't have a microscope, you can only guess, what the minimal possible number of bacteria can remain in your Petri dish when you finally will find any microscope.

Input
The first line contains two space separated positive integers $n$ and $K$ ($1 \le n \le 2 \cdot 10^5$, $1 \le K \le 10^6$) — number of bacteria and intergalactic constant $K$.
The second line contains $n$ space separated integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — sizes of bacteria you have.

Output
Print the only integer — minimal possible number of bacteria can remain.

Note
The first example is clarified in the problem statement.
In the second example an optimal possible sequence of swallows is: $[20, 15, 10, 15, \underline{20}, 25]$ $\to$ $[20, 15, 10, \underline{15}, 25]$ $\to$ $[20, 15, \underline{10}, 25]$ $\to$ $[20, \underline{15}, 25]$ $\to$ $[\underline{20}, 25]$ $\to$ $[25]$.
In the third example no bacteria can swallow any other bacteria.


---

## 998B (rating 1200)
**Title:** Cutting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are a lot of things which could be cut — trees, paper, "the rope". In this problem you are going to cut a sequence of integers.
There is a sequence of integers, which contains the equal number of even and odd numbers. Given a limited budget, you need to make maximum possible number of cuts such that each resulting segment will have the same number of odd and even integers.
Cuts separate a sequence to continuous (contiguous) segments. You may think about each cut as a break between two adjacent elements in a sequence. So after cutting each element belongs to exactly one segment. Say, $[4, 1, 2, 3, 4, 5, 4, 4, 5, 5]$ $\to$ two cuts $\to$ $[4, 1 | 2, 3, 4, 5 | 4, 4, 5, 5]$. On each segment the number of even elements should be equal to the number of odd elements.
The cost of the cut between $x$ and $y$ numbers is $|x - y|$ bitcoins. Find the maximum possible number of cuts that can be made while spending no more than $B$ bitcoins.

Input
First line of the input contains an integer $n$ ($2 \le n \le 100$) and an integer $B$ ($1 \le B \le 100$) — the number of elements in the sequence and the number of bitcoins you have.
Second line contains $n$ integers: $a_1$, $a_2$, ..., $a_n$ ($1 \le a_i \le 100$) — elements of the sequence, which contains the equal number of even and odd numbers

Output
Print the maximum possible number of cuts which can be made while spending no more than $B$ bitcoins.

Note
In the first sample the optimal answer is to split sequence between $2$ and $5$. Price of this cut is equal to $3$ bitcoins.
In the second sample it is not possible to make even one cut even with unlimited number of bitcoins.
In the third sample the sequence should be cut between $2$ and $3$, and between $4$ and $5$. The total price of the cuts is $1 + 1 = 2$ bitcoins.


---

## 999C (rating 1200)
**Title:** Alphabetic Removals
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ consisting of $n$ lowercase Latin letters. Polycarp wants to remove exactly $k$ characters ($k \le n$) from the string $s$. Polycarp uses the following algorithm $k$ times:
if there is at least one letter 'a', remove the leftmost occurrence and stop the algorithm, otherwise go to next item;
if there is at least one letter 'b', remove the leftmost occurrence and stop the algorithm, otherwise go to next item;
...
remove the leftmost occurrence of the letter 'z' and stop the algorithm.

This algorithm removes a single letter from the string. Polycarp performs this algorithm exactly $k$ times, thus removing exactly $k$ characters.
Help Polycarp find the resulting string.

Input
The first line of input contains two integers $n$ and $k$ ($1 \le k \le n \le 4 \cdot 10^5$) — the length of the string and the number of letters Polycarp will remove.
The second line contains the string $s$ consisting of $n$ lowercase Latin letters.

Output
Print the string that will be obtained from $s$ after Polycarp removes exactly $k$ letters using the above algorithm $k$ times.
If the resulting string is empty, print nothing. It is allowed to print nothing or an empty line (line break).


---

## 1000A (rating 1200)
**Title:** Codehorses T-shirts
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Codehorses has just hosted the second Codehorses Cup. This year, the same as the previous one, organizers are giving T-shirts for the winners.
The valid sizes of T-shirts are either "M" or from $0$ to $3$ "X" followed by "S" or "L". For example, sizes "M", "XXS", "L", "XXXL" are valid and "XM", "Z", "XXXXL" are not.
There are $n$ winners to the cup for both the previous year and the current year. Ksenia has a list with the T-shirt sizes printed for the last year cup and is yet to send the new list to the printing office.
Organizers want to distribute the prizes as soon as possible, so now Ksenia is required not to write the whole list from the scratch but just make some changes to the list of the previous year. In one second she can choose arbitrary position in any word and replace its character with some uppercase Latin letter. Ksenia can't remove or add letters in any of the words.
What is the minimal number of seconds Ksenia is required to spend to change the last year list to the current one?
The lists are unordered. That means, two lists are considered equal if and only if the number of occurrences of any string is the same in both lists.

Input
The first line contains one integer $n$ ($1 \le n \le 100$) — the number of T-shirts.
The $i$-th of the next $n$ lines contains $a_i$ — the size of the $i$-th T-shirt of the list for the previous year.
The $i$-th of the next $n$ lines contains $b_i$ — the size of the $i$-th T-shirt of the list for the current year.
It is guaranteed that all the sizes in the input are valid. It is also guaranteed that Ksenia can produce list $b$ from the list $a$.

Output
Print the minimal number of seconds Ksenia is required to spend to change the last year list to the current one. If the lists are already equal, print 0.

Note
In the first example Ksenia can replace "M" with "S" and "S" in one of the occurrences of "XS" with "L".
In the second example Ksenia should replace "L" in "XXXL" with "S".
In the third example lists are equal.


---

## 1001H (rating 1200)
**Title:** Oracle for f(x) = parity of the number of 1s in x
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Implement a quantum oracle on N qubits which implements the following function: [img], i.e., the value of the function is 1 if x has odd number of 1s, and 0 otherwise.

Input
You have to implement an operation which takes the following inputs:
an array of qubits x (input register),
a qubit y (output qubit).

The operation doesn't have an output; the "output" of your solution is the state in which it left the qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (x : Qubit[], y : Qubit) : ()
{
body
{
// your code here
}
}
}


---

## 1002D1 (rating 1200)
**Title:** Oracle for f(x) = b * x mod 2
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Implement a quantum oracle on N qubits which implements the following function: [img], where [img] (a vector of N integers, each of which can be 0 or 1).
For an explanation on how this type of quantum oracles works, see Introduction to quantum oracles.
You have to implement an operation which takes the following inputs:
an array of N qubits x in arbitrary state (input register), 1 ≤ N ≤ 8,
a qubit y in arbitrary state (output qubit),
an array of N integers b, representing the vector [img]. Each element of b will be 0 or 1.

The operation doesn't have an output; its "output" is the state in which it leaves the qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (x : Qubit[], y : Qubit, b : Int[]) : ()
{
body
{
// your code here
}
}
}


---

## 1006B (rating 1200)
**Title:** Polycarp's Practice
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is practicing his problem solving skill. He has a list of $n$ problems with difficulties $a_1, a_2, \dots, a_n$, respectively. His plan is to practice for exactly $k$ days. Each day he has to solve at least one problem from his list. Polycarp solves the problems in the order they are given in his list, he cannot skip any problem from his list. He has to solve all $n$ problems in exactly $k$ days.
Thus, each day Polycarp solves a contiguous sequence of (consecutive) problems from the start of the list. He can't skip problems or solve them multiple times. As a result, in $k$ days he will solve all the $n$ problems.
The profit of the $j$-th day of Polycarp's practice is the maximum among all the difficulties of problems Polycarp solves during the $j$-th day (i.e. if he solves problems with indices from $l$ to $r$ during a day, then the profit of the day is $\max\limits_{l \le i \le r}a_i$). The total profit of his practice is the sum of the profits over all $k$ days of his practice.
You want to help Polycarp to get the maximum possible total profit over all valid ways to solve problems. Your task is to distribute all $n$ problems between $k$ days satisfying the conditions above in such a way, that the total profit is maximum.
For example, if $n = 8, k = 3$ and $a = [5, 4, 2, 6, 5, 1, 9, 2]$, one of the possible distributions with maximum total profit is: $[5, 4, 2], [6, 5], [1, 9, 2]$. Here the total profit equals $5 + 6 + 9 = 20$.

Input
The first line of the input contains two integers $n$ and $k$ ($1 \le k \le n \le 2000$) — the number of problems and the number of days, respectively.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 2000$) — difficulties of problems in Polycarp's list, in the order they are placed in the list (i.e. in the order Polycarp will solve them).

Output
In the first line of the output print the maximum possible total profit.
In the second line print exactly $k$ positive integers $t_1, t_2, \dots, t_k$ ($t_1 + t_2 + \dots + t_k$ must equal $n$), where $t_j$ means the number of problems Polycarp will solve during the $j$-th day in order to achieve the maximum possible total profit of his practice.
If there are many possible answers, you may print any of them.

Note
The first example is described in the problem statement.
In the second example there is only one possible distribution.
In the third example the best answer is to distribute problems in the following way: $[1, 2000], [2000, 2]$. The total profit of this distribution is $2000 + 2000 = 4000$.


---

## 1006C (rating 1200)
**Title:** Three Parts of the Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $d_1, d_2, \dots, d_n$ consisting of $n$ integer numbers.
Your task is to split this array into three parts (some of which may be empty) in such a way that each element of the array belongs to exactly one of the three parts, and each of the parts forms a consecutive contiguous subsegment (possibly, empty) of the original array.
Let the sum of elements of the first part be $sum_1$, the sum of elements of the second part be $sum_2$ and the sum of elements of the third part be $sum_3$. Among all possible ways to split the array you have to choose a way such that $sum_1 = sum_3$ and $sum_1$ is maximum possible.
More formally, if the first part of the array contains $a$ elements, the second part of the array contains $b$ elements and the third part contains $c$ elements, then:
$$sum_1 = \sum\limits_{1 \le i \le a}d_i,$$ $$sum_2 = \sum\limits_{a + 1 \le i \le a + b}d_i,$$ $$sum_3 = \sum\limits_{a + b + 1 \le i \le a + b + c}d_i.$$
The sum of an empty array is $0$.
Your task is to find a way to split the array such that $sum_1 = sum_3$ and $sum_1$ is maximum possible.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in the array $d$.
The second line of the input contains $n$ integers $d_1, d_2, \dots, d_n$ ($1 \le d_i \le 10^9$) — the elements of the array $d$.

Output
Print a single integer — the maximum possible value of $sum_1$, considering that the condition $sum_1 = sum_3$ must be met.
Obviously, at least one valid way to split the array exists (use $a=c=0$ and $b=n$).

Note
In the first example there is only one possible splitting which maximizes $sum_1$: $[1, 3, 1], [~], [1, 4]$.
In the second example the only way to have $sum_1=4$ is: $[1, 3], [2, 1], [4]$.
In the third example there is only one way to split the array: $[~], [4, 1, 2], [~]$.


---

## 1011B (rating 1200)
**Title:** Planning The Expedition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Natasha is planning an expedition to Mars for $n$ people. One of the important tasks is to provide food for each participant.
The warehouse has $m$ daily food packages. Each package has some food type $a_i$.
Each participant must eat exactly one food package each day. Due to extreme loads, each participant must eat the same food type throughout the expedition. Different participants may eat different (or the same) types of food.
Formally, for each participant $j$ Natasha should select his food type $b_j$ and each day $j$-th participant will eat one food package of type $b_j$. The values $b_j$ for different participants may be different.
What is the maximum possible number of days the expedition can last, following the requirements above?

Input
The first line contains two integers $n$ and $m$ ($1 \le n \le 100$, $1 \le m \le 100$) — the number of the expedition participants and the number of the daily food packages available.
The second line contains sequence of integers $a_1, a_2, \dots, a_m$ ($1 \le a_i \le 100$), where $a_i$ is the type of $i$-th food package.

Output
Print the single integer — the number of days the expedition can last. If it is not possible to plan the expedition for even one day, print 0.

Note
In the first example, Natasha can assign type $1$ food to the first participant, the same type $1$ to the second, type $5$ to the third and type $2$ to the fourth. In this case, the expedition can last for $2$ days, since each participant can get two food packages of his food type (there will be used $4$ packages of type $1$, two packages of type $2$ and two packages of type $5$).
In the second example, there are $100$ participants and only $1$ food package. In this case, the expedition can't last even $1$ day.


---

## 1013B (rating 1200)
**Title:** And
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is an array with n elements a_1, a_2, ..., a_n and the number x.
In one operation you can select some i (1 ≤ i ≤ n) and replace element a_i with a_i & x, where & denotes the bitwise and operation.
You want the array to have at least two equal elements after applying some operations (possibly, none). In other words, there should be at least two distinct indices i ≠ j such that a_i = a_j. Determine whether it is possible to achieve and, if possible, the minimal number of operations to apply.

Input
The first line contains integers n and x (2 ≤ n ≤ 100 000, 1 ≤ x ≤ 100 000), number of elements in the array and the number to and with.
The second line contains n integers a_i (1 ≤ a_i ≤ 100 000), the elements of the array.

Output
Print a single integer denoting the minimal number of operations to do, or -1, if it is impossible.

Note
In the first example one can apply the operation to the last element of the array. That replaces 7 with 3, so we achieve the goal in one move.
In the second example the array already has two equal elements.
In the third example applying the operation won't change the array at all, so it is impossible to make some pair of elements equal.


---

## 1015B (rating 1200)
**Title:** Obtaining the String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two strings $s$ and $t$. Both strings have length $n$ and consist of lowercase Latin letters. The characters in the strings are numbered from $1$ to $n$.
You can successively perform the following move any number of times (possibly, zero):
swap any two adjacent (neighboring) characters of $s$ (i.e. for any $i = \{1, 2, \dots, n - 1\}$ you can swap $s_i$ and $s_{i + 1})$.

You can't apply a move to the string $t$. The moves are applied to the string $s$ one after another.
Your task is to obtain the string $t$ from the string $s$. Find any way to do it with at most $10^4$ such moves.
You do not have to minimize the number of moves, just find any sequence of moves of length $10^4$ or less to transform $s$ into $t$.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 50$) — the length of strings $s$ and $t$.
The second line of the input contains the string $s$ consisting of $n$ lowercase Latin letters.
The third line of the input contains the string $t$ consisting of $n$ lowercase Latin letters.

Output
If it is impossible to obtain the string $t$ using moves, print "-1".
Otherwise in the first line print one integer $k$ — the number of moves to transform $s$ to $t$. Note that $k$ must be an integer number between $0$ and $10^4$ inclusive.
In the second line print $k$ integers $c_j$ ($1 \le c_j \lt n$), where $c_j$ means that on the $j$-th move you swap characters $s_{c_j}$ and $s_{c_j + 1}$.
If you do not need to apply any moves, print a single integer $0$ in the first line and either leave the second line empty or do not print it at all.

Note
In the first example the string $s$ changes as follows: "abcdef" $\rightarrow$ "abdcef" $\rightarrow$ "abdcfe" $\rightarrow$ "abdfce" $\rightarrow$ "abdfec".
In the second example there is no way to transform the string $s$ into the string $t$ through any allowed moves.


---

## 1017B (rating 1200)
**Title:** The Bits
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Rudolf is on his way to the castle. Before getting into the castle, the security staff asked him a question:
Given two binary numbers $a$ and $b$ of length $n$. How many different ways of swapping two digits in $a$ (only in $a$, not $b$) so that bitwise OR of these two numbers will be changed? In other words, let $c$ be the bitwise OR of $a$ and $b$, you need to find the number of ways of swapping two bits in $a$ so that bitwise OR will not be equal to $c$.
Note that binary numbers can contain leading zeros so that length of each number is exactly $n$.
Bitwise OR is a binary operation. A result is a binary number which contains a one in each digit if there is a one in at least one of the two numbers. For example, $01010_2$ OR $10011_2$ = $11011_2$.
Well, to your surprise, you are not Rudolf, and you don't need to help him$\ldots$ You are the security staff! Please find the number of ways of swapping two bits in $a$ so that bitwise OR will be changed.

Input
The first line contains one integer $n$ ($2\leq n\leq 10^5$) — the number of bits in each number.
The second line contains a binary number $a$ of length $n$.
The third line contains a binary number $b$ of length $n$.

Output
Print the number of ways to swap two bits in $a$ so that bitwise OR will be changed.

Note
In the first sample, you can swap bits that have indexes $(1, 4)$, $(2, 3)$, $(3, 4)$, and $(3, 5)$.
In the second example, you can swap bits that have indexes $(1, 2)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, $(3, 5)$, and $(3, 6)$.


---

## 1023A (rating 1200)
**Title:** Single Wildcard Pattern Matching
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two strings $s$ and $t$. The string $s$ consists of lowercase Latin letters and at most one wildcard character '*', the string $t$ consists only of lowercase Latin letters. The length of the string $s$ equals $n$, the length of the string $t$ equals $m$.
The wildcard character '*' in the string $s$ (if any) can be replaced with an arbitrary sequence (possibly empty) of lowercase Latin letters. No other character of $s$ can be replaced with anything. If it is possible to replace a wildcard character '*' in $s$ to obtain a string $t$, then the string $t$ matches the pattern $s$.
For example, if $s=$"aba*aba" then the following strings match it "abaaba", "abacaba" and "abazzzaba", but the following strings do not match: "ababa", "abcaaba", "codeforces", "aba1aba", "aba?aba".
If the given string $t$ matches the given string $s$, print "YES", otherwise print "NO".

Input
The first line contains two integers $n$ and $m$ ($1 \le n, m \le 2 \cdot 10^5$) — the length of the string $s$ and the length of the string $t$, respectively.
The second line contains string $s$ of length $n$, which consists of lowercase Latin letters and at most one wildcard character '*'.
The third line contains string $t$ of length $m$, which consists only of lowercase Latin letters.

Output
Print "YES" (without quotes), if you can obtain the string $t$ from the string $s$. Otherwise print "NO" (without quotes).

Note
In the first example a wildcard character '*' can be replaced with a string "force". So the string $s$ after this replacement is "codeforces" and the answer is "YES".
In the second example a wildcard character '*' can be replaced with an empty string. So the string $s$ after this replacement is "vkcup" and the answer is "YES".
There is no wildcard character '*' in the third example and the strings "v" and "k" are different so the answer is "NO".
In the fourth example there is no such replacement of a wildcard character '*' that you can obtain the string $t$ so the answer is "NO".


---

## 1023C (rating 1200)
**Title:** Bracket Subsequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A bracket sequence is a string containing only characters "(" and ")". A regular bracket sequence is a bracket sequence that can be transformed into a correct arithmetic expression by inserting characters "1" and "+" between the original characters of the sequence. For example, bracket sequences "()()" and "(())" are regular (the resulting expressions are: "(1)+(1)" and "((1+1)+1)"), and ")(", "(" and ")" are not.
Subsequence is a sequence that can be derived from another sequence by deleting some elements without changing the order of the remaining elements.
You are given a regular bracket sequence $s$ and an integer number $k$. Your task is to find a regular bracket sequence of length exactly $k$ such that it is also a subsequence of $s$.
It is guaranteed that such sequence always exists.

Input
The first line contains two integers $n$ and $k$ ($2 \le k \le n \le 2 \cdot 10^5$, both $n$ and $k$ are even) — the length of $s$ and the length of the sequence you are asked to find.
The second line is a string $s$ — regular bracket sequence of length $n$.

Output
Print a single string — a regular bracket sequence of length exactly $k$ such that it is also a subsequence of $s$.
It is guaranteed that such sequence always exists.


---

## 1027B (rating 1200)
**Title:** Numbers on the Chessboard
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a chessboard of size $n \times n$. It is filled with numbers from $1$ to $n^2$ in the following way: the first $\lceil \frac{n^2}{2} \rceil$ numbers from $1$ to $\lceil \frac{n^2}{2} \rceil$ are written in the cells with even sum of coordinates from left to right from top to bottom. The rest $n^2 - \lceil \frac{n^2}{2} \rceil$ numbers from $\lceil \frac{n^2}{2} \rceil + 1$ to $n^2$ are written in the cells with odd sum of coordinates from left to right from top to bottom. The operation $\lceil\frac{x}{y}\rceil$ means division $x$ by $y$ rounded up.
For example, the left board on the following picture is the chessboard which is given for $n=4$ and the right board is the chessboard which is given for $n=5$.
[img] You are given $q$ queries. The $i$-th query is described as a pair $x_i, y_i$. The answer to the $i$-th query is the number written in the cell $x_i, y_i$ ($x_i$ is the row, $y_i$ is the column). Rows and columns are numbered from $1$ to $n$.

Input
The first line contains two integers $n$ and $q$ ($1 \le n \le 10^9$, $1 \le q \le 10^5$) — the size of the board and the number of queries.
The next $q$ lines contain two integers each. The $i$-th line contains two integers $x_i, y_i$ ($1 \le x_i, y_i \le n$) — description of the $i$-th query.

Output
For each query from $1$ to $q$ print the answer to this query. The answer to the $i$-th query is the number written in the cell $x_i, y_i$ ($x_i$ is the row, $y_i$ is the column). Rows and columns are numbered from $1$ to $n$. Queries are numbered from $1$ to $q$ in order of the input.

Note
Answers to the queries from examples are on the board in the picture from the problem statement.


---

## 1028B (rating 1200)
**Title:** Unnatural Conditions
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let $s(x)$ be sum of digits in decimal representation of positive integer $x$. Given two integers $n$ and $m$, find some positive integers $a$ and $b$ such that
$s(a) \ge n$,
$s(b) \ge n$,
$s(a + b) \le m$.

Input
The only line of input contain two integers $n$ and $m$ ($1 \le n, m \le 1129$).

Output
Print two lines, one for decimal representation of $a$ and one for decimal representation of $b$. Both numbers must not contain leading zeros and must have length no more than $2230$.

Note
In the first sample, we have $n = 6$ and $m = 5$. One valid solution is $a = 6$, $b = 7$. Indeed, we have $s(a) = 6 \ge n$ and $s(b) = 7 \ge n$, and also $s(a + b) = s(13) = 4 \le m$.


---

## 1029B (rating 1200)
**Title:** Creating the Contest
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a problemset consisting of $n$ problems. The difficulty of the $i$-th problem is $a_i$. It is guaranteed that all difficulties are distinct and are given in the increasing order.
You have to assemble the contest which consists of some problems of the given problemset. In other words, the contest you have to assemble should be a subset of problems (not necessary consecutive) of the given problemset. There is only one condition that should be satisfied: for each problem but the hardest one (the problem with the maximum difficulty) there should be a problem with the difficulty greater than the difficulty of this problem but not greater than twice the difficulty of this problem. In other words, let $a_{i_1}, a_{i_2}, \dots, a_{i_p}$ be the difficulties of the selected problems in increasing order. Then for each $j$ from $1$ to $p-1$ $a_{i_{j + 1}} \le a_{i_j} \cdot 2$ should hold. It means that the contest consisting of only one problem is always valid.
Among all contests satisfying the condition above you have to assemble one with the maximum number of problems. Your task is to find this number of problems.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of problems in the problemset.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — difficulties of the problems. It is guaranteed that difficulties of the problems are distinct and are given in the increasing order.

Output
Print a single integer — maximum number of problems in the contest satisfying the condition in the problem statement.

Note
Description of the first example: there are $10$ valid contests consisting of $1$ problem, $10$ valid contests consisting of $2$ problems ($[1, 2], [5, 6], [5, 7], [5, 10], [6, 7], [6, 10], [7, 10], [21, 23], [21, 24], [23, 24]$), $5$ valid contests consisting of $3$ problems ($[5, 6, 7], [5, 6, 10], [5, 7, 10], [6, 7, 10], [21, 23, 24]$) and a single valid contest consisting of $4$ problems ($[5, 6, 7, 10]$).
In the second example all the valid contests consist of $1$ problem.
In the third example are two contests consisting of $3$ problems: $[4, 7, 12]$ and $[100, 150, 199]$.


---

## 1032B (rating 1200)
**Title:** Personalized Cup
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

At many competitions that have a word «cup» in its official name the winner is presented with an actual cup. This time the organizers of one unusual programming competition have decided to please the winner even more and to add a nameplate to the cup with the handle of the winner.
The nameplate is to be rectangular and the text on it will be printed as a table of several rows and columns. Having some measurements done, the organizers have found out that the number $a$ of rows cannot be greater than $5$ while the number $b$ of columns cannot exceed $20$. Every cell of the table will contain either an asterisk («*») or a letter of user's handle.
Furthermore, the organizers want the rows of the table to be uniform, which means that the number of asterisks used in different rows should differ by at most one (i.e. you can't have two asterisks in the first row and none in the second). The main goal, however, is to obtain the winner's handle precisely when reading the table from top to bottom and from left to right in every row (skipping asterisks).
The organizers want for the nameplate to have as few rows as possible and among all valid tables with the minimum number of rows they want to choose the one that has the minimum number of columns.
The winner is not yet determined so your task is to write a program that, given a certain handle, generates the necessary table.

Input
The only line contains one string $s$ ($1 \le |s| \le 100$), comprised of uppercase and lowercase Latin letters, — the handle of the winner.

Output
In the first line output the minimum number $a$ of rows in the table and the minimum number $b$ of columns in an optimal table with rows.
The following $a$ lines should contain $b$ characters each — any valid table.


---

## 1042B (rating 1200)
**Title:** Vitamins
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Berland shop sells $n$ kinds of juices. Each juice has its price $c_i$. Each juice includes some set of vitamins in it. There are three types of vitamins: vitamin "A", vitamin "B" and vitamin "C". Each juice can contain one, two or all three types of vitamins in it.
Petya knows that he needs all three types of vitamins to stay healthy. What is the minimum total price of juices that Petya has to buy to obtain all three vitamins? Petya obtains some vitamin if he buys at least one juice containing it and drinks it.

Input
The first line contains a single integer $n$ $(1 \le n \le 1\,000)$ — the number of juices.
Each of the next $n$ lines contains an integer $c_i$ $(1 \le c_i \le 100\,000)$ and a string $s_i$ — the price of the $i$-th juice and the vitamins it contains. String $s_i$ contains from $1$ to $3$ characters, and the only possible characters are "A", "B" and "C". It is guaranteed that each letter appears no more than once in each string $s_i$. The order of letters in strings $s_i$ is arbitrary.

Output
Print -1 if there is no way to obtain all three vitamins. Otherwise print the minimum total price of juices that Petya has to buy to obtain all three vitamins.

Note
In the first example Petya buys the first, the second and the fourth juice. He spends $5 + 6 + 4 = 15$ and obtains all three vitamins. He can also buy just the third juice and obtain three vitamins, but its cost is $16$, which isn't optimal.
In the second example Petya can't obtain all three vitamins, as no juice contains vitamin "C".


---

## 1043B (rating 1200)
**Title:** Lost Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Bajtek, known for his unusual gifts, recently got an integer array $x_0, x_1, \ldots, x_{k-1}$.
Unfortunately, after a huge array-party with his extraordinary friends, he realized that he'd lost it. After hours spent on searching for a new toy, Bajtek found on the arrays producer's website another array $a$ of length $n + 1$. As a formal description of $a$ says, $a_0 = 0$ and for all other $i$ ($1 \le i \le n$) $a_i = x_{(i-1)\bmod k} + a_{i-1}$, where $p \bmod q$ denotes the remainder of division $p$ by $q$.
For example, if the $x = [1, 2, 3]$ and $n = 5$, then:
$a_0 = 0$,
$a_1 = x_{0\bmod 3}+a_0=x_0+0=1$,
$a_2 = x_{1\bmod 3}+a_1=x_1+1=3$,
$a_3 = x_{2\bmod 3}+a_2=x_2+3=6$,
$a_4 = x_{3\bmod 3}+a_3=x_0+6=7$,
$a_5 = x_{4\bmod 3}+a_4=x_1+7=9$.

So, if the $x = [1, 2, 3]$ and $n = 5$, then $a = [0, 1, 3, 6, 7, 9]$.
Now the boy hopes that he will be able to restore $x$ from $a$! Knowing that $1 \le k \le n$, help him and find all possible values of $k$ — possible lengths of the lost array.

Input
The first line contains exactly one integer $n$ ($1 \le n \le 1000$) — the length of the array $a$, excluding the element $a_0$.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^6$).
Note that $a_0$ is always $0$ and is not given in the input.

Output
The first line of the output should contain one integer $l$ denoting the number of correct lengths of the lost array.
The second line of the output should contain $l$ integers — possible lengths of the lost array in increasing order.

Note
In the first example, any $k$ is suitable, since $a$ is an arithmetic progression.
Possible arrays $x$:
$[1]$
$[1, 1]$
$[1, 1, 1]$
$[1, 1, 1, 1]$
$[1, 1, 1, 1, 1]$

In the second example, Bajtek's array can have three or five elements.
Possible arrays $x$:
$[1, 2, 2]$
$[1, 2, 2, 1, 2]$

For example, $k = 4$ is bad, since it leads to $6 + x_0 = 8$ and $0 + x_0 = 1$, which is an obvious contradiction.
In the third example, only $k = n$ is good.
Array $[1, 4, -2]$ satisfies the requirements.
Note that $x_i$ may be negative.


---

## 1051A (rating 1200)
**Title:** Vasya And Password
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya came up with a password to register for EatForces — a string $s$. The password in EatForces should be a string, consisting of lowercase and uppercase Latin letters and digits.
But since EatForces takes care of the security of its users, user passwords must contain at least one digit, at least one uppercase Latin letter and at least one lowercase Latin letter. For example, the passwords "abaCABA12", "Z7q" and "3R24m" are valid, and the passwords "qwerty", "qwerty12345" and "Password" are not.
A substring of string $s$ is a string $x = s_l s_{l + 1} \dots s_{l + len - 1} (1 \le l \le |s|, 0 \le len \le |s| - l + 1)$. $len$ is the length of the substring. Note that the empty string is also considered a substring of $s$, it has the length $0$.
Vasya's password, however, may come too weak for the security settings of EatForces. He likes his password, so he wants to replace some its substring with another string of the same length in order to satisfy the above conditions. This operation should be performed exactly once, and the chosen string should have the minimal possible length.
Note that the length of $s$ should not change after the replacement of the substring, and the string itself should contain only lowercase and uppercase Latin letters and digits.

Input
The first line contains a single integer $T$ ($1 \le T \le 100$) — the number of testcases.
Each of the next $T$ lines contains the initial password $s~(3 \le |s| \le 100)$, consisting of lowercase and uppercase Latin letters and digits.
Only $T = 1$ is allowed for hacks.

Output
For each testcase print a renewed password, which corresponds to given conditions.
The length of the replaced substring is calculated as following: write down all the changed positions. If there are none, then the length is $0$. Otherwise the length is the difference between the first and the last changed position plus one. For example, the length of the changed substring between the passwords "abcdef" $\rightarrow$ "a7cdEf" is $4$, because the changed positions are $2$ and $5$, thus $(5 - 2) + 1 = 4$.
It is guaranteed that such a password always exists.
If there are several suitable passwords — output any of them.

Note
In the first example Vasya's password lacks a digit, he replaces substring "C" with "4" and gets password "abcD4E". That means, he changed the substring of length 1.
In the second example Vasya's password is ok from the beginning, and nothing has to be changed. That is the same as replacing the empty substring with another empty substring (length 0).


---

## 1064B (rating 1200)
**Title:** Equations of Mathematical Magic
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Colossal! — exclaimed Hawk-nose. — A programmer! That's exactly what we are looking for.
Arkadi and Boris Strugatsky. Monday starts on Saturday

Reading the book "Equations of Mathematical Magic" Roman Oira-Oira and Cristobal Junta found an interesting equation: $a - (a \oplus x) - x = 0$ for some given $a$, where $\oplus$ stands for a bitwise exclusive or (XOR) of two integers (this operation is denoted as ^ or xor in many modern programming languages). Oira-Oira quickly found some $x$, which is the solution of the equation, but Cristobal Junta decided that Oira-Oira's result is not interesting enough, so he asked his colleague how many non-negative solutions of this equation exist. This task turned out to be too difficult for Oira-Oira, so he asks you to help.

Input
Each test contains several possible values of $a$ and your task is to find the number of equation's solution for each of them. The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of these values.
The following $t$ lines contain the values of parameter $a$, each value is an integer from $0$ to $2^{30} - 1$ inclusive.

Output
For each value of $a$ print exactly one integer — the number of non-negative solutions of the equation for the given value of the parameter. Print answers in the same order as values of $a$ appear in the input.
One can show that the number of solutions is always finite.

Note
Let's define the bitwise exclusive OR (XOR) operation. Given two integers $x$ and $y$, consider their binary representations (possibly with leading zeroes): $x_k \dots x_2 x_1 x_0$ and $y_k \dots y_2 y_1 y_0$. Here, $x_i$ is the $i$-th bit of the number $x$ and $y_i$ is the $i$-th bit of the number $y$. Let $r = x \oplus y$ be the result of the XOR operation of $x$ and $y$. Then $r$ is defined as $r_k \dots r_2 r_1 r_0$ where:
$$ r_i = \left\{ \begin{aligned} 1, ~ \text{if} ~ x_i \ne y_i \\ 0, ~ \text{if} ~ x_i = y_i \end{aligned} \right. $$
For the first value of the parameter, only $x = 0$ is a solution of the equation.
For the second value of the parameter, solutions are $x = 0$ and $x = 2$.


---

## 1068B (rating 1200)
**Title:** LCM
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ivan has number $b$. He is sorting through the numbers $a$ from $1$ to $10^{18}$, and for every $a$ writes $\frac{[a, \,\, b]}{a}$ on blackboard. Here $[a, \,\, b]$ stands for least common multiple of $a$ and $b$. Ivan is very lazy, that's why this task bored him soon. But he is interested in how many different numbers he would write on the board if he would finish the task. Help him to find the quantity of different numbers he would write on the board.

Input
The only line contains one integer — $b$ $(1 \le b \le 10^{10})$.

Output
Print one number — answer for the problem.

Note
In the first example $[a, \,\, 1] = a$, therefore $\frac{[a, \,\, b]}{a}$ is always equal to $1$.
In the second example $[a, \,\, 2]$ can be equal to $a$ or $2 \cdot a$ depending on parity of $a$. $\frac{[a, \,\, b]}{a}$ can be equal to $1$ and $2$.


---

## 1075B (rating 1200)
**Title:** Taxi drivers and Lyft
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Palo Alto is an unusual city because it is an endless coordinate line. It is also known for the office of Lyft Level 5.
Lyft has become so popular so that it is now used by all $m$ taxi drivers in the city, who every day transport the rest of the city residents — $n$ riders.
Each resident (including taxi drivers) of Palo-Alto lives in its unique location (there is no such pair of residents that their coordinates are the same).
The Lyft system is very clever: when a rider calls a taxi, his call does not go to all taxi drivers, but only to the one that is the closest to that person. If there are multiple ones with the same distance, then to taxi driver with a smaller coordinate is selected.
But one morning the taxi drivers wondered: how many riders are there that would call the given taxi driver if they were the first to order a taxi on that day? In other words, you need to find for each taxi driver $i$ the number $a_{i}$ — the number of riders that would call the $i$-th taxi driver when all drivers and riders are at their home?
The taxi driver can neither transport himself nor other taxi drivers.

Input
The first line contains two integers $n$ and $m$ ($1 \le n,m \le 10^5$) — number of riders and taxi drivers.
The second line contains $n + m$ integers $x_1, x_2, \ldots, x_{n+m}$ ($1 \le x_1 \lt x_2 \lt \ldots \lt x_{n+m} \le 10^9$), where $x_i$ is the coordinate where the $i$-th resident lives.
The third line contains $n + m$ integers $t_1, t_2, \ldots, t_{n+m}$ ($0 \le t_i \le 1$). If $t_i = 1$, then the $i$-th resident is a taxi driver, otherwise $t_i = 0$.
It is guaranteed that the number of $i$ such that $t_i = 1$ is equal to $m$.

Output
Print $m$ integers $a_1, a_2, \ldots, a_{m}$, where $a_i$ is the answer for the $i$-th taxi driver. The taxi driver has the number $i$ if among all the taxi drivers he lives in the $i$-th smallest coordinate (see examples for better understanding).

Note
In the first example, we have only one taxi driver, which means an order from any of $n$ riders will go to him.
In the second example, the first taxi driver lives at the point with the coordinate $2$, and the second one lives at the point with the coordinate $6$. Obviously, the nearest taxi driver to the rider who lives on the $3$ coordinate is the first one, and to the rider who lives on the coordinate $5$ is the second one. The rider who lives on the $4$ coordinate has the same distance to the first and the second taxi drivers, but since the first taxi driver has a smaller coordinate, the call from this rider will go to the first taxi driver.
In the third example, we have one rider and the taxi driver nearest to him is the fourth one.


---

## 1076A (rating 1200)
**Title:** Minimizing the String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ consisting of $n$ lowercase Latin letters.
You have to remove at most one (i.e. zero or one) character of this string in such a way that the string you obtain will be lexicographically smallest among all strings that can be obtained using this operation.
String $s = s_1 s_2 \dots s_n$ is lexicographically smaller than string $t = t_1 t_2 \dots t_m$ if $n \lt m$ and $s_1 = t_1, s_2 = t_2, \dots, s_n = t_n$ or there exists a number $p$ such that $p \le min(n, m)$ and $s_1 = t_1, s_2 = t_2, \dots, s_{p-1} = t_{p-1}$ and $s_p \lt t_p$.
For example, "aaa" is smaller than "aaaa", "abb" is smaller than "abc", "pqr" is smaller than "z".

Input
The first line of the input contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of $s$.
The second line of the input contains exactly $n$ lowercase Latin letters — the string $s$.

Output
Print one string — the smallest possible lexicographically string that can be obtained by removing at most one character from the string $s$.

Note
In the first example you can remove any character of $s$ to obtain the string "aa".
In the second example "abca" < "abcd" < "abcda" < "abda" < "acda" < "bcda".


---

## 1076B (rating 1200)
**Title:** Divisor Subtraction
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer number $n$. The following algorithm is applied to it:
if $n = 0$, then end algorithm;
find the smallest prime divisor $d$ of $n$;
subtract $d$ from $n$ and go to step $1$.

Determine the number of subtrations the algorithm will make.

Input
The only line contains a single integer $n$ ($2 \le n \le 10^{10}$).

Output
Print a single integer — the number of subtractions the algorithm will make.

Note
In the first example $5$ is the smallest prime divisor, thus it gets subtracted right away to make a $0$.
In the second example $2$ is the smallest prime divisor at both steps.


---

## 1082A (rating 1200)
**Title:** Vasya and Book
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya is reading a e-book. The file of the book consists of $n$ pages, numbered from $1$ to $n$. The screen is currently displaying the contents of page $x$, and Vasya wants to read the page $y$. There are two buttons on the book which allow Vasya to scroll $d$ pages forwards or backwards (but he cannot scroll outside the book). For example, if the book consists of $10$ pages, and $d = 3$, then from the first page Vasya can scroll to the first or to the fourth page by pressing one of the buttons; from the second page — to the first or to the fifth; from the sixth page — to the third or to the ninth; from the eighth — to the fifth or to the tenth.
Help Vasya to calculate the minimum number of times he needs to press a button to move to page $y$.

Input
The first line contains one integer $t$ ($1 \le t \le 10^3$) — the number of testcases.
Each testcase is denoted by a line containing four integers $n$, $x$, $y$, $d$ ($1\le n, d \le 10^9$, $1 \le x, y \le n$) — the number of pages, the starting page, the desired page, and the number of pages scrolled by pressing one button, respectively.

Output
Print one line for each test.
If Vasya can move from page $x$ to page $y$, print the minimum number of times he needs to press a button to do it. Otherwise print $-1$.

Note
In the first test case the optimal sequence is: $4 \rightarrow 2 \rightarrow 1 \rightarrow 3 \rightarrow 5$.
In the second test case it is possible to get to pages $1$ and $5$.
In the third test case the optimal sequence is: $4 \rightarrow 7 \rightarrow 10 \rightarrow 13 \rightarrow 16 \rightarrow 19$.


---

## 1084B (rating 1200)
**Title:** Kvass and the Fair Nut
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The Fair Nut likes kvass very much. On his birthday parents presented him $n$ kegs of kvass. There are $v_i$ liters of kvass in the $i$-th keg. Each keg has a lever. You can pour your glass by exactly $1$ liter pulling this lever. The Fair Nut likes this drink very much, so he wants to pour his glass by $s$ liters of kvass. But he wants to do it, so kvass level in the least keg is as much as possible.
Help him find out how much kvass can be in the least keg or define it's not possible to pour his glass by $s$ liters of kvass.

Input
The first line contains two integers $n$ and $s$ ($1 \le n \le 10^3$, $1 \le s \le 10^{12}$) — the number of kegs and glass volume.
The second line contains $n$ integers $v_1, v_2, \ldots, v_n$ ($1 \le v_i \le 10^9$) — the volume of $i$-th keg.

Output
If the Fair Nut cannot pour his glass by $s$ liters of kvass, print $-1$. Otherwise, print a single integer — how much kvass in the least keg can be.

Note
In the first example, the answer is $3$, the Fair Nut can take $1$ liter from the first keg and $2$ liters from the third keg. There are $3$ liters of kvass in each keg.
In the second example, the answer is $2$, the Fair Nut can take $3$ liters from the first keg and $1$ liter from the second keg.
In the third example, the Fair Nut can't pour his cup by $7$ liters, so the answer is $-1$.


---

## 1091B (rating 1200)
**Title:** New Year and the Treasure Geolocation
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Bob is a pirate looking for the greatest treasure the world has ever seen. The treasure is located at the point $T$, which coordinates to be found out.
Bob travelled around the world and collected clues of the treasure location at $n$ obelisks. These clues were in an ancient language, and he has only decrypted them at home. Since he does not know which clue belongs to which obelisk, finding the treasure might pose a challenge. Can you help him?
As everyone knows, the world is a two-dimensional plane. The $i$-th obelisk is at integer coordinates $(x_i, y_i)$. The $j$-th clue consists of $2$ integers $(a_j, b_j)$ and belongs to the obelisk $p_j$, where $p$ is some (unknown) permutation on $n$ elements. It means that the treasure is located at $T=(x_{p_j} + a_j, y_{p_j} + b_j)$. This point $T$ is the same for all clues.
In other words, each clue belongs to exactly one of the obelisks, and each obelisk has exactly one clue that belongs to it. A clue represents the vector from the obelisk to the treasure. The clues must be distributed among the obelisks in such a way that they all point to the same position of the treasure.
Your task is to find the coordinates of the treasure. If there are multiple solutions, you may print any of them.
Note that you don't need to find the permutation. Permutations are used only in order to explain the problem.

Input
The first line contains an integer $n$ ($1 \leq n \leq 1000$) — the number of obelisks, that is also equal to the number of clues.
Each of the next $n$ lines contains two integers $x_i$, $y_i$ ($-10^6 \leq x_i, y_i \leq 10^6$) — the coordinates of the $i$-th obelisk. All coordinates are distinct, that is $x_i \neq x_j$ or $y_i \neq y_j$ will be satisfied for every $(i, j)$ such that $i \neq j$.
Each of the next $n$ lines contains two integers $a_i$, $b_i$ ($-2 \cdot 10^6 \leq a_i, b_i \leq 2 \cdot 10^6$) — the direction of the $i$-th clue. All coordinates are distinct, that is $a_i \neq a_j$ or $b_i \neq b_j$ will be satisfied for every $(i, j)$ such that $i \neq j$.
It is guaranteed that there exists a permutation $p$, such that for all $i,j$ it holds $\left(x_{p_i} + a_i, y_{p_i} + b_i\right) = \left(x_{p_j} + a_j, y_{p_j} + b_j\right)$.

Output
Output a single line containing two integers $T_x, T_y$ — the coordinates of the treasure.
If there are multiple answers, you may print any of them.

Note
As $n = 2$, we can consider all permutations on two elements.
If $p = [1, 2]$, then the obelisk $(2, 5)$ holds the clue $(7, -2)$, which means that the treasure is hidden at $(9, 3)$. The second obelisk $(-6, 4)$ would give the clue $(-1,-3)$ and the treasure at $(-7, 1)$. However, both obelisks must give the same location, hence this is clearly not the correct permutation.
If the hidden permutation is $[2, 1]$, then the first clue belongs to the second obelisk and the second clue belongs to the first obelisk. Hence $(-6, 4) + (7, -2) = (2,5) + (-1,-3) = (1, 2)$, so $T = (1,2)$ is the location of the treasure.
[img] In the second sample, the hidden permutation is $[2, 3, 4, 1]$.


---

## 1097B (rating 1200)
**Title:** Petr and a Combination Lock
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Petr has just bought a new car. He's just arrived at the most known Petersburg's petrol station to refuel it when he suddenly discovered that the petrol tank is secured with a combination lock! The lock has a scale of $360$ degrees and a pointer which initially points at zero:
[img] Petr called his car dealer, who instructed him to rotate the lock's wheel exactly $n$ times. The $i$-th rotation should be $a_i$ degrees, either clockwise or counterclockwise, and after all $n$ rotations the pointer should again point at zero.
This confused Petr a little bit as he isn't sure which rotations should be done clockwise and which should be done counterclockwise. As there are many possible ways of rotating the lock, help him and find out whether there exists at least one, such that after all $n$ rotations the pointer will point at zero again.

Input
The first line contains one integer $n$ ($1 \leq n \leq 15$) — the number of rotations.
Each of the following $n$ lines contains one integer $a_i$ ($1 \leq a_i \leq 180$) — the angle of the $i$-th rotation in degrees.

Output
If it is possible to do all the rotations so that the pointer will point at zero after all of them are performed, print a single word "YES". Otherwise, print "NO". Petr will probably buy a new car in this case.
You can print each letter in any case (upper or lower).

Note
In the first example, we can achieve our goal by applying the first and the second rotation clockwise, and performing the third rotation counterclockwise.
In the second example, it's impossible to perform the rotations in order to make the pointer point at zero in the end.
In the third example, Petr can do all three rotations clockwise. In this case, the whole wheel will be rotated by $360$ degrees clockwise and the pointer will point at zero again.


---

## 1099C (rating 1200)
**Title:** Postcard
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrey received a postcard from Irina. It contained only the words "Hello, Andrey!", and a strange string consisting of lowercase Latin letters, snowflakes and candy canes. Andrey thought that this string is an encrypted message, and decided to decrypt it.
Andrey noticed that snowflakes and candy canes always stand after the letters, so he supposed that the message was encrypted as follows. Candy cane means that the letter before it can be removed, or can be left. A snowflake means that the letter before it can be removed, left, or repeated several times.
For example, consider the following string:
[img] This string can encode the message «happynewyear». For this, candy canes and snowflakes should be used as follows:
candy cane 1: remove the letter w,
snowflake 1: repeat the letter p twice,
candy cane 2: leave the letter n,
snowflake 2: remove the letter w,
snowflake 3: leave the letter e.

[img] Please note that the same string can encode different messages. For example, the string above can encode «hayewyar», «happpppynewwwwwyear», and other messages.
Andrey knows that messages from Irina usually have a length of $k$ letters. Help him to find out if a given string can encode a message of $k$ letters, and if so, give an example of such a message.

Input
The first line contains the string received in the postcard. The string consists only of lowercase Latin letters, as well as the characters «*» and «?», meaning snowflake and candy cone, respectively. These characters can only appear immediately after the letter. The length of the string does not exceed $200$.
The second line contains an integer number $k$ ($1 \leq k \leq 200$), the required message length.

Output
Print any message of length $k$ that the given string can encode, or «Impossible» if such a message does not exist.


---

## 1100C (rating 1200)
**Title:** NN and the Optical Illusion
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

NN is an experienced internet user and that means he spends a lot of time on the social media. Once he found the following image on the Net, which asked him to compare the sizes of inner circles:
[img] It turned out that the circles are equal. NN was very surprised by this fact, so he decided to create a similar picture himself.
He managed to calculate the number of outer circles $n$ and the radius of the inner circle $r$. NN thinks that, using this information, you can exactly determine the radius of the outer circles $R$ so that the inner circle touches all of the outer ones externally and each pair of neighboring outer circles also touches each other. While NN tried very hard to guess the required radius, he didn't manage to do that.
Help NN find the required radius for building the required picture.

Input
The first and the only line of the input file contains two numbers $n$ and $r$ ($3 \leq n \leq 100$, $1 \leq r \leq 100$) — the number of the outer circles and the radius of the inner circle respectively.

Output
Output a single number $R$ — the radius of the outer circle required for building the required picture.
Your answer will be accepted if its relative or absolute error does not exceed $10^{-6}$.
Formally, if your answer is $a$ and the jury's answer is $b$. Your answer is accepted if and only when $\frac{|a-b|}{max(1, |b|)} \le 10^{-6}$.


---

## 1102C (rating 1200)
**Title:** Doors Breaking and Repairing
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are policeman and you are playing a game with Slavik. The game is turn-based and each turn consists of two phases. During the first phase you make your move and during the second phase Slavik makes his move.
There are $n$ doors, the $i$-th door initially has durability equal to $a_i$.
During your move you can try to break one of the doors. If you choose door $i$ and its current durability is $b_i$ then you reduce its durability to $max(0, b_i - x)$ (the value $x$ is given).
During Slavik's move he tries to repair one of the doors. If he chooses door $i$ and its current durability is $b_i$ then he increases its durability to $b_i + y$ (the value $y$ is given). Slavik cannot repair doors with current durability equal to $0$.
The game lasts $10^{100}$ turns. If some player cannot make his move then he has to skip it.
Your goal is to maximize the number of doors with durability equal to $0$ at the end of the game. You can assume that Slavik wants to minimize the number of such doors. What is the number of such doors in the end if you both play optimally?

Input
The first line of the input contains three integers $n$, $x$ and $y$ ($1 \le n \le 100$, $1 \le x, y \le 10^5$) — the number of doors, value $x$ and value $y$, respectively.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^5$), where $a_i$ is the initial durability of the $i$-th door.

Output
Print one integer — the number of doors with durability equal to $0$ at the end of the game, if you and Slavik both play optimally.

Note
Clarifications about the optimal strategy will be ignored.


---

## 1104B (rating 1200)
**Title:** Game with string
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Two people are playing a game with a string $s$, consisting of lowercase latin letters.
On a player's turn, he should choose two consecutive equal letters in the string and delete them.
For example, if the string is equal to "xaax" than there is only one possible turn: delete "aa", so the string will become "xx". A player not able to make a turn loses.
Your task is to determine which player will win if both play optimally.

Input
The only line contains the string $s$, consisting of lowercase latin letters ($1 \leq |s| \leq 100\,000$), where $|s|$ means the length of a string $s$.

Output
If the first player wins, print "Yes". If the second player wins, print "No".

Note
In the first example the first player is unable to make a turn, so he loses.
In the second example first player turns the string into "q", then second player is unable to move, so he loses.


---

## 1118B (rating 1200)
**Title:** Tanya and Candies
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tanya has $n$ candies numbered from $1$ to $n$. The $i$-th candy has the weight $a_i$.
She plans to eat exactly $n-1$ candies and give the remaining candy to her dad. Tanya eats candies in order of increasing their numbers, exactly one candy per day.
Your task is to find the number of such candies $i$ (let's call these candies good) that if dad gets the $i$-th candy then the sum of weights of candies Tanya eats in even days will be equal to the sum of weights of candies Tanya eats in odd days. Note that at first, she will give the candy, after it she will eat the remaining candies one by one.
For example, $n=4$ and weights are $[1, 4, 3, 3]$. Consider all possible cases to give a candy to dad:
Tanya gives the $1$-st candy to dad ($a_1=1$), the remaining candies are $[4, 3, 3]$. She will eat $a_2=4$ in the first day, $a_3=3$ in the second day, $a_4=3$ in the third day. So in odd days she will eat $4+3=7$ and in even days she will eat $3$. Since $7 \ne 3$ this case shouldn't be counted to the answer (this candy isn't good).
Tanya gives the $2$-nd candy to dad ($a_2=4$), the remaining candies are $[1, 3, 3]$. She will eat $a_1=1$ in the first day, $a_3=3$ in the second day, $a_4=3$ in the third day. So in odd days she will eat $1+3=4$ and in even days she will eat $3$. Since $4 \ne 3$ this case shouldn't be counted to the answer (this candy isn't good).
Tanya gives the $3$-rd candy to dad ($a_3=3$), the remaining candies are $[1, 4, 3]$. She will eat $a_1=1$ in the first day, $a_2=4$ in the second day, $a_4=3$ in the third day. So in odd days she will eat $1+3=4$ and in even days she will eat $4$. Since $4 = 4$ this case should be counted to the answer (this candy is good).
Tanya gives the $4$-th candy to dad ($a_4=3$), the remaining candies are $[1, 4, 3]$. She will eat $a_1=1$ in the first day, $a_2=4$ in the second day, $a_3=3$ in the third day. So in odd days she will eat $1+3=4$ and in even days she will eat $4$. Since $4 = 4$ this case should be counted to the answer (this candy is good).

In total there $2$ cases which should counted (these candies are good), so the answer is $2$.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of candies.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^4$), where $a_i$ is the weight of the $i$-th candy.

Output
Print one integer — the number of such candies $i$ (good candies) that if dad gets the $i$-th candy then the sum of weights of candies Tanya eats in even days will be equal to the sum of weights of candies Tanya eats in odd days.

Note
In the first example indices of good candies are $[1, 2]$.
In the second example indices of good candies are $[2, 3]$.
In the third example indices of good candies are $[4, 5, 9]$.


---

## 1121B (rating 1200)
**Title:** Mike and Children
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mike decided to teach programming to children in an elementary school. He knows that it is not an easy task to interest children in that age to code. That is why he decided to give each child two sweets.
Mike has $n$ sweets with sizes $a_1, a_2, \ldots, a_n$. All his sweets have different sizes. That is, there is no such pair $(i, j)$ ($1 \leq i, j \leq n$) such that $i \ne j$ and $a_i = a_j$.
Since Mike has taught for many years, he knows that if he gives two sweets with sizes $a_i$ and $a_j$ to one child and $a_k$ and $a_p$ to another, where $(a_i + a_j) \neq (a_k + a_p)$, then a child who has a smaller sum of sizes will be upset. That is, if there are two children who have different sums of sweets, then one of them will be upset. Apparently, Mike does not want somebody to be upset.
Mike wants to invite children giving each of them two sweets. Obviously, he can't give one sweet to two or more children. His goal is to invite as many children as he can.
Since Mike is busy preparing to his first lecture in the elementary school, he is asking you to find the maximum number of children he can invite giving each of them two sweets in such way that nobody will be upset.

Input
The first line contains one integer $n$ ($2 \leq n \leq 1\,000$) — the number of sweets Mike has.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^5$) — the sizes of the sweets. It is guaranteed that all integers are distinct.

Output
Print one integer — the maximum number of children Mike can invite giving each of them two sweets in such way that nobody will be upset.

Note
In the first example, Mike can give $9+2=11$ to one child, $8+3=11$ to another one, and $7+4=11$ to the third child. Therefore, Mike can invite three children. Note that it is not the only solution.
In the second example, Mike can give $3+9=12$ to one child and $1+11$ to another one. Therefore, Mike can invite two children. Note that it is not the only solution.


---

## 1130B (rating 1200)
**Title:** Two Cakes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Sasha and Dima want to buy two $n$-tier cakes. Each cake should consist of $n$ different tiers: from the size of $1$ to the size of $n$. Tiers should go in order from the smallest to the biggest (from top to bottom).
They live on the same street, there are $2 \cdot n$ houses in a row from left to right. Each house has a pastry shop where you can buy a cake tier. Unfortunately, in each pastry shop you can buy only one tier of only one specific size: in the $i$-th house you can buy a tier of the size $a_i$ ($1 \le a_i \le n$).
Since the guys carry already purchased tiers, and it is impossible to insert a new tier in the middle of the cake, they agreed to buy tiers from the smallest to the biggest. That is, each of them buys tiers in order: $1$, then $2$, then $3$ and so on up to $n$.
Initially, Sasha and Dima are located near the first (leftmost) house. Output the minimum distance that they will have to walk in total to buy both cakes. The distance between any two neighboring houses is exactly $1$.

Input
The first line of the input contains an integer number $n$ — the number of tiers in each cake ($1 \le n \le 10^5$).
The second line contains $2 \cdot n$ integers $a_1, a_2, \dots, a_{2n}$ ($1 \le a_i \le n$), where $a_i$ is equal to the size of the tier, which can be bought in the $i$-th house. Remember that in each house you can buy only one tier. It is guaranteed that every number from $1$ to $n$ occurs in $a$ exactly two times.

Output
Print one number — the minimum distance that the guys have to walk in total to buy both cakes. Guys can be near same house at the same time. They begin near the first (leftmost) house. Each of the guys should buy $n$ tiers in ascending order of their sizes.

Note
In the first example, the possible optimal sequence of actions is:
Sasha buys a tier of size $1$ near the $1$-st house ($a_1=1$);
Dima goes to the house $2$;
Dima buys a tier of size $1$ near the $2$-nd house ($a_2=1$);
Sasha goes to the house $4$;
Sasha buys a tier of size $2$ near the $4$-th house ($a_4=2$);
Sasha goes to the house $5$;
Sasha buys a tier of size $3$ near the $5$-th house ($a_5=3$);
Dima goes to the house $3$;
Dima buys a tier of size $2$ near the $3$-rd house ($a_3=2$);
Dima goes to the house $6$;
Dima buys a tier of size $3$ near the $6$-th house ($a_6=3$).

So, Sasha goes the distance $3+1=4$, and Dima goes the distance $1+1+3=5$. In total, they cover a distance of $4+5=9$. You can make sure that with any other sequence of actions they will walk no less distance.


---

## 1131C (rating 1200)
**Title:** Birthday
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Cowboy Vlad has a birthday today! There are $n$ children who came to the celebration. In order to greet Vlad, the children decided to form a circle around him. Among the children who came, there are both tall and low, so if they stand in a circle arbitrarily, it may turn out, that there is a tall and low child standing next to each other, and it will be difficult for them to hold hands. Therefore, children want to stand in a circle so that the maximum difference between the growth of two neighboring children would be minimal possible.
Formally, let's number children from $1$ to $n$ in a circle order, that is, for every $i$ child with number $i$ will stand next to the child with number $i+1$, also the child with number $1$ stands next to the child with number $n$. Then we will call the discomfort of the circle the maximum absolute difference of heights of the children, who stand next to each other.
Please help children to find out how they should reorder themselves, so that the resulting discomfort is smallest possible.

Input
The first line contains a single integer $n$ ($2 \leq n \leq 100$) — the number of the children who came to the cowboy Vlad's birthday.
The second line contains integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$) denoting heights of every child.

Output
Print exactly $n$ integers — heights of the children in the order in which they should stand in a circle. You can start printing a circle with any child.
If there are multiple possible answers, print any of them.

Note
In the first example, the discomfort of the circle is equal to $1$, since the corresponding absolute differences are $1$, $1$, $1$ and $0$. Note, that sequences $[2, 3, 2, 1, 1]$ and $[3, 2, 1, 1, 2]$ form the same circles and differ only by the selection of the starting point.
In the second example, the discomfort of the circle is equal to $20$, since the absolute difference of $10$ and $30$ is equal to $20$.


---

## 1133B (rating 1200)
**Title:** Preparation for International Women's Day
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

International Women's Day is coming soon! Polycarp is preparing for the holiday.
There are $n$ candy boxes in the shop for sale. The $i$-th box contains $d_i$ candies.
Polycarp wants to prepare the maximum number of gifts for $k$ girls. Each gift will consist of exactly two boxes. The girls should be able to share each gift equally, so the total amount of candies in a gift (in a pair of boxes) should be divisible by $k$. In other words, two boxes $i$ and $j$ ($i \ne j$) can be combined as a gift if $d_i + d_j$ is divisible by $k$.
How many boxes will Polycarp be able to give? Of course, each box can be a part of no more than one gift. Polycarp cannot use boxes "partially" or redistribute candies between them.

Input
The first line of the input contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5, 1 \le k \le 100$) — the number the boxes and the number the girls.
The second line of the input contains $n$ integers $d_1, d_2, \dots, d_n$ ($1 \le d_i \le 10^9$), where $d_i$ is the number of candies in the $i$-th box.

Output
Print one integer — the maximum number of the boxes Polycarp can give as gifts.

Note
In the first example Polycarp can give the following pairs of boxes (pairs are presented by indices of corresponding boxes):
$(2, 3)$;
$(5, 6)$;
$(1, 4)$.

So the answer is $6$.
In the second example Polycarp can give the following pairs of boxes (pairs are presented by indices of corresponding boxes):
$(6, 8)$;
$(2, 3)$;
$(1, 4)$;
$(5, 7)$.

So the answer is $8$.
In the third example Polycarp can give the following pairs of boxes (pairs are presented by indices of corresponding boxes):
$(1, 2)$;
$(6, 7)$.

So the answer is $4$.


---

## 1133C (rating 1200)
**Title:** Balanced Team
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are a coach at your local university. There are $n$ students under your supervision, the programming skill of the $i$-th student is $a_i$.
You have to create a team for a new programming competition. As you know, the more students some team has the more probable its victory is! So you have to create a team with the maximum number of students. But you also know that a team should be balanced. It means that the programming skill of each pair of students in a created team should differ by no more than $5$.
Your task is to report the maximum possible number of students in a balanced team.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of students.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is a programming skill of the $i$-th student.

Output
Print one integer — the maximum possible number of students in a balanced team.

Note
In the first example you can create a team with skills $[12, 17, 15]$.
In the second example you can take all students in a team because their programming skills are equal.
In the third example you can create a team consisting of a single student (and you cannot create a team consisting of at least two students).


---

## 1140B (rating 1200)
**Title:** Good String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a string $s$ of length $n$ consisting of only characters > and <. You may do some operations with this string, for each operation you have to choose some character that still remains in the string. If you choose a character >, the character that comes right after it is deleted (if the character you chose was the last one, nothing happens). If you choose a character <, the character that comes right before it is deleted (if the character you chose was the first one, nothing happens).
For example, if we choose character > in string > > < >, the string will become to > > >. And if we choose character < in string > <, the string will become to <.
The string is good if there is a sequence of operations such that after performing it only one character will remain in the string. For example, the strings >, > > are good.
Before applying the operations, you may remove any number of characters from the given string (possibly none, possibly up to $n - 1$, but not the whole string). You need to calculate the minimum number of characters to be deleted from string $s$ so that it becomes good.

Input
The first line contains one integer $t$ ($1 \le t \le 100$) – the number of test cases. Each test case is represented by two lines.
The first line of $i$-th test case contains one integer $n$ ($1 \le n \le 100$) – the length of string $s$.
The second line of $i$-th test case contains string $s$, consisting of only characters > and <.

Output
For each test case print one line.
For $i$-th test case print the minimum number of characters to be deleted from string $s$ so that it becomes good.

Note
In the first test case we can delete any character in string <>.
In the second test case we don't need to delete any characters. The string > < < is good, because we can perform the following sequence of operations: > < < $\rightarrow$ < < $\rightarrow$ <.


---

## 1140D (rating 1200)
**Title:** Minimum Triangulation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a regular polygon with $n$ vertices labeled from $1$ to $n$ in counter-clockwise order. The triangulation of a given polygon is a set of triangles such that each vertex of each triangle is a vertex of the initial polygon, there is no pair of triangles such that their intersection has non-zero area, and the total area of all triangles is equal to the area of the given polygon. The weight of a triangulation is the sum of weigths of triangles it consists of, where the weight of a triagle is denoted as the product of labels of its vertices.
Calculate the minimum weight among all triangulations of the polygon.

Input
The first line contains single integer $n$ ($3 \le n \le 500$) — the number of vertices in the regular polygon.

Output
Print one integer — the minimum weight among all triangulations of the given polygon.

Note
According to Wiki: polygon triangulation is the decomposition of a polygonal area (simple polygon) $P$ into a set of triangles, i. e., finding a set of triangles with pairwise non-intersecting interiors whose union is $P$.
In the first example the polygon is a triangle, so we don't need to cut it further, so the answer is $1 \cdot 2 \cdot 3 = 6$.
In the second example the polygon is a rectangle, so it should be divided into two triangles. It's optimal to cut it using diagonal $1-3$ so answer is $1 \cdot 2 \cdot 3 + 1 \cdot 3 \cdot 4 = 6 + 12 = 18$.


---

## 1143B (rating 1200)
**Title:** Nirvana
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Kurt reaches nirvana when he finds the product of all the digits of some positive integer. Greater value of the product makes the nirvana deeper.
Help Kurt find the maximum possible product of digits among all integers from $1$ to $n$.

Input
The only input line contains the integer $n$ ($1 \le n \le 2\cdot10^9$).

Output
Print the maximum product of digits among all integers from $1$ to $n$.

Note
In the first example the maximum product is achieved for $389$ (the product of digits is $3\cdot8\cdot9=216$).
In the second example the maximum product is achieved for $7$ (the product of digits is $7$).
In the third example the maximum product is achieved for $999999999$ (the product of digits is $9^9=387420489$).


---

## 1149A (rating 1200)
**Title:** Prefix Sum Primes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

We're giving away nice huge bags containing number tiles! A bag we want to present to you contains $n$ tiles. Each of them has a single number written on it — either $1$ or $2$.
However, there is one condition you must fulfill in order to receive the prize. You will need to put all the tiles from the bag in a sequence, in any order you wish. We will then compute the sums of all prefixes in the sequence, and then count how many of these sums are prime numbers. If you want to keep the prize, you will need to maximize the number of primes you get.
Can you win the prize? Hurry up, the bags are waiting!

Input
The first line of the input contains a single integer $n$ ($1 \leq n \leq 200\,000$) — the number of number tiles in the bag. The following line contains $n$ space-separated integers $a_1, a_2, \dots, a_n$ ($a_i \in \{1, 2\}$) — the values written on the tiles.

Output
Output a permutation $b_1, b_2, \dots, b_n$ of the input sequence $(a_1, a_2, \dots, a_n)$ maximizing the number of the prefix sums being prime numbers. If there are multiple optimal permutations, output any.

Note
The first solution produces the prefix sums $1, \mathbf{\color{blue}{2}}, \mathbf{\color{blue}{3}}, \mathbf{\color{blue}{5}}, \mathbf{\color{blue}{7}}$ (four primes constructed), while the prefix sums in the second solution are $1, \mathbf{\color{blue}{2}}, \mathbf{\color{blue}{3}}, \mathbf{\color{blue}{5}}, 6, \mathbf{\color{blue}{7}}, 8, 10, \mathbf{\color{blue}{11}}$ (five primes). Primes are marked bold and blue. In each of these cases, the number of produced primes is maximum possible.


---

## 1153B (rating 1200)
**Title:** Serval and Toy Bricks
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Luckily, Serval got onto the right bus, and he came to the kindergarten on time. After coming to kindergarten, he found the toy bricks very funny.
He has a special interest to create difficult problems for others to solve. This time, with many $1 \times 1 \times 1$ toy bricks, he builds up a 3-dimensional object. We can describe this object with a $n \times m$ matrix, such that in each cell $(i,j)$, there are $h_{i,j}$ bricks standing on the top of each other.
However, Serval doesn't give you any $h_{i,j}$, and just give you the front view, left view, and the top view of this object, and he is now asking you to restore the object. Note that in the front view, there are $m$ columns, and in the $i$-th of them, the height is the maximum of $h_{1,i},h_{2,i},\dots,h_{n,i}$. It is similar for the left view, where there are $n$ columns. And in the top view, there is an $n \times m$ matrix $t_{i,j}$, where $t_{i,j}$ is $0$ or $1$. If $t_{i,j}$ equals $1$, that means $h_{i,j} \gt 0$, otherwise, $h_{i,j}=0$.
However, Serval is very lonely because others are bored about his unsolvable problems before, and refused to solve this one, although this time he promises there will be at least one object satisfying all the views. As his best friend, can you have a try?

Input
The first line contains three positive space-separated integers $n, m, h$ ($1\leq n, m, h \leq 100$) — the length, width and height.
The second line contains $m$ non-negative space-separated integers $a_1,a_2,\dots,a_m$, where $a_i$ is the height in the $i$-th column from left to right of the front view ($0\leq a_i \leq h$).
The third line contains $n$ non-negative space-separated integers $b_1,b_2,\dots,b_n$ ($0\leq b_j \leq h$), where $b_j$ is the height in the $j$-th column from left to right of the left view.
Each of the following $n$ lines contains $m$ numbers, each is $0$ or $1$, representing the top view, where $j$-th number of $i$-th row is $1$ if $h_{i, j} \gt 0$, and $0$ otherwise.
It is guaranteed that there is at least one structure satisfying the input.

Output
Output $n$ lines, each of them contains $m$ integers, the $j$-th number in the $i$-th line should be equal to the height in the corresponding position of the top view. If there are several objects satisfying the views, output any one of them.

Note
[img] The graph above illustrates the object in the first example.
[img] [img] The first graph illustrates the object in the example output for the second example, and the second graph shows the three-view drawing of it.


---

## 1154B (rating 1200)
**Title:** Make Them Equal
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a_1, a_2, \dots, a_n$ consisting of $n$ integers.
You can choose any non-negative integer $D$ (i.e. $D \ge 0$), and for each $a_i$ you can:
add $D$ (only once), i. e. perform $a_i := a_i + D$, or
subtract $D$ (only once), i. e. perform $a_i := a_i - D$, or
leave the value of $a_i$ unchanged.

It is possible that after an operation the value $a_i$ becomes negative.
Your goal is to choose such minimum non-negative integer $D$ and perform changes in such a way, that all $a_i$ are equal (i.e. $a_1=a_2=\dots=a_n$).
Print the required $D$ or, if it is impossible to choose such value $D$, print -1.
For example, for array $[2, 8]$ the value $D=3$ is minimum possible because you can obtain the array $[5, 5]$ if you will add $D$ to $2$ and subtract $D$ from $8$. And for array $[1, 4, 7, 7]$ the value $D=3$ is also minimum possible. You can add it to $1$ and subtract it from $7$ and obtain the array $[4, 4, 4, 4]$.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 100$) — the number of elements in $a$.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 100$) — the sequence $a$.

Output
Print one integer — the minimum non-negative integer value $D$ such that if you add this value to some $a_i$, subtract this value from some $a_i$ and leave some $a_i$ without changes, all obtained values become equal.
If it is impossible to choose such value $D$, print -1.


---

## 1155B (rating 1200)
**Title:** Game with Telephone Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A telephone number is a sequence of exactly $11$ digits such that its first digit is 8.
Vasya and Petya are playing a game. Initially they have a string $s$ of length $n$ ($n$ is odd) consisting of digits. Vasya makes the first move, then players alternate turns. In one move the player must choose a character and erase it from the current string. For example, if the current string 1121, after the player's move it may be 112, 111 or 121. The game ends when the length of string $s$ becomes 11. If the resulting string is a telephone number, Vasya wins, otherwise Petya wins.
You have to determine if Vasya has a winning strategy (that is, if Vasya can win the game no matter which characters Petya chooses during his moves).

Input
The first line contains one integer $n$ ($13 \le n \lt 10^5$, $n$ is odd) — the length of string $s$.
The second line contains the string $s$ ($|s| = n$) consisting only of decimal digits.

Output
If Vasya has a strategy that guarantees him victory, print YES.
Otherwise print NO.

Note
In the first example Vasya needs to erase the second character. Then Petya cannot erase a character from the remaining string 880011223344 so that it does not become a telephone number.
In the second example after Vasya's turn Petya can erase one character character 8. The resulting string can't be a telephone number, because there is no digit 8 at all.


---

## 1174B (rating 1200)
**Title:** Ehab Is an Odd Person
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You're given an array $a$ of length $n$. You can perform the following operation on it as many times as you want:
Pick two integers $i$ and $j$ $(1 \le i,j \le n)$ such that $a_i+a_j$ is odd, then swap $a_i$ and $a_j$.

What is lexicographically the smallest array you can obtain?
An array $x$ is lexicographically smaller than an array $y$ if there exists an index $i$ such that $x_i \lt y_i$, and $x_j=y_j$ for all $1 \le j \lt i$. Less formally, at the first index $i$ in which they differ, $x_i \lt y_i$

Input
The first line contains an integer $n$ ($1 \le n \le 10^5$) — the number of elements in the array $a$.
The second line contains $n$ space-separated integers $a_1$, $a_2$, $\ldots$, $a_{n}$ ($1 \le a_i \le 10^9$) — the elements of the array $a$.

Output
The only line contains $n$ space-separated integers, the lexicographically smallest array you can obtain.

Note
In the first example, we can swap $1$ and $4$ since $1+4=5$, which is odd.


---

## 1184A1 (rating 1200)
**Title:** Heidi Learns Hashing (Easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Melody Pond was stolen from her parents as a newborn baby by Madame Kovarian, to become a weapon of the Silence in their crusade against the Doctor. Madame Kovarian changed Melody's name to River Song, giving her a new identity that allowed her to kill the Eleventh Doctor.
Heidi figured out that Madame Kovarian uses a very complicated hashing function in order to change the names of the babies she steals. In order to prevent this from happening to future Doctors, Heidi decided to prepare herself by learning some basic hashing techniques.
The first hashing function she designed is as follows.
Given two positive integers $(x, y)$ she defines $H(x,y):=x^2+2xy+x+1$.
Now, Heidi wonders if the function is reversible. That is, given a positive integer $r$, can you find a pair $(x, y)$ (of positive integers) such that $H(x, y) = r$?
If multiple such pairs exist, output the one with smallest possible $x$. If there is no such pair, output "NO".

Input
The first and only line contains an integer $r$ ($1 \le r \le 10^{12}$).

Output
Output integers $x, y$ such that $H(x,y) = r$ and $x$ is smallest possible, or "NO" if no such pair exists.


---

## 1185B (rating 1200)
**Title:** Email from Polycarp
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Methodius received an email from his friend Polycarp. However, Polycarp's keyboard is broken, so pressing a key on it once may cause the corresponding symbol to appear more than once (if you press a key on a regular keyboard, it prints exactly one symbol).
For example, as a result of typing the word "hello", the following words could be printed: "hello", "hhhhello", "hheeeellllooo", but the following could not be printed: "hell", "helo", "hhllllooo".
Note, that when you press a key, the corresponding symbol must appear (possibly, more than once). The keyboard is broken in a random manner, it means that pressing the same key you can get the different number of letters in the result.
For each word in the letter, Methodius has guessed what word Polycarp actually wanted to write, but he is not sure about it, so he asks you to help him.
You are given a list of pairs of words. For each pair, determine if the second word could be printed by typing the first one on Polycarp's keyboard.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 10^5$) — the number of pairs to check. Further input contains $n$ descriptions of pairs.
The first line of each description contains a single non-empty word $s$ consisting of lowercase Latin letters. The second line of the description contains a single non-empty word $t$ consisting of lowercase Latin letters. The lengths of both strings are not greater than $10^6$.
It is guaranteed that the total length of all words $s$ in the input is not greater than $10^6$. Also, it is guaranteed that the total length of all words $t$ in the input is not greater than $10^6$.

Output
Output $n$ lines. In the $i$-th line for the $i$-th pair of words $s$ and $t$ print YES if the word $t$ could be printed by typing the word $s$. Otherwise, print NO.


---

## 1185C1 (rating 1200)
**Title:** Exam in BerSU (easy version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between easy and hard versions is constraints.
A session has begun at Beland State University. Many students are taking exams.
Polygraph Poligrafovich is going to examine a group of $n$ students. Students will take the exam one-by-one in order from $1$-th to $n$-th. Rules of the exam are following:
The $i$-th student randomly chooses a ticket.
if this ticket is too hard to the student, he doesn't answer and goes home immediately (this process is so fast that it's considered no time elapses). This student fails the exam.
if the student finds the ticket easy, he spends exactly $t_i$ minutes to pass the exam. After it, he immediately gets a mark and goes home.

Students take the exam in the fixed order, one-by-one, without any interruption. At any moment of time, Polygraph Poligrafovich takes the answer from one student.
The duration of the whole exam for all students is $M$ minutes ($\max t_i \le M$), so students at the end of the list have a greater possibility to run out of time to pass the exam.
For each student $i$, you should count the minimum possible number of students who need to fail the exam so the $i$-th student has enough time to pass the exam.
For each student $i$, find the answer independently. That is, if when finding the answer for the student $i_1$ some student $j$ should leave, then while finding the answer for $i_2$ ($i_2 \gt i_1$) the student $j$ student does not have to go home.

Input
The first line of the input contains two integers $n$ and $M$ ($1 \le n \le 100$, $1 \le M \le 100$) — the number of students and the total duration of the exam in minutes, respectively.
The second line of the input contains $n$ integers $t_i$ ($1 \le t_i \le 100$) — time in minutes that $i$-th student spends to answer to a ticket.
It's guaranteed that all values of $t_i$ are not greater than $M$.

Output
Print $n$ numbers: the $i$-th number must be equal to the minimum number of students who have to leave the exam in order to $i$-th student has enough time to pass the exam.

Note
The explanation for the example 1.
Please note that the sum of the first five exam times does not exceed $M=15$ (the sum is $1+2+3+4+5=15$). Thus, the first five students can pass the exam even if all the students before them also pass the exam. In other words, the first five numbers in the answer are $0$.
In order for the $6$-th student to pass the exam, it is necessary that at least $2$ students must fail it before (for example, the $3$-rd and $4$-th, then the $6$-th will finish its exam in $1+2+5+6=14$ minutes, which does not exceed $M$).
In order for the $7$-th student to pass the exam, it is necessary that at least $3$ students must fail it before (for example, the $2$-nd, $5$-th and $6$-th, then the $7$-th will finish its exam in $1+3+4+7=15$ minutes, which does not exceed $M$).


---

## 1191B (rating 1200)
**Title:** Tokitsukaze and Mahjong
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tokitsukaze is playing a game derivated from Japanese mahjong. In this game, she has three tiles in her hand. Each tile she owns is a suited tile, which means it has a suit (manzu, pinzu or souzu) and a number (a digit ranged from $1$ to $9$). In this problem, we use one digit and one lowercase letter, which is the first character of the suit, to represent a suited tile. All possible suited tiles are represented as 1m, 2m, $\ldots$, 9m, 1p, 2p, $\ldots$, 9p, 1s, 2s, $\ldots$, 9s.
In order to win the game, she must have at least one mentsu (described below) in her hand, so sometimes she should draw extra suited tiles. After drawing a tile, the number of her tiles increases by one. She can draw any tiles she wants, including those already in her hand.
Do you know the minimum number of extra suited tiles she needs to draw so that she can win?
Here are some useful definitions in this game:
A mentsu, also known as meld, is formed by a koutsu or a shuntsu;
A koutsu, also known as triplet, is made of three identical tiles, such as [1m, 1m, 1m], however, [1m, 1p, 1s] or [1m, 4m, 7m] is NOT a koutsu;
A shuntsu, also known as sequence, is made of three sequential numbered tiles in the same suit, such as [1m, 2m, 3m] and [5s, 7s, 6s], however, [9m, 1m, 2m] or [1m, 2p, 3s] is NOT a shuntsu.

Some examples:
[2m, 3p, 2s, 4m, 1s, 2s, 4s] — it contains no koutsu or shuntsu, so it includes no mentsu;
[4s, 3m, 3p, 4s, 5p, 4s, 5p] — it contains a koutsu, [4s, 4s, 4s], but no shuntsu, so it includes a mentsu;
[5p, 5s, 9m, 4p, 1s, 7p, 7m, 6p] — it contains no koutsu but a shuntsu, [5p, 4p, 6p] or [5p, 7p, 6p], so it includes a mentsu.

Note that the order of tiles is unnecessary and you can assume the number of each type of suited tiles she can draw is infinite.

Input
The only line contains three strings — the tiles in Tokitsukaze's hand. For each string, the first character is a digit ranged from $1$ to $9$ and the second character is m, p or s.

Output
Print a single integer — the minimum number of extra suited tiles she needs to draw.

Note
In the first example, Tokitsukaze already has a shuntsu.
In the second example, Tokitsukaze already has a koutsu.
In the third example, Tokitsukaze can get a shuntsu by drawing one suited tile — 1p or 4p. The resulting tiles will be [3p, 9m, 2p, 1p] or [3p, 9m, 2p, 4p].


---

## 1196B (rating 1200)
**Title:** Odd Sum Segments
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers $a_1, a_2, \dots, a_n$. You want to split it into exactly $k$ non-empty non-intersecting subsegments such that each subsegment has odd sum (i. e. for each subsegment, the sum of all elements that belong to this subsegment is odd). It is impossible to rearrange (shuffle) the elements of a given array. Each of the $n$ elements of the array $a$ must belong to exactly one of the $k$ subsegments.
Let's see some examples of dividing the array of length $5$ into $3$ subsegments (not necessarily with odd sums): $[1, 2, 3, 4, 5]$ is the initial array, then all possible ways to divide it into $3$ non-empty non-intersecting subsegments are described below:
$[1], [2], [3, 4, 5]$;
$[1], [2, 3], [4, 5]$;
$[1], [2, 3, 4], [5]$;
$[1, 2], [3], [4, 5]$;
$[1, 2], [3, 4], [5]$;
$[1, 2, 3], [4], [5]$.

Of course, it can be impossible to divide the initial array into exactly $k$ subsegments in such a way that each of them will have odd sum of elements. In this case print "NO". Otherwise, print "YES" and any possible division of the array. See the output format for the detailed explanation.
You have to answer $q$ independent queries.

Input
The first line contains one integer $q$ ($1 \le q \le 2 \cdot 10^5$) — the number of queries. Then $q$ queries follow.
The first line of the query contains two integers $n$ and $k$ ($1 \le k \le n \le 2 \cdot 10^5$) — the number of elements in the array and the number of subsegments, respectively.
The second line of the query contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ over all queries does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each query, print the answer to it. If it is impossible to divide the initial array into exactly $k$ subsegments in such a way that each of them will have odd sum of elements, print "NO" in the first line. Otherwise, print "YES" in the first line and any possible division of the array in the second line. The division can be represented as $k$ integers $r_1$, $r_2$, ..., $r_k$ such that $1 \le r_1 \lt r_2 \lt \dots \lt r_k = n$, where $r_j$ is the right border of the $j$-th segment (the index of the last element that belongs to the $j$-th segment), so the array is divided into subsegments $[1; r_1], [r_1 + 1; r_2], [r_2 + 1, r_3], \dots, [r_{k - 1} + 1, n]$. Note that $r_k$ is always $n$ but you should print it anyway.


---

## 1200B (rating 1200)
**Title:** Block Adventure
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Gildong is playing a video game called Block Adventure. In Block Adventure, there are $n$ columns of blocks in a row, and the columns are numbered from $1$ to $n$. All blocks have equal heights. The height of the $i$-th column is represented as $h_i$, which is the number of blocks stacked in the $i$-th column.
Gildong plays the game as a character that can stand only on the top of the columns. At the beginning, the character is standing on the top of the $1$-st column. The goal of the game is to move the character to the top of the $n$-th column.
The character also has a bag that can hold infinitely many blocks. When the character is on the top of the $i$-th column, Gildong can take one of the following three actions as many times as he wants:
if there is at least one block on the column, remove one block from the top of the $i$-th column and put it in the bag;
if there is at least one block in the bag, take one block out of the bag and place it on the top of the $i$-th column;
if $i \lt n$ and $|h_i - h_{i+1}| \le k$, move the character to the top of the $i+1$-st column. $k$ is a non-negative integer given at the beginning of the game. Note that it is only possible to move to the next column.

In actions of the first two types the character remains in the $i$-th column, and the value $h_i$ changes.
The character initially has $m$ blocks in the bag. Gildong wants to know if it is possible to win the game. Help Gildong find the answer to his question.

Input
Each test contains one or more test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). Description of the test cases follows.
The first line of each test case contains three integers $n$, $m$, and $k$ ($1 \le n \le 100$, $0 \le m \le 10^6$, $0 \le k \le 10^6$) — the number of columns in the game, the number of blocks in the character's bag at the beginning, and the non-negative integer $k$ described in the statement.
The second line of each test case contains $n$ integers. The $i$-th integer is $h_i$ ($0 \le h_i \le 10^6$), the initial height of the $i$-th column.

Output
For each test case, print "YES" if it is possible to win the game. Otherwise, print "NO".
You can print each letter in any case (upper or lower).

Note
In the first case, Gildong can take one block from the $1$-st column, move to the $2$-nd column, put the block on the $2$-nd column, then move to the $3$-rd column.
In the second case, Gildong has to put the block in his bag on the $1$-st column to get to the $2$-nd column. But it is impossible to get to the $3$-rd column because $|h_2 - h_3| = 3 \gt k$ and there is no way to decrease the gap.
In the fifth case, the character is already on the $n$-th column from the start so the game is won instantly.


---

## 1203B (rating 1200)
**Title:** Equal Rectangles
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $4n$ sticks, the length of the $i$-th stick is $a_i$.
You have to create $n$ rectangles, each rectangle will consist of exactly $4$ sticks from the given set. The rectangle consists of four sides, opposite sides should have equal length and all angles in it should be right. Note that each stick can be used in only one rectangle. Each stick should be used as a side, you cannot break the stick or use it not to the full length.
You want to all rectangles to have equal area. The area of the rectangle with sides $a$ and $b$ is $a \cdot b$.
Your task is to say if it is possible to create exactly $n$ rectangles of equal area or not.
You have to answer $q$ independent queries.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 500$) — the number of queries. Then $q$ queries follow.
The first line of the query contains one integer $n$ ($1 \le n \le 100$) — the number of rectangles.
The second line of the query contains $4n$ integers $a_1, a_2, \dots, a_{4n}$ ($1 \le a_i \le 10^4$), where $a_i$ is the length of the $i$-th stick.

Output
For each query print the answer to it. If it is impossible to create exactly $n$ rectangles of equal area using given sticks, print "NO". Otherwise print "YES".


---

## 1205A (rating 1200)
**Title:** Almost Equal
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given integer $n$. You have to arrange numbers from $1$ to $2n$, using each of them exactly once, on the circle, so that the following condition would be satisfied:
For every $n$ consecutive numbers on the circle write their sum on the blackboard. Then any two of written on the blackboard $2n$ numbers differ not more than by $1$.
For example, choose $n = 3$. On the left you can see an example of a valid arrangement: $1 + 4 + 5 = 10$, $4 + 5 + 2 = 11$, $5 + 2 + 3 = 10$, $2 + 3 + 6 = 11$, $3 + 6 + 1 = 10$, $6 + 1 + 4 = 11$, any two numbers differ by at most $1$. On the right you can see an invalid arrangement: for example, $5 + 1 + 6 = 12$, and $3 + 2 + 4 = 9$, $9$ and $12$ differ more than by $1$.
[img]
Input
The first and the only line contain one integer $n$ ($1 \le n \le 10^5$).

Output
If there is no solution, output "NO" in the first line.
If there is a solution, output "YES" in the first line. In the second line output $2n$ numbers — numbers from $1$ to $2n$ in the order they will stay in the circle. Each number should appear only once. If there are several solutions, you can output any of them.

Note
Example from the statement is shown for the first example.
It can be proved that there is no solution in the second example.


---

## 1207B (rating 1200)
**Title:** Square Filling
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two matrices $A$ and $B$. Each matrix contains exactly $n$ rows and $m$ columns. Each element of $A$ is either $0$ or $1$; each element of $B$ is initially $0$.
You may perform some operations with matrix $B$. During each operation, you choose any submatrix of $B$ having size $2 \times 2$, and replace every element in the chosen submatrix with $1$. In other words, you choose two integers $x$ and $y$ such that $1 \le x \lt n$ and $1 \le y \lt m$, and then set $B_{x, y}$, $B_{x, y + 1}$, $B_{x + 1, y}$ and $B_{x + 1, y + 1}$ to $1$.
Your goal is to make matrix $B$ equal to matrix $A$. Two matrices $A$ and $B$ are equal if and only if every element of matrix $A$ is equal to the corresponding element of matrix $B$.
Is it possible to make these matrices equal? If it is, you have to come up with a sequence of operations that makes $B$ equal to $A$. Note that you don't have to minimize the number of operations.

Input
The first line contains two integers $n$ and $m$ ($2 \le n, m \le 50$).
Then $n$ lines follow, each containing $m$ integers. The $j$-th integer in the $i$-th line is $A_{i, j}$. Each integer is either $0$ or $1$.

Output
If it is impossible to make $B$ equal to $A$, print one integer $-1$.
Otherwise, print any sequence of operations that transforms $B$ into $A$ in the following format: the first line should contain one integer $k$ — the number of operations, and then $k$ lines should follow, each line containing two integers $x$ and $y$ for the corresponding operation (set $B_{x, y}$, $B_{x, y + 1}$, $B_{x + 1, y}$ and $B_{x + 1, y + 1}$ to $1$). The condition $0 \le k \le 2500$ should hold.

Note
The sequence of operations in the first example:
$\begin{matrix} 0 & 0 & 0 & & 1 & 1 & 0 & & 1 & 1 & 1 & & 1 & 1 & 1 \\ 0 & 0 & 0 & \rightarrow & 1 & 1 & 0 & \rightarrow & 1 & 1 & 1 & \rightarrow & 1 & 1 & 1 \\ 0 & 0 & 0 & & 0 & 0 & 0 & & 0 & 0 & 0 & & 0 & 1 & 1 \end{matrix}$


---

## 1213C (rating 1200)
**Title:** Book Reading
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is reading a book consisting of $n$ pages numbered from $1$ to $n$. Every time he finishes the page with the number divisible by $m$, he writes down the last digit of this page number. For example, if $n=15$ and $m=5$, pages divisible by $m$ are $5, 10, 15$. Their last digits are $5, 0, 5$ correspondingly, their sum is $10$.
Your task is to calculate the sum of all digits Polycarp has written down.
You have to answer $q$ independent queries.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 1000$) — the number of queries.
The following $q$ lines contain queries, one per line. Each query is given as two integers $n$ and $m$ ($1 \le n, m \le 10^{16}$) — the number of pages in the book and required divisor, respectively.

Output
For each query print the answer for it — the sum of digits written down by Polycarp.


---

## 1214C (rating 1200)
**Title:** Bad Sequence
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Petya's friends made him a birthday present — a bracket sequence. Petya was quite disappointed with his gift, because he dreamed of correct bracket sequence, yet he told his friends nothing about his dreams and decided to fix present himself.
To make everything right, Petya is going to move at most one bracket from its original place in the sequence to any other position. Reversing the bracket (e.g. turning "(" into ")" or vice versa) isn't allowed.
We remind that bracket sequence $s$ is called correct if:
$s$ is empty;
$s$ is equal to "($t$)", where $t$ is correct bracket sequence;
$s$ is equal to $t_1 t_2$, i.e. concatenation of $t_1$ and $t_2$, where $t_1$ and $t_2$ are correct bracket sequences.

For example, "(()())", "()" are correct, while ")(" and "())" are not. Help Petya to fix his birthday present and understand whether he can move one bracket so that the sequence becomes correct.

Input
First of line of input contains a single number $n$ ($1 \leq n \leq 200\,000$) — length of the sequence which Petya received for his birthday.
Second line of the input contains bracket sequence of length $n$, containing symbols "(" and ")".

Output
Print "Yes" if Petya can make his sequence correct moving at most one bracket. Otherwise print "No".

Note
In the first example, Petya can move first bracket to the end, thus turning the sequence into "()", which is correct bracket sequence.
In the second example, there is no way to move at most one bracket so that the sequence becomes correct.
In the third example, the sequence is already correct and there's no need to move brackets.


---

## 1221C (rating 1200)
**Title:** Perfect Team
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You may have already known that a standard ICPC team consists of exactly three members. The perfect team however has more restrictions. A student can have some specialization: coder or mathematician. She/he can have no specialization, but can't have both at the same time.
So the team is considered perfect if it includes at least one coder, at least one mathematician and it consists of exactly three members.
You are a coach at a very large university and you know that $c$ of your students are coders, $m$ are mathematicians and $x$ have no specialization.
What is the maximum number of full perfect teams you can distribute them into?
Note that some students can be left without a team and each student can be a part of no more than one team.
You are also asked to answer $q$ independent queries.

Input
The first line contains a single integer $q$ ($1 \le q \le 10^4$) — the number of queries.
Each of the next $q$ lines contains three integers $c$, $m$ and $x$ ($0 \le c, m, x \le 10^8$) — the number of coders, mathematicians and students without any specialization in the university, respectively.
Note that the no student is both coder and mathematician at the same time.

Output
Print $q$ integers — the $i$-th of them should be the answer to the $i$ query in the order they are given in the input. The answer is the maximum number of full perfect teams you can distribute your students into.

Note
In the first example here are how teams are formed:
the only team of 1 coder, 1 mathematician and 1 without specialization;
all three teams consist of 1 coder and 2 mathematicians;
no teams can be formed;
no teams can be formed;
one team consists of 1 coder, 1 mathematician and 1 without specialization, the rest aren't able to form any team;
one team consists of 1 coder, 1 mathematician and 1 without specialization, one consists of 2 coders and 1 mathematician and one consists of 1 coder and 2 mathematicians.


---

## 1227B (rating 1200)
**Title:** Box
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Permutation $p$ is a sequence of integers $p=[p_1, p_2, \dots, p_n]$, consisting of $n$ distinct (unique) positive integers between $1$ and $n$, inclusive. For example, the following sequences are permutations: $[3, 4, 1, 2]$, $[1]$, $[1, 2]$. The following sequences are not permutations: $[0]$, $[1, 2, 1]$, $[2, 3]$, $[0, 1, 2]$.
The important key is in the locked box that you need to open. To open the box you need to enter secret code. Secret code is a permutation $p$ of length $n$.
You don't know this permutation, you only know the array $q$ of prefix maximums of this permutation. Formally:
$q_1=p_1$,
$q_2=\max(p_1, p_2)$,
$q_3=\max(p_1, p_2,p_3)$,
...
$q_n=\max(p_1, p_2,\dots,p_n)$.

You want to construct any possible suitable permutation (i.e. any such permutation, that calculated $q$ for this permutation is equal to the given array).

Input
The first line contains integer number $t$ ($1 \le t \le 10^4$) — the number of test cases in the input. Then $t$ test cases follow.
The first line of a test case contains one integer $n$ $(1 \le n \le 10^{5})$ — the number of elements in the secret code permutation $p$.
The second line of a test case contains $n$ integers $q_1, q_2, \dots, q_n$ $(1 \le q_i \le n)$ — elements of the array $q$ for secret permutation. It is guaranteed that $q_i \le q_{i+1}$ for all $i$ ($1 \le i \lt n$).
The sum of all values $n$ over all the test cases in the input doesn't exceed $10^5$.

Output
For each test case, print:
If it's impossible to find such a permutation $p$, print "-1" (without quotes).
Otherwise, print $n$ distinct integers $p_1, p_2, \dots, p_n$ ($1 \le p_i \le n$). If there are multiple possible answers, you can print any of them.

Note
In the first test case of the example answer $[1,3,4,5,2]$ is the only possible answer:
$q_{1} = p_{1} = 1$;
$q_{2} = \max(p_{1}, p_{2}) = 3$;
$q_{3} = \max(p_{1}, p_{2}, p_{3}) = 4$;
$q_{4} = \max(p_{1}, p_{2}, p_{3}, p_{4}) = 5$;
$q_{5} = \max(p_{1}, p_{2}, p_{3}, p_{4}, p_{5}) = 5$.

It can be proved that there are no answers for the second test case of the example.


---

## 1245B (rating 1200)
**Title:** Restricted RPS
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let $n$ be a positive integer. Let $a, b, c$ be nonnegative integers such that $a + b + c = n$.
Alice and Bob are gonna play rock-paper-scissors $n$ times. Alice knows the sequences of hands that Bob will play. However, Alice has to play rock $a$ times, paper $b$ times, and scissors $c$ times.
Alice wins if she beats Bob in at least $\lceil \frac{n}{2} \rceil$ ($\frac{n}{2}$ rounded up to the nearest integer) hands, otherwise Alice loses.
Note that in rock-paper-scissors:
rock beats scissors;
paper beats rock;
scissors beat paper.

The task is, given the sequence of hands that Bob will play, and the numbers $a, b, c$, determine whether or not Alice can win. And if so, find any possible sequence of hands that Alice can use to win.
If there are multiple answers, print any of them.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.
Then, $t$ testcases follow, each consisting of three lines:
The first line contains a single integer $n$ ($1 \le n \le 100$).
The second line contains three integers, $a, b, c$ ($0 \le a, b, c \le n$). It is guaranteed that $a + b + c = n$.
The third line contains a string $s$ of length $n$. $s$ is made up of only 'R', 'P', and 'S'. The $i$-th character is 'R' if for his $i$-th Bob plays rock, 'P' if paper, and 'S' if scissors.

Output
For each testcase:
If Alice cannot win, print "NO" (without the quotes).
Otherwise, print "YES" (without the quotes). Also, print a string $t$ of length $n$ made up of only 'R', 'P', and 'S' — a sequence of hands that Alice can use to win. $t$ must contain exactly $a$ 'R's, $b$ 'P's, and $c$ 'S's.
If there are multiple answers, print any of them.

The "YES" / "NO" part of the output is case-insensitive (i.e. "yEs", "no" or "YEs" are all valid answers). Note that 'R', 'P' and 'S' are case-sensitive.

Note
In the first testcase, in the first hand, Alice plays paper and Bob plays rock, so Alice beats Bob. In the second hand, Alice plays scissors and Bob plays paper, so Alice beats Bob. In the third hand, Alice plays rock and Bob plays scissors, so Alice beats Bob. Alice beat Bob 3 times, and $3 \ge \lceil \frac{3}{2} \rceil = 2$, so Alice wins.
In the second testcase, the only sequence of hands that Alice can play is "RRR". Alice beats Bob only in the last hand, so Alice can't win. $1 \lt \lceil \frac{3}{2} \rceil = 2$.


---

## 1257C (rating 1200)
**Title:** Dominated Subarray
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call an array $t$ dominated by value $v$ in the next situation.
At first, array $t$ should have at least $2$ elements. Now, let's calculate number of occurrences of each number $num$ in $t$ and define it as $occ(num)$. Then $t$ is dominated (by $v$) if (and only if) $occ(v) \gt occ(v')$ for any other number $v'$. For example, arrays $[1, 2, 3, 4, 5, 2]$, $[11, 11]$ and $[3, 2, 3, 2, 3]$ are dominated (by $2$, $11$ and $3$ respectevitely) but arrays $[3]$, $[1, 2]$ and $[3, 3, 2, 2, 1]$ are not.
Small remark: since any array can be dominated only by one number, we can not specify this number and just say that array is either dominated or not.
You are given array $a_1, a_2, \dots, a_n$. Calculate its shortest dominated subarray or say that there are no such subarrays.
The subarray of $a$ is a contiguous part of the array $a$, i. e. the array $a_i, a_{i + 1}, \dots, a_j$ for some $1 \le i \le j \le n$.

Input
The first line contains single integer $T$ ($1 \le T \le 1000$) — the number of test cases. Each test case consists of two lines.
The first line contains single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$) — the corresponding values of the array $a$.
It's guaranteed that the total length of all arrays in one test doesn't exceed $2 \cdot 10^5$.

Output
Print $T$ integers — one per test case. For each test case print the only integer — the length of the shortest dominated subarray, or $-1$ if there are no such subarrays.

Note
In the first test case, there are no subarrays of length at least $2$, so the answer is $-1$.
In the second test case, the whole array is dominated (by $1$) and it's the only dominated subarray.
In the third test case, the subarray $a_4, a_5, a_6$ is the shortest dominated subarray.
In the fourth test case, all subarrays of length more than one are dominated.


---

## 1270B (rating 1200)
**Title:** Interesting Subarray
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For an array $a$ of integers let's denote its maximal element as $\max(a)$, and minimal as $\min(a)$. We will call an array $a$ of $k$ integers interesting if $\max(a) - \min(a) \ge k$. For example, array $[1, 3, 4, 3]$ isn't interesting as $\max(a) - \min(a) = 4 - 1 = 3 \lt 4$ while array $[7, 3, 0, 4, 3]$ is as $\max(a) - \min(a) = 7 - 0 = 7 \ge 5$.
You are given an array $a$ of $n$ integers. Find some interesting nonempty subarray of $a$, or tell that it doesn't exist.
An array $b$ is a subarray of an array $a$ if $b$ can be obtained from $a$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end. In particular, an array is a subarray of itself.

Input
The first line contains integer number $t$ ($1 \le t \le 10\,000$). Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($2\le n \le 2\cdot 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0\le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "NO" in a separate line if there is no interesting nonempty subarray in $a$.
Otherwise, output "YES" in a separate line. In the next line, output two integers $l$ and $r$ ($1\le l \le r \le n$) — bounds of the chosen subarray. If there are multiple answers, print any.
You can print each letter in any case (upper or lower).

Note
In the second test case of the example, one of the interesting subarrays is $a = [2, 0, 1, 9]$: $\max(a) - \min(a) = 9 - 0 = 9 \ge 4$.


---

## 1272B (rating 1200)
**Title:** Snow Walking Robot
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently you have bought a snow walking robot and brought it home. Suppose your home is a cell $(0, 0)$ on an infinite grid.
You also have the sequence of instructions of this robot. It is written as the string $s$ consisting of characters 'L', 'R', 'U' and 'D'. If the robot is in the cell $(x, y)$ right now, he can move to one of the adjacent cells (depending on the current instruction).
If the current instruction is 'L', then the robot can move to the left to $(x - 1, y)$;
if the current instruction is 'R', then the robot can move to the right to $(x + 1, y)$;
if the current instruction is 'U', then the robot can move to the top to $(x, y + 1)$;
if the current instruction is 'D', then the robot can move to the bottom to $(x, y - 1)$.

You've noticed the warning on the last page of the manual: if the robot visits some cell (except $(0, 0)$) twice then it breaks.
So the sequence of instructions is valid if the robot starts in the cell $(0, 0)$, performs the given instructions, visits no cell other than $(0, 0)$ two or more times and ends the path in the cell $(0, 0)$. Also cell $(0, 0)$ should be visited at most two times: at the beginning and at the end (if the path is empty then it is visited only once). For example, the following sequences of instructions are considered valid: "UD", "RL", "UUURULLDDDDLDDRRUU", and the following are considered invalid: "U" (the endpoint is not $(0, 0)$) and "UUDD" (the cell $(0, 1)$ is visited twice).
The initial sequence of instructions, however, might be not valid. You don't want your robot to break so you decided to reprogram it in the following way: you will remove some (possibly, all or none) instructions from the initial sequence of instructions, then rearrange the remaining instructions as you wish and turn on your robot to move.
Your task is to remove as few instructions from the initial sequence as possible and rearrange the remaining ones so that the sequence is valid. Report the valid sequence of the maximum length you can obtain.
Note that you can choose any order of remaining instructions (you don't need to minimize the number of swaps or any other similar metric).
You have to answer $q$ independent test cases.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 2 \cdot 10^4$) — the number of test cases.
The next $q$ lines contain test cases. The $i$-th test case is given as the string $s$ consisting of at least $1$ and no more than $10^5$ characters 'L', 'R', 'U' and 'D' — the initial sequence of instructions.
It is guaranteed that the sum of $|s|$ (where $|s|$ is the length of $s$) does not exceed $10^5$ over all test cases ($\sum |s| \le 10^5$).

Output
For each test case print the answer on it. In the first line print the maximum number of remaining instructions. In the second line print the valid sequence of remaining instructions $t$ the robot has to perform. The moves are performed from left to right in the order of the printed sequence. If there are several answers, you can print any. If the answer is $0$, you are allowed to print an empty line (but you can don't print it).

Note
There are only two possible answers in the first test case: "LR" and "RL".
The picture corresponding to the second test case:
[img] Note that the direction of traverse does not matter Another correct answer to the third test case: "URDDLLLUURDR".


---

## 1272C (rating 1200)
**Title:** Yet Another Broken Keyboard
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently, Norge found a string $s = s_1 s_2 \ldots s_n$ consisting of $n$ lowercase Latin letters. As an exercise to improve his typing speed, he decided to type all substrings of the string $s$. Yes, all $\frac{n (n + 1)}{2}$ of them!
A substring of $s$ is a non-empty string $x = s[a \ldots b] = s_{a} s_{a + 1} \ldots s_{b}$ ($1 \leq a \leq b \leq n$). For example, "auto" and "ton" are substrings of "automaton".
Shortly after the start of the exercise, Norge realized that his keyboard was broken, namely, he could use only $k$ Latin letters $c_1, c_2, \ldots, c_k$ out of $26$.
After that, Norge became interested in how many substrings of the string $s$ he could still type using his broken keyboard. Help him to find this number.

Input
The first line contains two space-separated integers $n$ and $k$ ($1 \leq n \leq 2 \cdot 10^5$, $1 \leq k \leq 26$) — the length of the string $s$ and the number of Latin letters still available on the keyboard.
The second line contains the string $s$ consisting of exactly $n$ lowercase Latin letters.
The third line contains $k$ space-separated distinct lowercase Latin letters $c_1, c_2, \ldots, c_k$ — the letters still available on the keyboard.

Output
Print a single number — the number of substrings of $s$ that can be typed using only available letters $c_1, c_2, \ldots, c_k$.

Note
In the first example Norge can print substrings $s[1\ldots2]$, $s[2\ldots3]$, $s[1\ldots3]$, $s[1\ldots1]$, $s[2\ldots2]$, $s[3\ldots3]$, $s[5\ldots6]$, $s[6\ldots7]$, $s[5\ldots7]$, $s[5\ldots5]$, $s[6\ldots6]$, $s[7\ldots7]$.


---

## 1277B (rating 1200)
**Title:** Make Them Odd
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ positive integers $a_1, a_2, \dots, a_n$. For the one move you can choose any even value $c$ and divide by two all elements that equal $c$.
For example, if $a=[6,8,12,6,3,12]$ and you choose $c=6$, and $a$ is transformed into $a=[3,8,12,3,3,12]$ after the move.
You need to find the minimal number of moves for transforming $a$ to an array of only odd integers (each element shouldn't be divisible by $2$).

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the input. Then $t$ test cases follow.
The first line of a test case contains $n$ ($1 \le n \le 2\cdot10^5$) — the number of integers in the sequence $a$. The second line contains positive integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$).
The sum of $n$ for all test cases in the input doesn't exceed $2\cdot10^5$.

Output
For $t$ test cases print the answers in the order of test cases in the input. The answer for the test case is the minimal number of moves needed to make all numbers in the test case odd (i.e. not divisible by $2$).

Note
In the first test case of the example, the optimal sequence of moves can be as follows:
before making moves $a=[40, 6, 40, 3, 20, 1]$;
choose $c=6$;
now $a=[40, 3, 40, 3, 20, 1]$;
choose $c=40$;
now $a=[20, 3, 20, 3, 20, 1]$;
choose $c=20$;
now $a=[10, 3, 10, 3, 10, 1]$;
choose $c=10$;
now $a=[5, 3, 5, 3, 5, 1]$ — all numbers are odd.

Thus, all numbers became odd after $4$ moves. In $3$ or fewer moves, you cannot make them all odd.


---

## 1294B (rating 1200)
**Title:** Collecting Packages
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a robot in a warehouse and $n$ packages he wants to collect. The warehouse can be represented as a coordinate grid. Initially, the robot stays at the point $(0, 0)$. The $i$-th package is at the point $(x_i, y_i)$. It is guaranteed that there are no two packages at the same point. It is also guaranteed that the point $(0, 0)$ doesn't contain a package.
The robot is semi-broken and only can move up ('U') and right ('R'). In other words, in one move the robot can go from the point $(x, y)$ to the point ($x + 1, y$) or to the point $(x, y + 1)$.
As we say above, the robot wants to collect all $n$ packages (in arbitrary order). He wants to do it with the minimum possible number of moves. If there are several possible traversals, the robot wants to choose the lexicographically smallest path.
The string $s$ of length $n$ is lexicographically less than the string $t$ of length $n$ if there is some index $1 \le j \le n$ that for all $i$ from $1$ to $j-1$ $s_i = t_i$ and $s_j \lt t_j$. It is the standard comparison of string, like in a dictionary. Most programming languages compare strings in this way.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 100$) — the number of test cases. Then test cases follow.
The first line of a test case contains one integer $n$ ($1 \le n \le 1000$) — the number of packages.
The next $n$ lines contain descriptions of packages. The $i$-th package is given as two integers $x_i$ and $y_i$ ($0 \le x_i, y_i \le 1000$) — the $x$-coordinate of the package and the $y$-coordinate of the package.
It is guaranteed that there are no two packages at the same point. It is also guaranteed that the point $(0, 0)$ doesn't contain a package.
The sum of all values $n$ over test cases in the test doesn't exceed $1000$.

Output
Print the answer for each test case.
If it is impossible to collect all $n$ packages in some order starting from ($0,0$), print "NO" on the first line.
Otherwise, print "YES" in the first line. Then print the shortest path — a string consisting of characters 'R' and 'U'. Among all such paths choose the lexicographically smallest path.
Note that in this problem "YES" and "NO" can be only uppercase words, i.e. "Yes", "no" and "YeS" are not acceptable.

Note
For the first test case in the example the optimal path RUUURRRRUU is shown below:
[img]


---

## 1305B (rating 1200)
**Title:** Kuroni and Simple Strings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Now that Kuroni has reached 10 years old, he is a big boy and doesn't like arrays of integers as presents anymore. This year he wants a Bracket sequence as a Birthday present. More specifically, he wants a bracket sequence so complex that no matter how hard he tries, he will not be able to remove a simple subsequence!
We say that a string formed by $n$ characters '(' or ')' is simple if its length $n$ is even and positive, its first $\frac{n}{2}$ characters are '(', and its last $\frac{n}{2}$ characters are ')'. For example, the strings () and (()) are simple, while the strings )( and ()() are not simple.
Kuroni will be given a string formed by characters '(' and ')' (the given string is not necessarily simple). An operation consists of choosing a subsequence of the characters of the string that forms a simple string and removing all the characters of this subsequence from the string. Note that this subsequence doesn't have to be continuous. For example, he can apply the operation to the string ')()(()))', to choose a subsequence of bold characters, as it forms a simple string '(())', delete these bold characters from the string and to get '))()'.
Kuroni has to perform the minimum possible number of operations on the string, in such a way that no more operations can be performed on the remaining string. The resulting string does not have to be empty.
Since the given string is too large, Kuroni is unable to figure out how to minimize the number of operations. Can you help him do it instead?
A sequence of characters $a$ is a subsequence of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) characters.

Input
The only line of input contains a string $s$ ($1 \le |s| \le 1000$) formed by characters '(' and ')', where $|s|$ is the length of $s$.

Output
In the first line, print an integer $k$ — the minimum number of operations you have to apply. Then, print $2k$ lines describing the operations in the following format:
For each operation, print a line containing an integer $m$ — the number of characters in the subsequence you will remove.
Then, print a line containing $m$ integers $1 \le a_1 \lt a_2 \lt \dots \lt a_m$ — the indices of the characters you will remove. All integers must be less than or equal to the length of the current string, and the corresponding subsequence must form a simple string.
If there are multiple valid sequences of operations with the smallest $k$, you may print any of them.

Note
In the first sample, the string is '(()(('. The operation described corresponds to deleting the bolded subsequence. The resulting string is '(((', and no more operations can be performed on it. Another valid answer is choosing indices $2$ and $3$, which results in the same final string.
In the second sample, it is already impossible to perform any operations.


---

## 1311B (rating 1200)
**Title:** WeirdSort
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$.
You are also given a set of distinct positions $p_1, p_2, \dots, p_m$, where $1 \le p_i \lt n$. The position $p_i$ means that you can swap elements $a[p_i]$ and $a[p_i + 1]$. You can apply this operation any number of times for each of the given positions.
Your task is to determine if it is possible to sort the initial array in non-decreasing order ($a_1 \le a_2 \le \dots \le a_n$) using only allowed swaps.
For example, if $a = [3, 2, 1]$ and $p = [1, 2]$, then we can first swap elements $a[2]$ and $a[3]$ (because position $2$ is contained in the given set $p$). We get the array $a = [3, 1, 2]$. Then we swap $a[1]$ and $a[2]$ (position $1$ is also contained in $p$). We get the array $a = [1, 3, 2]$. Finally, we swap $a[2]$ and $a[3]$ again and get the array $a = [1, 2, 3]$, sorted in non-decreasing order.
You can see that if $a = [4, 1, 2, 3]$ and $p = [3, 2]$ then you cannot sort the array.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 100$) — the number of test cases.
Then $t$ test cases follow. The first line of each test case contains two integers $n$ and $m$ ($1 \le m \lt n \le 100$) — the number of elements in $a$ and the number of elements in $p$. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 100$). The third line of the test case contains $m$ integers $p_1, p_2, \dots, p_m$ ($1 \le p_i \lt n$, all $p_i$ are distinct) — the set of positions described in the problem statement.

Output
For each test case, print the answer — "YES" (without quotes) if you can sort the initial array in non-decreasing order ($a_1 \le a_2 \le \dots \le a_n$) using only allowed swaps. Otherwise, print "NO".


---

## 1315C (rating 1200)
**Title:** Restoring Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $b_1, b_2, \ldots, b_n$. Find the lexicographically minimal permutation $a_1, a_2, \ldots, a_{2n}$ such that $b_i = \min(a_{2i-1}, a_{2i})$, or determine that it is impossible.

Input
Each test contains one or more test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$).
The first line of each test case consists of one integer $n$ — the number of elements in the sequence $b$ ($1 \le n \le 100$).
The second line of each test case consists of $n$ different integers $b_1, \ldots, b_n$ — elements of the sequence $b$ ($1 \le b_i \le 2n$).
It is guaranteed that the sum of $n$ by all test cases doesn't exceed $100$.

Output
For each test case, if there is no appropriate permutation, print one number $-1$.
Otherwise, print $2n$ integers $a_1, \ldots, a_{2n}$ — required lexicographically minimal permutation of numbers from $1$ to $2n$.


---

## 1327B (rating 1200)
**Title:** Princesses and Princes
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The King of Berland Polycarp LXXXIV has $n$ daughters. To establish his power to the neighbouring kingdoms he wants to marry his daughters to the princes of these kingdoms. As a lucky coincidence there are $n$ other kingdoms as well.
So Polycarp LXXXIV has enumerated his daughters from $1$ to $n$ and the kingdoms from $1$ to $n$. For each daughter he has compiled a list of kingdoms princes of which she wanted to marry.
Polycarp LXXXIV is very busy, so he finds a couple for his daughters greedily one after another.
For the first daughter he takes the kingdom with the lowest number from her list and marries the daughter to their prince. For the second daughter he takes the kingdom with the lowest number from her list, prince of which hasn't been taken already. If there are no free princes in the list then the daughter marries nobody and Polycarp LXXXIV proceeds to the next daughter. The process ends after the $n$-th daughter.
For example, let there be $4$ daughters and kingdoms, the lists daughters have are $[2, 3]$, $[1, 2]$, $[3, 4]$, $[3]$, respectively.
[img] In that case daughter $1$ marries the prince of kingdom $2$, daughter $2$ marries the prince of kingdom $1$, daughter $3$ marries the prince of kingdom $3$, leaving daughter $4$ nobody to marry to.
Actually, before starting the marriage process Polycarp LXXXIV has the time to convince one of his daughters that some prince is also worth marrying to. Effectively, that means that he can add exactly one kingdom to exactly one of his daughter's list. Note that this kingdom should not be present in the daughter's list.
Polycarp LXXXIV wants to increase the number of married couples.
Unfortunately, what he doesn't have the time for is determining what entry to add. If there is no way to increase the total number of married couples then output that the marriages are already optimal. Otherwise, find such an entry that the total number of married couples increases if Polycarp LXXXIV adds it.
If there are multiple ways to add an entry so that the total number of married couples increases then print any of them.
For your and our convenience you are asked to answer $t$ independent test cases.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases.
Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of daughters and the number of kingdoms.
Each of the next $n$ lines contains the description of each daughter's list. The first integer $k$ ($0 \le k \le n$) is the number of entries in the $i$-th daughter's list. After that $k$ distinct integers follow $g_i[1], g_i[2], \dots, g_i[k]$ ($1 \le g_i[j] \le n$) — the indices of the kingdoms in the list in the increasing order ($g_i[1] \lt g_i[2] \lt \dots \lt g_i[k]$).
It's guaranteed that the total number of daughters over all test cases does not exceed $10^5$.
It's also guaranteed that the total number of kingdoms in lists over all test cases does not exceed $10^5$.

Output
For each test case print the answer to it.
Print "IMPROVE" in the first line if Polycarp LXXXIV can add some kingdom to some of his daughter's list so that the total number of married couples increases. The second line then should contain two integers — the index of the daughter and the index of the kingdom Polycarp LXXXIV should add to that daughter's list.
If there are multiple ways to add an entry so that the total number of married couples increases then print any of them.
Otherwise the only line should contain one word "OPTIMAL".

Note
The first test case is depicted in the statement. Adding the fourth kingdom to the list of the fourth daughter makes her marry the prince of the fourth kingdom.
In the second test case any new entry will increase the number of marriages from $0$ to $1$.
In the third and the fourth test cases there is no way to add an entry.
In the fifth test case there is no way to change the marriages by adding any entry.


---

## 1328C (rating 1200)
**Title:** Ternary XOR
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A number is ternary if it contains only digits $0$, $1$ and $2$. For example, the following numbers are ternary: $1022$, $11$, $21$, $2002$.
You are given a long ternary number $x$. The first (leftmost) digit of $x$ is guaranteed to be $2$, the other digits of $x$ can be $0$, $1$ or $2$.
Let's define the ternary XOR operation $\odot$ of two ternary numbers $a$ and $b$ (both of length $n$) as a number $c = a \odot b$ of length $n$, where $c_i = (a_i + b_i) \% 3$ (where $\%$ is modulo operation). In other words, add the corresponding digits and take the remainders of the sums when divided by $3$. For example, $10222 \odot 11021 = 21210$.
Your task is to find such ternary numbers $a$ and $b$ both of length $n$ and both without leading zeros that $a \odot b = x$ and $max(a, b)$ is the minimum possible.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow. The first line of the test case contains one integer $n$ ($1 \le n \le 5 \cdot 10^4$) — the length of $x$. The second line of the test case contains ternary number $x$ consisting of $n$ digits $0, 1$ or $2$. It is guaranteed that the first digit of $x$ is $2$. It is guaranteed that the sum of $n$ over all test cases does not exceed $5 \cdot 10^4$ ($\sum n \le 5 \cdot 10^4$).

Output
For each test case, print the answer — two ternary integers $a$ and $b$ both of length $n$ and both without leading zeros such that $a \odot b = x$ and $max(a, b)$ is the minimum possible. If there are several answers, you can print any.


---

## 1334A (rating 1200)
**Title:** Level Statistics
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp has recently created a new level in this cool new game Berlio Maker 85 and uploaded it online. Now players from all over the world can try his level.
All levels in this game have two stats to them: the number of plays and the number of clears. So when a player attempts the level, the number of plays increases by $1$. If he manages to finish the level successfully then the number of clears increases by $1$ as well. Note that both of the statistics update at the same time (so if the player finishes the level successfully then the number of plays will increase at the same time as the number of clears).
Polycarp is very excited about his level, so he keeps peeking at the stats to know how hard his level turns out to be.
So he peeked at the stats $n$ times and wrote down $n$ pairs of integers — $(p_1, c_1), (p_2, c_2), \dots, (p_n, c_n)$, where $p_i$ is the number of plays at the $i$-th moment of time and $c_i$ is the number of clears at the same moment of time. The stats are given in chronological order (i.e. the order of given pairs is exactly the same as Polycarp has written down).
Between two consecutive moments of time Polycarp peeked at the stats many players (but possibly zero) could attempt the level.
Finally, Polycarp wonders if he hasn't messed up any records and all the pairs are correct. If there could exist such a sequence of plays (and clears, respectively) that the stats were exactly as Polycarp has written down, then he considers his records correct.
Help him to check the correctness of his records.
For your convenience you have to answer multiple independent test cases.

Input
The first line contains a single integer $T$ $(1 \le T \le 500)$ — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 100$) — the number of moments of time Polycarp peeked at the stats.
Each of the next $n$ lines contains two integers $p_i$ and $c_i$ ($0 \le p_i, c_i \le 1000$) — the number of plays and the number of clears of the level at the $i$-th moment of time.
Note that the stats are given in chronological order.

Output
For each test case print a single line.
If there could exist such a sequence of plays (and clears, respectively) that the stats were exactly as Polycarp has written down, then print "YES".
Otherwise, print "NO".
You can print each letter in any case (upper or lower).

Note
In the first test case at the third moment of time the number of clears increased but the number of plays did not, that couldn't have happened.
The second test case is a nice example of a Super Expert level.
In the third test case the number of plays decreased, which is impossible.
The fourth test case is probably an auto level with a single jump over the spike.
In the fifth test case the number of clears decreased, which is also impossible.
Nobody wanted to play the sixth test case; Polycarp's mom attempted it to make him feel better, however, she couldn't clear it.


---

## 1339B (rating 1200)
**Title:** Sorted Adjacent Differences
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have array of $n$ numbers $a_{1}, a_{2}, \ldots, a_{n}$.
Rearrange these numbers to satisfy $|a_{1} - a_{2}| \le |a_{2} - a_{3}| \le \ldots \le |a_{n-1} - a_{n}|$, where $|x|$ denotes absolute value of $x$. It's always possible to find such rearrangement.
Note that all numbers in $a$ are not necessarily different. In other words, some numbers of $a$ may be same.
You have to answer independent $t$ test cases.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^{4}$) — the number of test cases.
The first line of each test case contains single integer $n$ ($3 \le n \le 10^{5}$) — the length of array $a$. It is guaranteed that the sum of values of $n$ over all test cases in the input does not exceed $10^{5}$.
The second line of each test case contains $n$ integers $a_{1}, a_{2}, \ldots, a_{n}$ ($-10^{9} \le a_{i} \le 10^{9}$).

Output
For each test case, print the rearranged version of array $a$ which satisfies given condition. If there are multiple valid rearrangements, print any of them.

Note
In the first test case, after given rearrangement, $|a_{1} - a_{2}| = 0 \le |a_{2} - a_{3}| = 1 \le |a_{3} - a_{4}| = 2 \le |a_{4} - a_{5}| = 2 \le |a_{5} - a_{6}| = 10$. There are other possible answers like "5 4 5 6 -2 8".
In the second test case, after given rearrangement, $|a_{1} - a_{2}| = 1 \le |a_{2} - a_{3}| = 2 \le |a_{3} - a_{4}| = 4$. There are other possible answers like "2 4 8 1".


---

## 1343C (rating 1200)
**Title:** Alternating Subsequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Recall that the sequence $b$ is a a subsequence of the sequence $a$ if $b$ can be derived from $a$ by removing zero or more elements without changing the order of the remaining elements. For example, if $a=[1, 2, 1, 3, 1, 2, 1]$, then possible subsequences are: $[1, 1, 1, 1]$, $[3]$ and $[1, 2, 1, 3, 1, 2, 1]$, but not $[3, 2, 3]$ and $[1, 1, 1, 1, 2]$.
You are given a sequence $a$ consisting of $n$ positive and negative elements (there is no zeros in the sequence).
Your task is to choose maximum by size (length) alternating subsequence of the given sequence (i.e. the sign of each next element is the opposite from the sign of the current element, like positive-negative-positive and so on or negative-positive-negative and so on). Among all such subsequences, you have to choose one which has the maximum sum of elements.
In other words, if the maximum length of alternating subsequence is $k$ then your task is to find the maximum sum of elements of some alternating subsequence of length $k$.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in $a$. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($-10^9 \le a_i \le 10^9, a_i \ne 0$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each test case, print the answer — the maximum sum of the maximum by size (length) alternating subsequence of $a$.

Note
In the first test case of the example, one of the possible answers is $[1, 2, \underline{3}, \underline{-1}, -2]$.
In the second test case of the example, one of the possible answers is $[-1, -2, \underline{-1}, -3]$.
In the third test case of the example, one of the possible answers is $[\underline{-2}, 8, 3, \underline{8}, \underline{-4}, -15, \underline{5}, \underline{-2}, -3, \underline{1}]$.
In the fourth test case of the example, one of the possible answers is $[\underline{1}, \underline{-1000000000}, \underline{1}, \underline{-1000000000}, \underline{1}, \underline{-1000000000}]$.


---

## 1352B (rating 1200)
**Title:** Same Parity Summands
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two positive integers $n$ ($1 \le n \le 10^9$) and $k$ ($1 \le k \le 100$). Represent the number $n$ as the sum of $k$ positive integers of the same parity (have the same remainder when divided by $2$).
In other words, find $a_1, a_2, \ldots, a_k$ such that all $a_i \gt 0$, $n = a_1 + a_2 + \ldots + a_k$ and either all $a_i$ are even or all $a_i$ are odd at the same time.
If such a representation does not exist, then report it.

Input
The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases in the input. Next, $t$ test cases are given, one per line.
Each test case is two positive integers $n$ ($1 \le n \le 10^9$) and $k$ ($1 \le k \le 100$).

Output
For each test case print:
YES and the required values $a_i$, if the answer exists (if there are several answers, print any of them);
NO if the answer does not exist.

The letters in the words YES and NO can be printed in any case.


---

## 1352C (rating 1200)
**Title:** K-th Not Divisible by n
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two positive integers $n$ and $k$. Print the $k$-th positive integer that is not divisible by $n$.
For example, if $n=3$, and $k=7$, then all numbers that are not divisible by $3$ are: $1, 2, 4, 5, 7, 8, 10, 11, 13 \dots$. The $7$-th number among them is $10$.

Input
The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases in the input. Next, $t$ test cases are given, one per line.
Each test case is two positive integers $n$ ($2 \le n \le 10^9$) and $k$ ($1 \le k \le 10^9$).

Output
For each test case print the $k$-th positive integer that is not divisible by $n$.


---

## 1354B (rating 1200)
**Title:** Ternary String
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ such that each its character is either 1, 2, or 3. You have to choose the shortest contiguous substring of $s$ such that it contains each of these three characters at least once.
A contiguous substring of string $s$ is a string that can be obtained from $s$ by removing some (possibly zero) characters from the beginning of $s$ and some (possibly zero) characters from the end of $s$.

Input
The first line contains one integer $t$ ($1 \le t \le 20000$) — the number of test cases.
Each test case consists of one line containing the string $s$ ($1 \le |s| \le 200000$). It is guaranteed that each character of $s$ is either 1, 2, or 3.
The sum of lengths of all strings in all test cases does not exceed $200000$.

Output
For each test case, print one integer — the length of the shortest contiguous substring of $s$ containing all three types of characters at least once. If there is no such substring, print $0$ instead.

Note
Consider the example test:
In the first test case, the substring 123 can be used.
In the second test case, the substring 213 can be used.
In the third test case, the substring 1223 can be used.
In the fourth test case, the substring 3221 can be used.
In the fifth test case, there is no character 3 in $s$.
In the sixth test case, there is no character 1 in $s$.
In the seventh test case, the substring 3112 can be used.


---

## 1355A (rating 1200)
**Title:** Sequence with Digits
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's define the following recurrence: $$a_{n+1} = a_{n} + minDigit(a_{n}) \cdot maxDigit(a_{n}).$$
Here $minDigit(x)$ and $maxDigit(x)$ are the minimal and maximal digits in the decimal representation of $x$ without leading zeroes. For examples refer to notes.
Your task is calculate $a_{K}$ for given $a_{1}$ and $K$.

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of independent test cases.
Each test case consists of a single line containing two integers $a_{1}$ and $K$ ($1 \le a_{1} \le 10^{18}$, $1 \le K \le 10^{16}$) separated by a space.

Output
For each test case print one integer $a_{K}$ on a separate line.

Note
$a_{1} = 487$
$a_{2} = a_{1} + minDigit(a_{1}) \cdot maxDigit(a_{1}) = 487 + \min (4, 8, 7) \cdot \max (4, 8, 7) = 487 + 4 \cdot 8 = 519$
$a_{3} = a_{2} + minDigit(a_{2}) \cdot maxDigit(a_{2}) = 519 + \min (5, 1, 9) \cdot \max (5, 1, 9) = 519 + 1 \cdot 9 = 528$
$a_{4} = a_{3} + minDigit(a_{3}) \cdot maxDigit(a_{3}) = 528 + \min (5, 2, 8) \cdot \max (5, 2, 8) = 528 + 2 \cdot 8 = 544$
$a_{5} = a_{4} + minDigit(a_{4}) \cdot maxDigit(a_{4}) = 544 + \min (5, 4, 4) \cdot \max (5, 4, 4) = 544 + 4 \cdot 5 = 564$
$a_{6} = a_{5} + minDigit(a_{5}) \cdot maxDigit(a_{5}) = 564 + \min (5, 6, 4) \cdot \max (5, 6, 4) = 564 + 4 \cdot 6 = 588$
$a_{7} = a_{6} + minDigit(a_{6}) \cdot maxDigit(a_{6}) = 588 + \min (5, 8, 8) \cdot \max (5, 8, 8) = 588 + 5 \cdot 8 = 628$


---

## 1355B (rating 1200)
**Title:** Young Explorers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Young wilderness explorers set off to their first expedition led by senior explorer Russell. Explorers went into a forest, set up a camp and decided to split into groups to explore as much interesting locations as possible. Russell was trying to form groups, but ran into some difficulties...
Most of the young explorers are inexperienced, and sending them alone would be a mistake. Even Russell himself became senior explorer not long ago. Each of young explorers has a positive integer parameter $e_i$ — his inexperience. Russell decided that an explorer with inexperience $e$ can only join the group of $e$ or more people.
Now Russell needs to figure out how many groups he can organize. It's not necessary to include every explorer in one of the groups: some can stay in the camp. Russell is worried about this expedition, so he asked you to help him.

Input
The first line contains the number of independent test cases $T$($1 \leq T \leq 2 \cdot 10^5$). Next $2T$ lines contain description of test cases.
The first line of description of each test case contains the number of young explorers $N$ ($1 \leq N \leq 2 \cdot 10^5$).
The second line contains $N$ integers $e_1, e_2, \ldots, e_N$ ($1 \leq e_i \leq N$), where $e_i$ is the inexperience of the $i$-th explorer.
It's guaranteed that sum of all $N$ doesn't exceed $3 \cdot 10^5$.

Output
Print $T$ numbers, each number on a separate line.
In $i$-th line print the maximum number of groups Russell can form in $i$-th test case.

Note
In the first example we can organize three groups. There will be only one explorer in each group. It's correct because inexperience of each explorer equals to $1$, so it's not less than the size of his group.
In the second example we can organize two groups. Explorers with inexperience $1$, $2$ and $3$ will form the first group, and the other two explorers with inexperience equal to $2$ will form the second group.
This solution is not unique. For example, we can form the first group using the three explorers with inexperience equal to $2$, and the second group using only one explorer with inexperience equal to $1$. In this case the young explorer with inexperience equal to $3$ will not be included in any group.


---

## 1362B (rating 1200)
**Title:** Johnny and His Hobbies
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Among Johnny's numerous hobbies, there are two seemingly harmless ones: applying bitwise operations and sneaking into his dad's office. As it is usually the case with small children, Johnny is unaware that combining these two activities can get him in a lot of trouble.
There is a set $S$ containing very important numbers on his dad's desk. The minute Johnny heard about it, he decided that it's a good idea to choose a positive integer $k$ and replace each element $s$ of the set $S$ with $s \oplus k$ ($\oplus$ denotes the exclusive or operation).
Help him choose such $k$ that Johnny's dad will not see any difference after his son is done playing (i.e. Johnny will get the same set as before playing). It is possible that no such number exists. It is also possible that there are many of them. In such a case, output the smallest one. Note that the order of elements in a set doesn't matter, i.e. set $\{1, 2, 3\}$ equals to set $\{2, 1, 3\}$.
Formally, find the smallest positive integer $k$ such that $\{s \oplus k | s \in S\} = S$ or report that there is no such number.
For example, if $S = \{1, 3, 4\}$ and $k = 2$, new set will be equal to $\{3, 1, 6\}$. If $S = \{0, 1, 2, 3\}$ and $k = 1$, after playing set will stay the same.

Input
In the first line of input, there is a single integer $t$ ($1 \leq t \leq 1024$), the number of test cases. In the next lines, $t$ test cases follow. Each of them consists of two lines.
In the first line there is a single integer $n$ ($1 \leq n \leq 1024$) denoting the number of elements in set $S$. Second line consists of $n$ distinct integers $s_i$ ($0 \leq s_i \lt 1024$), elements of $S$.
It is guaranteed that the sum of $n$ over all test cases will not exceed $1024$.

Output
Print $t$ lines; $i$-th line should contain the answer to the $i$-th test case, the minimal positive integer $k$ satisfying the conditions or $-1$ if no such $k$ exists.

Note
In the first test case, the answer is $1$ because it is a minimum positive integer and it satisfies all the conditions.


---

## 1363A (rating 1200)
**Title:** Odd Selection
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Shubham has an array $a$ of size $n$, and wants to select exactly $x$ elements from it, such that their sum is odd. These elements do not have to be consecutive. The elements of the array are not guaranteed to be distinct.
Tell him whether he can do so.

Input
The first line of the input contains a single integer $t$ $(1\le t \le 100)$ — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $x$ $(1 \le x \le n \le 1000)$ — the length of the array and the number of elements you need to choose.
The next line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ $(1 \le a_i \le 1000)$ — elements of the array.

Output
For each test case, print "Yes" or "No" depending on whether it is possible to choose $x$ elements such that their sum is odd.
You may print every letter in any case you want.

Note
For $1$st case: We must select element $999$, and the sum is odd.
For $2$nd case: We must select element $1000$, so overall sum is not odd.
For $3$rd case: We can select element $51$.
For $4$th case: We must select both elements $50$ and $51$ — so overall sum is odd.
For $5$th case: We must select all elements — but overall sum is not odd.


---

## 1364A (rating 1200)
**Title:** XXXXX
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ehab loves number theory, but for some reason he hates the number $x$. Given an array $a$, find the length of its longest subarray such that the sum of its elements isn't divisible by $x$, or determine that such subarray doesn't exist.
An array $a$ is a subarray of an array $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
The first line contains an integer $t$ $(1 \le t \le 5)$ — the number of test cases you need to solve. The description of the test cases follows.
The first line of each test case contains 2 integers $n$ and $x$ ($1 \le n \le 10^5$, $1 \le x \le 10^4$) — the number of elements in the array $a$ and the number that Ehab hates.
The second line contains $n$ space-separated integers $a_1$, $a_2$, $\ldots$, $a_{n}$ ($0 \le a_i \le 10^4$) — the elements of the array $a$.

Output
For each testcase, print the length of the longest subarray whose sum isn't divisible by $x$. If there's no such subarray, print $-1$.

Note
In the first test case, the subarray $[2,3]$ has sum of elements $5$, which isn't divisible by $3$.
In the second test case, the sum of elements of the whole array is $6$, which isn't divisible by $4$.
In the third test case, all subarrays have an even sum, so the answer is $-1$.


---

## 1369B (rating 1200)
**Title:** AccurateLee
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Lee was cleaning his house for the party when he found a messy string under the carpets. Now he'd like to make it clean accurately and in a stylish way...
The string $s$ he found is a binary string of length $n$ (i. e. string consists only of 0-s and 1-s).
In one move he can choose two consecutive characters $s_i$ and $s_{i+1}$, and if $s_i$ is 1 and $s_{i + 1}$ is 0, he can erase exactly one of them (he can choose which one to erase but he can't erase both characters simultaneously). The string shrinks after erasing.
Lee can make an arbitrary number of moves (possibly zero) and he'd like to make the string $s$ as clean as possible. He thinks for two different strings $x$ and $y$, the shorter string is cleaner, and if they are the same length, then the lexicographically smaller string is cleaner.
Now you should answer $t$ test cases: for the $i$-th test case, print the cleanest possible string that Lee can get by doing some number of moves.
Small reminder: if we have two strings $x$ and $y$ of the same length then $x$ is lexicographically smaller than $y$ if there is a position $i$ such that $x_1 = y_1$, $x_2 = y_2$,..., $x_{i - 1} = y_{i - 1}$ and $x_i \lt y_i$.

Input
The first line contains the integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Next $2t$ lines contain test cases — one per two lines.
The first line of each test case contains the integer $n$ ($1 \le n \le 10^5$) — the length of the string $s$.
The second line contains the binary string $s$. The string $s$ is a string of length $n$ which consists only of zeroes and ones.
It's guaranteed that sum of $n$ over test cases doesn't exceed $10^5$.

Output
Print $t$ answers — one per test case.
The answer to the $i$-th test case is the cleanest string Lee can get after doing some number of moves (possibly zero).

Note
In the first test case, Lee can't perform any moves.
In the second test case, Lee should erase $s_2$.
In the third test case, Lee can make moves, for example, in the following order: 11001101 $\rightarrow$ 1100101 $\rightarrow$ 110101 $\rightarrow$ 10101 $\rightarrow$ 1101 $\rightarrow$ 101 $\rightarrow$ 01.


---

## 1371B (rating 1200)
**Title:** Magical Calendar
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A competitive eater, Alice is scheduling some practices for an eating contest on a magical calendar. The calendar is unusual because a week contains not necessarily $7$ days!
In detail, she can choose any integer $k$ which satisfies $1 \leq k \leq r$, and set $k$ days as the number of days in a week.
Alice is going to paint some $n$ consecutive days on this calendar. On this calendar, dates are written from the left cell to the right cell in a week. If a date reaches the last day of a week, the next day's cell is the leftmost cell in the next (under) row.
She wants to make all of the painted cells to be connected by side. It means, that for any two painted cells there should exist at least one sequence of painted cells, started in one of these cells, and ended in another, such that any two consecutive cells in this sequence are connected by side.
Alice is considering the shape of the painted cells. Two shapes are the same if there exists a way to make them exactly overlapped using only parallel moves, parallel to the calendar's sides.
For example, in the picture, a week has $4$ days and Alice paints $5$ consecutive days. [1] and [2] are different shapes, but [1] and [3] are equal shapes.
[img] Alice wants to know how many possible shapes exists if she set how many days a week has and choose consecutive $n$ days and paints them in calendar started in one of the days of the week. As was said before, she considers only shapes, there all cells are connected by side.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. Next $t$ lines contain descriptions of test cases.
For each test case, the only line contains two integers $n$, $r$ ($1 \le n \le 10^9, 1 \le r \le 10^9$).

Output
For each test case, print a single integer — the answer to the problem.
Please note, that the answer for some test cases won't fit into $32$-bit integer type, so you should use at least $64$-bit integer type in your programming language.

Note
In the first test case, Alice can set $1,2,3$ or $4$ days as the number of days in a week.
There are $6$ possible paintings shown in the picture, but there are only $4$ different shapes. So, the answer is $4$. Notice that the last example in the picture is an invalid painting because all cells are not connected by sides.
[img] In the last test case, be careful with the overflow issue, described in the output format.


---

## 1375B (rating 1200)
**Title:** Neighbor Grid
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a grid with $n$ rows and $m$ columns, where each cell has a non-negative integer written on it. We say the grid is good if for each cell the following condition holds: if it has a number $k \gt 0$ written on it, then exactly $k$ of its neighboring cells have a number greater than $0$ written on them. Note that if the number in the cell is $0$, there is no such restriction on neighboring cells.
You are allowed to take any number in the grid and increase it by $1$. You may apply this operation as many times as you want, to any numbers you want. Perform some operations (possibly zero) to make the grid good, or say that it is impossible. If there are multiple possible answers, you may find any of them.
Two cells are considered to be neighboring if they have a common edge.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \le t \le 5000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($2 \le n, m \le 300$) — the number of rows and columns, respectively.
The following $n$ lines contain $m$ integers each, the $j$-th element in the $i$-th line $a_{i, j}$ is the number written in the $j$-th cell of the $i$-th row ($0 \le a_{i, j} \le 10^9$).
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $10^5$.

Output
If it is impossible to obtain a good grid, print a single line containing "NO".
Otherwise, print a single line containing "YES", followed by $n$ lines each containing $m$ integers, which describe the final state of the grid. This final grid should be obtainable from the initial one by applying some operations (possibly zero).
If there are multiple possible answers, you may print any of them.

Note
In the first test case, we can obtain the resulting grid by increasing the number in row $2$, column $3$ once. Both of the cells that contain $1$ have exactly one neighbor that is greater than zero, so the grid is good. Many other solutions exist, such as the grid
$$0\;1\;0\;0$$ $$0\;2\;1\;0$$ $$0\;0\;0\;0$$ All of them are accepted as valid answers.
In the second test case, it is impossible to make the grid good.
In the third test case, notice that no cell has a number greater than zero on it, so the grid is automatically good.


---

## 1384A (rating 1200)
**Title:** Common Prefixes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The length of the longest common prefix of two strings $s = s_1 s_2 \ldots s_n$ and $t = t_1 t_2 \ldots t_m$ is defined as the maximum integer $k$ ($0 \le k \le min(n,m)$) such that $s_1 s_2 \ldots s_k$ equals $t_1 t_2 \ldots t_k$.
Koa the Koala initially has $n+1$ strings $s_1, s_2, \dots, s_{n+1}$.
For each $i$ ($1 \le i \le n$) she calculated $a_i$ — the length of the longest common prefix of $s_i$ and $s_{i+1}$.
Several days later Koa found these numbers, but she couldn't remember the strings.
So Koa would like to find some strings $s_1, s_2, \dots, s_{n+1}$ which would have generated numbers $a_1, a_2, \dots, a_n$. Can you help her?
If there are many answers print any. We can show that answer always exists for the given constraints.

Input
Each test contains multiple test cases. The first line contains $t$ ($1 \le t \le 100$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 100$) — the number of elements in the list $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 50$) — the elements of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $100$.

Output
For each test case:
Output $n+1$ lines. In the $i$-th line print string $s_i$ ($1 \le |s_i| \le 200$), consisting of lowercase Latin letters. Length of the longest common prefix of strings $s_i$ and $s_{i+1}$ has to be equal to $a_i$.
If there are many answers print any. We can show that answer always exists for the given constraints.

Note
In the $1$-st test case one of the possible answers is $s = [aeren, ari, arousal, around, ari]$.
Lengths of longest common prefixes are:
Between $\color{red}{a}eren$ and $\color{red}{a}ri$ $\rightarrow 1$
Between $\color{red}{ar}i$ and $\color{red}{ar}ousal$ $\rightarrow 2$
Between $\color{red}{arou}sal$ and $\color{red}{arou}nd$ $\rightarrow 4$
Between $\color{red}{ar}ound$ and $\color{red}{ar}i$ $\rightarrow 2$


---

## 1385C (rating 1200)
**Title:** Make It Good
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers. You have to find the length of the smallest (shortest) prefix of elements you need to erase from $a$ to make it a good array. Recall that the prefix of the array $a=[a_1, a_2, \dots, a_n]$ is a subarray consisting several first elements: the prefix of the array $a$ of length $k$ is the array $[a_1, a_2, \dots, a_k]$ ($0 \le k \le n$).
The array $b$ of length $m$ is called good, if you can obtain a non-decreasing array $c$ ($c_1 \le c_2 \le \dots \le c_{m}$) from it, repeating the following operation $m$ times (initially, $c$ is empty):
select either the first or the last element of $b$, remove it from $b$, and append it to the end of the array $c$.

For example, if we do $4$ operations: take $b_1$, then $b_{m}$, then $b_{m-1}$ and at last $b_2$, then $b$ becomes $[b_3, b_4, \dots, b_{m-3}]$ and $c =[b_1, b_{m}, b_{m-1}, b_2]$.
Consider the following example: $b = [1, 2, 3, 4, 4, 2, 1]$. This array is good because we can obtain non-decreasing array $c$ from it by the following sequence of operations:
take the first element of $b$, so $b = [2, 3, 4, 4, 2, 1]$, $c = [1]$;
take the last element of $b$, so $b = [2, 3, 4, 4, 2]$, $c = [1, 1]$;
take the last element of $b$, so $b = [2, 3, 4, 4]$, $c = [1, 1, 2]$;
take the first element of $b$, so $b = [3, 4, 4]$, $c = [1, 1, 2, 2]$;
take the first element of $b$, so $b = [4, 4]$, $c = [1, 1, 2, 2, 3]$;
take the last element of $b$, so $b = [4]$, $c = [1, 1, 2, 2, 3, 4]$;
take the only element of $b$, so $b = []$, $c = [1, 1, 2, 2, 3, 4, 4]$ — $c$ is non-decreasing.

Note that the array consisting of one element is good.
Print the length of the shortest prefix of $a$ to delete (erase), to make $a$ to be a good array. Note that the required length can be $0$.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of $a$. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 2 \cdot 10^5$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each test case, print the answer: the length of the shortest prefix of elements you need to erase from $a$ to make it a good array.

Note
In the first test case of the example, the array $a$ is already good, so we don't need to erase any prefix.
In the second test case of the example, the initial array $a$ is not good. Let's erase first $4$ elements of $a$, the result is $[4, 5, 2]$. The resulting array is good. You can prove that if you erase fewer number of first elements, the result will not be good.


---

## 1392C (rating 1200)
**Title:** Omkar and Waterslide
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Omkar is building a waterslide in his water park, and he needs your help to ensure that he does it as efficiently as possible.
Omkar currently has $n$ supports arranged in a line, the $i$-th of which has height $a_i$. Omkar wants to build his waterslide from the right to the left, so his supports must be nondecreasing in height in order to support the waterslide. In $1$ operation, Omkar can do the following: take any contiguous subsegment of supports which is nondecreasing by heights and add $1$ to each of their heights.
Help Omkar find the minimum number of operations he needs to perform to make his supports able to support his waterslide!
An array $b$ is a subsegment of an array $c$ if $b$ can be obtained from $c$ by deletion of several (possibly zero or all) elements from the beginning and several (possibly zero or all) elements from the end.
An array $b_1, b_2, \dots, b_n$ is called nondecreasing if $b_i\le b_{i+1}$ for every $i$ from $1$ to $n-1$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 100$). Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the number of supports Omkar has.
The second line of each test case contains $n$ integers $a_{1},a_{2},...,a_{n}$ $(0 \leq a_{i} \leq 10^9)$ — the heights of the supports.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of operations Omkar needs to perform to make his supports able to support his waterslide.

Note
The subarray with which Omkar performs the operation is bolded.
In the first test case:
First operation:
$[5, 3, \textbf{2}, 5] \to [5, 3, \textbf{3}, 5]$

Second operation:
$[5, \textbf{3}, \textbf{3}, 5] \to [5, \textbf{4}, \textbf{4}, 5]$

Third operation:
$[5, \textbf{4}, \textbf{4}, 5] \to [5, \textbf{5}, \textbf{5}, 5]$

In the third test case, the array is already nondecreasing, so Omkar does $0$ operations.


---

## 1399C (rating 1200)
**Title:** Boats Competition
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ people who want to participate in a boat competition. The weight of the $i$-th participant is $w_i$. Only teams consisting of two people can participate in this competition. As an organizer, you think that it's fair to allow only teams with the same total weight.
So, if there are $k$ teams $(a_1, b_1)$, $(a_2, b_2)$, $\dots$, $(a_k, b_k)$, where $a_i$ is the weight of the first participant of the $i$-th team and $b_i$ is the weight of the second participant of the $i$-th team, then the condition $a_1 + b_1 = a_2 + b_2 = \dots = a_k + b_k = s$, where $s$ is the total weight of each team, should be satisfied.
Your task is to choose such $s$ that the number of teams people can create is the maximum possible. Note that each participant can be in no more than one team.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 50$) — the number of participants. The second line of the test case contains $n$ integers $w_1, w_2, \dots, w_n$ ($1 \le w_i \le n$), where $w_i$ is the weight of the $i$-th participant.

Output
For each test case, print one integer $k$: the maximum number of teams people can compose with the total weight $s$, if you choose $s$ optimally.

Note
In the first test case of the example, we can reach the optimal answer for $s=6$. Then the first boat is used by participants $1$ and $5$ and the second boat is used by participants $2$ and $4$ (indices are the same as weights).
In the second test case of the example, we can reach the optimal answer for $s=12$. Then first $6$ participants can form $3$ pairs.
In the third test case of the example, we can reach the optimal answer for $s=3$. The answer is $4$ because we have $4$ participants with weight $1$ and $4$ participants with weight $2$.
In the fourth test case of the example, we can reach the optimal answer for $s=4$ or $s=6$.
In the fifth test case of the example, we can reach the optimal answer for $s=3$. Note that participant with weight $3$ can't use the boat because there is no suitable pair for him in the list.


---

## 1406B (rating 1200)
**Title:** Maximum Product
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an array of integers $a_1,a_2,\ldots,a_n$. Find the maximum possible value of $a_ia_ja_ka_la_t$ among all five indices $(i, j, k, l, t)$ ($i \lt j \lt k \lt l \lt t$).

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1\le t\le 2 \cdot 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($5\le n\le 10^5$) — the size of the array.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($-3\times 10^3\le a_i\le 3\times 10^3$) — given array.
It's guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print one integer — the answer to the problem.

Note
In the first test case, choosing $a_1,a_2,a_3,a_4,a_5$ is a best choice: $(-1)\cdot (-2) \cdot (-3)\cdot (-4)\cdot (-5)=-120$.
In the second test case, choosing $a_1,a_2,a_3,a_5,a_6$ is a best choice: $(-1)\cdot (-2) \cdot (-3)\cdot 2\cdot (-1)=12$.
In the third test case, choosing $a_1,a_2,a_3,a_4,a_5$ is a best choice: $(-1)\cdot 0\cdot 0\cdot 0\cdot (-1)=0$.
In the fourth test case, choosing $a_1,a_2,a_3,a_4,a_6$ is a best choice: $(-9)\cdot (-7) \cdot (-5)\cdot (-3)\cdot 1=945$.


---

## 1409C (rating 1200)
**Title:** Yet Another Array Restoration
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

We have a secret array. You don't know this array and you have to restore it. However, you know some facts about this array:
The array consists of $n$ distinct positive (greater than $0$) integers.
The array contains two elements $x$ and $y$ (these elements are known for you) such that $x \lt y$.
If you sort the array in increasing order (such that $a_1 \lt a_2 \lt \ldots \lt a_n$), differences between all adjacent (consecutive) elements are equal (i.e. $a_2 - a_1 = a_3 - a_2 = \ldots = a_n - a_{n-1})$.

It can be proven that such an array always exists under the constraints given below.
Among all possible arrays that satisfy the given conditions, we ask you to restore one which has the minimum possible maximum element. In other words, you have to minimize $\max(a_1, a_2, \dots, a_n)$.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 100$) — the number of test cases. Then $t$ test cases follow.
The only line of the test case contains three integers $n$, $x$ and $y$ ($2 \le n \le 50$; $1 \le x \lt y \le 50$) — the length of the array and two elements that are present in the array, respectively.

Output
For each test case, print the answer: $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the $i$-th element of the required array. If there are several answers, you can print any (it also means that the order of elements doesn't matter).
It can be proven that such an array always exists under the given constraints.


---

## 1419B (rating 1200)
**Title:** Stairs
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Jett is tired after destroying the town and she wants to have a rest. She likes high places, that's why for having a rest she wants to get high and she decided to craft staircases.
A staircase is a squared figure that consists of square cells. Each staircase consists of an arbitrary number of stairs. If a staircase has $n$ stairs, then it is made of $n$ columns, the first column is $1$ cell high, the second column is $2$ cells high, $\ldots$, the $n$-th column if $n$ cells high. The lowest cells of all stairs must be in the same row.
A staircase with $n$ stairs is called nice, if it may be covered by $n$ disjoint squares made of cells. All squares should fully consist of cells of a staircase.
This is how a nice covered staircase with $7$ stairs looks like: [img] Find out the maximal number of different nice staircases, that can be built, using no more than $x$ cells, in total. No cell can be used more than once.

Input
The first line contains a single integer $t$ $(1 \le t \le 1000)$ — the number of test cases.
The description of each test case contains a single integer $x$ $(1 \le x \le 10^{18})$ — the number of cells for building staircases.

Output
For each test case output a single integer — the number of different nice staircases, that can be built, using not more than $x$ cells, in total.

Note
In the first test case, it is possible to build only one staircase, that consists of $1$ stair. It's nice. That's why the answer is $1$.
In the second test case, it is possible to build two different nice staircases: one consists of $1$ stair, and another consists of $3$ stairs. This will cost $7$ cells. In this case, there is one cell left, but it is not possible to use it for building any nice staircases, that have not been built yet. That's why the answer is $2$.
In the third test case, it is possible to build only one of two nice staircases: with $1$ stair or with $3$ stairs. In the first case, there will be $5$ cells left, that may be used only to build a staircase with $2$ stairs. This staircase is not nice, and Jett only builds nice staircases. That's why in this case the answer is $1$. If Jett builds a staircase with $3$ stairs, then there are no more cells left, so the answer is $1$ again.


---

## 1420B (rating 1200)
**Title:** Rock and Lever
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

"You must lift the dam. With a lever. I will give it to you.You must block the canal. With a rock. I will not give the rock to you."

Danik urgently needs rock and lever! Obviously, the easiest way to get these things is to ask Hermit Lizard for them.
Hermit Lizard agreed to give Danik the lever. But to get a stone, Danik needs to solve the following task.
You are given a positive integer $n$, and an array $a$ of positive integers. The task is to calculate the number of such pairs $(i,j)$ that $i \lt j$ and $a_i$ $\&$ $a_j \ge a_i \oplus a_j$, where $\&$ denotes the bitwise AND operation, and $\oplus$ denotes the bitwise XOR operation.
Danik has solved this task. But can you solve it?

Input
Each test contains multiple test cases.
The first line contains one positive integer $t$ ($1 \le t \le 10$) denoting the number of test cases. Description of the test cases follows.
The first line of each test case contains one positive integer $n$ ($1 \le n \le 10^5$) — length of the array.
The second line contains $n$ positive integers $a_i$ ($1 \le a_i \le 10^9$) — elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For every test case print one non-negative integer — the answer to the problem.

Note
In the first test case there is only one pair: $(4,7)$: for it $4$ $\&$ $7 = 4$, and $4 \oplus 7 = 3$.
In the second test case all pairs are good.
In the third test case there are two pairs: $(6,5)$ and $(2,3)$.
In the fourth test case there are no good pairs.


---

## 1428B (rating 1200)
**Title:** Belted Rooms
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In the snake exhibition, there are $n$ rooms (numbered $0$ to $n - 1$) arranged in a circle, with a snake in each room. The rooms are connected by $n$ conveyor belts, and the $i$-th conveyor belt connects the rooms $i$ and $(i+1) \bmod n$. In the other words, rooms $0$ and $1$, $1$ and $2$, $\ldots$, $n-2$ and $n-1$, $n-1$ and $0$ are connected with conveyor belts.
The $i$-th conveyor belt is in one of three states:
If it is clockwise, snakes can only go from room $i$ to $(i+1) \bmod n$.
If it is anticlockwise, snakes can only go from room $(i+1) \bmod n$ to $i$.
If it is off, snakes can travel in either direction.

[img] Above is an example with $4$ rooms, where belts $0$ and $3$ are off, $1$ is clockwise, and $2$ is anticlockwise.
Each snake wants to leave its room and come back to it later. A room is returnable if the snake there can leave the room, and later come back to it using the conveyor belts. How many such returnable rooms are there?

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 1000$): the number of test cases. The description of the test cases follows.
The first line of each test case description contains a single integer $n$ ($2 \le n \le 300\,000$): the number of rooms.
The next line of each test case description contains a string $s$ of length $n$, consisting of only '<', '>' and '-'.
If $s_{i} = $ '>', the $i$-th conveyor belt goes clockwise.
If $s_{i} = $ '<', the $i$-th conveyor belt goes anticlockwise.
If $s_{i} = $ '-', the $i$-th conveyor belt is off.

It is guaranteed that the sum of $n$ among all test cases does not exceed $300\,000$.

Output
For each test case, output the number of returnable rooms.

Note
In the first test case, all rooms are returnable except room $2$. The snake in the room $2$ is trapped and cannot exit. This test case corresponds to the picture from the problem statement.
In the second test case, all rooms are returnable by traveling on the series of clockwise belts.


---

## 1433D (rating 1200)
**Title:** Districts Connection
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ districts in the town, the $i$-th district belongs to the $a_i$-th bandit gang. Initially, no districts are connected to each other.
You are the mayor of the city and want to build $n-1$ two-way roads to connect all districts (two districts can be connected directly or through other connected districts).
If two districts belonging to the same gang are connected directly with a road, this gang will revolt.
You don't want this so your task is to build $n-1$ two-way roads in such a way that all districts are reachable from each other (possibly, using intermediate districts) and each pair of directly connected districts belong to different gangs, or determine that it is impossible to build $n-1$ roads to satisfy all the conditions.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 500$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($2 \le n \le 5000$) — the number of districts. The second line of the test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the gang the $i$-th district belongs to.
It is guaranteed that the sum of $n$ does not exceed $5000$ ($\sum n \le 5000$).

Output
For each test case, print:
NO on the only line if it is impossible to connect all districts satisfying the conditions from the problem statement.
YES on the first line and $n-1$ roads on the next $n-1$ lines. Each road should be presented as a pair of integers $x_i$ and $y_i$ ($1 \le x_i, y_i \le n; x_i \ne y_i$), where $x_i$ and $y_i$ are two districts the $i$-th road connects.

For each road $i$, the condition $a[x_i] \ne a[y_i]$ should be satisfied. Also, all districts should be reachable from each other (possibly, using intermediate districts).


---

## 1437B (rating 1200)
**Title:** Reverse Binary Strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ of even length $n$. String $s$ is binary, in other words, consists only of 0's and 1's.
String $s$ has exactly $\frac{n}{2}$ zeroes and $\frac{n}{2}$ ones ($n$ is even).
In one operation you can reverse any substring of $s$. A substring of a string is a contiguous subsequence of that string.
What is the minimum number of operations you need to make string $s$ alternating? A string is alternating if $s_i \neq s_{i + 1}$ for all $i$. There are two types of alternating strings in general: 01010101... or 10101010...

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$; $n$ is even) — the length of string $s$.
The second line of each test case contains a binary string $s$ of length $n$ ($s_i \in$ {0, 1}). String $s$ has exactly $\frac{n}{2}$ zeroes and $\frac{n}{2}$ ones.
It's guaranteed that the total sum of $n$ over test cases doesn't exceed $10^5$.

Output
For each test case, print the minimum number of operations to make $s$ alternating.

Note
In the first test case, string 10 is already alternating.
In the second test case, we can, for example, reverse the last two elements of $s$ and get: 0110 $\rightarrow$ 0101.
In the third test case, we can, for example, make the following two operations:
11101000 $\rightarrow$ 10101100;
10101100 $\rightarrow$ 10101010.


---

## 1454C (rating 1200)
**Title:** Sequence Transformation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a$, initially consisting of $n$ integers.
You want to transform this sequence so that all elements in it are equal (i. e. it contains several occurrences of the same element).
To achieve this, you choose some integer $x$ that occurs at least once in $a$, and then perform the following operation any number of times (possibly zero): choose some segment $[l, r]$ of the sequence and remove it. But there is one exception: you are not allowed to choose a segment that contains $x$. More formally, you choose some contiguous subsequence $[a_l, a_{l + 1}, \dots, a_r]$ such that $a_i \ne x$ if $l \le i \le r$, and remove it. After removal, the numbering of elements to the right of the removed segment changes: the element that was the $(r+1)$-th is now $l$-th, the element that was $(r+2)$-th is now $(l+1)$-th, and so on (i. e. the remaining sequence just collapses).
Note that you can not change $x$ after you chose it.
For example, suppose $n = 6$, $a = [1, 3, 2, 4, 1, 2]$. Then one of the ways to transform it in two operations is to choose $x = 1$, then:
choose $l = 2$, $r = 4$, so the resulting sequence is $a = [1, 1, 2]$;
choose $l = 3$, $r = 3$, so the resulting sequence is $a = [1, 1]$.

Note that choosing $x$ is not an operation. Also, note that you can not remove any occurrence of $x$.
Your task is to find the minimum number of operations required to transform the sequence in a way described above.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in $a$. The second line of the test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each test case, print the answer — the minimum number of operations required to transform the given sequence in a way described in the problem statement. It can be proven that it is always possible to perform a finite sequence of operations so the sequence is transformed in the required way.


---

## 1455B (rating 1200)
**Title:** Jumps
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are standing on the $\mathit{OX}$-axis at point $0$ and you want to move to an integer point $x \gt 0$.
You can make several jumps. Suppose you're currently at point $y$ ($y$ may be negative) and jump for the $k$-th time. You can:
either jump to the point $y + k$
or jump to the point $y - 1$.

What is the minimum number of jumps you need to reach the point $x$?

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first and only line of each test case contains the single integer $x$ ($1 \le x \le 10^6$) — the destination point.

Output
For each test case, print the single integer — the minimum number of jumps to reach $x$. It can be proved that we can reach any integer point $x$.

Note
In the first test case $x = 1$, so you need only one jump: the $1$-st jump from $0$ to $0 + 1 = 1$.
In the second test case $x = 2$. You need at least three jumps:
the $1$-st jump from $0$ to $0 + 1 = 1$;
the $2$-nd jump from $1$ to $1 + 2 = 3$;
the $3$-rd jump from $3$ to $3 - 1 = 2$;

Two jumps are not enough because these are the only possible variants:
the $1$-st jump as $-1$ and the $2$-nd one as $-1$ — you'll reach $0 -1 -1 =-2$;
the $1$-st jump as $-1$ and the $2$-nd one as $+2$ — you'll reach $0 -1 +2 = 1$;
the $1$-st jump as $+1$ and the $2$-nd one as $-1$ — you'll reach $0 +1 -1 = 0$;
the $1$-st jump as $+1$ and the $2$-nd one as $+2$ — you'll reach $0 +1 +2 = 3$;

In the third test case, you need two jumps: the $1$-st one as $+1$ and the $2$-nd one as $+2$, so $0 + 1 + 2 = 3$.
In the fourth test case, you need three jumps: the $1$-st one as $-1$, the $2$-nd one as $+2$ and the $3$-rd one as $+3$, so $0 - 1 + 2 + 3 = 4$.


---

## 1472D (rating 1200)
**Title:** Even-Odd Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

During their New Year holidays, Alice and Bob play the following game using an array $a$ of $n$ integers:
Players take turns, Alice moves first.
Each turn a player chooses any element and removes it from the array.
If Alice chooses even value, then she adds it to her score. If the chosen value is odd, Alice's score does not change.
Similarly, if Bob chooses odd value, then he adds it to his score. If the chosen value is even, then Bob's score does not change.

If there are no numbers left in the array, then the game ends. The player with the highest score wins. If the scores of the players are equal, then a draw is declared.
For example, if $n = 4$ and $a = [5, 2, 7, 3]$, then the game could go as follows (there are other options):
On the first move, Alice chooses $2$ and get two points. Her score is now $2$. The array $a$ is now $[5, 7, 3]$.
On the second move, Bob chooses $5$ and get five points. His score is now $5$. The array $a$ is now $[7, 3]$.
On the third move, Alice chooses $7$ and get no points. Her score is now $2$. The array $a$ is now $[3]$.
On the last move, Bob chooses $3$ and get three points. His score is now $8$. The array $a$ is empty now.
Since Bob has more points at the end of the game, he is the winner.

You want to find out who will win if both players play optimally. Note that there may be duplicate numbers in the array.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains an integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in the array $a$.
The next line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the array $a$ used to play the game.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output on a separate line:
"Alice" if Alice wins with the optimal play;
"Bob" if Bob wins with the optimal play;
"Tie", if a tie is declared during the optimal play.


---

## 1485B (rating 1200)
**Title:** Replace and Keep Sorted
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a positive integer $k$, two arrays are called $k$-similar if:
they are strictly increasing;
they have the same length;
all their elements are positive integers between $1$ and $k$ (inclusive);
they differ in exactly one position.

You are given an integer $k$, a strictly increasing array $a$ and $q$ queries. For each query, you are given two integers $l_i \leq r_i$. Your task is to find how many arrays $b$ exist, such that $b$ is $k$-similar to array $[a_{l_i},a_{l_i+1}\ldots,a_{r_i}]$.

Input
The first line contains three integers $n$, $q$ and $k$ ($1\leq n, q \leq 10^5$, $n\leq k \leq 10^9$) — the length of array $a$, the number of queries and number $k$.
The second line contains $n$ integers $a_1, a_2, \ldots,a_n$ ($1 \leq a_i \leq k$). This array is strictly increasing — $a_1 \lt a_2 \lt \ldots \lt a_n$.
Each of the following $q$ lines contains two integers $l_i$, $r_i$ ($1 \leq l_i \leq r_i \leq n$).

Output
Print $q$ lines. The $i$-th of them should contain the answer to the $i$-th query.

Note
In the first example:
In the first query there are $4$ arrays that are $5$-similar to $[2,4]$: $[1,4],[3,4],[2,3],[2,5]$.
In the second query there are $3$ arrays that are $5$-similar to $[4,5]$: $[1,5],[2,5],[3,5]$.


---

## 1487B (rating 1200)
**Title:** Cat Cycle
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Suppose you are living with two cats: A and B. There are $n$ napping spots where both cats usually sleep.
Your cats like to sleep and also like all these spots, so they change napping spot each hour cyclically:
Cat A changes its napping place in order: $n, n - 1, n - 2, \dots, 3, 2, 1, n, n - 1, \dots$ In other words, at the first hour it's on the spot $n$ and then goes in decreasing order cyclically;
Cat B changes its napping place in order: $1, 2, 3, \dots, n - 1, n, 1, 2, \dots$ In other words, at the first hour it's on the spot $1$ and then goes in increasing order cyclically.

The cat B is much younger, so they have a strict hierarchy: A and B don't lie together. In other words, if both cats'd like to go in spot $x$ then the A takes this place and B moves to the next place in its order (if $x \lt n$ then to $x + 1$, but if $x = n$ then to $1$). Cat B follows his order, so it won't return to the skipped spot $x$ after A frees it, but will move to the spot $x + 2$ and so on.
Calculate, where cat B will be at hour $k$?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first and only line of each test case contains two integers $n$ and $k$ ($2 \le n \le 10^9$; $1 \le k \le 10^9$) — the number of spots and hour $k$.

Output
For each test case, print one integer — the index of the spot where cat B will sleep at hour $k$.

Note
In the first and second test cases $n = 2$, so:
at the $1$-st hour, A is on spot $2$ and B is on $1$;
at the $2$-nd hour, A moves to spot $1$ and B — to $2$.

If $n = 3$ then: at the $1$-st hour, A is on spot $3$ and B is on $1$;
at the $2$-nd hour, A moves to spot $2$; B'd like to move from $1$ to $2$, but this spot is occupied, so it moves to $3$;
at the $3$-rd hour, A moves to spot $1$; B also would like to move from $3$ to $1$, but this spot is occupied, so it moves to $2$.

In the sixth test case:
A's spots at each hour are $[5, 4, 3, 2, 1]$;
B's spots at each hour are $[1, 2, 4, 5, 2]$.


---

## 1490D (rating 1200)
**Title:** Permutation Transformation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A permutation — is a sequence of length $n$ integers from $1$ to $n$, in which all the numbers occur exactly once. For example, $[1]$, $[3, 5, 2, 1, 4]$, $[1, 3, 2]$ — permutations, and $[2, 3, 2]$, $[4, 3, 1]$, $[0]$ — no.
Polycarp was recently gifted a permutation $a[1 \dots n]$ of length $n$. Polycarp likes trees more than permutations, so he wants to transform permutation $a$ into a rooted binary tree. He transforms an array of different integers into a tree as follows:
the maximum element of the array becomes the root of the tree;
all elements to the left of the maximum — form a left subtree (which is built according to the same rules but applied to the left part of the array), but if there are no elements to the left of the maximum, then the root has no left child;
all elements to the right of the maximum — form a right subtree (which is built according to the same rules but applied to the right side of the array), but if there are no elements to the right of the maximum, then the root has no right child.

For example, if he builds a tree by permutation $a=[3, 5, 2, 1, 4]$, then the root will be the element $a_2=5$, and the left subtree will be the tree that will be built for the subarray $a[1 \dots 1] = [3]$, and the right one — for the subarray $a[3 \dots 5] = [2, 1, 4]$. As a result, the following tree will be built:
[img] The tree corresponding to the permutation $a=[3, 5, 2, 1, 4]$. Another example: let the permutation be $a=[1, 3, 2, 7, 5, 6, 4]$. In this case, the tree looks like this:
[img] The tree corresponding to the permutation $a=[1, 3, 2, 7, 5, 6, 4]$. Let us denote by $d_v$ the depth of the vertex $a_v$, that is, the number of edges on the path from the root to the vertex numbered $a_v$. Note that the root depth is zero. Given the permutation $a$, for each vertex, find the value of $d_v$.

Input
The first line contains one integer $t$ ($1 \le t \le 100$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains an integer $n$ ($1 \le n \le 100$) — the length of the permutation.
This is followed by $n$ numbers $a_1, a_2, \ldots, a_n$ — permutation $a$.

Output
For each test case, output $n$ values — $d_1, d_2, \ldots, d_n$.


---

## 1491B (rating 1200)
**Title:** Minimal Cost
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a graph of $n$ rows and $10^6 + 2$ columns, where rows are numbered from $1$ to $n$ and columns from $0$ to $10^6 + 1$:
[img] Let's denote the node in the row $i$ and column $j$ by $(i, j)$.
Initially for each $i$ the $i$-th row has exactly one obstacle — at node $(i, a_i)$. You want to move some obstacles so that you can reach node $(n, 10^6+1)$ from node $(1, 0)$ by moving through edges of this graph (you can't pass through obstacles). Moving one obstacle to an adjacent by edge free node costs $u$ or $v$ coins, as below:
If there is an obstacle in the node $(i, j)$, you can use $u$ coins to move it to $(i-1, j)$ or $(i+1, j)$, if such node exists and if there is no obstacle in that node currently.
If there is an obstacle in the node $(i, j)$, you can use $v$ coins to move it to $(i, j-1)$ or $(i, j+1)$, if such node exists and if there is no obstacle in that node currently.
Note that you can't move obstacles outside the grid. For example, you can't move an obstacle from $(1,1)$ to $(0,1)$.

Refer to the picture above for a better understanding.
Now you need to calculate the minimal number of coins you need to spend to be able to reach node $(n, 10^6+1)$ from node $(1, 0)$ by moving through edges of this graph without passing through obstacles.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains three integers $n$, $u$ and $v$ ($2 \le n \le 100$, $1 \le u, v \le 10^9$) — the number of rows in the graph and the numbers of coins needed to move vertically and horizontally respectively.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — where $a_i$ represents that the obstacle in the $i$-th row is in node $(i, a_i)$.
It's guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^4$.

Output
For each test case, output a single integer — the minimal number of coins you need to spend to be able to reach node $(n, 10^6+1)$ from node $(1, 0)$ by moving through edges of this graph without passing through obstacles.
It can be shown that under the constraints of the problem there is always a way to make such a trip possible.

Note
In the first sample, two obstacles are at $(1, 2)$ and $(2,2)$. You can move the obstacle on $(2, 2)$ to $(2, 3)$, then to $(1, 3)$. The total cost is $u+v = 7$ coins.
[img] In the second sample, two obstacles are at $(1, 3)$ and $(2,2)$. You can move the obstacle on $(1, 3)$ to $(2, 3)$. The cost is $u = 3$ coins.
[img]


---

## 1495A (rating 1200)
**Title:** Diamond Miner
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Diamond Miner is a game that is similar to Gold Miner, but there are $n$ miners instead of $1$ in this game.
The mining area can be described as a plane. The $n$ miners can be regarded as $n$ points on the y-axis. There are $n$ diamond mines in the mining area. We can regard them as $n$ points on the x-axis. For some reason, no miners or diamond mines can be at the origin (point $(0, 0)$).
Every miner should mine exactly one diamond mine. Every miner has a hook, which can be used to mine a diamond mine. If a miner at the point $(a,b)$ uses his hook to mine a diamond mine at the point $(c,d)$, he will spend $\sqrt{(a-c)^2+(b-d)^2}$ energy to mine it (the distance between these points). The miners can't move or help each other.
The object of this game is to minimize the sum of the energy that miners spend. Can you find this minimum?

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1\le t\le 10$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of miners and mines.
Each of the next $2n$ lines contains two space-separated integers $x$ ($-10^8 \le x \le 10^8$) and $y$ ($-10^8 \le y \le 10^8$), which represent the point $(x,y)$ to describe a miner's or a diamond mine's position. Either $x = 0$, meaning there is a miner at the point $(0, y)$, or $y = 0$, meaning there is a diamond mine at the point $(x, 0)$. There can be multiple miners or diamond mines at the same point.
It is guaranteed that no point is at the origin. It is guaranteed that the number of points on the x-axis is equal to $n$ and the number of points on the y-axis is equal to $n$.
It's guaranteed that the sum of $n$ for all test cases does not exceed $10^5$.

Output
For each test case, print a single real number — the minimal sum of energy that should be spent.
Your answer is considered correct if its absolute or relative error does not exceed $10^{-9}$.
Formally, let your answer be $a$, and the jury's answer be $b$. Your answer is accepted if and only if $\frac{|a - b|}{\max{(1, |b|)}} \le 10^{-9}$.

Note
In the first test case, the miners are at $(0,1)$ and $(0,-1)$, while the diamond mines are at $(1,0)$ and $(-2,0)$. If you arrange the miners to get the diamond mines in the way, shown in the picture, you can get the sum of the energy $\sqrt2 + \sqrt5$.
[img]


---

## 1497B (rating 1200)
**Title:** M-arrays
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \ldots, a_n$ consisting of $n$ positive integers and a positive integer $m$.
You should divide elements of this array into some arrays. You can order the elements in the new arrays as you want.
Let's call an array $m$-divisible if for each two adjacent numbers in the array (two numbers on the positions $i$ and $i+1$ are called adjacent for each $i$) their sum is divisible by $m$. An array of one element is $m$-divisible.
Find the smallest number of $m$-divisible arrays that $a_1, a_2, \ldots, a_n$ is possible to divide into.

Input
The first line contains a single integer $t$ $(1 \le t \le 1000)$ — the number of test cases.
The first line of each test case contains two integers $n$, $m$ $(1 \le n \le 10^5, 1 \le m \le 10^5)$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ $(1 \le a_i \le 10^9)$.
It is guaranteed that the sum of $n$ and the sum of $m$ over all test cases do not exceed $10^5$.

Output
For each test case print the answer to the problem.

Note
In the first test case we can divide the elements as follows:
$[4, 8]$. It is a $4$-divisible array because $4+8$ is divisible by $4$.
$[2, 6, 2]$. It is a $4$-divisible array because $2+6$ and $6+2$ are divisible by $4$.
$[9]$. It is a $4$-divisible array because it consists of one element.


---

## 1497C1 (rating 1200)
**Title:** k-LCM (easy version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

It is the easy version of the problem. The only difference is that in this version $k = 3$.
You are given a positive integer $n$. Find $k$ positive integers $a_1, a_2, \ldots, a_k$, such that:
$a_1 + a_2 + \ldots + a_k = n$
$LCM(a_1, a_2, \ldots, a_k) \le \frac{n}{2}$

Here $LCM$ is the least common multiple of numbers $a_1, a_2, \ldots, a_k$.
We can show that for given constraints the answer always exists.

Input
The first line contains a single integer $t$ $(1 \le t \le 10^4)$ — the number of test cases.
The only line of each test case contains two integers $n$, $k$ ($3 \le n \le 10^9$, $k = 3$).

Output
For each test case print $k$ positive integers $a_1, a_2, \ldots, a_k$, for which all conditions are satisfied.


---

## 1504B (rating 1200)
**Title:** Flip the Bits
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a binary string $a$ of length $n$. In one operation, you can select any prefix of $a$ with an equal number of $0$ and $1$ symbols. Then all symbols in the prefix are inverted: each $0$ becomes $1$ and each $1$ becomes $0$.
For example, suppose $a=0111010000$.
In the first operation, we can select the prefix of length $8$ since it has four $0$'s and four $1$'s: $[01110100]00\to [10001011]00$.
In the second operation, we can select the prefix of length $2$ since it has one $0$ and one $1$: $[10]00101100\to [01]00101100$.
It is illegal to select the prefix of length $4$ for the third operation, because it has three $0$'s and one $1$.

Can you transform the string $a$ into the string $b$ using some finite number of operations (possibly, none)?

Input
The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 3\cdot 10^5$) — the length of the strings $a$ and $b$.
The following two lines contain strings $a$ and $b$ of length $n$, consisting of symbols $0$ and $1$.
The sum of $n$ across all test cases does not exceed $3\cdot 10^5$.

Output
For each test case, output "YES" if it is possible to transform $a$ into $b$, or "NO" if it is impossible. You can print each letter in any case (upper or lower).

Note
The first test case is shown in the statement.
In the second test case, we transform $a$ into $b$ by using zero operations.
In the third test case, there is no legal operation, so it is impossible to transform $a$ into $b$.
In the fourth test case, here is one such transformation:
Select the length $2$ prefix to get $100101010101$.
Select the length $12$ prefix to get $011010101010$.
Select the length $8$ prefix to get $100101011010$.
Select the length $4$ prefix to get $011001011010$.
Select the length $6$ prefix to get $100110011010$.

In the fifth test case, the only legal operation is to transform $a$ into $111000$. From there, the only legal operation is to return to the string we started with, so we cannot transform $a$ into $b$.


---

## 1510K (rating 1200)
**Title:** King's Task
*time limit: 3 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

The brave Knight came to the King and asked permission to marry the princess. The King knew that the Knight was brave, but he also wanted to know if he was smart enough. So he asked him to solve the following task.
There is a permutation $p_i$ of numbers from 1 to $2n$. You can make two types of operations.
Swap $p_1$ and $p_2$, $p_3$ and $p_4$, ..., $p_{2n-1}$ and $p_{2n}$.
Swap $p_1$ and $p_{n+1}$, $p_2$ and $p_{n+2}$, ..., $p_{n}$ and $p_{2n}$.

The task is to find the minimal number of operations required to sort the given permutation.
The Knight was not that smart actually, but quite charming, so the princess asks you to help him to solve the King's task.

Input
The first line contains the integer $n$ ($1\le n\le 1000$). The second line contains $2n$ integers $p_i$ — the permutation of numbers from 1 to $2n$.

Output
Print one integer — the minimal number of operations required to sort the permutation. If it is impossible to sort the permutation using these operations, print $-1$.

Note
In the first example, you can sort the permutation in three operations:
Make operation 1: $3, 6, 5, 2, 1, 4$.
Make operation 2: $2, 1, 4, 3, 6, 5$.
Make operation 1: $1, 2, 3, 4, 5, 6$.


---

## 1512C (rating 1200)
**Title:** A-B Palindrome
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ consisting of the characters '0', '1', and '?'. You need to replace all the characters with '?' in the string $s$ by '0' or '1' so that the string becomes a palindrome and has exactly $a$ characters '0' and exactly $b$ characters '1'. Note that each of the characters '?' is replaced independently from the others.
A string $t$ of length $n$ is called a palindrome if the equality $t[i] = t[n-i+1]$ is true for all $i$ ($1 \le i \le n$).
For example, if $s=$"01?????0", $a=4$ and $b=4$, then you can replace the characters '?' in the following ways:
"01011010";
"01100110".

For the given string $s$ and the numbers $a$ and $b$, replace all the characters with '?' in the string $s$ by '0' or '1' so that the string becomes a palindrome and has exactly $a$ characters '0' and exactly $b$ characters '1'.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$). Then $t$ test cases follow.
The first line of each test case contains two integers $a$ and $b$ ($0 \le a, b \le 2 \cdot 10^5$, $a + b \ge 1$).
The second line of each test case contains the string $s$ of length $a+b$, consisting of the characters '0', '1', and '?'.
It is guaranteed that the sum of the string lengths of $s$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output:
"-1", if you can't replace all the characters '?' in the string $s$ by '0' or '1' so that the string becomes a palindrome and that it contains exactly $a$ characters '0' and exactly $b$ characters '1';
the string that is obtained as a result of the replacement, otherwise.

If there are several suitable ways to replace characters, you can output any.


---

## 1512D (rating 1200)
**Title:** Corrupted Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a number $n$ and an array $b_1, b_2, \ldots, b_{n+2}$, obtained according to the following algorithm:
some array $a_1, a_2, \ldots, a_n$ was guessed;
array $a$ was written to array $b$, i.e. $b_i = a_i$ ($1 \le i \le n$);
The $(n+1)$-th element of the array $b$ is the sum of the numbers in the array $a$, i.e. $b_{n+1} = a_1+a_2+\ldots+a_n$;
The $(n+2)$-th element of the array $b$ was written some number $x$ ($1 \le x \le 10^9$), i.e. $b_{n+2} = x$; The
array $b$ was shuffled.

For example, the array $b=[2, 3, 7, 12 ,2]$ it could be obtained in the following ways:
$a=[2, 2, 3]$ and $x=12$;
$a=[3, 2, 7]$ and $x=2$.

For the given array $b$, find any array $a$ that could have been guessed initially.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$). Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second row of each test case contains $n+2$ integers $b_1, b_2, \ldots, b_{n+2}$ ($1 \le b_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output:
"-1", if the array $b$ could not be obtained from any array $a$;
$n$ integers $a_1, a_2, \ldots, a_n$, otherwise.

If there are several arrays of $a$, you can output any.


---

## 1514B (rating 1200)
**Title:** AND 0, Sum Big
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Baby Badawy's first words were "AND 0 SUM BIG", so he decided to solve the following problem. Given two integers $n$ and $k$, count the number of arrays of length $n$ such that:
all its elements are integers between $0$ and $2^k-1$ (inclusive);
the bitwise AND of all its elements is $0$;
the sum of its elements is as large as possible.

Since the answer can be very large, print its remainder when divided by $10^9+7$.

Input
The first line contains an integer $t$ ($1 \le t \le 10$) — the number of test cases you need to solve.
Each test case consists of a line containing two integers $n$ and $k$ ($1 \le n \le 10^{5}$, $1 \le k \le 20$).

Output
For each test case, print the number of arrays satisfying the conditions. Since the answer can be very large, print its remainder when divided by $10^9+7$.

Note
In the first example, the $4$ arrays are:
$[3,0]$,
$[0,3]$,
$[1,2]$,
$[2,1]$.


---

## 1517B (rating 1200)
**Title:** Morning Jogging
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The 2050 volunteers are organizing the "Run! Chase the Rising Sun" activity. Starting on Apr 25 at 7:30 am, runners will complete the 6km trail around the Yunqi town.
There are $n+1$ checkpoints on the trail. They are numbered by $0$, $1$, ..., $n$. A runner must start at checkpoint $0$ and finish at checkpoint $n$. No checkpoint is skippable — he must run from checkpoint $0$ to checkpoint $1$, then from checkpoint $1$ to checkpoint $2$ and so on. Look at the picture in notes section for clarification.
Between any two adjacent checkpoints, there are $m$ different paths to choose. For any $1\le i\le n$, to run from checkpoint $i-1$ to checkpoint $i$, a runner can choose exactly one from the $m$ possible paths. The length of the $j$-th path between checkpoint $i-1$ and $i$ is $b_{i,j}$ for any $1\le j\le m$ and $1\le i\le n$.
To test the trail, we have $m$ runners. Each runner must run from the checkpoint $0$ to the checkpoint $n$ once, visiting all the checkpoints. Every path between every pair of adjacent checkpoints needs to be ran by exactly one runner. If a runner chooses the path of length $l_i$ between checkpoint $i-1$ and $i$ ($1\le i\le n$), his tiredness is $$\min_{i=1}^n l_i,$$ i. e. the minimum length of the paths he takes.
Please arrange the paths of the $m$ runners to minimize the sum of tiredness of them.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). Description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n,m \leq 100$).
The $i$-th of the next $n$ lines contains $m$ integers $b_{i,1}$, $b_{i,2}$, ..., $b_{i,m}$ ($1 \le b_{i,j} \le 10^9$).
It is guaranteed that the sum of $n\cdot m$ over all test cases does not exceed $10^4$.

Output
For each test case, output $n$ lines. The $j$-th number in the $i$-th line should contain the length of the path that runner $j$ chooses to run from checkpoint $i-1$ to checkpoint $i$. There should be exactly $m$ integers in the $i$-th line and these integers should form a permuatation of $b_{i, 1}$, ..., $b_{i, m}$ for all $1\le i\le n$.
If there are multiple answers, print any.

Note
In the first case, the sum of tiredness is $\min(2,5) + \min(3,3) + \min(4,1) = 6$.
[img] In the second case, the sum of tiredness is $\min(2,4,3) + \min(3,1,5) = 3$.


---

## 1520D (rating 1200)
**Title:** Same Differences
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ integers. Count the number of pairs of indices $(i, j)$ such that $i \lt j$ and $a_j - a_i = j - i$.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$). Then $t$ test cases follow.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$) — array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case output the number of pairs of indices $(i, j)$ such that $i \lt j$ and $a_j - a_i = j - i$.


---

## 1527B1 (rating 1200)
**Title:** Palindrome Game (easy version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between the easy and hard versions is that the given string $s$ in the easy version is initially a palindrome, this condition is not always true for the hard version.
A palindrome is a string that reads the same left to right and right to left. For example, "101101" is a palindrome, while "0101" is not.
Alice and Bob are playing a game on a string $s$ (which is initially a palindrome in this version) of length $n$ consisting of the characters '0' and '1'. Both players take alternate turns with Alice going first.
In each turn, the player can perform one of the following operations:
Choose any $i$ ($1 \le i \le n$), where $s[i] =$ '0' and change $s[i]$ to '1'. Pay 1 dollar.
Reverse the whole string, pay 0 dollars. This operation is only allowed if the string is currently not a palindrome, and the last operation was not reverse. That is, if Alice reverses the string, then Bob can't reverse in the next move, and vice versa.

Reversing a string means reordering its letters from the last to the first. For example, "01001" becomes "10010" after reversing.
The game ends when every character of string becomes '1'. The player who spends minimum dollars till this point wins the game and it is a draw if both spend equal dollars. If both players play optimally, output whether Alice wins, Bob wins, or if it is a draw.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$). Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^3$).
The second line of each test case contains the string $s$ of length $n$, consisting of the characters '0' and '1'. It is guaranteed that the string $s$ is a palindrome and contains at least one '0'.
Note that there is no limit on the sum of $n$ over test cases.

Output
For each test case print a single word in a new line:
"ALICE", if Alice will win the game,
"BOB", if Bob will win the game,
"DRAW", if the game ends in a draw.

Note
In the first test case of the example,
in the $1$-st move Alice has to perform the $1$-st operation, since the string is currently a palindrome.
in the $2$-nd move Bob reverses the string.
in the $3$-rd move Alice again has to perform the $1$-st operation. All characters of the string are '1', game over.

Alice spends $2$ dollars while Bob spends $0$ dollars. Hence, Bob always wins.


---

## 1530C (rating 1200)
**Title:** Pursuit
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You and your friend Ilya are participating in an individual programming contest consisting of multiple stages. A contestant can get between $0$ and $100$ points, inclusive, for each stage, independently of other contestants.
Points received by contestants in different stages are used for forming overall contest results. Suppose that $k$ stages of the contest are completed. For each contestant, $k - \lfloor \frac{k}{4} \rfloor$ stages with the highest scores are selected, and these scores are added up. This sum is the overall result of the contestant. (Here $\lfloor t \rfloor$ denotes rounding $t$ down.)
For example, suppose $9$ stages are completed, and your scores are $50, 30, 50, 50, 100, 10, 30, 100, 50$. First, $7$ stages with the highest scores are chosen — for example, all stages except for the $2$-nd and the $6$-th can be chosen. Then your overall result is equal to $50 + 50 + 50 + 100 + 30 + 100 + 50 = 430$.
As of now, $n$ stages are completed, and you know the points you and Ilya got for these stages. However, it is unknown how many more stages will be held. You wonder what the smallest number of additional stages is, after which your result might become greater than or equal to Ilya's result, at least in theory. Find this number!

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). Description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of completed stages.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 100$) — your points for the completed stages.
The third line contains $n$ integers $b_1, b_2, \ldots, b_n$ ($0 \le b_i \le 100$) — Ilya's points for the completed stages.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print a single integer — the smallest number of additional stages required for your result to be able to become greater than or equal to Ilya's result.
If your result is already not less than Ilya's result, print $0$.

Note
In the first test case, you have scored $100$ points for the first stage, while Ilya has scored $0$. Thus, your overall result ($100$) is already not less than Ilya's result ($0$).
In the second test case, you have scored $0$ points for the first stage, while Ilya has scored $100$. A single stage with an opposite result is enough for both your and Ilya's overall scores to become equal to $100$.
In the third test case, your overall result is $30 + 40 + 50 = 120$, while Ilya's result is $100 + 100 + 100 = 300$. After three additional stages your result might become equal to $420$, while Ilya's result might become equal to $400$.
In the fourth test case, your overall result after four additional stages might become equal to $470$, while Ilya's result might become equal to $400$. Three stages are not enough.


---

## 1536B (rating 1200)
**Title:** Prinzessin der Verurteilung
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

I, Fischl, Prinzessin der Verurteilung, descend upon this land by the call of fate an — Oh, you are also a traveler from another world? Very well, I grant you permission to travel with me.
It is no surprise Fischl speaks with a strange choice of words. However, this time, not even Oz, her raven friend, can interpret her expressions! Maybe you can help us understand what this young princess is saying?
You are given a string of $n$ lowercase Latin letters, the word that Fischl just spoke. You think that the MEX of this string may help you find the meaning behind this message. The MEX of the string is defined as the shortest string that doesn't appear as a contiguous substring in the input. If multiple strings exist, the lexicographically smallest one is considered the MEX. Note that the empty substring does NOT count as a valid MEX.
A string $a$ is lexicographically smaller than a string $b$ if and only if one of the following holds:
$a$ is a prefix of $b$, but $a \ne b$;
in the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

A string $a$ is a substring of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.
Find out what the MEX of the string is!

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 1000$). Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 1000$) — the length of the word. The second line for each test case contains a single string of $n$ lowercase Latin letters.
The sum of $n$ over all test cases will not exceed $1000$.

Output
For each test case, output the MEX of the string on a new line.


---

## 1537C (rating 1200)
**Title:** Challenging Cliffs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are a game designer and want to make an obstacle course. The player will walk from left to right. You have $n$ heights of mountains already selected and want to arrange them so that the absolute difference of the heights of the first and last mountains is as small as possible.
In addition, you want to make the game difficult, and since walking uphill or flat is harder than walking downhill, the difficulty of the level will be the number of mountains $i$ ($1 \leq i \lt n$) such that $h_i \leq h_{i+1}$ where $h_i$ is the height of the $i$-th mountain. You don't want to waste any of the mountains you modelled, so you have to use all of them.
From all the arrangements that minimize $|h_1-h_n|$, find one that is the most difficult. If there are multiple orders that satisfy these requirements, you may find any.

Input
The first line will contain a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 2 \cdot 10^5$) — the number of mountains.
The second line of each test case contains $n$ integers $h_1,\ldots,h_n$ ($1 \leq h_i \leq 10^9$), where $h_i$ is the height of the $i$-th mountain.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ integers — the given heights in an order that maximizes the difficulty score among all orders that minimize $|h_1-h_n|$.
If there are multiple orders that satisfy these requirements, you may output any.

Note
In the first test case:
The player begins at height $2$, next going up to height $4$ increasing the difficulty by $1$. After that he will go down to height $1$ and the difficulty doesn't change because he is going downhill. Finally the player will go up to height $2$ and the difficulty will increase by $1$. The absolute difference between the starting height and the end height is equal to $0$ and it's minimal. The difficulty is maximal.
In the second test case:
The player begins at height $1$, next going up to height $3$ increasing the difficulty by $1$. The absolute difference between the starting height and the end height is equal to $2$ and it's minimal as they are the only heights. The difficulty is maximal.


---

## 1539C (rating 1200)
**Title:** Stable Groups
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ students numerated from $1$ to $n$. The level of the $i$-th student is $a_i$. You need to split the students into stable groups. A group of students is called stable, if in the sorted array of their levels no two neighboring elements differ by more than $x$.
For example, if $x = 4$, then the group with levels $[1, 10, 8, 4, 4]$ is stable (because $4 - 1 \le x$, $4 - 4 \le x$, $8 - 4 \le x$, $10 - 8 \le x$), while the group with levels $[2, 10, 10, 7]$ is not stable ($7 - 2 = 5 \gt x$).
Apart from the $n$ given students, teachers can invite at most $k$ additional students with arbitrary levels (at teachers' choice). Find the minimum number of stable groups teachers can form from all students (including the newly invited).
For example, if there are two students with levels $1$ and $5$; $x = 2$; and $k \ge 1$, then you can invite a new student with level $3$ and put all the students in one stable group.

Input
The first line contains three integers $n$, $k$, $x$ ($1 \le n \le 200\,000$, $0 \le k \le 10^{18}$, $1 \le x \le 10^{18}$) — the initial number of students, the number of students you can additionally invite, and the maximum allowed level difference.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^{18}$) — the students levels.

Output
In the only line print a single integer: the minimum number of stable groups you can split the students into.

Note
In the first example you can invite two students with levels $2$ and $11$. Then you can split the students into two stable groups:
$[1, 1, 2, 5, 8, 11, 12, 13]$,
$[20, 22]$.

In the second example you are not allowed to invite new students, so you need $3$ groups:
$[1, 1, 5, 5, 20, 20]$
$[60, 70, 70, 70, 80, 90]$
$[420]$


---

## 1541B (rating 1200)
**Title:** Pleasant Pairs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$ consisting of $n$ distinct integers. Count the number of pairs of indices $(i, j)$ such that $i \lt j$ and $a_i \cdot a_j = i + j$.

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Then $t$ cases follow.
The first line of each test case contains one integer $n$ ($2 \leq n \leq 10^5$) — the length of array $a$.
The second line of each test case contains $n$ space separated integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 2 \cdot n$) — the array $a$. It is guaranteed that all elements are distinct.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the number of pairs of indices $(i, j)$ such that $i \lt j$ and $a_i \cdot a_j = i + j$.

Note
For the first test case, the only pair that satisfies the constraints is $(1, 2)$, as $a_1 \cdot a_2 = 1 + 2 = 3$
For the second test case, the only pair that satisfies the constraints is $(2, 3)$.
For the third test case, the pairs that satisfy the constraints are $(1, 2)$, $(1, 5)$, and $(2, 3)$.


---

## 1546B (rating 1200)
**Title:** AquaMoon and Stolen String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

AquaMoon had $n$ strings of length $m$ each. $n$ is an odd number.
When AquaMoon was gone, Cirno tried to pair these $n$ strings together. After making $\frac{n-1}{2}$ pairs, she found out that there was exactly one string without the pair!
In her rage, she disrupted each pair of strings. For each pair, she selected some positions (at least $1$ and at most $m$) and swapped the letters in the two strings of this pair at the selected positions.
For example, if $m = 6$ and two strings "abcdef" and "xyzklm" are in one pair and Cirno selected positions $2$, $3$ and $6$ she will swap 'b' with 'y', 'c' with 'z' and 'f' with 'm'. The resulting strings will be "ayzdem" and "xbcklf".
Cirno then stole away the string without pair and shuffled all remaining strings in arbitrary order.
AquaMoon found the remaining $n-1$ strings in complete disarray. Also, she remembers the initial $n$ strings. She wants to know which string was stolen, but she is not good at programming. Can you help her?

Input
This problem is made as interactive. It means, that your solution will read the input, given by the interactor. But the interactor will give you the full input at the beginning and after that, you should print the answer. So you should solve the problem, like as you solve the usual, non-interactive problem because you won't have any interaction process. The only thing you should not forget is to flush the output buffer, after printing the answer. Otherwise, you can get an "Idleness limit exceeded" verdict. Refer to the interactive problems guide for the detailed information about flushing the output buffer.
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases.
The first line of each test case contains two integers $n$, $m$ ($1 \leq n \leq 10^5$, $1 \leq m \leq 10^5$) — the number of strings and the length of each string, respectively.
The next $n$ lines each contain a string with length $m$, describing the original $n$ strings. All string consists of lowercase Latin letters.
The next $n-1$ lines each contain a string with length $m$, describing the strings after Cirno exchanged and reordered them.
It is guaranteed that $n$ is odd and that the sum of $n \cdot m$ over all test cases does not exceed $10^5$.
Hack format:
The first line should contain a single integer $t$. After that $t$ test cases should follow in the following format:
The first line should contain two integers $n$ and $m$.
The following $n$ lines should contain $n$ strings of length $m$, describing the original strings.
The following $\frac{n-1}{2}$ lines should describe the pairs. They should contain, in the following order: the index of the first string $i$ ($1 \leq i \leq n$), the index of the second string $j$ ($1 \leq j \leq n$, $i \neq j$), the number of exchanged positions $k$ ($1 \leq k \leq m$), and the list of $k$ positions that are exchanged ($k$ distinct indices from $1$ to $m$ in any order).
The final line should contain a permutation of integers from $1$ to $n$, describing the way the strings should be reordered. The strings will be placed in the order indices placed in this permutation, the stolen string index will be ignored.

Output
For each test case print a single line with the stolen string.

Note
In the first test case, "aaaaa" and "bbbbb" exchanged all positions, and "ccccc" is the stolen string.
In the second test case, "aaaa" and "bbbb" exchanged two first positions, and "cccc" is the stolen string.
This is the first test in the hack format:

3
3 5
aaaaa
bbbbb
ccccc
1 2 5 1 2 3 4 5
2 1 3
3 4
aaaa
bbbb
cccc
1 2 2 1 2
2 1 3
5 6
abcdef
uuuuuu
kekeke
ekekek
xyzklm
1 5 3 2 3 6
2 4 3 2 4 6
5 4 1 2 3


---

## 1553C (rating 1200)
**Title:** Penalty
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Consider a simplified penalty phase at the end of a football match.
A penalty phase consists of at most $10$ kicks, the first team takes the first kick, the second team takes the second kick, then the first team takes the third kick, and so on. The team that scores more goals wins; if both teams score the same number of goals, the game results in a tie (note that it goes against the usual football rules). The penalty phase is stopped if one team has scored more goals than the other team could reach with all of its remaining kicks. For example, if after the $7$-th kick the first team has scored $1$ goal, and the second team has scored $3$ goals, the penalty phase ends — the first team cannot reach $3$ goals.
You know which player will be taking each kick, so you have your predictions for each of the $10$ kicks. These predictions are represented by a string $s$ consisting of $10$ characters. Each character can either be 1, 0, or ?. This string represents your predictions in the following way:
if $s_i$ is 1, then the $i$-th kick will definitely score a goal;
if $s_i$ is 0, then the $i$-th kick definitely won't score a goal;
if $s_i$ is ?, then the $i$-th kick could go either way.

Based on your predictions, you have to calculate the minimum possible number of kicks there can be in the penalty phase (that means, the earliest moment when the penalty phase is stopped, considering all possible ways it could go). Note that the referee doesn't take into account any predictions when deciding to stop the penalty phase — you may know that some kick will/won't be scored, but the referee doesn't.

Input
The first line contains one integer $t$ ($1 \le t \le 1\,000$) — the number of test cases.
Each test case is represented by one line containing the string $s$, consisting of exactly $10$ characters. Each character is either 1, 0, or ?.

Output
For each test case, print one integer — the minimum possible number of kicks in the penalty phase.

Note
Consider the example test:
In the first test case, consider the situation when the $1$-st, $5$-th and $7$-th kicks score goals, and kicks $2$, $3$, $4$ and $6$ are unsuccessful. Then the current number of goals for the first team is $3$, for the second team is $0$, and the referee sees that the second team can score at most $2$ goals in the remaining kicks. So the penalty phase can be stopped after the $7$-th kick.
In the second test case, the penalty phase won't be stopped until all $10$ kicks are finished.
In the third test case, if the first team doesn't score any of its three first kicks and the second team scores all of its three first kicks, then after the $6$-th kick, the first team has scored $0$ goals and the second team has scored $3$ goals, and the referee sees that the first team can score at most $2$ goals in the remaining kicks. So, the penalty phase can be stopped after the $6$-th kick.
In the fourth test case, even though you can predict the whole penalty phase, the referee understands that the phase should be ended only after the $9$-th kick.


---

## 1559C (rating 1200)
**Title:** Mocha and Hiking
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The city where Mocha lives in is called Zhijiang. There are $n+1$ villages and $2n-1$ directed roads in this city.
There are two kinds of roads:
$n-1$ roads are from village $i$ to village $i+1$, for all $1\leq i \leq n-1$.
$n$ roads can be described by a sequence $a_1,\ldots,a_n$. If $a_i=0$, the $i$-th of these roads goes from village $i$ to village $n+1$, otherwise it goes from village $n+1$ to village $i$, for all $1\leq i\leq n$.

Mocha plans to go hiking with Taki this weekend. To avoid the trip being boring, they plan to go through every village exactly once. They can start and finish at any villages. Can you help them to draw up a plan?

Input
Each test contains multiple test cases.
The first line contains a single integer $t$ ($1 \le t \le 20$) — the number of test cases. Each test case consists of two lines.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^4$) — indicates that the number of villages is $n+1$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 1$). If $a_i=0$, it means that there is a road from village $i$ to village $n+1$. If $a_i=1$, it means that there is a road from village $n+1$ to village $i$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^4$.

Output
For each test case, print a line with $n+1$ integers, where the $i$-th number is the $i$-th village they will go through. If the answer doesn't exist, print $-1$.
If there are multiple correct answers, you can print any one of them.

Note
In the first test case, the city looks like the following graph:
[img]
So all possible answers are $(1 \to 4 \to 2 \to 3)$, $(1 \to 2 \to 3 \to 4)$.
In the second test case, the city looks like the following graph:
[img]
So all possible answers are $(4 \to 1 \to 2 \to 3)$, $(1 \to 2 \to 3 \to 4)$, $(3 \to 4 \to 1 \to 2)$, $(2 \to 3 \to 4 \to 1)$.


---

## 1578E (rating 1200)
**Title:** Easy Scheduling
*time limit: 2 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

Eonathan Eostar decided to learn the magic of multiprocessor systems. He has a full binary tree of tasks with height $h$. In the beginning, there is only one ready task in the tree — the task in the root. At each moment of time, $p$ processes choose at most $p$ ready tasks and perform them. After that, tasks whose parents were performed become ready for the next moment of time. Once the task becomes ready, it stays ready until it is performed.
You shall calculate the smallest number of time moments the system needs to perform all the tasks.

Input
The first line of the input contains the number of tests $t$ ($1 \leq t \leq 5\cdot 10^5$). Each of the next $t$ lines contains the description of a test. A test is described by two integers $h$ ($1 \leq h \leq 50$) and $p$ ($1 \leq p \leq 10^4$) — the height of the full binary tree and the number of processes. It is guaranteed that all the tests are different.

Output
For each test output one integer on a separate line — the smallest number of time moments the system needs to perform all the tasks.

Note
Let us consider the second test from the sample input. There is a full binary tree of height $3$ and there are two processes. At the first moment of time, there is only one ready task, $1$, and $p_1$ performs it. At the second moment of time, there are two ready tasks, $2$ and $3$, and the processes perform them. At the third moment of time, there are four ready tasks, $4$, $5$, $6$, and $7$, and $p_1$ performs $6$ and $p_2$ performs $5$. At the fourth moment of time, there are two ready tasks, $4$ and $7$, and the processes perform them. Thus, the system spends $4$ moments of time to perform all the tasks.
[img]


---

## 1581B (rating 1200)
**Title:** Diameter of Graph
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

CQXYM wants to create a connected undirected graph with $n$ nodes and $m$ edges, and the diameter of the graph must be strictly less than $k-1$. Also, CQXYM doesn't want a graph that contains self-loops or multiple edges (i.e. each edge connects two different vertices and between each pair of vertices there is at most one edge).
The diameter of a graph is the maximum distance between any two nodes.
The distance between two nodes is the minimum number of the edges on the path which endpoints are the two nodes.
CQXYM wonders whether it is possible to create such a graph.

Input
The input consists of multiple test cases.
The first line contains an integer $t (1 \leq t \leq 10^5)$ — the number of test cases. The description of the test cases follows.
Only one line of each test case contains three integers $n(1 \leq n \leq 10^9)$, $m$, $k$ $(0 \leq m,k \leq 10^9)$.

Output
For each test case, print YES if it is possible to create the graph, or print NO if it is impossible. You can print each letter in any case (upper or lower).

Note
In the first test case, the graph's diameter equal to 0.
In the second test case, the graph's diameter can only be 2.
In the third test case, the graph's diameter can only be 1.


---

## 1582C (rating 1200)
**Title:** Grandma Capa Knits a Scarf
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Grandma Capa has decided to knit a scarf and asked Grandpa Sher to make a pattern for it, a pattern is a string consisting of lowercase English letters. Grandpa Sher wrote a string $s$ of length $n$.
Grandma Capa wants to knit a beautiful scarf, and in her opinion, a beautiful scarf can only be knit from a string that is a palindrome. She wants to change the pattern written by Grandpa Sher, but to avoid offending him, she will choose one lowercase English letter and erase some (at her choice, possibly none or all) occurrences of that letter in string $s$.
She also wants to minimize the number of erased symbols from the pattern. Please help her and find the minimum number of symbols she can erase to make string $s$ a palindrome, or tell her that it's impossible. Notice that she can only erase symbols equal to the one letter she chose.
A string is a palindrome if it is the same from the left to the right and from the right to the left. For example, the strings 'kek', 'abacaba', 'r' and 'papicipap' are palindromes, while the strings 'abb' and 'iq' are not.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. The next $2 \cdot t$ lines contain the description of test cases. The description of each test case consists of two lines.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the string.
The second line of each test case contains the string $s$ consisting of $n$ lowercase English letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print the minimum number of erased symbols required to make the string a palindrome, if it is possible, and $-1$, if it is impossible.

Note
In the first test case, you can choose a letter 'a' and erase its first and last occurrences, you will get a string 'bcaacb', which is a palindrome. You can also choose a letter 'b' and erase all its occurrences, you will get a string 'acaaca', which is a palindrome as well.
In the second test case, it can be shown that it is impossible to choose a letter and erase some of its occurrences to get a palindrome.
In the third test case, you don't have to erase any symbols because the string is already a palindrome.


---

## 1583B (rating 1200)
**Title:** Omkar and Heavenly Tree
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Lord Omkar would like to have a tree with $n$ nodes ($3 \le n \le 10^5$) and has asked his disciples to construct the tree. However, Lord Omkar has created $m$ ($\mathbf{1 \le m \lt n}$) restrictions to ensure that the tree will be as heavenly as possible.
A tree with $n$ nodes is an connected undirected graph with $n$ nodes and $n-1$ edges. Note that for any two nodes, there is exactly one simple path between them, where a simple path is a path between two nodes that does not contain any node more than once.
Here is an example of a tree:
[img] A restriction consists of $3$ pairwise distinct integers, $a$, $b$, and $c$ ($1 \le a,b,c \le n$). It signifies that node $b$ cannot lie on the simple path between node $a$ and node $c$.
Can you help Lord Omkar and become his most trusted disciple? You will need to find heavenly trees for multiple sets of restrictions. It can be shown that a heavenly tree will always exist for any set of restrictions under the given constraints.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 10^4$). Description of the test cases follows.
The first line of each test case contains two integers, $n$ and $m$ ($3 \leq n \leq 10^5$, $\mathbf{1 \leq m \lt n}$), representing the size of the tree and the number of restrictions.
The $i$-th of the next $m$ lines contains three integers $a_i$, $b_i$, $c_i$ ($1 \le a_i, b_i, c_i \le n$, $a$, $b$, $c$ are distinct), signifying that node $b_i$ cannot lie on the simple path between nodes $a_i$ and $c_i$.
It is guaranteed that the sum of $n$ across all test cases will not exceed $10^5$.

Output
For each test case, output $n-1$ lines representing the $n-1$ edges in the tree. On each line, output two integers $u$ and $v$ ($1 \le u, v \le n$, $u \neq v$) signifying that there is an edge between nodes $u$ and $v$. Given edges have to form a tree that satisfies Omkar's restrictions.

Note
The output of the first sample case corresponds to the following tree:
[img] For the first restriction, the simple path between $1$ and $3$ is $1, 3$, which doesn't contain $2$. The simple path between $3$ and $5$ is $3, 5$, which doesn't contain $4$. The simple path between $5$ and $7$ is $5, 3, 1, 2, 7$, which doesn't contain $6$. The simple path between $6$ and $4$ is $6, 7, 2, 1, 3, 4$, which doesn't contain $5$. Thus, this tree meets all of the restrictions.The output of the second sample case corresponds to the following tree:
[img]


---

## 1592B (rating 1200)
**Title:** Hemose Shopping
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Hemose was shopping with his friends Samez, AhmedZ, AshrafEzz, TheSawan and O_E in Germany. As you know, Hemose and his friends are problem solvers, so they are very clever. Therefore, they will go to all discount markets in Germany.
Hemose has an array of $n$ integers. He wants Samez to sort the array in the non-decreasing order. Since it would be a too easy problem for Samez, Hemose allows Samez to use only the following operation:
Choose indices $i$ and $j$ such that $1 \le i, j \le n$, and $\lvert i - j \rvert \geq x$. Then, swap elements $a_i$ and $a_j$.

Can you tell Samez if there's a way to sort the array in the non-decreasing order by using the operation written above some finite number of times (possibly $0$)?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ $(1 \leq t \leq 10^5)$. Description of the test cases follows.
The first line of each test case contains two integers $n$ and $x$ $(1 \leq x \leq n \leq 10^5)$.
The second line of each test case contains $n$ integers $a_1, a_2, ..., a_n$ $(1 \leq a_i \leq 10^9)$.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, you should output a single string.
If Samez can sort the array in non-decreasing order using the operation written above, output "YES" (without quotes). Otherwise, output "NO" (without quotes).
You can print each letter of "YES" and "NO" in any case (upper or lower).

Note
In the first test case, you can't do any operations.
In the second test case, the array is already sorted.
In the third test case, you can do the operations as follows:
$[5,1,2,3,4]$, $swap(a_1,a_3)$
$[2,1,5,3,4]$, $swap(a_2,a_5)$
$[2,4,5,3,1]$, $swap(a_2,a_4)$
$[2,3,5,4,1]$, $swap(a_1,a_5)$
$[1,3,5,4,2]$, $swap(a_2,a_5)$
$[1,2,5,4,3]$, $swap(a_3,a_5)$
$[1,2,3,4,5]$

(Here $swap(a_i, a_j)$ refers to swapping elements at positions $i$, $j$).


---

## 1594C (rating 1200)
**Title:** Make Them Equal
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Theofanis has a string $s_1 s_2 \dots s_n$ and a character $c$. He wants to make all characters of the string equal to $c$ using the minimum number of operations.
In one operation he can choose a number $x$ ($1 \le x \le n$) and for every position $i$, where $i$ is not divisible by $x$, replace $s_i$ with $c$.
Find the minimum number of operations required to make all the characters equal to $c$ and the $x$-s that he should use in his operations.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains the integer $n$ ($3 \le n \le 3 \cdot 10^5$) and a lowercase Latin letter $c$ — the length of the string $s$ and the character the resulting string should consist of.
The second line of each test case contains a string $s$ of lowercase Latin letters — the initial string.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, firstly print one integer $m$ — the minimum number of operations required to make all the characters equal to $c$.
Next, print $m$ integers $x_1, x_2, \dots, x_m$ ($1 \le x_j \le n$) — the $x$-s that should be used in the order they are given.
It can be proved that under given constraints, an answer always exists. If there are multiple answers, print any.

Note
Let's describe what happens in the third test case:
$x_1 = 2$: we choose all positions that are not divisible by $2$ and replace them, i. e. bzyx $\rightarrow$ bzbx;
$x_2 = 3$: we choose all positions that are not divisible by $3$ and replace them, i. e. bzbx $\rightarrow$ bbbb.


---

## 1598C (rating 1200)
**Title:** Delete Two Elements
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp has got an array $a$ consisting of $n$ integers. Let's denote $k$ as the mathematic mean of these elements (note that it's possible that $k$ is not an integer).
The mathematic mean of an array of $n$ elements is the sum of elements divided by the number of these elements (i. e. sum divided by $n$).
Monocarp wants to delete exactly two elements from $a$ so that the mathematic mean of the remaining $(n - 2)$ elements is still equal to $k$.
Your task is to calculate the number of pairs of positions $[i, j]$ ($i \lt j$) such that if the elements on these positions are deleted, the mathematic mean of $(n - 2)$ remaining elements is equal to $k$ (that is, it is equal to the mathematic mean of $n$ elements of the original array $a$).

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains one integer $n$ ($3 \le n \le 2 \cdot 10^5$) — the number of elements in the array.
The second line contains a sequence of integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^{9}$), where $a_i$ is the $i$-th element of the array.
The sum of $n$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
Print one integer — the number of pairs of positions $[i, j]$ ($i \lt j$) such that if the elements on these positions are deleted, the mathematic mean of $(n - 2)$ remaining elements is equal to $k$ (that is, it is equal to the mathematic mean of $n$ elements of the original array $a$).

Note
In the first example, any pair of elements can be removed since all of them are equal.
In the second example, there is no way to delete two elements so the mathematic mean doesn't change.
In the third example, it is possible to delete the elements on positions $1$ and $3$, or the elements on positions $4$ and $5$.


---

## 1608B (rating 1200)
**Title:** Build the Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three integers $n, a, b$. Determine if there exists a permutation $p_1, p_2, \ldots, p_n$ of integers from $1$ to $n$, such that:
There are exactly $a$ integers $i$ with $2 \le i \le n-1$ such that $p_{i-1} \lt p_i \gt p_{i+1}$ (in other words, there are exactly $a$ local maximums).

There are exactly $b$ integers $i$ with $2 \le i \le n-1$ such that $p_{i-1} \gt p_i \lt p_{i+1}$ (in other words, there are exactly $b$ local minimums).

If such permutations exist, find any such permutation.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of test cases follows.
The only line of each test case contains three integers $n$, $a$ and $b$ ($2 \leq n \leq 10^5$, $0 \leq a,b \leq n$).
The sum of $n$ over all test cases doesn't exceed $10^5$.

Output
For each test case, if there is no permutation with the requested properties, output $-1$.
Otherwise, print the permutation that you are found. If there are several such permutations, you may print any of them.

Note
In the first test case, one example of such permutations is $[1, 3, 2, 4]$. In it $p_1 \lt p_2 \gt p_3$, and $2$ is the only such index, and $p_2 \gt p_3 \lt p_4$, and $3$ the only such index.
One can show that there is no such permutation for the third test case.


---

## 1613C (rating 1200)
**Title:** Poisoned Dagger
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp is playing yet another computer game. In this game, his character has to kill a dragon. The battle with the dragon lasts $100^{500}$ seconds, during which Monocarp attacks the dragon with a poisoned dagger. The $i$-th attack is performed at the beginning of the $a_i$-th second from the battle start. The dagger itself does not deal damage, but it applies a poison effect on the dragon, which deals $1$ damage during each of the next $k$ seconds (starting with the same second when the dragon was stabbed by the dagger). However, if the dragon has already been poisoned, then the dagger updates the poison effect (i.e. cancels the current poison effect and applies a new one).
For example, suppose $k = 4$, and Monocarp stabs the dragon during the seconds $2$, $4$ and $10$. Then the poison effect is applied at the start of the $2$-nd second and deals $1$ damage during the $2$-nd and $3$-rd seconds; then, at the beginning of the $4$-th second, the poison effect is reapplied, so it deals exactly $1$ damage during the seconds $4$, $5$, $6$ and $7$; then, during the $10$-th second, the poison effect is applied again, and it deals $1$ damage during the seconds $10$, $11$, $12$ and $13$. In total, the dragon receives $10$ damage.
Monocarp knows that the dragon has $h$ hit points, and if he deals at least $h$ damage to the dragon during the battle — he slays the dragon. Monocarp has not decided on the strength of the poison he will use during the battle, so he wants to find the minimum possible value of $k$ (the number of seconds the poison effect lasts) that is enough to deal at least $h$ damage to the dragon.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of the test case contains two integers $n$ and $h$ ($1 \le n \le 100; 1 \le h \le 10^{18}$) — the number of Monocarp's attacks and the amount of damage that needs to be dealt.
The second line contains $n$ integers $a_1$, $a_2$, ..., $a_n$ ($1 \le a_i \le 10^9; a_i \lt a_{i + 1}$), where $a_i$ is the second when the $i$-th attack is performed.

Output
For each test case, print a single integer — the minimum value of the parameter $k$, such that Monocarp will cause at least $h$ damage to the dragon.

Note
In the first example, for $k=3$, damage is dealt in seconds $[1, 2, 3, 5, 6, 7]$.
In the second example, for $k=4$, damage is dealt in seconds $[2, 3, 4, 5, 6, 7, 10, 11, 12, 13]$.
In the third example, for $k=1$, damage is dealt in seconds $[1, 2, 4, 5, 7]$.


---

## 1619C (rating 1200)
**Title:** Wrong Addition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Tanya is learning how to add numbers, but so far she is not doing it correctly. She is adding two numbers $a$ and $b$ using the following algorithm:
If one of the numbers is shorter than the other, Tanya adds leading zeros so that the numbers are the same length.
The numbers are processed from right to left (that is, from the least significant digits to the most significant).
In the first step, she adds the last digit of $a$ to the last digit of $b$ and writes their sum in the answer.
At each next step, she performs the same operation on each pair of digits in the same place and writes the result to the left side of the answer.

For example, the numbers $a = 17236$ and $b = 3465$ Tanya adds up as follows:
$$ \large{ \begin{array}{r} + \begin{array}{r} 17236\\ 03465\\ \end{array} \\ \hline \begin{array}{r} 1106911 \end{array} \end{array}} $$
calculates the sum of $6 + 5 = 11$ and writes $11$ in the answer.
calculates the sum of $3 + 6 = 9$ and writes the result to the left side of the answer to get $911$.
calculates the sum of $2 + 4 = 6$ and writes the result to the left side of the answer to get $6911$.
calculates the sum of $7 + 3 = 10$, and writes the result to the left side of the answer to get $106911$.
calculates the sum of $1 + 0 = 1$ and writes the result to the left side of the answer and get $1106911$.

As a result, she gets $1106911$.
You are given two positive integers $a$ and $s$. Find the number $b$ such that by adding $a$ and $b$ as described above, Tanya will get $s$. Or determine that no suitable $b$ exists.

Input
The first line of input data contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of a single line containing two positive integers $a$ and $s$ ($1 \le a \lt s \le 10^{18}$) separated by a space.

Output
For each test case print the answer on a separate line.
If the solution exists, print a single positive integer $b$. The answer must be written without leading zeros. If multiple answers exist, print any of them.
If no suitable number $b$ exists, output -1.

Note
The first test case is explained in the main part of the statement.
In the third test case, we cannot choose $b$ that satisfies the problem statement.


---

## 1635C (rating 1200)
**Title:** Differential Sorting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ elements.
Your can perform the following operation no more than $n$ times: Select three indices $x,y,z$ $(1 \leq x \lt y \lt z \leq n)$ and replace $a_x$ with $a_y - a_z$. After the operation, $|a_x|$ need to be less than $10^{18}$.
Your goal is to make the resulting array non-decreasing. If there are multiple solutions, you can output any. If it is impossible to achieve, you should report it as well.

Input
Each test contains multiple test cases. The first line will contain a single integer $t$ $(1 \leq t \leq 10000)$ — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ $(3 \leq n \leq 2 \cdot 10^5)$ — the size of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots ,a_n$ $(-10^9 \leq a_i \leq 10^9)$, the elements of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print $-1$ in a single line if there is no solution. Otherwise in the first line you should print a single integer $m$ $(0 \leq m \leq n)$ — number of operations you performed.
Then the $i$-th of the following $m$ lines should contain three integers $x,y,z$ $(1 \leq x \lt y \lt z \leq n)$— description of the $i$-th operation.
If there are multiple solutions, you can output any. Note that you don't have to minimize the number of operations in this task.

Note
In the first example, the array becomes
$[-6,-4,2,-1,2]$ after the first operation,
$[-6,-4,-3,-1,2]$ after the second operation.
In the second example, it is impossible to make the array sorted after any sequence of operations.
In the third example, the array is already sorted, so we don't need to perform any operations.


---

## 1637C (rating 1200)
**Title:** Andrew and Stones
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrew has $n$ piles with stones. The $i$-th pile contains $a_i$ stones. He wants to make his table clean so he decided to put every stone either to the $1$-st or the $n$-th pile.
Andrew can perform the following operation any number of times: choose $3$ indices $1 \le i \lt j \lt k \le n$, such that the $j$-th pile contains at least $2$ stones, then he takes $2$ stones from the pile $j$ and puts one stone into pile $i$ and one stone into pile $k$.
Tell Andrew what is the minimum number of operations needed to move all the stones to piles $1$ and $n$, or determine if it's impossible.

Input
The input contains several test cases. The first line contains one integer $t$ ($1 \leq t \leq 10\,000$) — the number of test cases.
The first line for each test case contains one integer $n$ ($3 \leq n \leq 10^5$) — the length of the array.
The second line contains a sequence of integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$) — the array elements.
It is guaranteed that the sum of the values $n$ over all test cases does not exceed $10^5$.

Output
For each test case print the minimum number of operations needed to move stones to piles $1$ and $n$, or print $-1$ if it's impossible.

Note
In the first test case, it is optimal to do the following:
Select $(i, j, k) = (1, 2, 5)$. The array becomes equal to $[2, 0, 2, 3, 7]$.
Select $(i, j, k) = (1, 3, 4)$. The array becomes equal to $[3, 0, 0, 4, 7]$.
Twice select $(i, j, k) = (1, 4, 5)$. The array becomes equal to $[5, 0, 0, 0, 9]$. This array satisfy the statement, because every stone is moved to piles $1$ and $5$.

There are $4$ operations in total.In the second test case, it's impossible to put all stones into piles with numbers $1$ and $3$:
At the beginning there's only one possible operation with $(i, j, k) = (1, 2, 3)$. The array becomes equal to $[2, 1, 2]$.
Now there is no possible operation and the array doesn't satisfy the statement, so the answer is $-1$.

In the third test case, it's optimal to do the following:
Select $(i, j, k) = (1, 2, 3)$. The array becomes equal to $[2, 0, 2]$. This array satisfies the statement, because every stone is moved to piles $1$ and $3$.

The is $1$ operation in total.In the fourth test case, it's impossible to do any operation, and the array doesn't satisfy the statement, so the answer is $-1$.


---

## 1641A (rating 1200)
**Title:** Great Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A sequence of positive integers is called great for a positive integer $x$, if we can split it into pairs in such a way that in each pair the first number multiplied by $x$ is equal to the second number. More formally, a sequence $a$ of size $n$ is great for a positive integer $x$, if $n$ is even and there exists a permutation $p$ of size $n$, such that for each $i$ ($1 \le i \le \frac{n}{2}$) $a_{p_{2i-1}} \cdot x = a_{p_{2i}}$.
Sam has a sequence $a$ and a positive integer $x$. Help him to make the sequence great: find the minimum possible number of positive integers that should be added to the sequence $a$ to make it great for the number $x$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 20\,000$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains two integers $n$, $x$ ($1 \le n \le 2 \cdot 10^5$, $2 \le x \le 10^6$).
The next line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print a single integer — the minimum number of integers that can be added to the end of $a$ to make it a great sequence for the number $x$.

Note
In the first test case, Sam got lucky and the sequence is already great for the number $4$ because you can divide it into such pairs: $(1, 4)$, $(4, 16)$. Thus we can add $0$ numbers.
In the second test case, you can add numbers $1$ and $14$ to the sequence, then you can divide all $8$ integers into such pairs: $(1, 2)$, $(1, 2)$, $(2, 4)$, $(7, 14)$. It is impossible to add less than $2$ integers to fix the sequence.


---

## 1647B (rating 1200)
**Title:** Madoka and the Elegant Gift
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Madoka's father just reached $1$ million subscribers on Mathub! So the website decided to send him a personalized award — The Mathhub's Bit Button!
The Bit Button is a rectangular table with $n$ rows and $m$ columns with $0$ or $1$ in each cell. After exploring the table Madoka found out that:
A subrectangle $A$ is contained in a subrectangle $B$ if there's no cell contained in $A$ but not contained in $B$.
Two subrectangles intersect if there is a cell contained in both of them.
A subrectangle is called black if there's no cell with value $0$ inside it.
A subrectangle is called nice if it's black and it's not contained in another black subrectangle.
The table is called elegant if there are no two nice intersecting subrectangles.

For example, in the first illustration the red subrectangle is nice, but in the second one it's not, because it's contained in the purple subrectangle.
[img] Help Madoka to determine whether the table is elegant.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 200$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains two positive integers $n, m$ ($1 \le n, m \le 100$).
The next $n$ lines contain strings of length $m$ consisting of zeros and ones — the description of the table.
It is guaranteed that the sum of the values of $n$ and the sum of the values of $m$ for all test cases do not exceed $777$.

Output
For each test case print "YES" if its table is elegant or print "NO" otherwise.
You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as positive answer).

Note
In the second test case the table is not elegant, because the red and the purple subrectangles are nice and intersect.
[img] In the fourth test case the table is not elegant, because the red and the purple subrectangles are nice and intersect.
[img]


---

## 1650C (rating 1200)
**Title:** Weight of the System of Nested Segments
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

On the number line there are $m$ points, $i$-th of which has integer coordinate $x_i$ and integer weight $w_i$. The coordinates of all points are different, and the points are numbered from $1$ to $m$.
A sequence of $n$ segments $[l_1, r_1], [l_2, r_2], \dots, [l_n, r_n]$ is called system of nested segments if for each pair $i, j$ ($1 \le i \lt j \le n$) the condition $l_i \lt l_j \lt r_j \lt r_i$ is satisfied. In other words, the second segment is strictly inside the first one, the third segment is strictly inside the second one, and so on.
For a given number $n$, find a system of nested segments such that:
both ends of each segment are one of $m$ given points;
the sum of the weights $2\cdot n$ of the points used as ends of the segments is minimal.

For example, let $m = 8$. The given points are marked in the picture, their weights are marked in red, their coordinates are marked in blue. Make a system of three nested segments:
weight of the first segment: $1 + 1 = 2$
weight of the second segment: $10 + (-1) = 9$
weight of the third segment: $3 + (-2) = 1$
sum of the weights of all the segments in the system: $2 + 9 + 1 = 12$

[img] System of three nested segments
Input
The first line of input data contains an integer $t$ ($1 \le t \le 10^4$) —the number of input test cases.
An empty line is written before each test case.
The first line of each test case contains two positive integers $n$ ($1 \le n \le 10^5$) and $m$ ($2 \cdot n \le m \le 2 \cdot 10^5$).
The next $m$ lines contain pairs of integers $x_i$ ($-10^9 \le x_i \le 10^9$) and $w_i$ ($-10^4 \le w_i \le 10^4$) — coordinate and weight of point number $i$ ($1 \le i \le m$) respectively. All $x_i$ are different.
It is guaranteed that the sum of $m$ values over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n + 1$ lines: in the first of them, output the weight of the composed system, and in the next $n$ lines output exactly two numbers — the indices of the points which are the endpoints of the $i$-th segment ($1 \le i \le n$). The order in which you output the endpoints of a segment is not important — you can output the index of the left endpoint first and then the number of the right endpoint, or the other way around.
If there are several ways to make a system of nested segments with minimal weight, output any of them.

Note
The first test case coincides with the example from the condition. It can be shown that the weight of the composed system is minimal.
The second test case has only $6$ points, so you need to use each of them to compose $3$ segments.


---

## 1656C (rating 1200)
**Title:** Make Equal With Mod
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of $n$ non-negative integers $a_1, a_2, \ldots, a_n$. You can make the following operation: choose an integer $x \geq 2$ and replace each number of the array by the remainder when dividing that number by $x$, that is, for all $1 \leq i \leq n$ set $a_i$ to $a_i \bmod x$.
Determine if it is possible to make all the elements of the array equal by applying the operation zero or more times.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \leq a_i \leq 10^9$) where $a_i$ is the $i$-th element of the array.
The sum of $n$ for all test cases is at most $2 \cdot 10^5$.

Output
For each test case, print a line with YES if you can make all elements of the list equal by applying the operation. Otherwise, print NO.
You may print each letter in any case (for example, "YES", "Yes", "yes", "yEs" will all be recognized as a positive answer).

Note
In the first test case, one can apply the operation with $x = 3$ to obtain the array $[2, 2, 0, 2]$, and then apply the operation with $x = 2$ to obtain $[0, 0, 0, 0]$.
In the second test case, all numbers are already equal.
In the fourth test case, applying the operation with $x = 4$ results in the array $[1, 1, 1, 1]$.


---

## 1657C (rating 1200)
**Title:** Bracket Sequence Deletion
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a bracket sequence consisting of $n$ characters '(' and/or )'. You perform several operations with it.
During one operation, you choose the shortest prefix of this string (some amount of first characters of the string) that is good and remove it from the string.
The prefix is considered good if one of the following two conditions is satisfied:
this prefix is a regular bracket sequence;
this prefix is a palindrome of length at least two.

A bracket sequence is called regular if it is possible to obtain a correct arithmetic expression by inserting characters '+' and '1' into this sequence. For example, sequences (())(), () and (()(())) are regular, while )(, (() and (()))( are not.
The bracket sequence is called palindrome if it reads the same back and forth. For example, the bracket sequences )), (( and )(() are palindromes, while bracket sequences (), )( and ))( are not palindromes.
You stop performing the operations when it's not possible to find a good prefix. Your task is to find the number of operations you will perform on the given string and the number of remaining characters in the string.
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The next $2t$ lines describe test cases.
The first line of the test case contains one integer $n$ ($1 \le n \le 5 \cdot 10^5$) — the length of the bracket sequence.
The second line of the test case contains $n$ characters '(' and/or ')' — the bracket sequence itself.
It is guaranteed that the sum of $n$ over all test cases do not exceed $5 \cdot 10^5$ ($\sum n \le 5 \cdot 10^5$).

Output
For each test case, print two integers $c$ and $r$ — the number of operations you will perform on the given bracket sequence and the number of characters that remain in the string after performing all operations.


---

## 1669E (rating 1200)
**Title:** 2-Letter Strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given $n$ strings, each of length $2$, consisting of lowercase Latin alphabet letters from 'a' to 'k', output the number of pairs of indices $(i, j)$ such that $i \lt j$ and the $i$-th string and the $j$-th string differ in exactly one position.
In other words, count the number of pairs $(i, j)$ ($i \lt j$) such that the $i$-th string and the $j$-th string have exactly one position $p$ ($1 \leq p \leq 2$) such that ${s_{i}}_{p} \neq {s_{j}}_{p}$.
The answer may not fit into 32-bit integer type, so you should use 64-bit integers like long long in C++ to avoid integer overflow.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of strings.
Then follows $n$ lines, the $i$-th of which containing a single string $s_i$ of length $2$, consisting of lowercase Latin letters from 'a' to 'k'.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print a single integer — the number of pairs $(i, j)$ ($i \lt j$) such that the $i$-th string and the $j$-th string have exactly one position $p$ ($1 \leq p \leq 2$) such that ${s_{i}}_{p} \neq {s_{j}}_{p}$.
Please note, that the answer for some test cases won't fit into 32-bit integer type, so you should use at least 64-bit integer type in your programming language (like long long for C++).

Note
For the first test case the pairs that differ in exactly one position are: ("ab", "cb"), ("ab", "db"), ("ab", "aa"), ("cb", "db") and ("cb", "cc").
For the second test case the pairs that differ in exactly one position are: ("aa", "ac"), ("aa", "ca"), ("cc", "ac"), ("cc", "ca"), ("ac", "aa") and ("ca", "aa").
For the third test case, the are no pairs satisfying the conditions.


---

## 1669G (rating 1200)
**Title:** Fall Down
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a grid with $n$ rows and $m$ columns, and three types of cells:
An empty cell, denoted with '.'.
A stone, denoted with '*'.
An obstacle, denoted with the lowercase Latin letter 'o'.

All stones fall down until they meet the floor (the bottom row), an obstacle, or other stone which is already immovable. (In other words, all the stones just fall down as long as they can fall.)
Simulate the process. What does the resulting grid look like?

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 100$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n, m \leq 50$) — the number of rows and the number of columns in the grid, respectively.
Then $n$ lines follow, each containing $m$ characters. Each of these characters is either '.', '*', or 'o' — an empty cell, a stone, or an obstacle, respectively.

Output
For each test case, output a grid with $n$ rows and $m$ columns, showing the result of the process.
You don't need to output a new line after each test, it is in the samples just for clarity.


---

## 1671C (rating 1200)
**Title:** Dolce Vita
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Turbulent times are coming, so you decided to buy sugar in advance. There are $n$ shops around that sell sugar: the $i$-th shop sells one pack of sugar for $a_i$ coins, but only one pack to one customer each day. So in order to buy several packs, you need to visit several shops.
Another problem is that prices are increasing each day: during the first day the cost is $a_i$, during the second day cost is $a_i + 1$, during the third day — $a_i + 2$ and so on for each shop $i$.
On the contrary, your everyday budget is only $x$ coins. In other words, each day you go and buy as many packs as possible with total cost not exceeding $x$. Note that if you don't spend some amount of coins during a day, you can't use these coins during the next days.
Eventually, the cost for each pack will exceed $x$, and you won't be able to buy even a single pack. So, how many packs will you be able to buy till that moment in total?

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. Next $t$ cases follow.
The first line of each test case contains two integers $n$ and $x$ ($1 \le n \le 2 \cdot 10^5$; $1 \le x \le 10^9$) — the number of shops and your everyday budget.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the initial cost of one pack in each shop.
It's guaranteed that the total sum of $n$ doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the total number of packs you will be able to buy until prices exceed your everyday budget.

Note
In the first test case,
Day 1: prices are $[2, 1, 2]$. You can buy all $3$ packs, since $2 + 1 + 2 \le 7$.
Day 2: prices are $[3, 2, 3]$. You can't buy all $3$ packs, since $3 + 2 + 3 \gt 7$, so you buy only $2$ packs.
Day 3: prices are $[4, 3, 4]$. You can buy $2$ packs with prices $4$ and $3$.
Day 4: prices are $[5, 4, 5]$. You can't buy $2$ packs anymore, so you buy only $1$ pack.
Day 5: prices are $[6, 5, 6]$. You can buy $1$ pack.
Day 6: prices are $[7, 6, 7]$. You can buy $1$ pack.
Day 7: prices are $[8, 7, 8]$. You still can buy $1$ pack of cost $7$.
Day 8: prices are $[9, 8, 9]$. Prices are too high, so you can't buy anything.

In total, you bought $3 + 2 + 2 + 1 + 1 + 1 + 1 = 11$ packs.In the second test case, prices are too high even at the first day, so you can't buy anything.
In the third test case, you can buy only one pack at day one.
In the fourth test case, you can buy $2$ packs first $500$ days. At day $501$ prices are $[501, 501]$, so you can buy only $1$ pack the next $500$ days. At day $1001$ prices are $[1001, 1001]$ so can't buy anymore. In total, you bought $500 \cdot 2 + 500 \cdot 1 = 1500$ packs.


---

## 1674D (rating 1200)
**Title:** A-B-C Sort
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three arrays $a$, $b$ and $c$. Initially, array $a$ consists of $n$ elements, arrays $b$ and $c$ are empty.
You are performing the following algorithm that consists of two steps:
Step $1$: while $a$ is not empty, you take the last element from $a$ and move it in the middle of array $b$. If $b$ currently has odd length, you can choose: place the element from $a$ to the left or to the right of the middle element of $b$. As a result, $a$ becomes empty and $b$ consists of $n$ elements.
Step $2$: while $b$ is not empty, you take the middle element from $b$ and move it to the end of array $c$. If $b$ currently has even length, you can choose which of two middle elements to take. As a result, $b$ becomes empty and $c$ now consists of $n$ elements.

Refer to the Note section for examples.Can you make array $c$ sorted in non-decreasing order?

Input
The first line contains a single integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. Next $t$ cases follow.
The first line of each test case contains the single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — the array $a$ itself.
It's guaranteed that the sum of $n$ doesn't exceed $2 \cdot 10^5$.

Output
For each test, print YES (case-insensitive), if you can make array $c$ sorted in non-decreasing order. Otherwise, print NO (case-insensitive).

Note
In the first test case, we can do the following for $a = [3, 1, 5, 3]$:
Step $1$:
$a$$[3, 1, 5, 3]$$\Rightarrow$$[3, 1, 5]$$\Rightarrow$$[3, 1]$$\Rightarrow$$[3]$$\Rightarrow$$[]$$b$$[]$$[\underline{3}]$$[3, \underline{5}]$$[3, \underline{1}, 5]$$[3, \underline{3}, 1, 5]$Step $2$:
$b$$[3, 3, \underline{1}, 5]$$\Rightarrow$$[3, \underline{3}, 5]$$\Rightarrow$$[\underline{3}, 5]$$\Rightarrow$$[\underline{5}]$$\Rightarrow$$[]$$c$$[]$$[1]$$[1, 3]$$[1, 3, 3]$$[1, 3, 3, 5]$ As a result, array $c = [1, 3, 3, 5]$ and it's sorted.


---

## 1679B (rating 1200)
**Title:** Stone Age Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Once upon a time Mike and Mike decided to come up with an outstanding problem for some stage of ROI (rare olympiad in informatics). One of them came up with a problem prototype but another stole the idea and proposed that problem for another stage of the same olympiad. Since then the first Mike has been waiting for an opportunity to propose the original idea for some other contest... Mike waited until this moment!
You are given an array $a$ of $n$ integers. You are also given $q$ queries of two types:
Replace $i$-th element in the array with integer $x$.
Replace each element in the array with integer $x$.

After performing each query you have to calculate the sum of all elements in the array.

Input
The first line contains two integers $n$ and $q$ ($1 \le n, q \le 2 \cdot 10^5$) — the number of elements in the array and the number of queries, respectively.
The second line contains $n$ integers $a_1, \ldots, a_n$ ($1 \le a_i \le 10^9$) — elements of the array $a$.
Each of the following $q$ lines contains a description of the corresponding query. Description begins with integer $t$ ($t \in \{1, 2\}$) which denotes a type of the query:
If $t = 1$, then two integers $i$ and $x$ are following ($1 \le i \le n$, $1 \le x \le 10^9$) — position of replaced element and it's new value.
If $t = 2$, then integer $x$ is following ($1 \le x \le 10^9$) — new value of each element in the array.

Output
Print $q$ integers, each on a separate line. In the $i$-th line print the sum of all elements in the array after performing the first $i$ queries.

Note
Consider array from the example and the result of performing each query:
Initial array is $[1, 2, 3, 4, 5]$.
After performing the first query, array equals to $[5, 2, 3, 4, 5]$. The sum of all elements is $19$.
After performing the second query, array equals to $[10, 10, 10, 10, 10]$. The sum of all elements is $50$.
After performing the third query, array equals to $[10, 10, 10, 10, 11$]. The sum of all elements is $51$.
After performing the fourth query, array equals to $[10, 10, 10, 1, 11]$. The sum of all elements is $42$.
After performing the fifth query, array equals to $[1, 1, 1, 1, 1]$. The sum of all elements is $5$.


---

## 1681C (rating 1200)
**Title:** Double Sort
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two arrays $a$ and $b$, both consisting of $n$ integers.
In one move, you can choose two indices $i$ and $j$ ($1 \le i, j \le n$; $i \neq j$) and swap $a_i$ with $a_j$ and $b_i$ with $b_j$. You have to perform the swap in both arrays.
You are allowed to perform at most $10^4$ moves (possibly, zero). Can you make both arrays sorted in a non-decreasing order at the end? If you can, print any sequence of moves that makes both arrays sorted.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of testcases.
The first line of each testcase contains a single integer $n$ ($2 \le n \le 100$) — the number of elements in both arrays.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$) — the first array.
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le n$) — the second array.

Output
For each testcase, print the answer. If it's impossible to make both arrays sorted in a non-decreasing order in at most $10^4$ moves, print -1. Otherwise, first, print the number of moves $k$ $(0 \le k \le 10^4)$. Then print $i$ and $j$ for each move $(1 \le i, j \le n$; $i \neq j)$.
If there are multiple answers, then print any of them. You don't have to minimize the number of moves.


---

## 1692E (rating 1200)
**Title:** Binary Deque
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Slavic has an array of length $n$ consisting only of zeroes and ones. In one operation, he removes either the first or the last element of the array.
What is the minimum number of operations Slavic has to perform such that the total sum of the array is equal to $s$ after performing all the operations? In case the sum $s$ can't be obtained after any amount of operations, you should output -1.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $s$ ($1 \leq n, s \leq 2 \cdot 10^5$) — the length of the array and the needed sum of elements.
The second line of each test case contains $n$ integers $a_i$ ($0 \leq a_i \leq 1$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum amount of operations required to have the total sum of the array equal to $s$, or -1 if obtaining an array with sum $s$ isn't possible.

Note
In the first test case, the sum of the whole array is $1$ from the beginning, so we don't have to make any operations.
In the second test case, the sum of the array is $2$ and we want it to be equal to $1$, so we should remove the first element. The array turns into $[1, 0]$, which has a sum equal to $1$.
In the third test case, the sum of the array is $5$ and we need it to be $3$. We can obtain such a sum by removing the first two elements and the last element, doing a total of three operations. The array turns into $[0, 1, 1, 1, 0, 0]$, which has a sum equal to $3$.


---

## 1694B (rating 1200)
**Title:** Paranoid String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call a binary string $T$ of length $m$ indexed from $1$ to $m$ paranoid if we can obtain a string of length $1$ by performing the following two kinds of operations $m-1$ times in any order :
Select any substring of $T$ that is equal to 01, and then replace it with 1.
Select any substring of $T$ that is equal to 10, and then replace it with 0.For example, if $T = $ 001, we can select the substring $[T_2T_3]$ and perform the first operation. So we obtain $T = $ 01.

You are given a binary string $S$ of length $n$ indexed from $1$ to $n$. Find the number of pairs of integers $(l, r)$ $1 \le l \le r \le n$ such that $S[l \ldots r]$ (the substring of $S$ from $l$ to $r$) is a paranoid string.

Input
The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the size of $S$.
The second line of each test case contains a binary string $S$ of $n$ characters $S_1S_2 \ldots S_n$. ($S_i = $ 0 or $S_i = $ 1 for each $1 \le i \le n$)
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output the number of pairs of integers $(l, r)$ $1 \le l \le r \le n$ such that $S[l \ldots r]$ (the substring of $S$ from $l$ to $r$) is a paranoid string.

Note
In the first sample, $S$ already has length $1$ and doesn't need any operations.
In the second sample, all substrings of $S$ are paranoid. For the entire string, it's enough to perform the first operation.
In the third sample, all substrings of $S$ are paranoid except $[S_2S_3]$, because we can't perform any operations on it, and $[S_1S_2S_3]$ (the entire string).


---

## 1703E (rating 1200)
**Title:** Mirror Grid
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a square grid with $n$ rows and $n$ columns. Each cell contains either $0$ or $1$.
In an operation, you can select a cell of the grid and flip it (from $0 \to 1$ or $1 \to 0$). Find the minimum number of operations you need to obtain a square that remains the same when rotated $0^{\circ}$, $90^{\circ}$, $180^{\circ}$ and $270^{\circ}$.
The picture below shows an example of all rotations of a grid.
[img]
Input
The first line contains a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 100$) — the size of the grid.
Then $n$ lines follow, each with $n$ characters $a_{i,j}$ ($0 \leq a_{i,j} \leq 1$) — the number written in each cell.

Output
For each test case output a single integer — the minimum number of operations needed to make the square look the same rotated $0^{\circ}$, $90^{\circ}$, $180^{\circ}$ and $270^{\circ}$.

Note
In the first test case, we can perform one operations to make the grid $\begin{matrix}0 & 1 & 0\\ 1 & 1 & \color{red}{1}\\ 0 & 1 & 0\end{matrix}$. Now, all rotations of the square are the same.
In the second test case, all rotations of the square are already the same, so we don't need any flips.


---

## 1704C (rating 1200)
**Title:** Virus
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ houses numbered from $1$ to $n$ on a circle. For each $1 \leq i \leq n - 1$, house $i$ and house $i + 1$ are neighbours; additionally, house $n$ and house $1$ are also neighbours.
Initially, $m$ of these $n$ houses are infected by a deadly virus. Each morning, Cirno can choose a house which is uninfected and protect the house from being infected permanently.
Every day, the following things happen in order:
Cirno chooses an uninfected house, and protect it permanently.
All uninfected, unprotected houses which have at least one infected neighbor become infected.

Cirno wants to stop the virus from spreading. Find the minimum number of houses that will be infected in the end, if she optimally choose the houses to protect.
Note that every day Cirno always chooses a house to protect before the virus spreads. Also, a protected house will not be infected forever.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Description of test cases follows.
The first line of each test case consists of two positive integers $n, m$ ($5 \leq n \leq 10^9$, $1 \leq m \leq \min(n, 10^5)$) — the number of houses on the circle, and the number of houses that are initially infected.
The second line of each test case consists of $m$ distinct positive integers $a_1, a_2, \cdots , a_m$ ($1 \leq a_i \leq n$) — the indices of the houses infected initially.
It is guaranteed that the sum of $m$ over all test cases does not exceed $10^5$.

Output
For each test case, output an integer on a separate line, which is the minimum number of infected houses in the end.

Note
In the first test case:
At the start of the first day, house $3$, $6$, $8$ are infected. Choose house $2$ to protect.
At the start of the second day, house $3$, $4$, $5$, $6$, $7$, $8$, $9$ are infected. Choose house $10$ to protect.
At the start of the third day, no more houses are infected.
In the second test case:
At the start of the first day, house $2$, $5$ are infected. Choose house $1$ to protect.
At the start of the second day, house $2$, $3$, $4$, $5$, $6$ are infected. No more available houses can be protected.


---

## 1713C (rating 1200)
**Title:** Build Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A $\mathbf{0}$-indexed array $a$ of size $n$ is called good if for all valid indices $i$ ($0 \le i \le n-1$), $a_i + i$ is a perfect square$^\dagger$.
Given an integer $n$. Find a permutation$^\ddagger$ $p$ of $[0,1,2,\ldots,n-1]$ that is good or determine that no such permutation exists.
$^\dagger$ An integer $x$ is said to be a perfect square if there exists an integer $y$ such that $x = y^2$.
$^\ddagger$ An array $b$ is a permutation of an array $a$ if $b$ consists of the elements of $a$ in arbitrary order. For example, $[4,2,3,4]$ is a permutation of $[3,2,4,4]$ while $[1,2,2]$ is not a permutation of $[1,2,3]$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The only line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the permutation $p$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output $n$ distinct integers $p_0, p_1, \dots, p_{n-1}$ ($0 \le p_i \le n-1$) — the permutation $p$ — if the answer exists, and $-1$ otherwise.

Note
In the first test case, we have $n=3$. The array $p = [1, 0, 2]$ is good since $1 + 0 = 1^2$, $0 + 1 = 1^2$, and $2 + 2 = 2^2$
In the second test case, we have $n=4$. The array $p = [0, 3, 2, 1]$ is good since $0 + 0 = 0^2$, $3 + 1 = 2^2$, $2+2 = 2^2$, and $1+3 = 2^2$.


---

## 1720C (rating 1200)
**Title:** Corners
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a matrix consisting of $n$ rows and $m$ columns. Each cell of this matrix contains $0$ or $1$.
Let's call a square of size $2 \times 2$ without one corner cell an L-shape figure. In one operation you can take one L-shape figure, with at least one cell containing $1$ and replace all numbers in it with zeroes.
Find the maximum number of operations that you can do with the given matrix.

Input
The first line contains one integer $t$ ($1 \leq t \leq 500$) — the number of test cases. Then follow the descriptions of each test case.
The first line of each test case contains two integers $n$ and $m$ ($2 \leq n, m \leq 500$) — the size of the matrix.
Each of the following $n$ lines contains a binary string of length $m$ — the description of the matrix.
It is guaranteed that the sum of $n$ and the sum of $m$ over all test cases does not exceed $1000$.

Output
For each test case output the maximum number of operations you can do with the given matrix.

Note
In the first testcase one of the optimal sequences of operations is the following (bold font shows l-shape figure on which operation was performed):
Matrix before any operation was performed: 101111011110
Matrix after $1$ operation was performed: 100101011110
Matrix after $2$ operations were performed: 100100011110
Matrix after $3$ operations were performed: 100100010110
Matrix after $4$ operations were performed: 100000010110
Matrix after $5$ operations were performed: 100000010100
Matrix after $6$ operations were performed: 100000000100
Matrix after $7$ operations were performed: 000000000100
Matrix after $8$ operations were performed: 000000000000

In the third testcase from the sample we can not perform any operation because the matrix doesn't contain any ones.
In the fourth testcase it does not matter which L-shape figure we pick in our first operation. We will always be left with single one. So we will perform $2$ operations.


---

## 1729D (rating 1200)
**Title:** Friends and the Restaurant
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A group of $n$ friends decide to go to a restaurant. Each of the friends plans to order meals for $x_i$ burles and has a total of $y_i$ burles ($1 \le i \le n$).
The friends decide to split their visit to the restaurant into several days. Each day, some group of at least two friends goes to the restaurant. Each of the friends visits the restaurant no more than once (that is, these groups do not intersect). These groups must satisfy the condition that the total budget of each group must be not less than the amount of burles that the friends in the group are going to spend at the restaurant. In other words, the sum of all $x_i$ values in the group must not exceed the sum of $y_i$ values in the group.
What is the maximum number of days friends can visit the restaurant?
For example, let there be $n = 6$ friends for whom $x$ = [$8, 3, 9, 2, 4, 5$] and $y$ = [$5, 3, 1, 4, 5, 10$]. Then:
first and sixth friends can go to the restaurant on the first day. They will spend $8+5=13$ burles at the restaurant, and their total budget is $5+10=15$ burles. Since $15 \ge 13$, they can actually form a group.
friends with indices $2, 4, 5$ can form a second group. They will spend $3+2+4=9$ burles at the restaurant, and their total budget will be $3+4+5=12$ burles ($12 \ge 9$).

It can be shown that they will not be able to form more groups so that each group has at least two friends and each group can pay the bill.
So, the maximum number of groups the friends can split into is $2$. Friends will visit the restaurant for a maximum of two days. Note that the $3$-rd friend will not visit the restaurant at all.
Output the maximum number of days the friends can visit the restaurant for given $n$, $x$ and $y$.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
The descriptions of the test cases follow.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$) — the number of friends.
The second line of each test case contains exactly $n$ integers $x_1, x_2, \dots, x_n$ ($1 \le x_i \le 10^9$). The value of $x_i$ corresponds to the number of burles that the friend numbered $i$ plans to spend at the restaurant.
The third line of each test case contains exactly $n$ integers $y_1, y_2, \dots, y_n$ ($1 \le y_i \le 10^9$). The value $y_i$ corresponds to the number of burles that the friend numbered $i$ has.
It is guaranteed that the sum of $n$ values over all test cases does not exceed $10^5$.

Output
For each test case, print the maximum number of days to visit the restaurant. If friends cannot form even one group to visit the restaurant, print 0.

Note
The first test case in explained in the problem statement.
In the second test case, friends cannot form at least one group of two or more people.
In the third test case, one way to visit the restaurant in one day is to go in a group of all three friends ($1+3+10 \ge 2+3+7$). Note that they do not have the option of splitting into two groups.


---

## 1730C (rating 1200)
**Title:** Minimum Notation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a string $s$ consisting of digits from $0$ to $9$ inclusive. You can perform the following operation any (possibly zero) number of times:
You can choose a position $i$ and delete a digit $d$ on the $i$-th position. Then insert the digit $\min{(d + 1, 9)}$ on any position (at the beginning, at the end or in between any two adjacent digits).

What is the lexicographically smallest string you can get by performing these operations?
A string $a$ is lexicographically smaller than a string $b$ of the same length if and only if the following holds:
in the first position where $a$ and $b$ differ, the string $a$ has a smaller digit than the corresponding digit in $b$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then the test cases follow.
Each test case consists of a single line that contains one string $s$ ($1 \le |s| \le 2 \cdot 10^5$) — the string consisting of digits. Please note that $s$ is just a string consisting of digits, so leading zeros are allowed.
It is guaranteed that the sum of lengths of $s$ over all test cases does not exceed $2 \cdot 10^5$.

Output
Print a single string — the minimum string that is possible to obtain.

Note
In the first test case:
Delete $8$ and insert $9$ at the end of the notation. The resulting notation is $04299$.
Delete $4$ and insert $5$ in the $3$-rd position of the notation. The resulting notation is $02599$.

Nothing needs to be done in the second and third test cases.


---

## 1734C (rating 1200)
**Title:** Removing Smallest Multiples
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a set $S$, which contains the first $n$ positive integers: $1, 2, \ldots, n$.
You can perform the following operation on $S$ any number of times (possibly zero):
Choose a positive integer $k$ where $1 \le k \le n$, such that there exists a multiple of $k$ in $S$. Then, delete the smallest multiple of $k$ from $S$. This operation requires a cost of $k$.

You are given a set $T$, which is a subset of $S$. Find the minimum possible total cost of operations such that $S$ would be transformed into $T$. We can show that such a transformation is always possible.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10\,000$) — the number of test cases. The description of the test cases follows.
The first line contains a single positive integer $n$ ($1 \le n \le 10^6$).
The second line of each test case contains a binary string of length $n$, describing the set $T$. The $i$-th character of the string is '1' if and only if $i$ is an element of $T$, and '0' otherwise.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^6$.

Output
For each test case, output one non-negative integer — the minimum possible total cost of operations such that $S$ would be transformed into $T$.

Note
In the first test case, we shall not perform any operations as $S$ is already equal to $T$, which is the set $\{1, 2, 3, 4, 5, 6\}$.
In the second test case, initially, $S = \{1, 2, 3, 4, 5, 6, 7\}$, and $T = \{1, 2, 4, 7\}$. We shall perform the following operations:
Choose $k=3$, then delete $3$ from $S$.
Choose $k=3$, then delete $6$ from $S$.
Choose $k=5$, then delete $5$ from $S$.

The total cost is $3+3+5 = 11$. It can be shown that this is the smallest cost possible.
In the third test case, initially, $S = \{1, 2, 3, 4\}$ and $T = \{\}$ (empty set). We shall perform $4$ operations of $k=1$ to delete $1$, $2$, $3$, and $4$.
In the fourth test case, initially, $S = \{1, 2, 3, 4\}$ and $T = \{3\}$. We shall perform two operations with $k=1$ to delete $1$ and $2$, then perform one operation with $k=2$ to delete $4$.


---

## 1736B (rating 1200)
**Title:** Playing with GCD
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer array $a$ of length $n$.
Does there exist an array $b$ consisting of $n+1$ positive integers such that $a_i=\gcd (b_i,b_{i+1})$ for all $i$ ($1 \leq i \leq n$)?
Note that $\gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 10^5$). Description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ space-separated integers $a_1,a_2,\ldots,a_n$ representing the array $a$ ($1 \leq a_i \leq 10^4$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output "YES" if such $b$ exists, otherwise output "NO". You can print each letter in any case (upper or lower).

Note
In the first test case, we can take $b=[343,343]$.
In the second test case, one possibility for $b$ is $b=[12,8,6]$.
In the third test case, it can be proved that there does not exist any array $b$ that fulfills all the conditions.


---

## 1738B (rating 1200)
**Title:** Prefix Sum Addicts
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Suppose $a_1, a_2, \dots, a_n$ is a sorted integer sequence of length $n$ such that $a_1 \leq a_2 \leq \dots \leq a_n$.
For every $1 \leq i \leq n$, the prefix sum $s_i$ of the first $i$ terms $a_1, a_2, \dots, a_i$ is defined by $$ s_i = \sum_{k=1}^i a_k = a_1 + a_2 + \dots + a_i. $$
Now you are given the last $k$ terms of the prefix sums, which are $s_{n-k+1}, \dots, s_{n-1}, s_{n}$. Your task is to determine whether this is possible.
Formally, given $k$ integers $s_{n-k+1}, \dots, s_{n-1}, s_{n}$, the task is to check whether there is a sequence $a_1, a_2, \dots, a_n$ such that
$a_1 \leq a_2 \leq \dots \leq a_n$, and
$s_i = a_1 + a_2 + \dots + a_i$ for all $n-k+1 \leq i \leq n$.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 10^5$) — the number of test cases. The following lines contain the description of each test case.
The first line of each test case contains two integers $n$ ($1 \leq n \leq 10^5$) and $k$ ($1 \leq k \leq n$), indicating the length of the sequence $a$ and the number of terms of prefix sums, respectively.
The second line of each test case contains $k$ integers $s_{n-k+1}, \dots, s_{n-1}, s_{n}$ ($-10^9 \leq s_i \leq 10^9$ for every $n-k+1 \leq i \leq n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output "YES" (without quotes) if it is possible and "NO" (without quotes) otherwise.
You can output "YES" and "NO" in any case (for example, strings "yEs", "yes" and "Yes" will be recognized as a positive response).

Note
In the first test case, we have the only sequence $a = [1, 1, 1, 1, 1]$.
In the second test case, we can choose, for example, $a = [-3, -2, -1, 0, 1, 2, 3]$.
In the third test case, the prefix sums define the only sequence $a = [2, 1, 1]$, but it is not sorted.
In the fourth test case, it can be shown that there is no sequence with the given prefix sums.


---

## 1742E (rating 1200)
**Title:** Scuza
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Timur has a stairway with $n$ steps. The $i$-th step is $a_i$ meters higher than its predecessor. The first step is $a_1$ meters higher than the ground, and the ground starts at $0$ meters.
[img] The stairs for the first test case. Timur has $q$ questions, each denoted by an integer $k_1, \dots, k_q$. For each question $k_i$, you have to print the maximum possible height Timur can achieve by climbing the steps if his legs are of length $k_i$. Timur can only climb the $j$-th step if his legs are of length at least $a_j$. In other words, $k_i \geq a_j$ for each step $j$ climbed.
Note that you should answer each question independently.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases.
The first line of each test case contains two integers $n, q$ ($1 \leq n, q \leq 2\cdot10^5$) — the number of steps and the number of questions, respectively.
The second line of each test case contains $n$ integers ($1 \leq a_i \leq 10^9$) — the height of the steps.
The third line of each test case contains $q$ integers ($0 \leq k_i \leq 10^9$) — the numbers for each question.
It is guaranteed that the sum of $n$ does not exceed $2\cdot10^5$, and the sum of $q$ does not exceed $2\cdot10^5$.

Output
For each test case, output a single line containing $q$ integers, the answer for each question.
Please note, that the answer for some questions won't fit into 32-bit integer type, so you should use at least 64-bit integer type in your programming language (like long long for C++).

Note
Consider the first test case, pictured in the statement.
If Timur's legs have length $1$, then he can only climb stair $1$, so the highest he can reach is $1$ meter.
If Timur's legs have length $2$ or $4$, then he can only climb stairs $1$, $2$, and $3$, so the highest he can reach is $1+2+1=4$ meters.
If Timur's legs have length $9$ or $10$, then he can climb the whole staircase, so the highest he can reach is $1+2+1+5=9$ meters.

In the first question of the second test case, Timur has no legs, so he cannot go up even a single step. :(


---

## 1744D (rating 1200)
**Title:** Divisibility by 2^n
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of positive integers $a_1, a_2, \ldots, a_n$.
Make the product of all the numbers in the array (that is, $a_1 \cdot a_2 \cdot \ldots \cdot a_n$) divisible by $2^n$.
You can perform the following operation as many times as you like:
select an arbitrary index $i$ ($1 \leq i \leq n$) and replace the value $a_i$ with $a_i=a_i \cdot i$.

You cannot apply the operation repeatedly to a single index. In other words, all selected values of $i$ must be different.
Find the smallest number of operations you need to perform to make the product of all the elements in the array divisible by $2^n$. Note that such a set of operations does not always exist.

Input
The first line of the input contains a single integer $t$ $(1 \leq t \leq 10^4$) — the number test cases.
Then the descriptions of the input data sets follow.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of array $a$.
The second line of each test case contains exactly $n$ integers: $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
It is guaranteed that the sum of $n$ values over all test cases in a test does not exceed $2 \cdot 10^5$.

Output
For each test case, print the least number of operations to make the product of all numbers in the array divisible by $2^n$. If the answer does not exist, print -1.

Note
In the first test case, the product of all elements is initially $2$, so no operations needed.
In the second test case, the product of elements initially equals $6$. We can apply the operation for $i = 2$, and then $a_2$ becomes $2\cdot2=4$, and the product of numbers becomes $3\cdot4=12$, and this product of numbers is divided by $2^n=2^2=4$.
In the fourth test case, even if we apply all possible operations, we still cannot make the product of numbers divisible by $2^n$ — it will be $(13\cdot1)\cdot(17\cdot2)\cdot(1\cdot3)\cdot(1\cdot4)=5304$, which does not divide by $2^n=2^4=16$.
In the fifth test case, we can apply operations for $i = 2$ and $i = 4$.


---

## 1747C (rating 1200)
**Title:** Swap Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game on an array $a$ of $n$ positive integers. Alice and Bob make alternating moves with Alice going first.
In his/her turn, the player makes the following move:
If $a_1 = 0$, the player loses the game, otherwise:
Player chooses some $i$ with $2\le i \le n$. Then player decreases the value of $a_1$ by $1$ and swaps $a_1$ with $a_i$.

Determine the winner of the game if both players play optimally.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ $(1 \leq t \leq 2 \cdot 10^4)$ — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ $(2 \leq n \leq 10^5)$ — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1,a_2 \ldots a_n$ $(1 \leq a_i \leq 10^9)$ — the elements of the array $a$.
It is guaranteed that sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, if Alice will win the game, output "Alice". Otherwise, output "Bob".
You can output each letter in any case. For example, "alIcE", "Alice", "alice" will all be considered identical.

Note
In the first testcase, in her turn, Alice can only choose $i = 2$, making the array equal $[1, 0]$. Then Bob, in his turn, will also choose $i = 2$ and make the array equal $[0, 0]$. As $a_1 = 0$, Alice loses.
In the second testcase, once again, players can only choose $i = 2$. Then the array will change as follows: $[2, 1] \to [1, 1] \to [1, 0] \to [0, 0]$, and Bob loses.
In the third testcase, we can show that Alice has a winning strategy.


---

## 1763B (rating 1200)
**Title:** Incinerate
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

To destroy humanity, The Monster Association sent $n$ monsters to Earth's surface. The $i$-th monster has health $h_i$ and power $p_i$.
With his last resort attack, True Spiral Incineration Cannon, Genos can deal $k$ damage to all monsters alive. In other words, Genos can reduce the health of all monsters by $k$ (if $k \gt 0$) with a single attack.
However, after every attack Genos makes, the monsters advance. With their combined efforts, they reduce Genos' attack damage by the power of the $^\dagger$weakest monster $^\ddagger$alive. In other words, the minimum $p_i$ among all currently living monsters is subtracted from the value of $k$ after each attack.
$^\dagger$The Weakest monster is the one with the least power.
$^\ddagger$A monster is alive if its health is strictly greater than $0$.
Will Genos be successful in killing all the monsters?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. The description of test cases follows.
The first line of each test case contains two integers, $n$ and $k$ ($1 \le n, k \le 10^5$) — the number of monsters and Genos' initial attack damage. Then two lines follow, each containing $n$ integers describing the arrays $h$ and $p$ ($1 \le h_i, p_i \le 10^9$).
It's guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print the answer — "YES" (without quotes) if Genos could kill all monsters and "NO" otherwise.

Note
In the first example, after Genos' first attack, $h$ and $k$ will update to:
$h: [11,0,6,2,3,0]$
$k: 7-1 = 6$

After second attack: $h: [5,0,0,0,0,0]$
$k: 6-2 = 4$

After third attack: $h: [1,0,0,0,0,0]$
$k: 4-2 = 2$

After fourth attack: $h: [0,0,0,0,0,0]$

As Genos could kill all monsters, the answer is YES.


---

## 1769C1 (rating 1200)
**Title:** Подкрутка I
*time limit: 2 секунды | memory limit: 512 мегабайт | input: стандартный ввод | output: стандартный вывод*

В этой версии задачи $n \le 50$ и $a_i \le 100$.
Вика за время работы в компании VK уже сделала $n$ коммитов в системе контроля версий. $i$-й коммит был сделан в $a_i$-й день работы Вики в компании. В некоторые дни Вика могла сделать несколько коммитов, а в другие — не сделать ни одного.
Вику интересуют такие отрезки подряд идущих дней, что в каждый из этих дней у неё есть хотя бы один коммит. Чем длиннее будет самый длинный такой отрезок, тем более продуктивным сотрудником она будет себя ощущать.
Недавно Вика нашла способ подкрутить время любого коммита вперёд, но не более чем на сутки. Таким образом, $i$-й коммит теперь может быть «сделан» либо в $a_i$-й, либо в $(a_i + 1)$-й день. Время каждого коммита можно подкрутить независимо от других — в частности, можно как оставить всем коммитам исходное время, так и перенести все коммиты ровно на день вперёд.
Найдите длину самого длинного возможного отрезка подряд идущих дней, в каждый из которых у Вики в профиле будет отображаться хотя бы один коммит, после возможной подкрутки времени некоторых коммитов.

Входные данные
Каждый тест состоит из нескольких наборов входных данных. В первой строке находится одно целое число $t$ ($1 \le t \le 100$) — количество наборов входных данных. Далее следует описание наборов входных данных.
Первая строка каждого набора входных данных содержит одно целое число $n$ ($1 \le n \le 50$) — число коммитов.
Вторая строка содержит $n$ целых чисел $a_1, a_2, \ldots, a_n$ в неубывающем порядке ($1 \le a_1 \le a_2 \le \ldots \le a_n \le 100$) — номера дней, в которые были сделаны коммиты.

Выходные данные
Для каждого набора входных данных выведите одно целое число — максимальную возможную длину отрезка дней, в каждый из которых у Вики в профиле будет отображаться хотя бы один коммит, после возможной подкрутки времени некоторых коммитов вперёд не более чем на сутки.

Примечание
В первом наборе входных данных можно поменять дату коммита в день $3$ на день $4$, дату коммита в день $4$ — на день $5$, а дату любого из коммитов в день $6$ — на день $7$. Тогда в каждый из дней $4$, $5$, $6$, $7$ и $8$ в профиле Вики будет отображаться хотя бы один коммит, и наибольший отрезок из подряд идущих дней с коммитами — $[4; 8]$ — будет иметь длину $5$.
Во втором наборе входных данных можно либо оставить все коммиты как есть, либо перенести каждый коммит на день вперёд. В любом случае длина отрезка дней составит $6$.
В третьем наборе входных данных Вика сделала много коммитов, но все в один и тот же день с номером $10$. В лучшем случае отрезок дней достигнет длины $2$ — если какие-то коммиты оставить на день $10$, а другие перенести на день $11$.


---

## 1790D (rating 1200)
**Title:** Matryoshkas
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Matryoshka is a wooden toy in the form of a painted doll, inside which you can put a similar doll of a smaller size.
A set of nesting dolls contains one or more nesting dolls, their sizes are consecutive positive integers. Thus, a set of nesting dolls is described by two numbers: $s$ — the size of a smallest nesting doll in a set and $m$ — the number of dolls in a set. In other words, the set contains sizes of $s, s + 1, \dots, s + m - 1$ for some integer $s$ and $m$ ($s,m \gt 0$).
You had one or more sets of nesting dolls. Recently, you found that someone mixed all your sets in one and recorded a sequence of doll sizes — integers $a_1, a_2, \dots, a_n$.
You do not remember how many sets you had, so you want to find the minimum number of sets that you could initially have.
For example, if a given sequence is $a=[2, 2, 3, 4, 3, 1]$. Initially, there could be $2$ sets:
the first set consisting of $4$ nesting dolls with sizes $[1, 2, 3, 4]$;
a second set consisting of $2$ nesting dolls with sizes $[2, 3]$.

According to a given sequence of sizes of nesting dolls $a_1, a_2, \dots, a_n$, determine the minimum number of nesting dolls that can make this sequence.
Each set is completely used, so all its nesting dolls are used. Each element of a given sequence must correspond to exactly one doll from some set.

Input
The first line of input data contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The description of the test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the total number of matryoshkas that were in all sets.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the sizes of the matryoshkas.
It is guaranteed that the sum of values of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, print one integer $k$ — the minimum possible number of matryoshkas sets.

Note
The first test case is described in the problem statement.
In the second test case, all matryoshkas could be part of the same set with minimum size $s=7$.
In the third test case, each matryoshka represents a separate set.


---

## 1792B (rating 1200)
**Title:** Stand-up Comedian
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Eve is a beginner stand-up comedian. Her first show gathered a grand total of two spectators: Alice and Bob.
Eve prepared $a_1 + a_2 + a_3 + a_4$ jokes to tell, grouped by their type:
type 1: both Alice and Bob like them;
type 2: Alice likes them, but Bob doesn't;
type 3: Bob likes them, but Alice doesn't;
type 4: neither Alice nor Bob likes them.

Initially, both spectators have their mood equal to $0$. When a spectator hears a joke he/she likes, his/her mood increases by $1$. When a spectator hears a joke he/she doesn't like, his/her mood decreases by $1$. If the mood of a spectator becomes negative (strictly below zero), he/she leaves.
When someone leaves, Eve gets sad and ends the show. If no one leaves, and Eve is out of jokes, she also ends the show.
Thus, Eve wants to arrange her jokes in such a way that the show lasts as long as possible. Help her to calculate the maximum number of jokes she can tell before the show ends.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The only line of each testcase contains four integers $a_1, a_2, a_3, a_4$ ($0 \le a_1, a_2, a_3, a_4 \le 10^8$; $a_1 + a_2 + a_3 + a_4 \ge 1$) — the number of jokes of each type Eve prepared.

Output
For each testcase, print a single integer — the maximum number of jokes Eve can tell before at least one of the spectators leaves or before she runs out of jokes.

Note
In the first testcase, Eve only has jokes of the first type. Thus, there's no order to choose. She tells all her jokes, both Alice and Bob like them. Their mood becomes $5$. The show ends after Eve runs out of jokes.
In the second testcase, Eve only has jokes of the fourth type. Thus, once again no order to choose. She tells a joke, and neither Alice, nor Bob likes it. Their mood decrease by one, becoming $-1$. They both have negative mood, thus, both leave, and the show ends.
In the third testcase, first, Eve tells both jokes of the first type. Both Alice and Bob has mood $2$. Then she can tell $2$ jokes of the third type. Alice's mood becomes $0$. Bob's mood becomes $4$. Then $4$ jokes of the second type. Alice's mood becomes $4$. Bob's mood becomes $0$. Then another $4$ jokes of the third type. Alice's mood becomes $0$. Bob's mood becomes $4$. Then the remaining joke of the second type. Alice's mood becomes $1$. Bob's mood becomes $3$. Then one more joke of the third type, and a joke of the fourth type, for example. Alice's mood becomes $-1$, she leaves, and the show ends.
In the fourth testcase, Eve should first tell the jokes both spectators like, then the jokes they don't. She can tell $4$ jokes of the fourth type until the spectators leave.


---

## 1793C (rating 1200)
**Title:** Dora and Search
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

As you know, the girl Dora is always looking for something. This time she was given a permutation, and she wants to find such a subsegment of it that none of the elements at its ends is either the minimum or the maximum of the entire subsegment. More formally, you are asked to find the numbers $l$ and $r$ $(1 \leq l \leq r \leq n)$ such that $a_l \neq \min(a_l, a_{l + 1}, \ldots, a_r)$, $a_l \neq \max(a_l, a_{l + 1}, \ldots, a_r)$ and $a_r \neq \min(a_l, a_{l + 1}, \ldots, a_r)$, $a_r \neq \max(a_l, a_{l + 1}, \ldots, a_r)$.
A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in any order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ occurs twice in the array) and $[1,3,4]$ is also not a permutation ($n=3$, but $4$ is present in the array).
Help Dora find such a subsegment, or tell her that such a subsegment does not exist.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Description of the test cases follows.
For each test case, the first line contains one integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the length of permutation.
The second line contains $n$ distinct integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq n$) — the elements of permutation.
It is guarented that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output $-1$ if the desired subsegment does not exist.
Otherwise, output two indexes $l, r$ such that $[a_{l}, a_{l + 1}, \ldots, a_{r}]$ satisfies all conditions.
If there are several solutions, then output any of them.

Note
In the first and fourth test cases, it can be shown that there are no desired subsegments.
In the second test case, the subsegment $[1, 4]$ satisfies all the conditions, because $\max(a_1, a_2, a_3, a_4) = 4, \min(a_1, a_2, a_3, a_4) = 1$, as we see, all the conditions are met.
In the third test case, the subsegment $[2, 6]$ also satisfies all the conditions described.


---

## 1799B (rating 1200)
**Title:** Equalize by Divide
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \ldots, a_n$ of positive integers.
You can make this operation multiple (possibly zero) times:
Choose two indices $i$, $j$ ($1 \leq i, j \leq n$, $i \neq j$).
Assign $a_i := \lceil \frac{a_i}{a_j} \rceil$. Here $\lceil x \rceil$ denotes $x$ rounded up to the smallest integer $\geq x$.

Is it possible to make all array elements equal by some sequence of operations (possibly empty)? If yes, print any way to do it in at most $30n$ operations.
It can be proven, that under the problem constraints, if some way exists to make all elements equal, there exists a way with at most $30n$ operations.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. Descriptions of test cases follow.
The first line of each test case description contains a single integer $n$ ($1 \leq n \leq 100$).
The second line of each test case description contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
It is guaranteed, that the sum of $n$ for all test cases does not exceed $1000$.

Output
For each test case print a single integer $q$ ($-1 \leq q \leq 30n$). If $q=-1$, there is no solution, otherwise $q$ is equal to the number of operations.
If $q \geq 0$, on the next $q$ lines print two integers $i$, $j$ ($1 \leq i, j \leq n$, $i \neq j$) — descriptions of operations.
If there are multiple solutions, you can print any.

Note
In the first and second, fourth test cases all numbers are equal, so it is possible to do nothing.
In the third test case, it is impossible to make all numbers equal.
In the fifth test case: $[\color{red}{4}, 3, \color{blue}{2}] \to [\color{blue}{2}, \color{red}{3}, 2] \to [2, 2, 2]$.
In the sixth test case: $[\color{blue}{3}, 3, \color{red}{4}, 4] \to [3, \color{blue}{3}, 2, \color{red}{4}] \to [\color{red}{3}, 3, \color{blue}{2}, 2] \to [2, \color{red}{3}, 2, \color{blue}{2}] \to [2, 2, 2, 2]$.
Here the red numbers are $i$ indices (that will be assigned), blue numbers are $j$ indices.


---

## 1800D (rating 1200)
**Title:** Remove Two Letters
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Dmitry has a string $s$, consisting of lowercase Latin letters.
Dmitry decided to remove two consecutive characters from the string $s$ and you are wondering how many different strings can be obtained after such an operation.
For example, Dmitry has a string "aaabcc". You can get the following different strings: "abcc"(by deleting the first two or second and third characters), "aacc"(by deleting the third and fourth characters),"aaac"(by deleting the fourth and the fifth character) and "aaab" (by deleting the last two).

Input
The first line of input data contains a single integer $t$ ($1 \le t \le 10^4$) — number of test cases.
The descriptions of the test cases follow.
The first line of the description of each test case contains an integer $n$ ($3 \le n \le 2 \cdot 10^5$).
The second line of the description of each test case contains a string $s$ of length $n$ consisting of lowercase Latin letters.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print one integer — the number of distinct strings that can be obtained by removing two consecutive letters.

Note
The first example is explained in the statement.
In the third example, the following strings are obtained: "cdef", "adef", "abef", "abcf", "abcd".
In the seventh example, any deletion will result in the string "aba".


---

## 1808B (rating 1200)
**Title:** Playing in a Casino
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] Galaxy Luck, a well-known casino in the entire solar system, introduces a new card game.
In this game, there is a deck that consists of $n$ cards. Each card has $m$ numbers written on it. Each of the $n$ players receives exactly one card from the deck.
Then all players play with each other in pairs, and each pair of players plays exactly once. Thus, if there are, for example, four players in total, then six games are played: the first against the second, the first against the third, the first against the fourth, the second against the third, the second against the fourth and the third against the fourth.
Each of these games determines the winner in some way, but the rules are quite complicated, so we will not describe them here. All that matters is how many chips are paid out to the winner. Let the first player's card have the numbers $a_1, a_2, \dots, a_m$, and the second player's card — $b_1, b_2, \dots, b_m$. Then the winner of the game gets $|a_1 - b_1| + |a_2 - b_2| + \dots + |a_m - b_m|$ chips from the total pot, where $|x|$ denotes the absolute value of $x$.
To determine the size of the total pot, it is necessary to calculate the winners' total winnings for all games. Since there can be many cards in a deck and many players, you have been assigned to write a program that does all the necessary calculations.

Input
Each test consists of several test cases. The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n \cdot m \le 3\cdot 10^5$) — the number of cards in the deck and the count of numbers on the one card.
Each of the following $n$ lines of the test case set contains $m$ integers $c_{i,j}$ ($1 \le c_{i,j} \le 10^6$) — a description of the $i$-th card.
It is guaranteed that the total $n \cdot m$ in all tests does not exceed $3 \cdot 10^5$.

Output
For each test case, print one number — the total amount of winnings from all games.

Note
Consider the first test case.
In the game between the first and second player, the winner receives $|1-7| + |4-9| + |2-2| + |8-1| + |5-4| = 19$ chips.
In the game between the first and third player, the winner receives $|1-3| + |4-8| + |2-5| + |8-3| + |5-1| = 18$ in chips.
In the game between the second and third player, the winner receives $|7-3| + |9-8| + |2-5| + |1-3| + |4-1| = 13$ chips.
The total is $19 + 18 + 13 = 50$ chips.


---

## 1822D (rating 1200)
**Title:** Super-Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A permutation is a sequence $n$ integers, where each integer from $1$ to $n$ appears exactly once. For example, $[1]$, $[3,5,2,1,4]$, $[1,3,2]$ are permutations, while $[2,3,2]$, $[4,3,1]$, $[0]$ are not.
Given a permutation $a$, we construct an array $b$, where $b_i = (a_1 + a_2 +~\dots~+ a_i) \bmod n$.
A permutation of numbers $[a_1, a_2, \dots, a_n]$ is called a super-permutation if $[b_1 + 1, b_2 + 1, \dots, b_n + 1]$ is also a permutation of length $n$.
Grisha became interested whether a super-permutation of length $n$ exists. Help him solve this non-trivial problem. Output any super-permutation of length $n$, if it exists. Otherwise, output $-1$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
Each test case consists of a single line containing one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the desired permutation.
The sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output in a separate line:
$n$ integers — a super-permutation of length $n$, if it exists.
$-1$, otherwise.

If there are several suitable permutations, output any of them.


---

## 1826A (rating 1200)
**Title:** Trust Nobody
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a group of $n$ people. Some of them might be liars, who always tell lies. Other people always tell the truth. The $i$-th person says "There are at least $l_i$ liars amongst us". Determine if what people are saying is contradictory, or if it is possible. If it is possible, output the number of liars in the group. If there are multiple possible answers, output any one of them.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 100$).
The second line of each test case contains $n$ integers $l_i$ ($0 \leq l_i \leq n$) — the number said by the $i$-th person.
It's guaranteed that the sum of all $n$ does not exceed $10^4$.

Output
For each test case output a single integer. If what people are saying is contradictory, output $-1$. Otherwise, output the number of liars in the group. If there are multiple possible answers, output any one of them.

Note
In the first example, the only possible answer is that the second person is a liar, so the answer is $1$ liar.
In the second example, it can be proven that we can't choose the liars so that all the requirements are satisfied.
In the third example, everybody tells the truth, so the answer is $0$ liars.


---

## 1832C (rating 1200)
**Title:** Contrast Value
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For an array of integers $[a_1, a_2, \dots, a_n]$, let's call the value $|a_1-a_2|+|a_2-a_3|+\cdots+|a_{n-1}-a_n|$ the contrast of the array. Note that the contrast of an array of size $1$ is equal to $0$.
You are given an array of integers $a$. Your task is to build an array of $b$ in such a way that all the following conditions are met:
$b$ is not empty, i.e there is at least one element;
$b$ is a subsequence of $a$, i.e $b$ can be produced by deleting some elements from $a$ (maybe zero);
the contrast of $b$ is equal to the contrast of $a$.

What is the minimum possible size of the array $b$?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 3 \cdot 10^5$) — the size of the array $a$.
The second line contains $n$ integers $a_1, a_2, \cdot, a_n$ ($0 \le a_i \le 10^9$) — elements of the array itself.
The sum of $n$ over all test cases doesn't exceed $3 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum possible size of the array $b$.


---

## 1834C (rating 1200)
**Title:** Game with Reversing
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. They have two strings $S$ and $T$ of the same length $n$ consisting of lowercase latin letters. Players take turns alternately, with Alice going first.
On her turn, Alice chooses an integer $i$ from $1$ to $n$, one of the strings $S$ or $T$, and any lowercase latin letter $c$, and replaces the $i$-th symbol in the chosen string with the character $c$.
On his turn, Bob chooses one of the strings $S$ or $T$, and reverses it. More formally, Bob makes the replacement $S := \operatorname{rev}(S)$ or $T := \operatorname{rev}(T)$, where $\operatorname{rev}(P) = P_n P_{n-1} \ldots P_1$.
The game lasts until the strings $S$ and $T$ are equal. As soon as the strings become equal, the game ends instantly.
Define the duration of the game as the total number of moves made by both players during the game. For example, if Alice made $2$ moves in total, and Bob made $1$ move, then the duration of this game is $3$.
Alice's goal is to minimize the duration of the game, and Bob's goal is to maximize the duration of the game.
What will be the duration of the game, if both players play optimally? It can be shown that the game will end in a finite number of turns.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the strings $S$ and $T$.
The second line of each test case contains a string $S$ of length $n$ consisting of lowercase latin letters.
The third line of each test case contains a string $T$ of length $n$ consisting of lowercase latin letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single number on a separate line — the duration of the described game, if both players play optimally.

Note
In the first test case, in her turn, Alice can replace the third symbol of the string $S$ with x. After that, both strings will become equal to "abxde" and the game will end after one move. Since Alice's goal is to finish the game in as few moves as possible, this move will be one of her optimal first moves, and the final answer will be $1$.
In the second test case, in her turn, Alice can replace the fifth symbol of the string $T$ with h. After this move, $S =$ "hello", $T =$ "olleh". Then Bob makes his turn. In his turn, he must reverse one of the strings. If Bob chooses the string $S$, then after his turn both strings will be equal to "olleh", and if he chooses the string $T$, then after his turn both strings will be equal to "hello". Thus, after the presented first move of Alice, the game will definitely end in $2$ moves. It can be shown that there is no strategy for Alice to finish the game in less than $2$ moves, with both players playing optimally. The final answer is $2$.
In the third test case, in her first move, Alice can replace the second symbol of the string $S$ with c. After this move, $S =$ "ac", $T =$ "cd". Then Bob makes his turn. If Bob reverses the string $S$, then after his turn $S =$ "ca", $T =$ "cd". Then it is easy to see that in this case Alice can definitely finish the game on the $3$-rd move, by replacing the second symbol of the string $T$ with a, after which both strings will become equal to "ca". If Bob reverses the string $T$, then after his turn $S =$ "ac", $T =$ "dc". In this case, Alice can also definitely finish the game on the $3$rd move, by replacing the first symbol of the string $S$ with d, after which both strings will become equal to "dc". Thus, Alice can definitely finish the game in $3$ moves regardless of Bob's moves. It can be shown that the game cannot end in less than $3$ moves, with both players playing optimally.
In the fifth test case, the strings $S$ and $T$ are equal, so the game will end without starting, in $0$ moves.


---

## 1843D (rating 1200)
**Title:** Apple Tree
*time limit: 4 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Timofey has an apple tree growing in his garden; it is a rooted tree of $n$ vertices with the root in vertex $1$ (the vertices are numbered from $1$ to $n$). A tree is a connected graph without loops and multiple edges.
This tree is very unusual — it grows with its root upwards. However, it's quite normal for programmer's trees.
The apple tree is quite young, so only two apples will grow on it. Apples will grow in certain vertices (these vertices may be the same). After the apples grow, Timofey starts shaking the apple tree until the apples fall. Each time Timofey shakes the apple tree, the following happens to each of the apples:
Let the apple now be at vertex $u$.
If a vertex $u$ has a child, the apple moves to it (if there are several such vertices, the apple can move to any of them).
Otherwise, the apple falls from the tree.

It can be shown that after a finite time, both apples will fall from the tree.
Timofey has $q$ assumptions in which vertices apples can grow. He assumes that apples can grow in vertices $x$ and $y$, and wants to know the number of pairs of vertices ($a$, $b$) from which apples can fall from the tree, where $a$ — the vertex from which an apple from vertex $x$ will fall, $b$ — the vertex from which an apple from vertex $y$ will fall. Help him do this.

Input
The first line contains integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains integer $n$ ($2 \leq n \leq 2 \cdot 10^5$) — the number of vertices in the tree.
Then there are $n - 1$ lines describing the tree. In line $i$ there are two integers $u_i$ and $v_i$ ($1 \leq u_i, v_i \leq n$, $u_i \ne v_i$) — edge in tree.
The next line contains a single integer $q$ ($1 \leq q \leq 2 \cdot 10^5$) — the number of Timofey's assumptions.
Each of the next $q$ lines contains two integers $x_i$ and $y_i$ ($1 \leq x_i, y_i \leq n$) — the supposed vertices on which the apples will grow for the assumption $i$.
It is guaranteed that the sum of $n$ does not exceed $2 \cdot 10^5$. Similarly, It is guaranteed that the sum of $q$ does not exceed $2 \cdot 10^5$.

Output
For each Timofey's assumption output the number of ordered pairs of vertices from which apples can fall from the tree if the assumption is true on a separate line.

Note
In the first example:
For the first assumption, there are two possible pairs of vertices from which apples can fall from the tree: $(4, 4), (5, 4)$.
For the second assumption there are also two pairs: $(5, 4), (5, 5)$.
For the third assumption there is only one pair: $(4, 4)$.
For the fourth assumption, there are $4$ pairs: $(4, 4), (4, 5), (5, 4), (5, 5)$.

[img] Tree from the first example. For the second example, there are $4$ of possible pairs of vertices from which apples can fall: $(2, 3), (2, 2), (3, 2), (3, 3)$. For the second assumption, there is only one possible pair: $(2, 3)$. For the third assumption, there are two pairs: $(3, 2), (3, 3)$.


---

## 1846C (rating 1200)
**Title:** Rudolf and the Another Competition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Rudolf has registered for a programming competition that will follow the rules of ICPC. The rules imply that for each solved problem, a participant gets $1$ point, and also incurs a penalty equal to the number of minutes passed from the beginning of the competition to the moment of solving the problem. In the final table, the participant with the most points is ranked higher, and in case of a tie in points, the participant with the lower penalty is ranked higher.
In total, $n$ participants have registered for the competition. Rudolf is a participant with index $1$. It is known that $m$ problems will be proposed. And the competition will last $h$ minutes.
A powerful artificial intelligence has predicted the values $t_{i, j}$, which represent the number of minutes it will take for the $i$-th participant to solve the $j$-th problem.
Rudolf realized that the order of solving problems will affect the final result. For example, if $h = 120$, and the times to solve problems are [$20, 15, 110$], then if Rudolf solves the problems in the order:
${3, 1, 2}$, then he will only solve the third problem and get $1$ point and $110$ penalty.
${1, 2, 3}$, then he will solve the first problem after $20$ minutes from the start, the second one after $20+15=35$ minutes, and he will not have time to solve the third one. Thus, he will get $2$ points and $20+35=55$ penalty.
${2, 1, 3}$, then he will solve the second problem after $15$ minutes from the start, the first one after $15+20=35$ minutes, and he will not have time to solve the third one. Thus, he will get $2$ points and $15+35=50$ penalty.

Rudolf became interested in what place he will take in the competition if each participant solves problems in the optimal order based on the predictions of the artificial intelligence. It will be assumed that in case of a tie in points and penalty, Rudolf will take the best place.

Input
The first line contains an integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
Then follow the descriptions of the test cases.
The first line of each test case contains three integers $n, m, h$ ($1 \le n \cdot m \le 2 \cdot 10^5, 1 \le h \le 10^6$) — the number of participants, the number of problems, and the duration of the competition, respectively.
Then there are $n$ lines, each containing $m$ integers $t_{i, j}$ ($1 \le t_{i, j} \le 10^6$) — the number of minutes it will take for the $i$-th participant to solve the $j$-th problem.
The sum of $n \cdot m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output an integer — Rudolf's place in the final table if all participants solve problems in the optimal order.

Note
In the first example, Rudolf will get $2$ points and $50$ penalty minutes. The second participant will solve only one problem and get $1$ point and $90$ penalty minutes. And the third participant will solve all $3$ problems and get $3$ points and $240$ penalty minutes. Thus, Rudolf will take the second place.
In the second example, both participants will get $1$ point and $30$ penalty minutes. In case of a tie in points, Rudolf gets the better position, so he will take the first place.
In the third example, Rudolf is the only participant, so he will take the first place.
In the fourth example, all participants can solve two problems with penalty of $25 = 8 + (8 + 9)$, $24 = 7 + (7 + 10)$ and $26 = 8 + (8 + 10)$, respectively, thanks to the penalty, the second participant gets the first place, and Rudolf gets the second.


---

## 1846D (rating 1200)
**Title:** Rudolph and Christmas Tree
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Rudolph drew a beautiful Christmas tree and decided to print the picture. However, the ink in the cartridge often runs out at the most inconvenient moment. Therefore, Rudolph wants to calculate in advance how much green ink he will need.
The tree is a vertical trunk with identical triangular branches at different heights. The thickness of the trunk is negligible.
Each branch is an isosceles triangle with base $d$ and height $h$, whose base is perpendicular to the trunk. The triangles are arranged upward at an angle, and the trunk passes exactly in the middle. The base of the $i$-th triangle is located at a height of $y_i$.
The figure below shows an example of a tree with $d = 4, h = 2$ and three branches with bases at heights $[1, 4, 5]$.
[img] Help Rudolph calculate the total area of the tree branches.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Then follow the descriptions of the test cases.
The first line of each test case contains three integers $n, d, h$ ($1 \le n, d, h \le 2 \cdot 10^5$) — the number of branches, the length of the base, and the height of the branches, respectively.
The second line of each test case contains $n$ integers $y_i$ $(1 \le y_i \le 10^9, y_1 \lt y_2 \lt ... \lt y_n)$ — the heights of the bases of the branches.
The sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single real number on a separate line — the total area of the tree branches. The answer will be considered correct if its absolute or relative error does not exceed $10^{-6}$.


---

## 1848B (rating 1200)
**Title:** Vika and the Bridge
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In the summer, Vika likes to visit her country house. There is everything for relaxation: comfortable swings, bicycles, and a river.
There is a wooden bridge over the river, consisting of $n$ planks. It is quite old and unattractive, so Vika decided to paint it. And in the shed, they just found cans of paint of $k$ colors.
After painting each plank in one of $k$ colors, Vika was about to go swinging to take a break from work. However, she realized that the house was on the other side of the river, and the paint had not yet completely dried, so she could not walk on the bridge yet.
In order not to spoil the appearance of the bridge, Vika decided that she would still walk on it, but only stepping on planks of the same color. Otherwise, a small layer of paint on her sole will spoil the plank of another color. Vika also has a little paint left, but it will only be enough to repaint one plank of the bridge.
Now Vika is standing on the ground in front of the first plank. To walk across the bridge, she will choose some planks of the same color (after repainting), which have numbers $1 \le i_1 \lt i_2 \lt \ldots \lt i_m \le n$ (planks are numbered from $1$ from left to right). Then Vika will have to cross $i_1 - 1, i_2 - i_1 - 1, i_3 - i_2 - 1, \ldots, i_m - i_{m-1} - 1, n - i_m$ planks as a result of each of $m + 1$ steps.
Since Vika is afraid of falling, she does not want to take too long steps. Help her and tell her the minimum possible maximum number of planks she will have to cross in one step, if she can repaint one (or zero) plank a different color while crossing the bridge.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 2 \cdot 10^5$) — the number of planks in the bridge and the number of different colors of paint.
The second line of each test case contains $n$ integers $c_1, c_2, c_3, \dots, c_n$ ($1 \le c_i \le k$) — the colors in which Vika painted the planks of the bridge.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum possible maximum number of planks that Vika will have to step over in one step.

Note
In the first test case, Vika can repaint the plank in the middle in color $1$ and walk across the bridge without stepping over any planks.
In the second test case, Vika can repaint the plank in the middle in color $2$ and walk across the bridge, stepping over only one plank each time.
In the third test case, Vika can repaint the penultimate plank in color $2$ and walk across the bridge, stepping only on planks with numbers $2$ and $5$. Then Vika will have to step over $1$, $2$ and $1$ plank each time she steps, so the answer is $2$.
In the fourth test case, Vika can simply walk across the bridge without repainting it, stepping over two planks each time, walking on planks of color $3$.
In the fifth test case, Vika can simply walk across the bridge without repainting it, without stepping over any planks.


---

## 1853B (rating 1200)
**Title:** Fibonaccharsis
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ntarsis has received two integers $n$ and $k$ for his birthday. He wonders how many fibonacci-like sequences of length $k$ can be formed with $n$ as the $k$-th element of the sequence.
A sequence of non-decreasing non-negative integers is considered fibonacci-like if $f_i = f_{i-1} + f_{i-2}$ for all $i \gt 2$, where $f_i$ denotes the $i$-th element in the sequence. Note that $f_1$ and $f_2$ can be arbitrary.
For example, sequences such as $[4,5,9,14]$ and $[0,1,1]$ are considered fibonacci-like sequences, while $[0,0,0,1,1]$, $[1, 2, 1, 3]$, and $[-1,-1,-2]$ are not: the first two do not always satisfy $f_i = f_{i-1} + f_{i-2}$, the latter does not satisfy that the elements are non-negative.
Impress Ntarsis by helping him with this task.

Input
The first line contains an integer $t$ ($1 \leq t \leq 2 \cdot 10^5$), the number of test cases. The description of each test case is as follows.
Each test case contains two integers, $n$ and $k$ ($1 \leq n \leq 2 \cdot 10^5$, $3 \leq k \leq 10^9$).
It is guaranteed the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case output an integer, the number of fibonacci-like sequences of length $k$ such that the $k$-th element in the sequence is $n$. That is, output the number of sequences $f$ of length $k$ so $f$ is a fibonacci-like sequence and $f_k = n$. It can be shown this number is finite.

Note
There are $4$ valid fibonacci-like sequences for $n = 22$, $k = 4$:
$[6,8,14,22]$,
$[4,9,13,22]$,
$[2,10,12,22]$,
$[0,11,11,22]$.

For $n = 3$, $k = 9$, it can be shown that there are no fibonacci-like sequences satisfying the given conditions.
For $n = 55$, $k = 11$, $[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]$ is the only fibonacci-like sequence.


---

## 1857C (rating 1200)
**Title:** Assembly via Minimums
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Sasha has an array $a$ of $n$ integers. He got bored and for all $i$, $j$ ($i \lt j$), he wrote down the minimum value of $a_i$ and $a_j$. He obtained a new array $b$ of size $\frac{n\cdot (n-1)}{2}$.
For example, if $a=$ [$2,3,5,1$], he would write [$\min(2, 3), \min(2, 5), \min(2, 1), \min(3, 5), \min(3, 1), min(5, 1)$] $=$ [$2, 2, 1, 3, 1, 1$].
Then, he randomly shuffled all the elements of the array $b$.
Unfortunately, he forgot the array $a$, and your task is to restore any possible array $a$ from which the array $b$ could have been obtained.
The elements of array $a$ should be in the range $[-10^9,10^9]$.

Input
The first line contains a single integer $t$ ($1\le t\le 200$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2\le n\le 10^3$) — the length of array $a$.
The second line of each test case contains $\frac{n\cdot (n-1)}{2}$ integers $b_1,b_2,\dots,b_{\frac{n\cdot (n-1)}{2}}$ ($−10^9\le b_i\le 10^9$) — the elements of array $b$.
It is guaranteed that the sum of $n$ over all tests does not exceed $10^3$ and for each array $b$ in the test, there exists an original array.

Output
For each test case, output any possible array $a$ of length $n$.

Note
In the first sample, Sasha chose the array $[1,3,3]$, then the array $b$ will look like $[\min(a_1,a_2)=1, \min(a_1,a_3)=1, \min(a_2,a_3)=3]$, after shuffling its elements, the array can look like $[1,3,1]$.
In the second sample, there is only one pair, so the array $[10,10]$ is suitable. Another suitable array could be $[15,10]$.


---

## 1859C (rating 1200)
**Title:** Another Permutation Problem
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Andrey is just starting to come up with problems, and it's difficult for him. That's why he came up with a strange problem about permutations$^{\dagger}$ and asks you to solve it. Can you do it?
Let's call the cost of a permutation $p$ of length $n$ the value of the expression:
$(\sum_{i = 1}^{n} p_i \cdot i) - (\max_{j = 1}^{n} p_j \cdot j)$. Find the maximum cost among all permutations of length $n$.
$^{\dagger}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 30$) — the number of test cases. The description of the test cases follows.
The only line of each test case contains a single integer $n$ ($2 \le n \le 250$) — the length of the permutation.
It is guaranteed that the sum of $n$ over all test cases does not exceed $500$.

Output
For each test case, output a single integer — the maximum cost among all permutations of length $n$.

Note
In the first test case, the permutation with the maximum cost is $[2, 1]$. The cost is equal to $2 \cdot 1 + 1 \cdot 2 - \max (2 \cdot 1, 1 \cdot 2)= 2 + 2 - 2 = 2$.
In the second test case, the permutation with the maximum cost is $[1, 2, 4, 3]$. The cost is equal to $1 \cdot 1 + 2 \cdot 2 + 4 \cdot 3 + 3 \cdot 4 - 4 \cdot 3 = 17$.


---

## 1860B (rating 1200)
**Title:** Fancy Coins
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp is going to make a purchase with cost of exactly $m$ burles.
He has two types of coins, in the following quantities:
coins worth $1$ burle: $a_1$ regular coins and infinitely many fancy coins;
coins worth $k$ burles: $a_k$ regular coins and infinitely many fancy coins.

Monocarp wants to make his purchase in such a way that there's no change — the total worth of provided coins is exactly $m$. He can use both regular and fancy coins. However, he wants to spend as little fancy coins as possible.
What's the smallest total number of fancy coins he can use to make a purchase?

Input
The first line contains a single integer $t$ ($1 \le t \le 3 \cdot 10^4$) — the number of testcases.
The only line of each testcase contains four integers $m, k, a_1$ and $a_k$ ($1 \le m \le 10^8$; $2 \le k \le 10^8$; $0 \le a_1, a_k \le 10^8$) — the cost of the purchase, the worth of the second type of coin and the amounts of regular coins of both types, respectively.

Output
For each testcase, print a single integer — the smallest total number of fancy coins Monocarp can use to make a purchase.

Note
In the first testcase, there are no regular coins of either type. Monocarp can use $2$ fancy coins worth $1$ burle and $3$ fancy coins worth $3$ (since $k=3$) burles to get $11$ total burles with $5$ total fancy coins.
In the second testcase, Monocarp has a lot of regular coins of both types. He can use $11$ regular coins worth $1$ burle, for example. Notice that Monocarp doesn't have to minimize the total number of used coins. That way he uses $0$ fancy coins.
In the third testcase, Monocarp can use $5$ regular coins worth $1$ burle and $1$ regular coin worth $3$ burles. That will get him to $8$ total burles when he needs $11$. So, $1$ fancy coin worth $3$ burles is enough.


---

## 1870B (rating 1200)
**Title:** Friendly Arrays
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two arrays of integers — $a_1, \ldots, a_n$ of length $n$, and $b_1, \ldots, b_m$ of length $m$. You can choose any element $b_j$ from array $b$ ($1 \leq j \leq m$), and for all $1 \leq i \leq n$ perform $a_i = a_i | b_j$. You can perform any number of such operations.
After all the operations, the value of $x = a_1 \oplus a_2 \oplus \ldots \oplus a_n$ will be calculated. Find the minimum and maximum values of $x$ that could be obtained after performing any set of operations.
Above, $|$ is the bitwise OR operation, and $\oplus$ is the bitwise XOR operation.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. This is followed by the description of the test cases.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n, m \leq 2 \cdot 10^5$) — the sizes of arrays $a$ and $b$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \leq a_i \leq 10^9$) — the array $a$.
The third line of each test case contains $m$ integers $b_1, b_2, \ldots, b_m$ ($0 \leq b_i \leq 10^9$) — the array $b$.
It is guaranteed that the sum of values of $n$ and $m$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $2$ numbers: the minimum and maximum possible values of $x$ after performing any set of operations.

Note
In the first test case, if we apply the operation with element $b_1 = 1$, the array $a$ will become $[1, 1]$, and $x$ will be $0$. If no operations are applied, then $x = 1$.
In the second test case, if no operations are applied, then $x = 2$. If we apply the operation with $b_1 = 1$, then $a = [1, 1, 3]$, and $x = 3$.


---

## 1872D (rating 1200)
**Title:** Plus Minus Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $3$ integers — $n$, $x$, $y$. Let's call the score of a permutation$^\dagger$ $p_1, \ldots, p_n$ the following value:
$$(p_{1 \cdot x} + p_{2 \cdot x} + \ldots + p_{\lfloor \frac{n}{x} \rfloor \cdot x}) - (p_{1 \cdot y} + p_{2 \cdot y} + \ldots + p_{\lfloor \frac{n}{y} \rfloor \cdot y})$$
In other words, the score of a permutation is the sum of $p_i$ for all indices $i$ divisible by $x$, minus the sum of $p_i$ for all indices $i$ divisible by $y$.
You need to find the maximum possible score among all permutations of length $n$.
For example, if $n = 7$, $x = 2$, $y = 3$, the maximum score is achieved by the permutation $[2,\color{red}{\underline{\color{black}{6}}},\color{blue}{\underline{\color{black}{1}}},\color{red}{\underline{\color{black}{7}}},5,\color{blue}{\underline{\color{red}{\underline{\color{black}{4}}}}},3]$ and is equal to $(6 + 7 + 4) - (1 + 4) = 17 - 5 = 12$.
$^\dagger$ A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in any order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation (the number $2$ appears twice in the array) and $[1,3,4]$ is also not a permutation ($n=3$, but the array contains $4$).

Input
The first line of input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Then follows the description of each test case.
The only line of each test case description contains $3$ integers $n$, $x$, $y$ ($1 \le n \le 10^9$, $1 \le x, y \le n$).

Output
For each test case, output a single integer — the maximum score among all permutations of length $n$.

Note
The first test case is explained in the problem statement above.
In the second test case, one of the optimal permutations will be $[12,11,\color{blue}{\underline{\color{black}{2}}},4,8,\color{blue}{\underline{\color{red}{\underline{\color{black}{9}}}}},10,6,\color{blue}{\underline{\color{black}{1}}},5,3,\color{blue}{\underline{\color{red}{\underline{\color{black}{7}}}}}]$. The score of this permutation is $(9 + 7) - (2 + 9 + 1 + 7) = -3$. It can be shown that a score greater than $-3$ can not be achieved. Note that the answer to the problem can be negative.
In the third test case, the score of the permutation will be $(p_1 + p_2 + \ldots + p_9) - p_9$. One of the optimal permutations for this case is $[9, 8, 7, 6, 5, 4, 3, 2, 1]$, and its score is $44$. It can be shown that a score greater than $44$ can not be achieved.
In the fourth test case, $x = y$, so the score of any permutation will be $0$.


---

## 1874A (rating 1200)
**Title:** Jellyfish and Game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Jellyfish has $n$ green apples with values $a_1, a_2, \dots, a_n$ and Gellyfish has $m$ green apples with values $b_1,b_2,\ldots,b_m$.
They will play a game with $k$ rounds. For $i=1,2,\ldots,k$ in this order, they will perform the following actions:
If $i$ is odd, Jellyfish can choose to swap one of her apples with one of Gellyfish's apples or do nothing.
If $i$ is even, Gellyfish can choose to swap one of his apples with one of Jellyfish's apples or do nothing.

Both players want to maximize the sum of the values of their apples.
Since you are one of the smartest people in the world, Jellyfish wants you to tell her the final sum of the value of her apples after all $k$ rounds of the game. Assume that both Jellyfish and Gellyfish play optimally to maximize the sum of values of their apples.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 2000$). The description of the test cases follows.
The first line of each test case contains three integers, $n$, $m$ and $k$ ($1 \leq n, m \leq 50$, $1 \leq k \leq 10^9$) — the number of green apples Jellyfish has, the number of green apples Gellyfish has and the number of rounds of the game respectively.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^9$) — the values of Jellyfish's green apples.
The third line of each test case contains $m$ integers $b_1, b_2, \dots, b_m$ ($1 \leq b_i \leq 10^9$) — the values of Gellyfish's green apples.
Do note that the sum of $n$ and $m$ over all test cases are both not bounded.

Output
For each test case, output a single integer — the final sum of the values of Jellyfish's apples.

Note
In the first test case, Jellyfish will swap the apple of value $1$ and $4$.
In the second test case, both players will swap the two apples $10,000$ times.
In the fourth test case, Jellyfish will do nothing.


---

## 1877C (rating 1200)
**Title:** Joyboard
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Chaneka, a gamer kid, invented a new gaming controller called joyboard. Interestingly, the joyboard she invented can only be used to play one game.
The joyboard has a screen containing $n+1$ slots numbered from $1$ to $n+1$ from left to right. The $n+1$ slots are going to be filled with an array of non-negative integers $[a_1,a_2,a_3,\ldots,a_{n+1}]$. Chaneka, as the player, must assign $a_{n+1}$ with an integer between $0$ and $m$ inclusive. Then, for each $i$ from $n$ to $1$, the value of $a_i$ will be equal to the remainder of dividing $a_{i+1}$ (the adjacent value to the right) by $i$. In other words, $a_i = a_{i + 1} \bmod i$.
Chaneka wants it such that after every slot is assigned with an integer, there are exactly $k$ distinct values in the entire screen (among all $n+1$ slots). How many valid ways are there for assigning a non-negative integer into slot $n+1$?

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 2\cdot10^4$) — the number of test cases. The following lines contain the description of each test case.
The only line of each test case contains three integers $n$, $m$, and $k$ ($1 \leq n \leq 10^9$; $0 \leq m \leq 10^9$; $1 \leq k \leq n+1$) — there are $n+1$ slots, the integer assigned in slot $n+1$ must not be bigger than $m$, and there should be exactly $k$ distinct values.

Output
For each test case, output a line containing an integer representing the number of valid ways for assigning a non-negative integer into slot $n+1$.

Note
In the first test case, one of the $2$ possible ways for Chaneka is to choose $a_{n+1}=6$. If she does that, then:
$a_4=a_5\bmod 4=6\bmod 4=2$
$a_3=a_4\bmod 3=2\bmod 3=2$
$a_2=a_3\bmod 2=2\bmod 2=0$
$a_1=a_2\bmod 1=0\bmod 1=0$
$a = [0, 0, 2, 2, 6]$
There are $3$ distinct values.

In the second test case, the $1$ possible way for Chaneka is to choose $a_{n+1}=0$. If she does that, then $a = [0, 0, 0]$. There is only $1$ distinct value.
In the third test case, there is no possible way for assigning a non-negative integer into slot $n+1$.


---

## 1881C (rating 1200)
**Title:** Perfect Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Kristina has a matrix of size $n$ by $n$, filled with lowercase Latin letters. The value of $n$ is even.
She wants to change some characters so that her matrix becomes a perfect square. A matrix is called a perfect square if it remains unchanged when rotated $90^\circ$ clockwise once.
Here is an example of rotating a matrix by $90^\circ$:
[img] In one operation, Kristina can choose any cell and replace its value with the next character in the alphabet. If the character is equal to "z", its value does not change.
Find the minimum number of operations required to make the matrix a perfect square.
For example, if the $4$ by $4$ matrix looks like this:
$$\matrix{ a & b & b & a \cr b & c & \textbf{b} & b \cr b & c & c & b\cr a & b & b & a \cr }$$
then it is enough to apply $1$ operation to the letter b, highlighted in bold.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^2$) — the number of test cases.
Then follows the description of each test case.
The first line of each test case contains a single even integer $n$ ($2 \le n \le 10^3$) — the number of rows and columns in the matrix.
Then follows $n$ lines, each containing exactly $n$ lowercase Latin letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^3$.

Output
For each test case, output a single number on a separate line: the minimum number of operations required for Kristina to obtain a perfect square.

Note
The first test case is explained in the problem statement.


---

## 1886B (rating 1200)
**Title:** Fear of the Dark
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp tries to get home from work. He is currently at the point $O = (0, 0)$ of a two-dimensional plane; his house is at the point $P = (P_x, P_y)$.
Unfortunately, it is late in the evening, so it is very dark. Monocarp is afraid of the darkness. He would like to go home along a path illuminated by something.
Thankfully, there are two lanterns, located in the points $A = (A_x, A_y)$ and $B = (B_x, B_y)$. You can choose any non-negative number $w$ and set the power of both lanterns to $w$. If a lantern's power is set to $w$, it illuminates a circle of radius $w$ centered at the lantern location (including the borders of the circle).
You have to choose the minimum non-negative value $w$ for the power of the lanterns in such a way that there is a path from the point $O$ to the point $P$ which is completely illuminated. You may assume that the lanterns don't interfere with Monocarp's movement.
[img] The picture for the first two test cases
Input
The first line of the input contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of three lines:
the first line contains two integers $P_x$ and $P_y$ ($-10^3 \le P_x, P_y \le 10^3$) — the location of Monocarp's house;
the second line contains two integers $A_x$ and $A_y$ ($-10^3 \le A_x, A_y \le 10^3$) — the location of the first lantern;
the third line contains two integers $B_x$ and $B_y$ ($-10^3 \le B_x, B_y \le 10^3$) — the location of the second lantern.

Additional constraint on the input:
in each test case, the points $O$, $P$, $A$ and $B$ are different from each other.

Output
For each test case, print the answer on a separate line — one real number equal to the minimum value of $w$ such that there is a completely illuminated path from the point $O$ to the point $P$.
Your answer will be considered correct if its absolute or relative error does not exceed $10^{-6}$ — formally, if your answer is $a$, and the jury's answer is $b$, your answer will be accepted if $\dfrac{|a - b|}{\max(1, b)} \le 10^{-6}$.


---

## 1903B (rating 1200)
**Title:** StORage room
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In Cyprus, the weather is pretty hot. Thus, Theofanis saw this as an opportunity to create an ice cream company.
He keeps the ice cream safe from other ice cream producers by locking it inside big storage rooms. However, he forgot the password. Luckily, the lock has a special feature for forgetful people!
It gives you a table $M$ with $n$ rows and $n$ columns of non-negative integers, and to open the lock, you need to find an array $a$ of $n$ elements such that:
$0 \le a_i \lt 2^{30}$, and
$M_{i,j} = a_i | a_j$ for all $i \neq j$, where $|$ denotes the bitwise OR operation.

The lock has a bug, and sometimes it gives tables without any solutions. In that case, the ice cream will remain frozen for the rest of eternity.
Can you find an array to open the lock?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^{3}$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^{3}$) — the size of the hidden array.
The next $n$ lines describe the rows of $M$, line $i$ contains the table values $M_{i,1}, M_{i,2}, \ldots, M_{i,n}$ ($0 \le M_{i,j} \lt 2^{30}$).
It is guaranteed that $M_{i,i} = 0$ and $M_{i,j} = M_{j,i}$ for all $1 \le i,j \le n$.
It is also guaranteed that the sum of $n$ over all test cases does not exceed $10^{3}$.

Output
For each test case, if there is a solution print YES and an array that satisfies the property, otherwise print NO.
If there are multiple solutions, print any of them.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.


---

## 1907C (rating 1200)
**Title:** Removal of Unattractive Pairs
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vlad found a string $s$ consisting of $n$ lowercase Latin letters, and he wants to make it as short as possible.
To do this, he can remove any pair of adjacent characters from $s$ any number of times, provided they are different. For example, if $s$=racoon, then by removing one pair of characters he can obtain the strings coon, roon, raon, and raco, but he cannot obtain racn (because the removed letters were the same) or rcon (because the removed letters were not adjacent).
What is the minimum length Vlad can achieve by applying any number of deletions?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Descriptions of the test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the string $s$.
The second line of each test case contains the string $s$ consisting of $n$ lowercase Latin letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single number—the minimum length of the string $s$, after removing pairs of adjacent characters with different values.

Note
In the first test case of the example, you need to act as follows: "aabc" $\rightarrow$ "ac" $\rightarrow$ "". Note that with a different order of deletions, the string will not become empty.


---

## 1909B (rating 1200)
**Title:** Make Almost Equal With Mod
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

xi - Solar Storm
⠀

You are given an array $a_1, a_2, \dots, a_n$ of distinct positive integers. You have to do the following operation exactly once:
choose a positive integer $k$;
for each $i$ from $1$ to $n$, replace $a_i$ with $a_i \text{ mod } k^\dagger$.

Find a value of $k$ such that $1 \leq k \leq 10^{18}$ and the array $a_1, a_2, \dots, a_n$ contains exactly $2$ distinct values at the end of the operation. It can be shown that, under the constraints of the problem, at least one such $k$ always exists. If there are multiple solutions, you can print any of them.
$^\dagger$ $a \text{ mod } b$ denotes the remainder after dividing $a$ by $b$. For example:
$7 \text{ mod } 3=1$ since $7 = 3 \cdot 2 + 1$
$15 \text{ mod } 4=3$ since $15 = 4 \cdot 3 + 3$
$21 \text{ mod } 1=0$ since $21 = 21 \cdot 1 + 0$

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 500$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 100$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^{17}$) — the initial state of the array. It is guaranteed that all the $a_i$ are distinct.
Note that there are no constraints on the sum of $n$ over all test cases.

Output
For each test case, output a single integer: a value of $k$ ($1 \leq k \leq 10^{18}$) such that the array $a_1, a_2, \dots, a_n$ contains exactly $2$ distinct values at the end of the operation.

Note
In the first test case, you can choose $k = 7$. The array becomes $[8 \text{ mod } 7, 15 \text{ mod } 7, 22 \text{ mod } 7, 30 \text{ mod } 7] = [1, 1, 1, 2]$, which contains exactly $2$ distinct values ($\{1, 2\}$).
In the second test case, you can choose $k = 30$. The array becomes $[0, 0, 8, 0, 8]$, which contains exactly $2$ distinct values ($\{0, 8\}$). Note that choosing $k = 10$ would also be a valid solution.
In the last test case, you can choose $k = 10^{18}$. The array becomes $[2, 1]$, which contains exactly $2$ distinct values ($\{1, 2\}$). Note that choosing $k = 10^{18} + 1$ would not be valid, because $1 \leq k \leq 10^{18}$ must be true.


---

## 1914D (rating 1200)
**Title:** Three Activities
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Winter holidays are coming up. They are going to last for $n$ days.
During the holidays, Monocarp wants to try all of these activities exactly once with his friends:
go skiing;
watch a movie in a cinema;
play board games.

Monocarp knows that, on the $i$-th day, exactly $a_i$ friends will join him for skiing, $b_i$ friends will join him for a movie and $c_i$ friends will join him for board games.
Monocarp also knows that he can't try more than one activity in a single day.
Thus, he asks you to help him choose three distinct days $x, y, z$ in such a way that the total number of friends to join him for the activities ($a_x + b_y + c_z$) is maximized.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains a single integer $n$ ($3 \le n \le 10^5$) — the duration of the winter holidays in days.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^8$) — the number of friends that will join Monocarp for skiing on the $i$-th day.
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^8$) — the number of friends that will join Monocarp for a movie on the $i$-th day.
The fourth line contains $n$ integers $c_1, c_2, \dots, c_n$ ($1 \le c_i \le 10^8$) — the number of friends that will join Monocarp for board games on the $i$-th day.
The sum of $n$ over all testcases doesn't exceed $10^5$.

Output
For each testcase, print a single integer — the maximum total number of friends that can join Monocarp for the activities on three distinct days.

Note
In the first testcase, Monocarp can choose day $2$ for skiing, day $1$ for a movie and day $3$ for board games. This way, $a_2 = 10$ friends will join him for skiing, $b_1 = 10$ friends will join him for a movie and $c_3 = 10$ friends will join him for board games. The total number of friends is $30$.
In the second testcase, Monocarp can choose day $1$ for skiing, day $4$ for a movie and day $2$ for board games. $30 + 20 + 25 = 75$ friends in total. Note that Monocarp can't choose day $1$ for all activities, because he can't try more than one activity in a single day.
In the third testcase, Monocarp can choose day $2$ for skiing, day $3$ for a movie and day $7$ for board games. $19 + 19 + 17 = 55$ friends in total.
In the fourth testcase, Monocarp can choose day $1$ for skiing, day $4$ for a movie and day $9$ for board games. $17 + 19 + 20 = 56$ friends in total.


---

## 1916C (rating 1200)
**Title:** Training Before the Olympiad
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Masha and Olya have an important team olympiad coming up soon. In honor of this, Masha, for warm-up, suggested playing a game with Olya:
There is an array $a$ of size $n$. Masha goes first, and the players take turns. Each move is described by the following sequence of actions:
$\bullet$ If the size of the array is $1$, the game ends.
$\bullet$ The player who is currently playing chooses two different indices $i$, $j$ ($1 \le i, j \le |a|$), and performs the following operation — removes $a_i$ and $a_j$ from the array and adds to the array a number equal to $\lfloor \frac{a_i + a_j}{2} \rfloor \cdot 2$. In other words, first divides the sum of the numbers $a_i$, $a_j$ by $2$ rounding down, and then multiplies the result by $2$.
Masha aims to maximize the final number, while Olya aims to minimize it.
Masha and Olya decided to play on each non-empty prefix of the initial array $a$, and asked for your help.
For each $k = 1, 2, \ldots, n$, answer the following question. Let only the first $k$ elements of the array $a$ be present in the game, with indices $1, 2, \ldots, k$ respectively. What number will remain at the end with optimal play by both players?

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the size of the array.
The second line contains $n$ integers $a_1,a_2, \ldots,a_n$ ($1 \leq a_i \leq 10^9$) — the array on which Masha and Olya play.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output $n$ integers. The $k$-th of these numbers should be equal to the number that will remain at the end with optimal play by both players, on the array consisting of the first $k$ elements of the array $a$.

Note
In the third test case, for a prefix of length $1$, the answer is $3$. For a prefix of length $2$, Masha has only one move, so the answer is $12$. For a prefix of length $3$, Masha has three possible moves: she chooses $3$ and $10$, then the final number is $22$, $3$ and $11$, then the final number is $24$, $10$ and $11$, then the final number is $22$, so Masha will choose $3$ and $11$ and get $24$.


---

## 1922B (rating 1200)
**Title:** Forming Triangles
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have $n$ sticks, numbered from $1$ to $n$. The length of the $i$-th stick is $2^{a_i}$.
You want to choose exactly $3$ sticks out of the given $n$ sticks, and form a non-degenerate triangle out of them, using the sticks as the sides of the triangle. A triangle is called non-degenerate if its area is strictly greater than $0$.
You have to calculate the number of ways to choose exactly $3$ sticks so that a triangle can be formed out of them. Note that the order of choosing sticks does not matter (for example, choosing the $1$-st, $2$-nd and $4$-th stick is the same as choosing the $2$-nd, $4$-th and $1$-st stick).

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines:
the first line contains one integer $n$ ($1 \le n \le 3 \cdot 10^5$);
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le n$).

Additional constraint on the input: the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, print one integer — the number of ways to choose exactly $3$ sticks so that a triangle can be formed out of them.

Note
In the first test case of the example, any three sticks out of the given $7$ can be chosen.
In the second test case of the example, you can choose the $1$-st, $2$-nd and $4$-th stick, or the $1$-st, $3$-rd and $4$-th stick.
In the third test case of the example, you cannot form a triangle out of the given sticks with lengths $2$, $4$ and $8$.


---

## 1925B (rating 1200)
**Title:** A Balanced Problemset?
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Jay managed to create a problem of difficulty $x$ and decided to make it the second problem for Codeforces Round #921.
But Yash fears that this problem will make the contest highly unbalanced, and the coordinator will reject it. So, he decided to break it up into a problemset of $n$ sub-problems such that the difficulties of all the sub-problems are a positive integer and their sum is equal to $x$.
The coordinator, Aleksey, defines the balance of a problemset as the GCD of the difficulties of all sub-problems in the problemset.
Find the maximum balance that Yash can achieve if he chooses the difficulties of the sub-problems optimally.

Input
The first line of input contains a single integer $t$ ($1\leq t\leq 10^3$) denoting the number of test cases.
Each test case contains a single line of input containing two integers $x$ ($1\leq x\leq 10^8$) and $n$ ($1\leq n\leq x$).

Output
For each test case, print a single line containing a single integer denoting the maximum balance of the problemset Yash can achieve.

Note
For the first test case, one possible way is to break up the problem of difficulty $10$ into a problemset having three problems of difficulties $4$, $2$ and $4$ respectively, giving a balance equal to $2$.
For the second test case, there is only one way to break up the problem of difficulty $5$ into a problemset of $5$ problems with each problem having a difficulty $1$ giving a balance equal to $1$.


---

## 1926C (rating 1200)
**Title:** Vlad and a Sum of Sum of Digits
*time limit: 0.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Please note that the time limit for this problem is only 0.5 seconds per test.
Vladislav wrote the integers from $1$ to $n$, inclusive, on the board. Then he replaced each integer with the sum of its digits.
What is the sum of the numbers on the board now?
For example, if $n=12$ then initially the numbers on the board are: $$1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.$$ Then after the replacement, the numbers become: $$1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3.$$ The sum of these numbers is $1+2+3+4+5+6+7+8+9+1+2+3=51$. Thus, for $n=12$ the answer is $51$.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The only line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the largest number Vladislav writes.

Output
For each test case, output a single integer — the sum of the numbers at the end of the process.


---

## 1928B (rating 1200)
**Title:** Equalize
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has two hobbies — adding permutations$^{\dagger}$ to arrays and finding the most frequently occurring element. Recently, he found an array $a$ and decided to find out the maximum number of elements equal to the same number in the array $a$ that he can obtain after adding some permutation to the array $a$.
More formally, Vasya must choose exactly one permutation $p_1, p_2, p_3, \ldots, p_n$ of length $n$, and then change the elements of the array $a$ according to the rule $a_i := a_i + p_i$. After that, Vasya counts how many times each number occurs in the array $a$ and takes the maximum of these values. You need to determine the maximum value he can obtain.
$^{\dagger}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 2 \cdot 10^4$) — the number of test cases. Then follows the description of the test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single number — the maximum number of elements equal to the same number after the operation of adding a permutation.

Note
In the first test case, it is optimal to choose $p = [2, 1]$. Then after applying the operation, the array $a$ will be $[3, 3]$, in which the number $3$ occurs twice, so the answer is $2$.
In the second test case, one of the optimal options is $p = [2, 3, 1, 4]$. After applying the operation, the array $a$ will be $[9, 4, 5, 5]$. Since the number $5$ occurs twice, the answer is $2$.


---

## 1933D (rating 1200)
**Title:** Turtle Tenacity: Continual Mods
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a_1, a_2, \ldots, a_n$, determine whether it is possible to rearrange its elements into $b_1, b_2, \ldots, b_n$, such that $b_1 \bmod b_2 \bmod \ldots \bmod b_n \neq 0$.
Here $x \bmod y$ denotes the remainder from dividing $x$ by $y$. Also, the modulo operations are calculated from left to right. That is, $x \bmod y \bmod z = (x \bmod y) \bmod z$. For example, $2024 \bmod 1000 \bmod 8 = (2024 \bmod 1000) \bmod 8 = 24 \bmod 8 = 0$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
The sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" if it is possible, "NO" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, rearranging the array into $b = [1, 2, 3, 4, 5, 6]$ (doing nothing) would result in $1 \bmod 2 \bmod 3 \bmod 4 \bmod 5 \bmod 6 = 1$. Hence it is possible to achieve the goal.
In the second test case, the array $b$ must be equal to $[3, 3, 3, 3, 3]$, which would result in $3 \bmod 3 \bmod 3 \bmod 3 \bmod 3 = 0$. Hence it is impossible to achieve the goal.
In the third test case, rearranging the array into $b = [3, 2, 2]$ would result in $3 \bmod 2 \bmod 2 = 1$. Hence it is possible to achieve the goal.


---

## 1934B (rating 1200)
**Title:** Yet Another Coin Problem
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have $5$ different types of coins, each with a value equal to one of the first $5$ triangular numbers: $1$, $3$, $6$, $10$, and $15$. These coin types are available in abundance. Your goal is to find the minimum number of these coins required such that their total value sums up to exactly $n$.
We can show that the answer always exists.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^9$) — the target value.

Output
For each test case, output a single number — the minimum number of coins required.

Note
In the first test case, for $n = 1$, the answer is $1$ since only one $1$ value coin is sufficient. $1 = 1 \cdot 1$.
In the fourth test case, for $n = 5$, the answer is $3$, which can be achieved using two $1$ value coins and one $3$ value coin. $5 = 2 \cdot 1 + 1 \cdot 3$.
In the seventh test case, for $n = 12$, the answer is $2$, which can be achieved using two $6$ value coins.
In the ninth test case, for $n = 16$, the answer is $2$, which can be achieved using one $1$ value coin and one $15$ value coin or using one $10$ value coin and one $6$ value coin. $16 = 1 \cdot 1 + 1 \cdot 15 = 1 \cdot 6 + 1 \cdot 10$.


---

## 1935B (rating 1200)
**Title:** Informatics in MAC
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

In the Master's Assistance Center, Nyam-Nyam was given a homework assignment in informatics.
There is an array $a$ of length $n$, and you want to divide it into $k \gt 1$ subsegments$^{\dagger}$ in such a way that the $\operatorname{MEX} ^{\ddagger}$ on each subsegment is equal to the same integer.
Help Nyam-Nyam find any suitable division, or determine that it does not exist.
$^{\dagger}$A division of an array into $k$ subsegments is defined as $k$ pairs of integers $(l_1, r_1), (l_2, r_2), \ldots, (l_k, r_k)$ such that $l_i \le r_i$ and for each $1 \le j \le k - 1$, $l_{j + 1} = r_j + 1$, and also $l_1 = 1$ and $r_k = n$. These pairs represent the subsegments themselves.
$^{\ddagger}\operatorname{MEX}$ of an array is the smallest non-negative integer that does not belong to the array.
For example:
$\operatorname{MEX}$ of the array $[2, 2, 1]$ is $0$, because $0$ does not belong to the array.
$\operatorname{MEX}$ of the array $[3, 1, 0, 1]$ is $2$, because $0$ and $1$ belong to the array, but $2$ does not.
$\operatorname{MEX}$ of the array $[0, 3, 1, 2]$ is $4$, because $0$, $1$, $2$, and $3$ belong to the array, but $4$ does not.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \lt n$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer $-1$ if a suitable division does not exist.
Otherwise, on the first line, output an integer $k$ ($2 \le k \le n$) — the number of subsegments in the division.
Then output $k$ lines — the division into subsegments. The $i$-th line should contain two integers $l_i$ and $r_i$ ($1 \le l_i \le r_i \le n$) — the boundaries of the $i$-th subsegment.
The following conditions must be satisfied:
For all $1 \le j \le k - 1$, $l_{j + 1} = r_j + 1$;
$l_1 = 1$, $r_k = n$.

If there are multiple possible solutions, output any of them.

Note
In the first test case, the array $a$ can be divided into $2$ subsegments with boundaries $[1, 1]$ and $[2, 2]$:
$\operatorname{MEX}$ of the first subsegment $[0]$ is $1$, as $0$ belongs to the subsegment, but $1$ does not.
$\operatorname{MEX}$ of the second subsegment $[0]$ is $1$, as $0$ belongs to the subsegment, but $1$ does not.

In the second test case, it can be proven that the required division does not exist.
In the third test case, the array $a$ can be divided into $3$ subsegments with boundaries $[1, 3]$, $[4, 5]$, $[6, 8]$:
$\operatorname{MEX}$ of the first subsegment $[0, 1, 7]$ is $2$, as $0$ and $1$ belong to the subsegment, but $2$ does not.
$\operatorname{MEX}$ of the second subsegment $[1, 0]$ is $2$, as $0$ and $1$ belong to the subsegment, but $2$ does not.
$\operatorname{MEX}$ of the third subsegment $[1, 0, 3]$ is $2$, as $0$ and $1$ belong to the subsegment, but $2$ does not.


---

## 1941D (rating 1200)
**Title:** Rudolf and the Ball Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Rudolf and Bernard decided to play a game with their friends. $n$ people stand in a circle and start throwing a ball to each other. They are numbered from $1$ to $n$ in the clockwise order.
Let's call a transition a movement of the ball from one player to his neighbor. The transition can be made clockwise or counterclockwise.
Let's call the clockwise (counterclockwise) distance from player $y_1$ to player $y_2$ the number of transitions clockwise (counterclockwise) that need to be made to move from player $y_1$ to player $y_2$. For example, if $n=7$ then the clockwise distance from $2$ to $5$ is $3$, and the counterclockwise distance from $2$ to $5$ is $4$.
Initially, the ball is with the player number $x$ (players are numbered clockwise). On the $i$-th move the person with the ball throws it at a distance of $r_i$ ($1 \le r_i \le n - 1$) clockwise or counterclockwise. For example, if there are $7$ players, and the $2$nd player, after receiving the ball, throws it a distance of $5$, then the ball will be caught by either the $7$th player (throwing clockwise) or the $4$th player (throwing counterclockwise). An illustration of this example is shown below.
[img] The game was interrupted after $m$ throws due to unexpected rain. When the rain stopped, the guys gathered again to continue. However, no one could remember who had the ball. As it turned out, Bernard remembered the distances for each of the throws and the direction for some of the throws (clockwise or counterclockwise).
Rudolf asks you to help him and based on the information from Bernard, calculate the numbers of the players who could have the ball after $m$ throws.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then follow the descriptions of the test cases.
The first line of each test case contains three integers $n, m, x$ ($2 \le n \le 1000$, $1 \le m \le 1000$, $1 \le x \le n$) — the number of players, the number of throws made, and the number of the player who threw the ball first, respectively.
The next $m$ lines contain information about each throw in order. Each of them contains an integer $r_i$ ($1 \le r_i \le n - 1$) — the distance at which the $i$-th throw was made, and a symbol $c_i$, equal to '0', '1', or '?':
if $c_i$='0', then the $i$-th throw was made clockwise,
if $c_i$='1', then the $i$-th throw was made counterclockwise,
if $c_i$='?', then Bernard does not remember the direction and the $i$-th throw could have been made either clockwise or counterclockwise.

It is guaranteed that the sum $n \cdot m$ ($n$ multiplied by $m$) over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output two lines.
In the first line, output the number of players $k$ ($1 \le k \le n$) who could have the ball at the end of the game.
In the next line, output $k$ numbers $b_i$ ($1 \le b_i \le n$) — the numbers of the players in increasing order. All numbers must be different.

Note
Below is an illustration of three throws for the first test case. The arrows denote possible throw directions. Players who could have the ball after the throw are highlighted in gray.
[img] [img] [img]


---

## 1945C (rating 1200)
**Title:** Left and Right Houses
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In the village of Letovo, there are $n$ houses. The villagers decided to build a big road that will divide the village into left and right sides. Each resident wants to live on either the right or the left side of the street, which is described as a sequence $a_1, a_2, \dots, a_n$, where $a_j = 0$ if the resident of the $j$-th house wants to live on the left side of the street; otherwise, $a_j = 1$.
The road will pass between two houses. The houses to the left of it will be declared the left-side, and the houses to the right will be declared the right-side. More formally, let the road pass between houses $i$ and $i+1$. Then the houses at positions between $1$ and $i$ will be on the left side of the street, and at positions between $i+1$ and $n$ will be on the right side. The road also may pass before the first and after the last house; in this case, the entire village is declared to be either the right or left side, respectively.
To make the design fair, it was decided to lay the road so that at least half of the residents on each side of the village are satisfied with the choice. That is, among $x$ residents on one side, at least $\lceil\frac{x}{2}\rceil$ should want to live on that side, where $\lceil x \rceil$ denotes rounding up a real number $x$.
[img] To the left of the road, there will be $i$ houses, among the corresponding $a_j$ there must be at least $\lceil\frac{i}{2}\rceil$ zeros. To the right of the road, there will be $n-i$ houses, among the corresponding $a_j$ there must be at least $\lceil\frac{n-i}{2}\rceil$ ones. Determine after which house $i$ the road should be laid in order to satisfy the described condition and be as close to the middle of the village as possible. Formally, among all suitable positions $i$, minimize $\left|\frac{n}{2} - i\right|$.
If there are multiple suitable positions $i$ with the minimum $\left|\frac{n}{2} - i\right|$, output the smaller one.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 2\cdot 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($3 \le n \le 3\cdot 10^5$). The next line of each test case contains a string $a$ of length $n$, consisting only of $0$ and $1$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3\cdot 10^5$.

Output
For each test case, output a single number $i$ — the position of the house after which the road should be laid (if it should be laid before the first house, output $0$). We can show that the answer always exists.

Note
Let's consider the first example of input data.
If we lay the road after the first house, there will be one house $a_1 = 1$ on the left side of the street, the resident of which would like to live on the right side of the street. Then $0$ out of $1$ residents on the even side will be satisfied with the choice, which means that the road cannot be laid after house $1$.
If we lay the road after the second house, $1$ out of $2$ residents on the left side (with preferences $a_1 = 1$, $a_2 = 0$) and $1$ out of $1$ resident on the right side (with preference $a_3 = 1$) will be satisfied with the choice. More than half of the residents on each side are satisfied with the choice, which means that the road can be laid after house $2$. We can show that this is the optimal answer.


---

## 1951B (rating 1200)
**Title:** Battle Cows
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The HU - Shireg Shireg
ඞ

There are $n$ cows participating in a coding tournament. Cow $i$ has a Cowdeforces rating of $a_i$ (all distinct), and is initially in position $i$. The tournament consists of $n-1$ matches as follows:
The first match is between the cow in position $1$ and the cow in position $2$.
Subsequently, each match $i$ is between the cow in position $i+1$ and the winner of match $i-1$.
In each match, the cow with the higher Cowdeforces rating wins and proceeds to the next match.

You are the owner of cow $k$. For you, winning the tournament is not important; rather, you want your cow to win in as many matches as possible. As an acquaintance of the tournament organizers, you can ask them to swap the position of your cow with another cow only once, or you can choose to do nothing.
Find the maximum number of wins your cow can achieve.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($2 \le n \le 10^5, 1 \le k \le n$) — the number of cows and your cow's index.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the Cowdeforces rating of the cows. It is guaranteed that $a_i$'s are pairwise different.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print one integer: the maximum number of wins cow $k$ can achieve if you choose to swap (or do nothing) optimally.

Note
In the first test case, it is optimal to do nothing. Let $a'$ be the Cowdeforces rating of the cows in the original order (with your cow's rating bolded), then
Initially, $a' = [\mathbf{12}, 10, 14, 11, 8, 3]$.
Your cow plays against the cow with Cowdeforces rating $10$ and wins. $a' = [\mathbf{12}, 14, 11, 8, 3]$.
Your cow plays against the cow with Cowdeforces rating $14$ and loses.

In total, your cow wins $1$ match.In the second test case, it is optimal to swap your cow to position $3$. Then, let $a'$ be the Cowdeforces rating of the cows in the order after the swap.
Initially, $a' = [7, 2, \mathbf{12}, 10, 727, 13]$.
The cow with Cowdeforces rating $7$ plays against the cow with Cowdeforces rating $2$ and wins. $a' = [7, \mathbf{12}, 10, 727, 13]$.
The cow with Cowdeforces rating $7$ plays against your cow, and your cow wins. $a' = [\mathbf{12}, 10, 727, 13]$.
Your cow plays against the cow with Cowdeforces rating $10$ and wins. $a' = [\mathbf{12}, 727, 13]$.
Your cow plays against the cow with Cowdeforces rating $727$ and loses.

In total, your cow wins $2$ matches.


---

## 1954B (rating 1200)
**Title:** Make It Ugly
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call an array $a$ beautiful if you can make all its elements the same by using the following operation an arbitrary number of times (possibly, zero):
choose an index $i$ ($2 \le i \le |a| - 1$) such that $a_{i - 1} = a_{i + 1}$, and replace $a_i$ with $a_{i - 1}$.

You are given a beautiful array $a_1, a_2, \dots, a_n$. What is the minimum number of elements you have to remove from it in order for it to stop being beautiful? Swapping elements is prohibited. If it is impossible to do so, then output -1.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 3 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$).
Additional constraints on the input:
in every test case, the given array $a$ is beautiful;
the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of elements you have to remove from the array $a$ in order for it to stop being beautiful. If it is impossible, then output -1.

Note
In the first testcase, it is impossible to modify the array in such a way that it stops being beautiful. An array consisting of identical numbers will remain beautiful no matter how many numbers we remove from it.
In the second testcase, you can remove the number at the index $5$, for example.
The resulting array will be $[1, 2, 1, 2]$. Let's check if it is beautiful. Two operations are available:
Choose $i = 2$: the array becomes $[1, 1, 1, 2]$. No more operations can be applied to it, and the numbers are not all the same.
Choose $i = 3$ instead: the array becomes $[1, 2, 2, 2]$. No more operations can be applied to it either, and the numbers are still not all the same.

Thus, the array $[1, 2, 1, 2]$ is not beautiful.
In the fourth testcase, you can remove the first three elements, for example. The resulting array $[5, 3, 3, 3]$ is not beautiful.


---

## 1954C (rating 1200)
**Title:** Long Multiplication
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $x$ and $y$ of the same length, consisting of digits from $1$ to $9$.
You can perform the following operation any number of times (possibly zero): swap the $i$-th digit in $x$ and the $i$-th digit in $y$.
For example, if $x=73$ and $y=31$, you can swap the $2$-nd digits and get $x=71$ and $y=33$.
Your task is to maximize the product of $x$ and $y$ using the aforementioned operation any number of times. If there are multiple answers, print any of them.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains a single integer $x$ ($1 \le x \lt 10^{100}$).
The second line of each test case contains a single integer $y$ ($1 \le y \lt 10^{100}$).
Additional constraint on input: the integers $x$ and $y$ consist only of digits from $1$ to $9$.

Output
For each test case, print two lines — the first line should contain the number $x$ after performing the operations; similarly, the second line should contain the number $y$ after performing the operations. If there are multiple answers, print any of them.


---

## 1975C (rating 1200)
**Title:** Chamo and Mocha's Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mocha likes arrays, so before her departure, Chamo gave her an array $a$ consisting of $n$ positive integers as a gift.
Mocha doesn't like arrays containing different numbers, so Mocha decides to use magic to change the array. Mocha can perform the following three-step operation some (possibly, zero) times:
Choose indices $l$ and $r$ ($1 \leq l \lt r \leq n$)
Let $x$ be the median$^\dagger$ of the subarray $[a_l, a_{l+1},\ldots, a_r]$
Set all values $a_l, a_{l+1},\ldots, a_r$ to $x$

Suppose $a=[1,2,3,4,5]$ initially:
If Mocha chooses $(l,r)=(3,4)$ in the first operation, then $x=3$, the array will be changed into $a=[1,2,3,3,5]$.
If Mocha chooses $(l,r)=(1,3)$ in the first operation, then $x=2$, the array will be changed into $a=[2,2,2,4,5]$.

Mocha will perform the operation until the array contains only the same number. Mocha wants to know what is the maximum possible value of this number.
$^\dagger$ The median in an array $b$ of length $m$ is an element that occupies position number $\lfloor \frac{m+1}{2} \rfloor$ after we sort the elements in non-decreasing order. For example, the median of $[3,1,4,1,5]$ is $3$ and the median of $[5,25,20,24]$ is $20$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1\leq t\leq 500$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2\leq n\leq 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1\leq a_i \leq 10^9$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output the maximum value of the number.

Note
In the first test case, $a=[1,2]$. Mocha can only choose the interval $(l,r)=(1,2)$. The array will be changed to $a=[1,1]$. Therefore, the answer is $1$.
In the second test case, Mocha can perform the following operations:
Choose the interval $(l,r)=(4,5)$, then $a=[1,2,3,4,4]$.
Choose the interval $(l,r)=(3,5)$, then $a=[1,2,4,4,4]$.
Choose the interval $(l,r)=(1,5)$, then $a=[4,4,4,4,4]$.

The array contains only the same number, which is $4$. It can be proven that the maximum value of the final number cannot be greater than $4$.


---

## 1979C (rating 1200)
**Title:** Earning on Bets
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have been offered to play a game. In this game, there are $n$ possible outcomes, and for each of them, you must bet a certain integer amount of coins. In the event that the $i$-th outcome turns out to be winning, you will receive back the amount of coins equal to your bet on that outcome, multiplied by $k_i$. Note that exactly one of the $n$ outcomes will be winning.
Your task is to determine how to distribute the coins in such a way that you will come out ahead in the event of any winning outcome. More formally, the total amount of coins you bet on all outcomes must be strictly less than the number of coins received back for each possible winning outcome.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 50$) — the number of outcomes.
The second line of each test case contains $n$ integers $k_1,k_2,\ldots,k_n$ ($2 \le k_i \le 20$) — the multiplier for the amount of coins if the $i$-th outcome turns out to be winning.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $-1$ if there is no way to distribute the coins as required. Otherwise, output $n$ integers $x_1, x_2,\ldots, x_n$ ($1 \le x_i \le 10^{9}$) — your bets on the outcomes.
It can be shown that if a solution exists, there is always a solution that satisfies these constraints.
If there are multiple suitable solutions, output any of them.

Note
In the first test case, the coins can be distributed as follows: $27$ coins on the first outcome, $41$ coins on the second outcome, $12$ coins on the third outcome. Then the total amount of coins bet on all outcomes is $27 + 41 + 12 = 80$ coins. If the first outcome turns out to be winning, you will receive back $3 \cdot 27 = 81$ coins, if the second outcome turns out to be winning, you will receive back $2 \cdot 41 = 82$ coins, if the third outcome turns out to be winning, you will receive back $7 \cdot 12 = 84$ coins. All these values are strictly greater than $80$.
In the second test case, one way is to bet one coin on each of the outcomes.


---

## 1982B (rating 1200)
**Title:** Collatz Conjecture
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently, the first-year student Maxim learned about the Collatz conjecture, but he didn't pay much attention during the lecture, so he believes that the following process is mentioned in the conjecture:
There is a variable $x$ and a constant $y$. The following operation is performed $k$ times:
increase $x$ by $1$, then
while the number $x$ is divisible by $y$, divide it by $y$.

Note that both of these actions are performed sequentially within one operation.For example, if the number $x = 16$, $y = 3$, and $k = 2$, then after one operation $x$ becomes $17$, and after another operation $x$ becomes $2$, because after adding one, $x = 18$ is divisible by $3$ twice.
Given the initial values of $x$, $y$, and $k$, Maxim wants to know what is the final value of $x$.

Input
Each test consists of multiple test cases. The first line contains an integer $t$ ($1 \le t \le 10^{4}$) — the number of test cases. Then follows the description of the test cases.
The only line of each test case contains three integers $x$, $y$, and $k$ ($1 \le x, k \le 10^{9}$, $2 \le y \le 10^{9}$) — the initial variable, constant and the number of operations.

Output
For each test case, output a single integer — the number obtained after applying $k$ operations.

Note
In the first test case, there is only one operation applied to $x = 1$, resulting in $x$ becoming $2$.
In the second test case, for $x = 2$, within one operation, one is added to $x$ and it's divided by $y = 3$, resulting in $x$ becoming $1$.
In the third test case, $x$ changes as follows:
After the first operation, $x = 1$, because $24 + 1 = 25$ and $25$ is divisible by $y = 5$ twice within one operation.
After the second operation, $x = 2$.
After the third operation, $x = 3$.
After the fourth operation, $x = 4$.
After the fifth operation, $x = 1$.


---

## 1982C (rating 1200)
**Title:** Boring Day
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

On another boring day, Egor got bored and decided to do something. But since he has no friends, he came up with a game to play.
Egor has a deck of $n$ cards, the $i$-th card from the top has a number $a_i$ written on it. Egor wants to play a certain number of rounds until the cards run out. In each round, he takes a non-zero number of cards from the top of the deck and finishes the round. If the sum of the numbers on the cards collected during the round is between $l$ and $r$, inclusive, the round is won; otherwise, it is lost.
Egor knows by heart the order of the cards. Help Egor determine the maximum number of rounds he can win in such a game. Note that Egor is not required to win rounds consecutively.

Input
Each test consists of several test cases. The first line contains an integer $t$ ($1 \le t \le 10^{4}$) — the number of test cases. This is followed by a description of the test cases.
The first line of each test case contains three integers $n$, $l$, and $r$ ($1 \le n \le 10^{5}$, $1 \le l \le r \le 10^9$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the numbers on the cards from top to bottom.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, output a single number — the maximum number of rounds Egor can win.

Note
In the first test case, Egor can win $3$ rounds:
In the first round, take the top $2$ cards with values $2$ and $1$ and win, as their sum is $3$. After this, the deck will look like this: $[11, 3, 7]$.
In the second round, take the top card and lose, as its value $11$ is greater than $r = 10$. After this, the deck will look like this: $[3, 7]$.
In the third round, take the top card with value $3$ and win. After this, the deck will look like this: $[7]$.
After this, in the fourth round, Egor only has to take the last card in the deck with value $7$ and win again.

In the second test case, Egor cannot win any rounds, no matter how hard he tries.
In the third test case, you can take one card in each round, then the first and third rounds will be losing, and the second round will be winning.
In the fourth test case, you can take two cards in each round and always win.


---

## 1983B (rating 1200)
**Title:** Corner Twist
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two grids of numbers $a$ and $b$, with $n$ rows and $m$ columns. All the values in the grid are $0$, $1$ or $2$.
You can perform the following operation on $a$ any number of times:
Pick any subrectangle in the grid with length and width $\ge 2$. You are allowed to choose the entire grid as a subrectangle.
The subrectangle has four corners. Take any pair of diagonally opposite corners of the chosen subrectangle and add $1$ to their values modulo $3$.
For the pair of corners not picked, add $2$ to their values modulo $3$.

Note that the operation only changes the values of the corners of the picked subrectangle.
Is it possible to convert the grid $a$ into grid $b$ by applying the above operation any number of times (possibly zero)?

Input
The first line contains an integer $t$, the number of testcases ($1 \le t \le 250$).
For each testcase:
The first line contains two integers $n$ and $m$, the number of rows and columns in the grid ($2 \le n,m \le 500$).
Each of the next n lines contain m characters — the $j$-th character of the $i$-th line represents $a_{i,j}$.
Each of the next n lines contain m characters — the $j$-th character of the $i$-th line represents $b_{i,j}$ ($0 \le a_{i,j}, b_{i,j} \le 2$).
It is guaranteed that the sum of $n$ over all test cases and the sum of $m$ over all test cases do not exceed $500$.

Output
For each test case print "YES" (without quotes) if it is possible to convert grid $a$ into grid $b$ and "NO" (without quotes) otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first testcase, grid $a$ can be converted into $b$ in the following manner:
$\begin{matrix}\fbox{0} & 0 & \fbox{0}\\ 0 & 0 & 0\\ \fbox{0} & 0 & \fbox{0}\end{matrix} \Rightarrow \begin{matrix}1 & 0 & 2\\ 0 & \fbox{0} & \fbox{0}\\ 2 & \fbox{0} & \fbox{1}\end{matrix} \Rightarrow \begin{matrix}1 & 0 & 2\\ \fbox{0} & \fbox{1} & 2\\ \fbox{2} & \fbox{2} & 2\end{matrix} \Rightarrow \begin{matrix}1 & \fbox{0} & \fbox{2}\\ 1 & 0 & 2\\ 1 & \fbox{0} & \fbox{2}\end{matrix} \Rightarrow \begin{matrix}1 & 1 & 1\\ 1 & \fbox{0} & \fbox{2}\\ 1 & \fbox{2} & \fbox{0}\end{matrix} \Rightarrow \begin{matrix}1 & 1 & 1\\ 1 & 1 & 1\\ 1 & 1 & 1\end{matrix}$
Here, in each operation, the top-right and bottom-left corners highlighted by a box are incremented by $2$ modulo $3$, while the top-left and bottom-right corners are incremented by $1$ modulo $3$.
In the fourth testcase, it can be proven that it is not possible to convert grid $a$ into grid $b$ using the above-mentioned operations any number of times.


---

## 1985E (rating 1200)
**Title:** Secret Box
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ntarsis has a box $B$ with side lengths $x$, $y$, and $z$. It lies in the 3D coordinate plane, extending from $(0,0,0)$ to $(x,y,z)$.
Ntarsis has a secret box $S$. He wants to choose its dimensions such that all side lengths are positive integers, and the volume of $S$ is $k$. He can place $S$ somewhere within $B$ such that:
$S$ is parallel to all axes.
every corner of $S$ lies on an integer coordinate.

$S$ is magical, so when placed at an integer location inside $B$, it will not fall to the ground.
Among all possible ways to choose the dimensions of $S$, determine the maximum number of distinct locations he can choose to place his secret box $S$ inside $B$. Ntarsis does not rotate $S$ once its side lengths are selected.

Input
The first line consists of an integer $t$, the number of test cases ($1 \leq t \leq 2000$). The description of the test cases follows.
The first and only line of each test case contains four integers $x, y, z$ and $k$ ($1 \leq x, y, z \leq 2000$, $1 \leq k \leq x \cdot y \cdot z$).
It is guaranteed the sum of all $x$, sum of all $y$, and sum of all $z$ do not exceed $2000$ over all test cases.
Note that $k$ may not fit in a standard 32-bit integer data type.

Output
For each test case, output the answer as an integer on a new line. If there is no way to select the dimensions of $S$ so it fits in $B$, output $0$.

Note
For the first test case, it is optimal to choose $S$ with side lengths $2$, $2$, and $2$, which has a volume of $2 \cdot 2 \cdot 2 = 8$. It can be shown there are $8$ ways to put $S$ inside $B$.
The coordinate with the least $x$, $y$, and $z$ values for each possible arrangement of $S$ are:
$(0, 0, 0)$
$(1, 0, 0)$
$(0, 1, 0)$
$(0, 0, 1)$
$(1, 0, 1)$
$(1, 1, 0)$
$(0, 1, 1)$
$(1, 1, 1)$

The arrangement of $S$ with a coordinate of $(0, 0, 0)$ is depicted below:
[img] For the second test case, $S$ with side lengths $2$, $3$, and $3$ are optimal.


---

## 1987C (rating 1200)
**Title:** Basil's Garden
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ flowers in a row, the $i$-th of them initially has a positive height of $h_i$ meters.
Every second, the wind will blow from the left, causing the height of some flowers to decrease.
Specifically, every second, for each $i$ from $1$ to $n$, in this order, the following happens:
If $i = n$ or $h_i \gt h_{i + 1}$, the value of $h_i$ changes to $\max(0, h_i - 1)$.

How many seconds will pass before $h_i=0$ for all $1 \le i \le n$ for the first time?

Input
Each test contains multiple test cases. The first line of input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of flowers.
The second line of each test case contains $n$ integers $h_1, h_2, \ldots, h_n$ ($1 \le h_i \le 10 ^ 9$) — the heights of the flowers.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the number of seconds that will pass before $h_i=0$ for all $1 \le i \le n$.

Note
In the first test case, the flower heights change as follows: $[1, 1, 2] \rightarrow [1, 1, 1] \rightarrow [1, 1, 0] \rightarrow [1, 0, 0] \rightarrow [0, 0, 0]$.
In the second test case, the flower heights change as follows: $[3, 1] \rightarrow [2, 0] \rightarrow [1, 0] \rightarrow [0, 0]$.


---

## 1989B (rating 1200)
**Title:** Substring and Subsequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two strings $a$ and $b$, both consisting of lowercase Latin letters.
A subsequence of a string is a string which can be obtained by removing several (possibly zero) characters from the original string. A substring of a string is a contiguous subsequence of that string.
For example, consider the string abac:
a, b, c, ab, aa, ac, ba, bc, aba, abc, aac, bac and abac are its subsequences;
a, b, c, ab, ba, ac, aba, bac and abac are its substrings.

Your task is to calculate the minimum possible length of the string that contains $a$ as a substring and $b$ as a subsequence.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
The first line of each test case contains a string $a$ ($1 \le |a| \le 100$), consisting of lowercase Latin letters.
The second line of each test case contains a string $b$ ($1 \le |b| \le 100$), consisting of lowercase Latin letters.

Output
For each test case, print a single integer — the minimum possible length of the string that contains $a$ as a substring and $b$ as a subsequence.

Note
In the examples below, the characters that correspond to the subsequence equal to $b$ are bolded.
In the first example, one of the possible answers is caba.
In the second example, one of the possible answers is ercf.
In the third example, one of the possible answers is mmm.
In the fourth example, one of the possible answers is contest.
In the fifth example, one of the possible answers is abcdefg.


---

## 1990B (rating 1200)
**Title:** Array Craft
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

For an array $b$ of size $m$, we define:
the maximum prefix position of $b$ is the smallest index $i$ that satisfies $b_1+\ldots+b_i=\max_{j=1}^{m}(b_1+\ldots+b_j)$;
the maximum suffix position of $b$ is the largest index $i$ that satisfies $b_i+\ldots+b_m=\max_{j=1}^{m}(b_j+\ldots+b_m)$.

You are given three integers $n$, $x$, and $y$ ($x \gt y$). Construct an array $a$ of size $n$ satisfying:
$a_i$ is either $1$ or $-1$ for all $1 \le i \le n$;
the maximum prefix position of $a$ is $x$;
the maximum suffix position of $a$ is $y$.

If there are multiple arrays that meet the conditions, print any. It can be proven that such an array always exists under the given conditions.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
For each test case:
The only line contains three integers $n$, $x$, and $y$ ($2 \leq n \leq 10^5, 1 \le y \lt x \le n)$.

It is guaranteed that the sum of $n$ over all test cases will not exceed $10^5$.

Output
For each test case, output $n$ space-separated integers $a_1, a_2, \ldots, a_n$ in a new line.

Note
In the second test case,
$i=x=4$ is the smallest index that satisfies $a_1+\ldots +a_i=\max_{j=1}^{n}(a_1+\ldots+a_j)=2$;
$i=y=3$ is the greatest index that satisfies $a_i+\ldots +a_n=\max_{j=1}^{n}(a_j+\ldots+a_n)=2$.

Thus, the array $a=[1,-1,1,1]$ is considered correct.


---

## 1992D (rating 1200)
**Title:** Test of Love
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

ErnKor is ready to do anything for Julen, even to swim through crocodile-infested swamps. We decided to test this love. ErnKor will have to swim across a river with a width of $1$ meter and a length of $n$ meters.
The river is very cold. Therefore, in total (that is, throughout the entire swim from $0$ to $n+1$) ErnKor can swim in the water for no more than $k$ meters. For the sake of humanity, we have added not only crocodiles to the river, but also logs on which he can jump. Our test is as follows:
Initially, ErnKor is on the left bank and needs to reach the right bank. They are located at the $0$ and $n+1$ meters respectively. The river can be represented as $n$ segments, each with a length of $1$ meter. Each segment contains either a log 'L', a crocodile 'C', or just water 'W'. ErnKor can move as follows:
If he is on the surface (i.e., on the bank or on a log), he can jump forward for no more than $m$ ($1 \le m \le 10$) meters (he can jump on the bank, on a log, or in the water).
If he is in the water, he can only swim to the next river segment (or to the bank if he is at the $n$-th meter).
ErnKor cannot land in a segment with a crocodile in any way.

Determine if ErnKor can reach the right bank.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains three numbers $n, m, k$ ($0 \le k \le 2 \cdot 10^5$, $1 \le n \le 2 \cdot 10^5$, $1 \le m \le 10$) — the length of the river, the distance ErnKor can jump, and the number of meters ErnKor can swim without freezing.
The second line of each test case contains a string $a$ of length $n$. $a_i$ denotes the object located at the $i$-th meter. ($a_i \in \{$'W','C','L'$\}$)
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" if ErnKor can pass the test, and output "NO" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
Let's consider examples:
First example: We jump from the shore to the first log ($0 \rightarrow 1$), from the first log to the second ($1 \rightarrow 3$), from the second to the fourth ($3 \rightarrow 5$), and from the last log to the shore ($5 \rightarrow 7$). So, we have $0 \rightarrow 1 \rightarrow 3 \rightarrow 5 \rightarrow 7$. Since we did not encounter a crocodile and swam no more than k meters, the answer is «YES».
Second example: $0 \rightarrow 1$, we jump into the water from the first log ($1 \rightarrow 2$), swim a cell to the log ($2 \leadsto 3$), $3 \rightarrow 4 \rightarrow 5 \rightarrow 6 \rightarrow 7$. Since we did not encounter a crocodile and swam no more than k meters, the answer is «YES».
In the third example, ErnKor needs to swim two cells 'W', but can only swim one. Therefore, the answer is «NO».
Sixth example: We jump from the shore into the water ($0 \rightarrow 6$) and swim one cell in the water ($6 \leadsto 7$). Since we did not encounter a crocodile and swam no more than k meters, the answer is «YES».


---

## 1996C (rating 1200)
**Title:** Sort
*time limit: 5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two strings $a$ and $b$ of length $n$. Then, you are (forced against your will) to answer $q$ queries.
For each query, you are given a range bounded by $l$ and $r$. In one operation, you can choose an integer $i$ ($l \leq i \leq r$) and set $a_i = x$ where $x$ is any character you desire. Output the minimum number of operations you must perform such that $\texttt{sorted(a[l..r])} = \texttt{sorted(b[l..r])}$. The operations you perform on one query does not affect other queries.
For an arbitrary string $c$, $\texttt{sorted(c[l..r])}$ denotes the substring consisting of characters $c_l, c_{l+1}, ... , c_r$ sorted in lexicographical order.

Input
The first line contains $t$ ($1 \leq t \leq 1000$) – the number of test cases.
The first line of each test case contains two integers $n$ and $q$ ($1 \leq n, q \leq 2 \cdot 10^5$) – the length of both strings and the number of queries.
The following line contains $a$ of length $n$. It is guaranteed $a$ only contains lowercase latin letters.
The following line contains $b$ of length $n$. It is guaranteed $b$ only contains lowercase latin letters.
The following $q$ lines contain two integers $l$ and $r$ ($1 \leq l \leq r \leq n$) – the range of the query.
It is guaranteed the sum of $n$ and $q$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each query, output an integer, the minimum number of operations you need to perform in a new line.

Note
For the first query, $\texttt{sorted(a[1..5])} =$ abcde and $\texttt{sorted(b[1..5])} =$ abcde, so no operations are necessary.
For the second query, you need to set $a_1 = $ e. Then, $\texttt{sorted(a[1..4])} = \texttt{sorted(b[1..4])} = $ bcde.


---

## 2000D (rating 1200)
**Title:** Right Left Wrong
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vlad found a strip of $n$ cells, numbered from left to right from $1$ to $n$. In the $i$-th cell, there is a positive integer $a_i$ and a letter $s_i$, where all $s_i$ are either 'L' or 'R'.
Vlad invites you to try to score the maximum possible points by performing any (possibly zero) number of operations.
In one operation, you can choose two indices $l$ and $r$ ($1 \le l \lt r \le n$) such that $s_l$ = 'L' and $s_r$ = 'R' and do the following:
add $a_l + a_{l + 1} + \dots + a_{r - 1} + a_r$ points to the current score;
replace $s_i$ with '.' for all $l \le i \le r$, meaning you can no longer choose these indices.

For example, consider the following strip:
$3$$5$$1$$4$$3$$2$LRLLLR You can first choose $l = 1$, $r = 2$ and add $3 + 5 = 8$ to your score.
$3$$5$$1$$4$$3$$2$..LLLR Then choose $l = 3$, $r = 6$ and add $1 + 4 + 3 + 2 = 10$ to your score.
$3$$5$$1$$4$$3$$2$...... As a result, it is impossible to perform another operation, and the final score is $18$.
What is the maximum score that can be achieved?

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the strip.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^5$) — the numbers written on the strip.
The third line of each test case contains a string $s$ of $n$ characters 'L' and 'R'.
It is guaranteed that the sum of the values of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the maximum possible number of points that can be scored.


---

## 2002C (rating 1200)
**Title:** Black Circles
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ circles on a two-dimensional plane. The $i$-th circle is centered at $(x_i,y_i)$. Initially, all circles have a radius of $0$.
The circles' radii increase at a rate of $1$ unit per second.
You are currently at $(x_s,y_s)$; your goal is to reach $(x_t,y_t)$ without touching the circumference of any circle (including the moment you reach $(x_t,y_t)$). You can move in any direction you want. However, your speed is limited to $1$ unit per second.
Please determine whether this is possible.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1\le t\le10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1\le n\le10^5$) — the number of circles.
The next $n$ lines each contain two integers $x_i$, $y_i$ ($1\le x_i,y_i\le10^9$) — the center of each circle.
The final line contains four integers $x_s$, $y_s$, $x_t$, $y_t$ ($1\le x_s,y_s,x_t,y_t\le10^9$) — the coordinates of the starting point and the goal, respectively.
It is guaranteed that these $n+2$ points are distinct.
It is guaranteed that the sum of $n$ over all testcases does not exceed $10^5$.

Output
For each test case, output $\texttt{YES}$ if it is possible to reach the goal without touching the circle boundaries, and output $\texttt{NO}$ otherwise.
You can output $\texttt{Yes}$ and $\texttt{No}$ in any case (for example, strings $\texttt{yEs}$, $\texttt{yes}$, $\texttt{Yes}$, and $\texttt{YES}$ will be recognized as a positive response).

Note
In the first test case, a feasible way of movement is as follows.
[img]


---

## 2003C (rating 1200)
**Title:** Turtle and Good Pairs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Turtle gives you a string $s$, consisting of lowercase Latin letters.
Turtle considers a pair of integers $(i, j)$ ($1 \le i \lt j \le n$) to be a pleasant pair if and only if there exists an integer $k$ such that $i \le k \lt j$ and both of the following two conditions hold:
$s_k \ne s_{k + 1}$;
$s_k \ne s_i$ or $s_{k + 1} \ne s_j$.

Besides, Turtle considers a pair of integers $(i, j)$ ($1 \le i \lt j \le n$) to be a good pair if and only if $s_i = s_j$ or $(i, j)$ is a pleasant pair.
Turtle wants to reorder the string $s$ so that the number of good pairs is maximized. Please help him!

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the string.
The second line of each test case contains a string $s$ of length $n$, consisting of lowercase Latin letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the string $s$ after reordering so that the number of good pairs is maximized. If there are multiple answers, print any of them.

Note
In the first test case, $(1, 3)$ is a good pair in the reordered string. It can be seen that we can't reorder the string so that the number of good pairs is greater than $1$. bac and cab can also be the answer.
In the second test case, $(1, 2)$, $(1, 4)$, $(1, 5)$, $(2, 4)$, $(2, 5)$, $(3, 5)$ are good pairs in the reordered string. efddd can also be the answer.


---

## 2005B2 (rating 1200)
**Title:** The Strict Teacher (Hard Version)
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the hard version of the problem. The only differences between the two versions are the constraints on $m$ and $q$. In this version, $m, q \le 10^5$. You can make hacks only if both versions of the problem are solved.
Narek and Tsovak were busy preparing this round, so they have not managed to do their homework and decided to steal David's homework. Their strict teacher noticed that David has no homework and now wants to punish him. She hires other teachers to help her catch David. And now $m$ teachers together are chasing him. Luckily, the classroom is big, so David has many places to hide.
The classroom can be represented as a one-dimensional line with cells from $1$ to $n$, inclusive.
At the start, all $m$ teachers and David are in distinct cells. Then they make moves. During each move
David goes to an adjacent cell or stays at the current one.
Then, each of the $m$ teachers simultaneously goes to an adjacent cell or stays at the current one.

This continues until David is caught. David is caught if any of the teachers (possibly more than one) is located in the same cell as David. Everyone sees others' moves, so they all act optimally.
Your task is to find how many moves it will take for the teachers to catch David if they all act optimally.
Acting optimally means the student makes his moves in a way that maximizes the number of moves the teachers need to catch him; and the teachers coordinate with each other to make their moves in a way that minimizes the number of moves they need to catch the student.
Also, as Narek and Tsovak think this task is easy, they decided to give you $q$ queries on David's position.

Input
In the first line of the input, you are given a single integer $t$ ($1 \le t \le 10^5$) — the number of test cases. The description of each test case follows.
In the first line of each test case, you are given three integers $n$, $m$, and $q$ ($3 \le n \le 10^9$, $1 \le m, q \le 10^5$) — the number of cells on the line, the number of teachers, and the number of queries.
In the second line of each test case, you are given $m$ distinct integers $b_1, b_2, \ldots, b_m$ ($1 \le b_i \le n$) — the cell numbers of the teachers.
In the third line of each test case, you are given $q$ integers $a_1, a_2, \ldots, a_q$ ($1 \le a_i \le n$) — David's cell number for every query.
It is guaranteed that for any $i$, $j$ such that $1 \le i \le m$ and $1 \le j \le q$, $b_i \neq a_j$.
It is guaranteed that the sum of values of $m$ over all test cases does not exceed $2 \cdot 10^5$.
It is guaranteed that the sum of values of $q$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $q$ lines, the $i$-th of them containing the answer of the $i$-th query.

Note
In the only query of the first example, the student can run to cell $1$. It will take the teacher five moves to reach from cell $6$ to cell $1$, so the answer is $5$.
In the second query of the second example, the student can just stay at cell $3$. The teacher, initially located in cell $4$, can reach cell $3$ in one move. Therefore, the answer is $1$.


---

## 2019B (rating 1200)
**Title:** All Pairs Segments
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Shirobon - FOX
⠀

You are given $n$ points on the $x$ axis, at increasing positive integer coordinates $x_1 \lt x_2 \lt \ldots \lt x_n$.
For each pair $(i, j)$ with $1 \leq i \lt j \leq n$, you draw the segment $[x_i, x_j]$. The segments are closed, i.e., a segment $[a, b]$ contains the points $a, a+1, \ldots, b$.
You are given $q$ queries. In the $i$-th query, you are given a positive integer $k_i$, and you have to determine how many points with integer coordinates are contained in exactly $k_i$ segments.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$, $q$ ($2 \le n \le 10^5$, $1 \le q \le 10^5$) — the number of points and the number of queries.
The second line of each test case contains $n$ integers $x_1, x_2, \ldots, x_n$ ($1 \leq x_1 \lt x_2 \lt \ldots \lt x_n \leq 10^9$) — the coordinates of the $n$ points.
The third line of each test case contains $q$ integers $k_1, k_2, \ldots, k_q$ ($1 \leq k_i \leq 10^{18}$) — the parameters of the $q$ queries.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$, and the sum of $q$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single line with $q$ integers: the $i$-th integer is the answer to the $i$-th query.

Note
In the first example, you only draw the segment $[101, 200]$. No point is contained in exactly $2$ segments, and the $100$ points $101, 102, \ldots, 200$ are contained in exactly $1$ segment.
In the second example, you draw $15$ segments: $[1, 2], [1, 3], [1, 5], [1, 6], [1, 7], [2, 3], [2, 5], [2, 6], [2, 7], [3, 5], [3, 6], [3, 7], [5, 6], [5, 7], [6, 7]$. Points $1, 7$ are contained in exactly $5$ segments; points $2, 4, 6$ are contained in exactly $9$ segments; points $3, 5$ are contained in exactly $11$ segments.


---

## 2020B (rating 1200)
**Title:** Brightness Begins
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Imagine you have $n$ light bulbs numbered $1, 2, \ldots, n$. Initially, all bulbs are on. To flip the state of a bulb means to turn it off if it used to be on, and to turn it on otherwise.
Next, you do the following:
for each $i = 1, 2, \ldots, n$, flip the state of all bulbs $j$ such that $j$ is divisible by $i^\dagger$.

After performing all operations, there will be several bulbs that are still on. Your goal is to make this number exactly $k$.
Find the smallest suitable $n$ such that after performing the operations there will be exactly $k$ bulbs on. We can show that an answer always exists.
$^\dagger$ An integer $x$ is divisible by $y$ if there exists an integer $z$ such that $x = y\cdot z$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The only line of each test case contains a single integer $k$ ($1 \le k \le 10^{18}$).

Output
For each test case, output $n$ — the minimum number of bulbs.

Note
In the first test case, the minimum number of bulbs is $2$. Let's denote the state of all bulbs with an array, where $1$ corresponds to a turned on bulb, and $0$ corresponds to a turned off bulb. Initially, the array is $[1, 1]$.
After performing the operation with $i = 1$, the array becomes $[\underline{0}, \underline{0}]$.
After performing the operation with $i = 2$, the array becomes $[0, \underline{1}]$.

In the end, there are $k = 1$ bulbs on. We can also show that the answer cannot be less than $2$.
In the second test case, the minimum number of bulbs is $5$. Initially, the array is $[1, 1, 1, 1, 1]$.
After performing the operation with $i = 1$, the array becomes $[\underline{0}, \underline{0}, \underline{0}, \underline{0}, \underline{0}]$.
After performing the operation with $i = 2$, the array becomes $[0, \underline{1}, 0, \underline{1}, 0]$.
After performing the operation with $i = 3$, the array becomes $[0, 1, \underline{1}, 1, 0]$.
After performing the operation with $i = 4$, the array becomes $[0, 1, 1, \underline{0}, 0]$.
After performing the operation with $i = 5$, the array becomes $[0, 1, 1, 0, \underline{1}]$.

In the end, there are $k = 3$ bulbs on. We can also show that the answer cannot be smaller than $5$.


---

## 2021B (rating 1200)
**Title:** Maximize Mex
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ positive integers and an integer $x$. You can do the following two-step operation any (possibly zero) number of times:
Choose an index $i$ ($1 \leq i \leq n$).
Increase $a_i$ by $x$, in other words $a_i := a_i + x$.

Find the maximum value of the $\operatorname{MEX}$ of $a$ if you perform the operations optimally.
The $\operatorname{MEX}$ (minimum excluded value) of an array is the smallest non-negative integer that is not in the array. For example:
The $\operatorname{MEX}$ of $[2,2,1]$ is $0$ because $0$ is not in the array.
The $\operatorname{MEX}$ of $[3,1,0,1]$ is $2$ because $0$ and $1$ are in the array but $2$ is not.
The $\operatorname{MEX}$ of $[0,3,1,2]$ is $4$ because $0$, $1$, $2$ and $3$ are in the array but $4$ is not.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 5000$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $x$ ($1 \le n \le 2 \cdot 10^5$; $1 \le x \le 10^9$) — the length of the array and the integer to be used in the operation.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$) — the given array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer: the maximum $\operatorname{MEX}$ of $a$ if you perform the operations optimally.

Note
In the first test case, the $\operatorname{MEX}$ of $a$ is $4$ without performing any operations, which is the maximum.
In the second test case, the $\operatorname{MEX}$ of $a$ is $5$ without performing any operations. If we perform two operations both with $i=1$, we will have the array $a=[5,3,4,1,0,2]$. Then, the $\operatorname{MEX}$ of $a$ will become $6$, which is the maximum.
In the third test case, the $\operatorname{MEX}$ of $a$ is $0$ without performing any operations, which is the maximum.


---

## 2039C1 (rating 1200)
**Title:** Shohag Loves XOR (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The differences between the two versions are highlighted in bold. You can only make hacks if both versions of the problem are solved.
Shohag has two integers $x$ and $m$. Help him count the number of integers $1 \le y \le m$ such that $\mathbf{x \neq y}$ and $x \oplus y$ is a divisor$^{\text{∗}}$ of either $x$, $y$, or both. Here $\oplus$ is the bitwise XOR operator.
$^{\text{∗}}$The number $b$ is a divisor of the number $a$ if there exists an integer $c$ such that $a = b \cdot c$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first and only line of each test case contains two space-separated integers $x$ and $m$ ($1 \le x \le 10^6$, $1 \le m \le 10^{18}$).
It is guaranteed that the sum of $x$ over all test cases does not exceed $10^7$.

Output
For each test case, print a single integer — the number of suitable $y$.

Note
In the first test case, for $x = 6$, there are $3$ valid values for $y$ among the integers from $1$ to $m = 9$, and they are $4$, $5$, and $7$.
$y = 4$ is valid because $x \oplus y = 6 \oplus 4 = 2$ and $2$ is a divisor of both $x = 6$ and $y = 4$.
$y = 5$ is valid because $x \oplus y = 6 \oplus 5 = 3$ and $3$ is a divisor of $x = 6$.
$y = 7$ is valid because $x \oplus y = 6 \oplus 7 = 1$ and $1$ is a divisor of both $x = 6$ and $y = 7$.

In the second test case, for $x = 5$, there are $2$ valid values for $y$ among the integers from $1$ to $m = 7$, and they are $4$ and $6$.
$y = 4$ is valid because $x \oplus y = 5 \oplus 4 = 1$ and $1$ is a divisor of both $x = 5$ and $y = 4$.
$y = 6$ is valid because $x \oplus y = 5 \oplus 6 = 3$ and $3$ is a divisor of $y = 6$.


---

## 2041B (rating 1200)
**Title:** Bowling Frame
*time limit: 1 second | memory limit: 1024 megabytes | input: standard input | output: standard output*

Bowling is a national sport in Taiwan; everyone in the country plays the sport on a daily basis since their youth. Naturally, there are a lot of bowling alleys all over the country, and the competition between them is as intense as you can imagine.
Maw-Shang owns one such bowling alley. To stand out from other competitors in the industry and draw attention from customers, he decided to hold a special event every month that features various unorthodox bowling rules. For the event this month, he came up with a new version of the game called X-pin bowling. In the traditional $10$-pin bowling game, a frame is built out of ten bowling pins forming a triangular shape of side length four. The pin closest to the player forms the first row, and the two pins behind it form the second row, and so on. Unlike the standard version, the game of $X$-pin bowling Maw-Shang designed allows a much larger number of pins that form a larger frame. The following figure shows a standard $10$-pin frame on the left, and on the right it shows a $21$-pin frame that forms a triangular shape of side length six which is allowed in the game of $X$-pin bowling.
[img] Being the national sport, the government of Taiwan strictly regulates and standardizes the manufacturing of bowling pins. There are two types of bowling pins allowed, one in black and the other in white, and the bowling alley Maw-Shang owns has $w$ white pins and $b$ black pins. To make this new game exciting for the customers, Maw-Shang wants to build the largest possible frame from these $w+b$ pins. However, even though he is okay with using both colors in building the frame, for aesthetic reasons, Maw-Shang still wants the colors of the pins on the same row to be identical. For example, the following figure shows two possible frames of side length six, but only the left one is acceptable to Maw-Shang since the other one has white and black pins mixed in the third row.
[img] The monthly special event is happening in just a few hours. Please help Maw-Shang calculate the side length of the largest frame that he can build from his $w+b$ pins!

Input
The first line of the input contains a single integer $t$, the number of test cases. Each of the following $t$ lines contains two integers $w$ and $b$, the number of white and black pins, respectively.
$1 \leq t \leq 100$
$0 \leq w, b \leq 10^9$

Output
For each test case, output in a single line the side length $k$ of the largest pin satisfying Maw-Shang's requirement you can build with the given pins.


---

## 2041E (rating 1200)
**Title:** Beautiful Array
*time limit: 1 second | memory limit: 1024 megabytes | input: standard input | output: standard output*

[img] Image generated by ChatGPT 4o. A-Ming's birthday is coming and his friend A-May decided to give him an integer array as a present. A-Ming has two favorite numbers $a$ and $b$, and he thinks an array is beautiful if its mean is exactly $a$ and its median is exactly $b$. Please help A-May find a beautiful array so her gift can impress A-Ming.
The mean of an array is its sum divided by its length. For example, the mean of array $[3, -1, 5, 5]$ is $12 \div 4 = 3$.
The median of an array is its middle element after sorting if its length is odd, or the mean of two middle elements after sorting if its length is even. For example, the median of $[1, 1, 2, 4, 8]$ is $2$ and the median of $[3, -1, 5, 5]$ is $(3 + 5) \div 2 = 4$.
Note that the mean and median are not rounded to an integer. For example, the mean of array $[1, 2]$ is $1.5$.

Input
The only line contains two integers $a$ and $b$.
$-100 \leq a, b \leq 100$.
The length of the array must be between $1$ and $1000$.
The elements of the array must be integers and their absolute values must not exceed $10^6$.

Output
In the first line, print the length of the array.
In the second line, print the elements of the array.
If there are multiple solutions, you can print any. It can be proved that, under the constraints of the problem, a solution always exists.


---

## 2046A (rating 1200)
**Title:** Swap Columns and Find a Path
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There is a matrix consisting of $2$ rows and $n$ columns. The rows are numbered from $1$ to $2$ from top to bottom; the columns are numbered from $1$ to $n$ from left to right. Let's denote the cell on the intersection of the $i$-th row and the $j$-th column as $(i,j)$. Each cell contains an integer; initially, the integer in the cell $(i,j)$ is $a_{i,j}$.
You can perform the following operation any number of times (possibly zero):
choose two columns and swap them (i. e. choose two integers $x$ and $y$ such that $1 \le x \lt y \le n$, then swap $a_{1,x}$ with $a_{1,y}$, and then swap $a_{2,x}$ with $a_{2,y}$).

After performing the operations, you have to choose a path from the cell $(1,1)$ to the cell $(2,n)$. For every cell $(i,j)$ in the path except for the last, the next cell should be either $(i+1,j)$ or $(i,j+1)$. Obviously, the path cannot go outside the matrix.
The cost of the path is the sum of all integers in all $(n+1)$ cells belonging to the path. You have to perform the operations and choose a path so that its cost is maximum possible.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 5000$). The description of the test cases follows.
Each test case consists of three lines:
the first line contains one integer $n$ ($1 \le n \le 5000$) — the number of columns in the matrix;
the second line contains $n$ integers $a_{1,1}, a_{1,2}, \ldots, a_{1,n}$ ($-10^5 \le a_{i,j} \le 10^5$) — the first row of the matrix;
the third line contains $n$ integers $a_{2,1}, a_{2,2}, \ldots, a_{2,n}$ ($-10^5 \le a_{i,j} \le 10^5$) — the second row of the matrix.

It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each test case, print one integer — the maximum cost of a path you can obtain.

Note
Here are the explanations of the first three test cases of the example. The left matrix is the matrix given in the input, the right one is the state of the matrix after several column swaps (possibly zero). The optimal path is highlighted in green.
[img]


---

## 2048C (rating 1200)
**Title:** Kevin and Binary Strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Kevin discovered a binary string $s$ that starts with 1 in the river at Moonlit River Park and handed it over to you. Your task is to select two non-empty substrings$^{\text{∗}}$ of $s$ (which can be overlapped) to maximize the XOR value of these two substrings.
The XOR of two binary strings $a$ and $b$ is defined as the result of the $\oplus$ operation applied to the two numbers obtained by interpreting $a$ and $b$ as binary numbers, with the leftmost bit representing the highest value. Here, $\oplus$ denotes the bitwise XOR operation.
The strings you choose may have leading zeros.
$^{\text{∗}}$A string $a$ is a substring of a string $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$).
The only line of each test case contains a binary string $s$ that starts with 1 ($1\le\lvert s\rvert\le 5000$).
It is guaranteed that the sum of $\lvert s\rvert$ over all test cases doesn't exceed $5000$.

Output
For each test case, output four integers $l_1, r_1, l_2, r_2$ ($1 \le l_1 \le r_1 \le |s|$, $1 \le l_2 \le r_2 \le |s|$) — in the case the two substrings you selected are $s_{l_1} s_{l_1 + 1} \ldots s_{r_1}$ and $s_{l_2} s_{l_2 + 1} \ldots s_{r_2}$.
If there are multiple solutions, print any of them.

Note
In the first test case, we can choose $ s_2=\texttt{1} $ and $ s_1 s_2 s_3=\texttt{111} $, and $ \texttt{1}\oplus\texttt{111}=\texttt{110} $. It can be proven that it is impossible to obtain a larger result. Additionally, $ l_1=3$, $r_1=3$, $l_2=1$, $r_2=3 $ is also a valid solution.
In the second test case, $ s_1 s_2 s_3=\texttt{100} $, $ s_1 s_2 s_3 s_4=\texttt{1000} $, the result is $ \texttt{100}\oplus\texttt{1000}=\texttt{1100} $, which is the maximum.


---

## 2050C (rating 1200)
**Title:** Uninteresting Number
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a number $n$ with a length of no more than $10^5$.
You can perform the following operation any number of times: choose one of its digits, square it, and replace the original digit with the result. The result must be a digit (that is, if you choose the digit $x$, then the value of $x^2$ must be less than $10$).
Is it possible to obtain a number that is divisible by $9$ through these operations?

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The only line of each test case contains the number $n$, without leading zeros. The length of the number does not exceed $10^5$.
It is guaranteed that the sum of the lengths of the numbers across all test cases does not exceed $10^5$.

Output
For each test case, output "YES" if it is possible to obtain a number divisible by $9$ using the described operations, and "NO" otherwise.
You can output each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes", and "YES" will be accepted as a positive answer.

Note
In the first example, from the integer $123$, it is possible to obtain only $123$, $143$, $129$, and $149$, none of which are divisible by $9$.
In the second example, you need to replace the second digit with its square; then $n$ will equal $342 = 38 \cdot 9$.
In the third example, the integer is already divisible by $9$.


---

## 2051D (rating 1200)
**Title:** Counting Pairs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a$, consisting of $n$ integers, where the $i$-th element of the sequence is equal to $a_i$. You are also given two integers $x$ and $y$ ($x \le y$).
A pair of integers $(i, j)$ is considered interesting if the following conditions are met:
$1 \le i \lt j \le n$;
if you simultaneously remove the elements at positions $i$ and $j$ from the sequence $a$, the sum of the remaining elements is at least $x$ and at most $y$.

Your task is to determine the number of interesting pairs of integers for the given sequence $a$.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines:
The first line contains three integers $n, x, y$ ($3 \le n \le 2 \cdot 10^5$, $1 \le x \le y \le 2 \cdot 10^{14}$);
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^{9}$).

Additional constraint on the input: the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the number of interesting pairs of integers for the given sequence $a$.

Note
In the first example, there are $4$ interesting pairs of integers:
$(1, 2)$;
$(1, 4)$;
$(2, 3)$;
$(3, 4)$.


---

## 2053B (rating 1200)
**Title:** Outstanding Impressionist
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

If it was so, then let's make it a deal...
— MayDay, Gentleness

Even after copying the paintings from famous artists for ten years, unfortunately, Eric is still unable to become a skillful impressionist painter. He wants to forget something, but the white bear phenomenon just keeps hanging over him.
Eric still remembers $n$ pieces of impressions in the form of an integer array. He records them as $w_1, w_2, \ldots, w_n$. However, he has a poor memory of the impressions. For each $1 \leq i \leq n$, he can only remember that $l_i \leq w_i \leq r_i$.
Eric believes that impression $i$ is unique if and only if there exists a possible array $w_1, w_2, \ldots, w_n$ such that $w_i \neq w_j$ holds for all $1 \leq j \leq n$ with $j \neq i$.
Please help Eric determine whether impression $i$ is unique for every $1 \leq i \leq n$, independently for each $i$. Perhaps your judgment can help rewrite the final story.

Input
Each test contains multiple test cases. The first line of the input contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2\cdot 10^5$) — the number of impressions.
Then $n$ lines follow, the $i$-th containing two integers $l_i$ and $r_i$ ($1 \leq l_i \leq r_i \leq 2\cdot n$) — the minimum possible value and the maximum possible value of $w_i$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output a binary string $s$ of length $n$: for each $1 \leq i \leq n$, if impression $i$ is unique, $s_i=\texttt{1}$; otherwise, $s_i=\texttt{0}$. Do not output spaces.

Note
In the first test case, the only possible array $w$ is $[1, 1]$, making neither impression $1$ nor $2$ unique (since $w_1 = w_2$).
In the second test case, all impressions can be made unique:
For $i = 1$, we can set $w$ to $[1, 3, 2, 3]$, in which $w_1 \neq w_2$, $w_1 \neq w_3$, and $w_1 \neq w_4$;
For $i = 2$, we can set $w$ to $[2, 3, 1, 2]$, in which $w_2 \neq w_1$, $w_2 \neq w_3$, and $w_2 \neq w_4$;
For $i = 3$, we can set $w$ to $[1, 1, 3, 1]$;
For $i = 4$, we can set $w$ to $[2, 3, 3, 1]$.

In the third test case, for $i = 4$, we can set $w$ to $[3, 2, 2, 1, 3, 2]$. Thus, impression $4$ is unique.


---

## 2056C (rating 1200)
**Title:** Palindromic Subsequences
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

For an integer sequence $a = [a_1, a_2, \ldots, a_n]$, we define $f(a)$ as the length of the longest subsequence$^{\text{∗}}$ of $a$ that is a palindrome$^{\text{†}}$.
Let $g(a)$ represent the number of subsequences of length $f(a)$ that are palindromes. In other words, $g(a)$ counts the number of palindromic subsequences in $a$ that have the maximum length.
Given an integer $n$, your task is to find any sequence $a$ of $n$ integers that satisfies the following conditions:
$1 \le a_i \le n$ for all $1 \le i \le n$.
$g(a) \gt n$

It can be proven that such a sequence always exists under the given constraints.
$^{\text{∗}}$A sequence $x$ is a subsequence of a sequence $y$ if $x$ can be obtained from $y$ by the deletion of several (possibly, zero or all) element from arbitrary positions.
$^{\text{†}}$A palindrome is a sequence that reads the same from left to right as from right to left. For example, $[1, 2, 1, 3, 1, 2, 1]$, $[5, 5, 5, 5]$, and $[4, 3, 3, 4]$ are palindromes, while $[1, 2]$ and $[2, 3, 3, 3, 3]$ are not.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($\color{red}{6} \le n \le 100$) — the length of the sequence.
Note that there are no constraints on the sum of $n$ over all test cases.

Output
For each test case, output $n$ integers $a_1, a_2, \ldots, a_n$, representing an array that satisfies the conditions.
If there are multiple solutions, you may output any of them.

Note
In the first example, one possible solution is $a = [1, 1, 2, 3, 1, 2]$. In this case, $f(a) = 3$ as the longest palindromic subsequence has length $3$. There are $7$ ways to choose a subsequence of length $3$ that is a palindrome, as shown below:
$[a_1, a_2, a_5] = [1, 1, 1]$
$[a_1, a_3, a_5] = [1, 2, 1]$
$[a_1, a_4, a_5] = [1, 3, 1]$
$[a_2, a_3, a_5] = [1, 2, 1]$
$[a_2, a_4, a_5] = [1, 3, 1]$
$[a_3, a_4, a_6] = [2, 3, 2]$
$[a_3, a_5, a_6] = [2, 1, 2]$

Therefore, $g(a) = 7$, which is greater than $n = 6$. Hence, $a = [1, 1, 2, 3, 1, 2]$ is a valid solution.
In the second example, one possible solution is $a = [7, 3, 3, 7, 5, 3, 7, 7, 3]$. In this case, $f(a) = 5$. There are $24$ ways to choose a subsequence of length $5$ that is a palindrome. Some examples are $[a_2, a_4, a_5, a_8, a_9] = [3, 7, 5, 7, 3]$ and $[a_1, a_4, a_6, a_7, a_8] = [7, 7, 3, 7, 7]$. Therefore, $g(a) = 24$, which is greater than $n = 9$. Hence, $a = [7, 3, 3, 7, 5, 3, 7, 7, 3]$ is a valid solution.
In the third example, $f(a) = 7$ and $g(a) = 190$, which is greater than $n = 15$.


---

## 2062C (rating 1200)
**Title:** Cirno and Operations
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Cirno has a sequence $a$ of length $n$. She can perform either of the following two operations for any (possibly, zero) times unless the current length of $a$ is $1$:
Reverse the sequence. Formally, $[a_1,a_2,\ldots,a_n]$ becomes $[a_n,a_{n-1},\ldots,a_1]$ after the operation.
Replace the sequence with its difference sequence. Formally, $[a_1,a_2,\ldots,a_n]$ becomes $[a_2-a_1,a_3-a_2,\ldots,a_n-a_{n-1}]$ after the operation.

Find the maximum possible sum of elements of $a$ after all operations.

Input
The first line of input contains a single integer $t$ ($1 \leq t \leq 100$) — the number of input test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 50$) — the length of sequence $a$.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($|a_i|\le 1000$) — the sequence $a$.

Output
For each test case, print an integer representing the maximum possible sum.

Note
In the first test case, Cirno can not perform any operation, so the answer is $-1000$.
In the second test case, Cirno firstly reverses the sequence, then replaces the sequence with its difference sequence: $[5,-3]\to[-3,5]\to[8]$. It can be proven that this maximizes the sum, so the answer is $8$.
In the third test case, Cirno can choose not to operate, so the answer is $1001$.


---

## 2065D (rating 1200)
**Title:** Skibidus and Sigma
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's denote the score of an array $b$ with $k$ elements as $\sum_{i=1}^{k}\left(\sum_{j=1}^ib_j\right)$. In other words, let $S_i$ denote the sum of the first $i$ elements of $b$. Then, the score can be denoted as $S_1+S_2+\ldots+S_k$.
Skibidus is given $n$ arrays $a_1,a_2,\ldots,a_n$, each of which contains $m$ elements. Being the sigma that he is, he would like to concatenate them in any order to form a single array containing $n\cdot m$ elements. Please find the maximum possible score Skibidus can achieve with his concatenated array!
Formally, among all possible permutations$^{\text{∗}}$ $p$ of length $n$, output the maximum score of $a_{p_1} + a_{p_2} + \dots + a_{p_n}$, where $+$ represents concatenation$^{\text{†}}$.
$^{\text{∗}}$A permutation of length $n$ contains all integers from $1$ to $n$ exactly once.
$^{\text{†}}$The concatenation of two arrays $c$ and $d$ with lengths $e$ and $f$ respectively (i.e. $c + d$) is $c_1, c_2, \ldots, c_e, d_1, d_2, \ldots d_f$.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n \cdot m \leq 2 \cdot 10^5$) — the number of arrays and the length of each array.
The $i$'th of the next $n$ lines contains $m$ integers $a_{i,1}, a_{i,2}, \ldots, a_{i,m}$ ($1 \leq a_{i,j} \leq 10^6$) — the elements of the $i$'th array.
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the maximum score among all possible permutations $p$ on a new line.

Note
For the first test case, there are two possibilities for $p$:
$p = [1, 2]$. Then, $a_{p_1} + a_{p_2} = [4, 4, 6, 1]$. Its score is $4+(4+4)+(4+4+6)+(4+4+6+1)=41$.
$p = [2, 1]$. Then, $a_{p_1} + a_{p_2} = [6, 1, 4, 4]$. Its score is $6+(6+1)+(6+1+4)+(6+1+4+4)=39$.

The maximum possible score is $41$.
In the second test case, one optimal arrangement of the final concatenated array is $[4,1,2,1,2,2,2,2,3,2,1,2]$. We can calculate that the score is $162$.


---

## 2067B (rating 1200)
**Title:** Two Large Bags
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have two large bags of numbers. Initially, the first bag contains $n$ numbers: $a_1, a_2, \ldots, a_n$, while the second bag is empty. You are allowed to perform the following operations:
Choose any number from the first bag and move it to the second bag.
Choose a number from the first bag that is also present in the second bag and increase it by one.

You can perform an unlimited number of operations of both types, in any order. Is it possible to make the contents of the first and second bags identical?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \le n \le 1000$) — the length of the array $a$. It is guaranteed that $n$ is an even number.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$).
It is guaranteed that the sum of $n^2$ over all test cases does not exceed $10^6$.

Output
For each test case, print "YES" if it is possible to equalize the contents of the bags. Otherwise, output "NO".
You can output each letter in any case (for example, "YES", "Yes", "yes", "yEs", "yEs" will be recognized as a positive answer).

Note
Let's analyze the sixth test case: we will show the sequence of operations that leads to the equality of the bags. Initially, the first bag consists of the numbers $(3, 3, 4, 5, 3, 3)$, and the second bag is empty.
In the first operation, move the number $3$ from the first bag to the second. State: $(3, 4, 5, 3, 3)$ and $(3)$.
In the second operation, increase the number $3$ from the first bag by one. This operation is possible because the second bag contains the number $3$. State: $(4, 4, 5, 3, 3)$ and $(3)$.
In the third operation, move the number $4$ from the first bag to the second. State: $(4, 5, 3, 3)$ and $(3, 4)$.
In the fourth operation, increase the number $4$ from the first bag by one. State: $(5, 5, 3, 3)$ and $(3, 4)$.
In the fifth operation, move the number $5$ from the first bag to the second. State: $(5, 3, 3)$ and $(3, 4, 5)$.
In the sixth operation, increase the number $3$ from the first bag by one. State: $(5, 3, 4)$ and $(3, 4, 5)$.

As we can see, as a result of these operations, it is possible to make the contents of the bags equal, so the answer exists.


---

## 2069B (rating 1200)
**Title:** Set of Strangers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a table of $n$ rows and $m$ columns. Initially, the cell at the $i$-th row and the $j$-th column has color $a_{i, j}$.
Let's say that two cells are strangers if they don't share a side. Strangers are allowed to touch with corners.
Let's say that the set of cells is a set of strangers if all pairs of cells in the set are strangers. Sets with no more than one cell are sets of strangers by definition.
In one step, you can choose any set of strangers such that all cells in it have the same color and paint all of them in some other color. You can choose the resulting color.
What is the minimum number of steps you need to make the whole table the same color?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Next, $t$ cases follow.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n \le m \le 700$) — the number of rows and columns in the table.
The next $n$ lines contain the colors of cells in the corresponding row $a_{i, 1}, \dots, a_{i, m}$ ($1 \le a_{i, j} \le nm$).
It's guaranteed that the total sum of $nm$ doesn't exceed $5 \cdot 10^5$ over all test cases.

Output
For each test case, print one integer — the minimum number of steps to paint all cells of the table the same color.

Note
In the first test case, the table is painted in one color from the start.
In the second test case, you can, for example, choose all cells with color $1$ and paint them in $3$. Then choose all cells with color $2$ and also paint them in $3$.
In the third test case, you can choose all cells with color $5$ and paint them in color $4$.


---

## 2072C (rating 1200)
**Title:** Creating Keys for StORages Has Become My Main Skill
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Akito still has nowhere to live, and the price for a small room is everywhere. For this reason, Akito decided to get a job at a bank as a key creator for storages.
In this magical world, everything is different. For example, the key for a storage with the code $(n, x)$ is an array $a$ of length $n$ such that:
$a_1 \ | \ a_2 \ | \ a_3 \ | \ \ldots \ | \ a_n = x$, where $a \ | \ b$ is the bitwise "OR" of numbers $a$ and $b$.
$\text{MEX}(\{ a_1, a_2, a_3, \ldots, a_n \})$$^{\text{∗}}$ is maximized among all such arrays.

Akito diligently performed his job for several hours, but suddenly he got a headache. Substitute for him for an hour; for the given $n$ and $x$, create any key for the storage with the code $(n, x)$.
$^{\text{∗}}$$\text{MEX}(S)$ is the minimum non-negative integer $z$ such that $z$ is not contained in the set $S$ and all $0 \le y \lt z$ are contained in $S$.

Input
The first line contains the number $t$ ($1 \le t \le 10^4$) — the number of test cases.
In the only line of each test case, two numbers $n$ and $x$ ($1 \le n \le 2 \cdot 10^5, 0 \le x \lt 2^{30}$) are given — the length of the array and the desired value of the bitwise "OR".
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output $n$ integers $a_i$ ($0 \le a_i \lt 2^{30}$) — the elements of the key array that satisfy all the conditions.
If there are multiple suitable arrays, output any of them.


---

## 2085B (rating 1200)
**Title:** Serval and Final MEX
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n\ge 4$ non-negative integers.
You need to perform the following operation on $a$ until its length becomes $1$:
Select two indices $l$ and $r$ ($1\le {\color{red}{ l \lt r }} \le |a|$), and replace the subarray $[a_l,a_{l+1},\ldots,a_r]$ with a single integer $\operatorname{mex}([a_l,a_{l+1},\ldots,a_r])$, where $\operatorname{mex}(b)$ denotes the minimum excluded (MEX)$^{\text{∗}}$ of the integers in $b$. In other words, let $x=\operatorname{mex}([a_l,a_{l+1},\ldots,a_r])$, the array $a$ will become $[a_1,a_2,\ldots,a_{l-1},x,a_{r+1},a_{r+2},\ldots,a_{|a|}]$. Note that the length of $a$ decreases by $(r-l)$ after this operation.

Serval wants the final element in $a$ to be $0$. Help him!
More formally, you have to find a sequence of operations, such that after performing these operations in order, the length of $a$ becomes $1$, and the final element in $a$ is $0$.
It can be shown that at least one valid operation sequence exists under the constraints of the problem, and the length of any valid operation sequence does not exceed $n$.
Note that you do not need to minimize the number of operations.
$^{\text{∗}}$The minimum excluded (MEX) of a collection of integers $b_1, b_2, \ldots, b_k$ is defined as the smallest non-negative integer $x$ which does not occur in the collection $b$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($4\le n\le 5000$) — the length of the array $a$.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0\le a_i\le n$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each test case, output a single integer $k$ ($0\le k\le n$) in the first line of output — the length of the operation sequence.
Then, output $k$ lines, the $i$-th line containing two integers $l_i$ and $r_i$ ($1\le l_i \lt r_i\le |a|$) — the two indices you choose in the $i$-th operation, where $|a|$ denotes the length of the array before this operation.
If there are multiple answers, you may print any of them.

Note
In the first test case, since $\operatorname{mex}([1,2,3,4])=0$, after the only operation, the array becomes $[0]$.
In the second test case, the array $a$ changes as follows: $$ [\underline{0,1},0,0,1]\to [\underline{2,0},0,1]\to [\underline{1,0},1]\to [\underline{2,1}]\to [0]. $$
In the third test case, the array $a$ changes as follows: $$ [0,0,0,0,\underline{0,0}]\to [0,0,\underline{0,0},1]\to [\underline{0,0},1,1]\to [\underline{1,1,1}]\to [0]. $$


---

## 2091D (rating 1200)
**Title:** Place of the Olympiad
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

For the final of the first Olympiad by IT Campus "NEIMARK", a rectangular venue was prepared. You may assume that the venue is divided into $n$ rows, each containing $m$ spots for participants' desks. A total of $k$ participants have registered for the final, and each participant will sit at an individual desk. Now, the organizing committee must choose the locations for the desks in the venue.
Each desk occupies one of the $m$ spots in a row. Moreover, if several desks occupy consecutive spots in the same row, we call such a group of desks a bench, and the number of desks in the group is the bench's length. For example, seating $7$ participants on a $3 \times 4$ venue (with $n = 3, m = 4$) can be arranged as follows:
[img] In the figure above, the first row has one bench of length $3$, the second row has one bench of length $2$, and the third row has two benches of length $1$.
The organizing committee wants to choose the locations so that the length of the longest bench is as small as possible. In particular, the same $7$ desks can be arranged in a more optimal way, so that the lengths of all benches do not exceed $2$:
[img] Given the integers $n$, $m$, and $k$, determine the minimum possible length of the longest bench.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 10^4$). The description of the test cases follows.
A single line of each test case contains three positive integers — $n$, $m$, $k$ ($1 \leq n, m, k \leq 10^9$, $k \leq n\cdot m$).

Output
For each test case, output a single number — the minimum possible length of the longest bench.


---

## 2092C (rating 1200)
**Title:** Asuna and the Mosquitoes
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

For her birthday, each of Asuna's $n$ admirers gifted her a tower. The height of the tower from the $i$-th admirer is equal to $a_i$.
Asuna evaluates the beauty of the received gifts as $\max(a_1, a_2, \ldots, a_n)$. She can perform the following operation an arbitrary number of times (possibly, zero).
Take such $1 \le i \neq j \le n$ that $a_i + a_j$ is odd and $a_i \gt 0$, then decrease $a_i$ by $1$ and increase $a_j$ by $1$.

It is easy to see that the heights of the towers remain non-negative during the operations. Help Asuna find the maximum possible beauty of the gifts after any number of operations!

Input
Each test consists of several test cases. The first line of the input data contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the number of admirers of Asuna.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n \ (1 \le a_i \le 10^9)$ — the heights of the towers.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer: the maximum value of the beauty of the gifts that Asuna can achieve.

Note
In the first test case, no pair of towers satisfies the required condition for applying the operation, so no operations can be performed. In this case, the answer is $\max(5, \ 3, \ 9) = 9$.
In the second test case, the operation with $i = 2$ and $j = 1$ can be applied twice. After that, the array becomes: $a \ = \ [5, \ 0]$. Thus, the answer is 5.
In the third test case, the following sequence of operations can be applied:
Operation with $i=1$ and $j=2$.$[1, \ 2, \ 2, \ 1] \quad \rightarrow \quad [0, \ 3, \ 2, \ 1]$

Operation with $i=3$ and $j=2$.$[0, \ 3, \ 2, \ 1] \quad \rightarrow \quad [0, \ 4, \ 1, \ 1]$

Operation with $i=3$ and $j=2$.$[0, \ 4, \ 1, \ 1] \quad \rightarrow \quad [0, \ 5, \ 0, \ 1]$

$\max(0, \ 5, \ 0, \ 1) \ = \ 5$.
Therefore, the answer is 5.


---

## 2094E (rating 1200)
**Title:** Boneca Ambalabu
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Boneca Ambalabu gives you a sequence of $n$ integers $a_1,a_2,\ldots,a_n$.
Output the maximum value of $(a_k\oplus a_1)+(a_k\oplus a_2)+\ldots+(a_k\oplus a_n)$ among all $1 \leq k \leq n$. Note that $\oplus$ denotes the bitwise XOR operation.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) – the number of independent test cases.
The first line of each test case contains an integer $n$ ($1 \leq n\leq 2\cdot 10^5$) – the length of the array.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($0 \leq a_i \lt 2^{30}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output the maximum value on a new line.

Note
In the first test case, the best we can do is $(18\oplus18)+(18\oplus18)+(18\oplus18)=0$.
In the second test case, we choose $k=5$ to get $(16\oplus1)+(16\oplus2)+(16\oplus4)+(16\oplus8)+(16\oplus16)=79$.


---

## 2109B (rating 1200)
**Title:** Slice to Survive
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Duelists Mouf and Fouad enter the arena, which is an $n \times m$ grid!
Fouad's monster starts at cell $(a, b)$, where rows are numbered $1$ to $n$ and columns $1$ to $m$.
Mouf and Fouad will keep duelling until the grid consists of only one cell.
In each turn:
Mouf first cuts the grid along a row or column line into two parts, discarding the part without Fouad's monster. Note that the grid must have at least two cells; otherwise, the game has already ended.
After that, in the same turn, Fouad moves his monster to any cell (possibly the same one it was in) within the remaining grid.

[img] Visualization of the phases of the fourth test case. Mouf wants to minimize the number of turns, while Fouad wants to maximize them. How many turns will this epic duel last if both play optimally?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first and only line of each test case contains four integers $n$, $m$, $a$, and $b$ ($2 \le n, m \le 10^9$, $1 \le a \le n$, $1 \le b \le m$) — denoting the number of rows, the number of columns, the starting row of the monster, and the starting column of the monster, respectively.

Output
For each test case, output a single integer — the number of turns this epic duel will last if both play optimally.

Note
In the first test case, one possible duel sequence is as follows:
Turn 1: Mouf cuts the grid horizontally along the line between the rows $1$ and $2$, removing the bottom half and leaving a $1 \times 2$ grid.
Turn 1: Fouad's monster is at the cell $(1,1)$.
Turn 2: Mouf cuts the $1 \times 2$ grid again, removes one column, and isolates the cell $(1,1)$.

The duel is completed in $2$ turns.
In the fourth case, one possible duel sequence is as follows:
Turn 1: Mouf cuts the grid vertically along the line between the columns $2$ and $3$, splitting it into a $2 \times 2$ and a $2 \times 5$ field, then removes the $2 \times 5$ part.
Turn 1: Fouad moves the monster to the cell $(1,1)$.
From this point on, the duel plays out just like the first test case—two more turns trim down the grid from $2 \times 2$ to a single $1 \times 1$ cell.

In total, the duel is completed in $3$ turns.
You can refer to the pictures mentioned in the problem statement for illustrations of the fourth test case.


---

## 2113B (rating 1200)
**Title:** Good Start
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The roof is a rectangle of size $w \times h$ with the bottom left corner at the point $(0, 0)$ on the plane. Your team needs to completely cover this roof with identical roofing sheets of size $a \times b$, with the following conditions:
The sheets cannot be rotated (not even by $90^\circ$).
The sheets must not overlap (but they can touch at the edges).
The sheets can extend beyond the boundaries of the rectangular roof.

A novice from your team has already placed two such sheets on the roof in such a way that the sheets do not overlap and each of them partially covers the roof.
Your task is to determine whether it is possible to completely tile the roof without removing either of the two already placed sheets.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains four integers $w$, $h$, $a$, and $b$ ($1 \le w, h, a, b \le 10^9$) — the dimensions of the roof and the dimensions of the roofing sheets, respectively.
The second line of each test case contains four integers $x_1$, $y_1$, $x_2$, and $y_2$ ($-a + 1 \le x_1, x_2 \le w - 1, -b + 1 \le y_1, y_2 \le h - 1$) — the coordinates of the bottom left corners of the already placed roofing sheets. It is guaranteed that these sheets do not overlap.

Output
For each test case, output "Yes" (without quotes) if it is possible to completely tile the roof without removing either of the two already placed tiles, and "No" (without quotes) otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, it is possible to add $8$ roofing sheets as follows:
[img] In the second test case, it is impossible to completely tile the roof:
[img]


---

## 2117C (rating 1200)
**Title:** Cool Partition
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yousef has an array $a$ of size $n$. He wants to partition the array into one or more contiguous segments such that each element $a_i$ belongs to exactly one segment.
A partition is called cool if, for every segment $b_j$, all elements in $b_j$ also appear in $b_{j + 1}$ (if it exists). That is, every element in a segment must also be present in the segment following it.
For example, if $a = [1, 2, 2, 3, 1, 5]$, a cool partition Yousef can make is $b_1 = [1, 2]$, $b_2 = [2, 3, 1, 5]$. This is a cool partition because every element in $b_1$ (which are $1$ and $2$) also appears in $b_2$. In contrast, $b_1 = [1, 2, 2]$, $b_2 = [3, 1, 5]$ is not a cool partition, since $2$ appears in $b_1$ but not in $b_2$.
Note that after partitioning the array, you do not change the order of the segments. Also, note that if an element appears several times in some segment $b_j$, it only needs to appear at least once in $b_{j + 1}$.
Your task is to help Yousef by finding the maximum number of segments that make a cool partition.

Input
The first line of the input contains integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the size of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the maximum number of segments that make a cool partition.

Note
The first test case is explained in the statement. We can partition it into $b_1 = [1, 2]$, $b_2 = [2, 3, 1, 5]$. It can be shown there is no other partition with more segments.
In the second test case, we can partition the array into $b_1 = [1, 2]$, $b_2 = [1, 3, 2]$, $b_3 = [1, 3, 2]$. The maximum number of segments is $3$.
In the third test case, the only partition we can make is $b_1 = [5, 4, 3, 2, 1]$. Any other partition will not satisfy the condition. Therefore, the answer is $1$.


---

## 2117D (rating 1200)
**Title:** Retaliation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yousef wants to explode an array $a_1, a_2, \dots, a_n$. An array gets exploded when all of its elements become equal to zero.
In one operation, Yousef can do exactly one of the following:
For every index $i$ in $a$, decrease $a_i$ by $i$.
For every index $i$ in $a$, decrease $a_i$ by $n - i + 1$.

Your task is to help Yousef determine if it is possible to explode the array using any number of operations.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the size of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print "YES" if Yousef can explode the array, otherwise output "NO".
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the second test case, we can do the following:
Perform $1$ operation of the first type. The array becomes $[20, 16, 12, 8, 4]$.
Perform $4$ operations of the second type. The array becomes $[0, 0, 0, 0, 0]$.

In the first, third, fourth, and sixth test cases, it can be proven that it is impossible to make all elements equal to zero using any number of operations.


---

## 2118B (rating 1200)
**Title:** Make It Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a matrix $A$ of size $n\times n$ where $A_{i,j}=j$ for all $1 \le i,j \le n$.
In one operation, you can select a row and reverse any subarray$^{\text{∗}}$ in it.
Find a sequence of at most $2n$ operations such that every column will contain a permutation$^{\text{†}}$ of length $n$.
It can be proven that the construction is always possible. If there are multiple solutions, output any of them.
$^{\text{∗}}$An array $a$ is a subarray of an array $b$ if $a$ can be obtained from $b$ by deleting zero or more elements from the beginning and zero or more elements from the end.
$^{\text{†}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($3 \le n \le 5000$) — denoting the number of rows and columns in the matrix.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each test case, on the first line, print an integer $k$ $(0 \le k \le 2n)$, the number of operations you wish to perform. On the next lines, you should print the operations.
To print an operation, use the format "$i\;l\;r$" ($1 \leq l \leq r \leq n$ and $1 \leq i \leq n$) which reverses the subarray $A_{i, l}$, $A_{i, l+1}$, $\ldots$, $A_{i, r}$.

Note
In the first test case, the following operations are a valid solution:
[img]


---

## 2119B (rating 1200)
**Title:** Line Segments
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

PIKASONIC - Lost My Mind (feat.nakotanmaru)

You are given two points $(p_x,p_y)$ and $(q_x,q_y)$ on a Euclidean plane.
You start at the starting point $(p_x,p_y)$ and will perform $n$ operations. In the $i$-th operation, you must choose any point such that the Euclidean distance$^{\text{∗}}$ between your current position and the point is exactly $a_i$, and then move to that point.
Determine whether it is possible to reach the terminal point $(q_x,q_y)$ after performing all operations.
$^{\text{∗}}$The Euclidean distance between $(x_1, y_1)$ and $(x_2, y_2)$ is $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1\leq n \leq 10^3$) — the length of the sequence $a$.
The second line of each test case contains four integers $p_x,p_y,q_x,q_y$ ($1\leq p_x,p_y,q_x,q_y\leq 10^7$) — the coordinates of the starting point and terminal point.
The third line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le 10^4$) — the distance to move in each operation.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output "Yes" if it is possible to reach the terminal point $(q_x,q_y)$ after all operations; otherwise, output "No".
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
Here is a picture that shows a possible movement of the first test case. The coordinates of point $r_1$ are $(3,1+\sqrt{5})$.
[img] The first test case. Here is a picture that shows a possible movement of the second test case. The coordinates of point $r_1$ are $(1+\sqrt{3},0)$, and the coordinates of point $r_2$ are $\left(-\frac{(\sqrt{3}+4)(3\sqrt{3(149-24\sqrt{3})}-7\sqrt{3}-38)}{104},-\frac{\sqrt{3(1331-764\sqrt{3})}+12\sqrt{3}-27}{104}\right)$.
[img] The second test case. For the third test case, it can be shown that there is no set of moves that satisfies all requirements.
Here is a picture that shows a possible movement of the fourth test case.
[img] The fourth test case.


---

## 2121C (rating 1200)
**Title:** Those Who Are With Us
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a matrix of integers with $n$ rows and $m$ columns. The cell at the intersection of the $i$-th row and the $j$-th column contains the number $a_{ij}$.
You can perform the following operation exactly once:
Choose two numbers $1 \leq r \leq n$ and $1 \leq c \leq m$.
For all cells $(i, j)$ in the matrix such that $i = r$ or $j = c$, decrease $a_{ij}$ by one.

You need to find the minimal possible maximum value in the matrix $a$ after performing exactly one such operation.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \leq n \cdot m \leq 10^5$) — the number of rows and columns in the matrix.
The next $n$ lines of each test case describe the matrix $a$. The $i$-th line contains $m$ integers $a_{i1}, a_{i2}, \ldots, a_{im}$ ($1 \leq a_{ij} \leq 100$) — the elements in the $i$-th row of the matrix.
It is guaranteed that the sum of $n \cdot m$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the minimum maximum value in the matrix $a$ after performing exactly one operation.

Note
In the first three test cases, you can choose $r = 1$ and $c = 1$.
In the fourth test case, you can choose $r = 1$ and $c = 2$.
[img] In the fifth test case, you can choose $r = 2$ and $c = 3$.
[img] In the sixth test case, you can choose $r = 3$ and $c = 2$.


---

## 2123D (rating 1200)
**Title:** Binary String Battle
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are given a binary string $s$ of length $n$, and an integer $k$ ($1\leq k \lt n$).
Alice wins if she is able to transform all characters of $s$ into zeroes. If Alice is unable to win in a finite number of moves, then Bob wins.
Alice and Bob take turns, with Alice going first.
On Alice's turn, she may choose any subsequence$^{\text{∗}}$ of length $k$ in $s$, then set all characters in that subsequence to zero.
On Bob's turn, he may choose any substring$^{\text{†}}$ of length $k$ in $s$, then set all characters in that substring to one.

Note that Alice wins if the string consists of all zeros at any point during the game, including in between Alice's and Bob's turns.
Determine who wins with optimal play.
$^{\text{∗}}$A subsequence of a string $s$ is a set of characters in $s$. Note that these characters do not have to be adjacent.
$^{\text{†}}$A substring of a string $s$ is a contiguous group of characters in $s$. Note that these characters must be adjacent.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($2\leq n \leq 2\cdot 10^5$, $1\leq k \lt n$).
The second line of each test case contains a binary string $s$ of length $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output on a single line "Alice" if Alice wins with optimal play, and "Bob" if Bob wins with optimal play.
You can output the answer in any case (upper or lower). For example, the strings "aLiCe", "alice", "ALICE", and "alICE" will be recognized as "Alice".

Note
In the third sample, Alice can choose the subsequence consisting of $s_2$, turning $s$ into $000000$. Then she wins immediately.
In the fourth sample, it can be shown that there is no way for Alice to guarantee that she can turn $s$ into $0000$ within a finite number of moves.


---

## 2126D (rating 1200)
**Title:** This Is the Last Time
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $n$ casinos, numbered from $1$ to $n$. Each casino is described by three integers: $l_i$, $r_i$, and $real_i$ ($l_i \le real_i \le r_i$). You initially have $k$ coins.
You can play at casino $i$ only if the current number of coins $x$ satisfies $l_i \le x \le r_i$. After playing, your number of coins becomes $real_i$.
You can visit the casinos in any order and are not required to visit all of them. Each casino can be visited no more than once.
Your task is to find the maximum final number of coins you can obtain.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 10^5$, $0 \le k \le 10^9$) — the number of casinos and the initial number of coins.
This is followed by $n$ lines. In the $i$-th line, there are three integers $l_i$, $r_i$, $real_i$ ($0 \le l_i \le real_i \le r_i \le 10^9$) — the parameters of the $i$-th casino.
It is guaranteed that the sum of all $n$ across all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the maximum number of coins you can obtain after optimally choosing the order of visiting the casinos.

Note
In the first test case, you can first play at the $2$-nd casino. After that, you will have $2$ coins. Then you can play at the $1$-st casino, and the number of coins will increase to $3$. Finally, after playing at the $3$-rd casino, you will have $10$ coins — this is the maximum possible amount.
In the second test case, you have no money, so you cannot earn more.
In the fourth test case, it is beneficial to play at the $2$-nd casino right away and earn $4$ coins.


---

## 2128C (rating 1200)
**Title:** Leftmost Below
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Consider an array $a_1, \ldots, a_n$. Initially, $a_i = 0$ for every $i$.
You can do operations of the following form.
You choose an integer $x$ greater than $\min(a)$.
Then, $i$ is defined as the minimum index such that $a_i \lt x$. In other words, $i$ is the unique integer between $1$ and $n$ inclusive such that $a_i \lt x$ and $a_j \geq x$ for every $1 \leq j \leq i-1$.
Finally, $a_i$ is incremented by $x$.

For example, if $a = [6, 8, 2, 1]$ and you choose $x = 6$, then $i$ will be equal to $3$ (since $a_1 \geq 6$, $a_2 \geq 6$, and $a_3 \lt 6$) and $a$ will become $[6, 8, 8, 1]$.
You can do as many operations as you want. Can you reach a target array $b_1, \ldots, b_n$?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 200\,000$).
The second line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le 10^9$).
The sum of $n$ over all test cases does not exceed $200\,000$.

Output
For each test case, print YES if you can reach the target array and NO otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, we can do the following sequence of operations:
we choose $x=2$, $a$ becomes $[2, 0, 0, 0]$
we choose $x=2$, $a$ becomes $[2, 2, 0, 0]$
we choose $x=3$, $a$ becomes $[5, 2, 0, 0]$
we choose $x=4$, $a$ becomes $[5, 6, 0, 0]$
we choose $x=1$, $a$ becomes $[5, 6, 1, 0]$
we choose $x=1$, $a$ becomes $[5, 6, 1, 1]$

In the second test case, we can prove there is no way to reach $[3, 1, 2]$.


---

## 2134B (rating 1200)
**Title:** Add 0 or K
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of $n$ positive integers $a_1, a_2, \ldots, a_n$ and a positive integer $k$.
In one operation, you may add either $0$ or $k$ to each $a_i$, i.e., choose another array of $n$ integers $b_1, b_2, \ldots, b_n$ where each $b_i$ is either $0$ or $k$, and update $a_i$ to $a_i + b_i$ for $1 \le i \le n$. Note that you can choose different values for each element of the array $b$.
Your task is to perform at most $k$ such operations to make $\gcd(a_1, a_2, \ldots, a_n) \gt 1$ $^{\text{∗}}$. It can be proved that this is always possible.
Output the final array after the operations. You do not have to output the operations themselves.
$^{\text{∗}}$$\gcd(a_1, a_2, \ldots, a_n)$ denotes the greatest common divisor (GCD) of $a_1, a_2, \ldots, a_n$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 10^5$, $1 \leq k \leq 10^9$) — the length of the array $a$ and the given constant.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le 10^9$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output an array of $n$ integers in a new line — the final array after the operations. The integers in the output should be within the range from $1$ to $10^9 + k^2$.
If there are multiple valid outputs, you can output any of them.
Note that you do not have to minimize the number of operations.

Note
In the first test case, the output $[8,10,10]$ is valid because $\gcd(8, 10, 10) = 2 \gt 1$, and the array $[2, 7, 1]$ can be transformed into $[8, 10, 10]$ using at most $3$ operations. One possible sequence of operations is shown below:
Operation$b$Resulting $a$$1$$[3,0,3]$$[5,7,4]$$2$$[0,0,3]$$[5,7,7]$$3$$[3,3,3]$$[8,10,10]$ Other outputs like $[2, 10, 4]$, $[8, 16, 4]$, and $[5, 10, 10]$ are also considered valid.
In the second test case, the output $[7, 14, 21, 14]$ is valid because:
$\gcd(7, 14, 21, 14) = 7 \gt 1$.
Starting from $[2, 9, 16, 14]$, applying the operation with $b = [5, 5, 5, 0]$ yields $[7, 14, 21, 14]$, requiring no more than $5$ operations.


---

## 2134C (rating 1200)
**Title:** Even Larger
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

An array is called good if, for every subarray$^{\text{∗}}$ of length at least $2$, the sum of the elements at even indices (with respect to the original array) is greater than or equal to the sum of the elements at odd indices. Array indexing starts from $1$.
For example, the arrays $[3,8,4,4]$ and $[2,3,1,4,2]$ are good. The array $[0,2,4,1]$ is not because, in the subarray $[2,4,1]$, the elements at even indices in the original array are $2$ (index $2$) and $1$ (index $4$), while the only element at an odd index is $4$ (index $3$). Since $2 + 1 \lt 4$, the condition does not hold for this subarray.
You are given an array of $n$ non-negative integers $a_1,a_2,\ldots,a_n$. In one operation, you can decrease any element in the array by $1$, but all elements must remain non-negative. Your task is to find the minimum number of operations needed to make the array $a$ good. It can be proved that it is possible to make the array good using a finite number of operations.
$^{\text{∗}}$An array $b$ is a subarray of an array $a$ if $b$ can be obtained from $a$ by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ non-negative integers $a_1,a_2,\ldots,a_n$ ($0 \le a_i \le 10^9$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer in a new line — the minimum number of operations needed to make the array $a$ good.

Note
In the first test case, the array $a$ is already good, so the answer is $0$. Below are the checks for each subarray:
SubarrayEven Index SumOdd Index SumCondition met?$[3,8]$$8$$3$Yes$[8,4]$$8$$4$Yes$[4,4]$$4$$4$Yes$[3,8,4]$$8$$3+4=7$Yes$[8,4,4]$$8+4 = 12$$4$Yes$[3,8,4,4]$$8+4=12$$3 + 4 = 7$Yes In the second test case, the array $a$ is not good:
SubarrayEven Index SumOdd Index SumCondition met?$[0,2]$$2$$0$Yes$[2,3]$$2$$3$No$[3,5]$$5$$3$Yes$[0,2,3]$$2$$0+3=3$No$[2,3,5]$$2 + 5 = 7$$3$Yes$[0,2,3,5]$$2+5 = 7$$0+3 = 3$Yes However, if we perform an operation on index $3$, the array becomes $[0,2,2,5]$ and is good now:
SubarrayEven Index SumOdd Index SumCondition met?$[0,2]$$2$$0$Yes$[2,2]$$2$$2$Yes$[2,5]$$5$$2$Yes$[0,2,2]$$2$$0+2=2$Yes$[2,2,5]$$2 + 5 = 7$$2$Yes$[0,2,2,5]$$2+5 = 7$$0+2 = 2$Yes Therefore, the answer is $1$.


---

## 2135A (rating 1200)
**Title:** Against the Difference
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

We define that a block is an array where all elements in it are equal to the length of the array. For example, $[3, 3, 3]$, $[1]$, and $[4, 4, 4, 4]$ are blocks, while $[1, 1, 1]$ and $[2, 3, 3]$ are not.
An array is called neat if it can be obtained by the concatenation of an arbitrary number of blocks (possibly zero). Note that an empty array is always neat.
You are given an array $a$ consisting of $n$ integers. Find the length of its longest neat subsequence$^{\text{∗}}$.
$^{\text{∗}}$A sequence $c$ is a subsequence of a sequence $a$ if $c$ can be obtained from $a$ by the deletion of several (possibly, zero or all) element from arbitrary positions.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \le n \le 2\cdot 10^5$) — the length of $a$.
The second line contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le n$) — the elements of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output a single integer — the length of the longest neat subsequence of $a$.

Note
In the first test case, the whole array $[1]$ is neat because it is a block.
In the second test case, the whole array $[2, 2]$ is neat because it is a block.
In the third test case, the whole array $[2,2,1,1]$ is neat because it is the concatenation of three blocks: $[2,2]$, $[1]$, and $[1]$.
In the fourth test case, one of the longest neat subsequences of $a$ is $[1, 3, 3, 3, 1]$.
In the fifth test case, the longest neat subsequence of $a$ is the empty subsequence.


---

## 2137D (rating 1200)
**Title:** Replace with Occurrences
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a$, let $f(x)$ be the number of occurrences of $x$ in the array $a$. For example, when $a=[1,2,3,1,4]$, then $f(1)=2$ and $f(3)=1$.
You have an array $b$ of size $n$. Please determine if there is an array $a$ of size $n$ such that $f(a_i)=b_i$ for all $1 \leq i \leq n$. If there is one, construct it.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 2\cdot 10^5$).
The second line contains $n$ integers $b_1,b_2,\ldots,b_n$ ($1 \leq b_i \leq n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output $-1$ if there is no valid array $a$.
Otherwise, print the array $a$ of $n$ integers on a new line. The elements should satisfy $1 \leq a_i \leq n$.

Note
In the first test case, it can be shown that no array matches the requirement.
In the second test case, $4$, $5$, $6$ appear $1,2,3$ times respectively. Thus, the output array is correct as $f(4),f(5),f(5),f(6),f(6),f(6)$ are $1,2,2,3,3,3$ respectively.


---

## 2141B (rating 1200)
**Title:** Games
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are planning to play an online game together but haven't decided on which one yet. Alice has a list of $n$ games she enjoys: $a_1, a_2, \dots, a_n$. Bob, on the other hand, has a list of $m$ games he likes: $b_1, b_2, \dots, b_m$. They share at least one game in common between their lists.
To choose a game, they take turns suggesting games from their lists. Alice begins by suggesting one of her favorite games. If Bob likes it, they play that game. If not, Bob suggests one of his favorite games. If Alice likes it, they play that game. This alternating process continues, with Alice and Bob each suggesting games from their lists in turn, ensuring that no game is suggested more than once.
Your task is to calculate the maximum possible number of suggestions they will make while choosing which game to play.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 100$).
The second line contains $n$ integers $a_1 \lt a_2 \lt \cdots \lt a_n$ ($1 \le a_i \le 100$).
The third line contains $m$ integers $b_1 \lt b_2 \lt \cdots \lt b_m$ ($1 \le b_i \le 100$).
Arrays $a$ and $b$ contain at least one common integer.

Output
For each test case, print a single integer — the maximum possible number of suggestions they will make while choosing which game to play.

Note
In the first test case, the maximum number of suggestions is $3$. It is achieved as follows:
Alice suggests game $1$, but Bob does not like it;
Bob suggests game $5$, but Alice does not like it;
Alice suggests game $2$, which Bob likes, and they go to play that game.

In the second test case, Alice can only suggest game $5$, which Bob likes, so they will immediately go to play it.
In the third test case, the maximum number of suggestions is $4$. It is achieved as follows:
Alice suggests game $7$, but Bob does not like it;
Bob suggests game $6$, but Alice does not like it;
Alice suggests game $1$, but Bob does not like it;
Bob suggests game $4$, which Alice likes, and they go to play it.


---

## 2148E (rating 1200)
**Title:** Split
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Farmer John has an array $a$ containing $n$ positive integers and an integer $k$.
Let $a[l, r]$ be a subarray$^{\text{∗}}$ of $a$. He performs the following procedure to independently determine if subarray $a[l, r]$ is awesome:
Initially, FJ has $k$ empty multisets, numbered from $1$ to $k$.
Then, for each element $a_i$ ($1 \leq i \leq n$) in $a$: If $l\leq i\leq r$ (that is, $a_i$ is in the subarray $a[l, r]$), he places $a_i$ in multiset $1$,
Otherwise, he places $a_i$ into any multiset he wants (which may be multiset $1$).

Subarray $a[l, r]$ is awesome if there is some way for him to place elements such that, for every value $v$, all multisets contain the same number of elements with value $v$. In other words, he wants to make all multisets contain the exact same elements (ignoring ordering).

Output the number of awesome subarrays.
$^{\text{∗}}$For array $a$ of size $n$ and integers $1\leq l\leq r\leq n$, the subarray $a[l, r]$ denotes the array consisting of the elements $a_l, \ldots, a_r$, in order.

Input
The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($2 \leq k \le n \leq 2 \cdot 10^5$).
The following line contains $n$ space-separated integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each testcase, output one integer on a new line: the number of awesome subarrays.

Note
Test case 1: $n=3$, $a=[1,1,1]$.
For $k=2$, you cannot finish with the same number of $1$'s in both multisets, so no subarray works.
Test case 2: $n=4$, $a=[1,2,1,2]$.
For $k=2$, the final state must give each multiset exactly one $1$ and one $2$. Thus a valid subarray can contain at most one $1$ and at most one $2$.


---

## 2149D (rating 1200)
**Title:** A and B
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Given a string $s$ of length $n$, consisting only of the characters 'a' and 'b'.
In one operation, you can choose a position $i$ ($1 \le i \le n-1$) and swap the neighboring characters $s_i$ and $s_{i+1}$.
You need to perform the minimum number of operations to ensure that all characters of one type (either $a$ or $b$) are located strictly together, forming exactly one continuous block.
Characters of the other type can be positioned either before or after this block, forming two (possibly empty) blocks.
Examples of valid final forms:
'aaabbbaaa' — all 'b's are located together (one block), 'a's can be both before and after this block;
'bbbaaaaaabbb' — all 'a's together, 'b's are at the edges of the string;
'aaaaabbbb' or 'bbbbaaaaa' — both types of characters form one continuous block each.

You need to find the minimum number of described operations required to achieve the specified state.

Input
Each test consists of several test cases.
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the string $s$.
The second line contains the string $s$ of length $n$, consisting only of the characters 'a' and 'b'.
It is guaranteed that the sum of the values of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the minimum number of operations required for all characters of one of the two types to form a single continuous block.

Note
In the first test case, the initial string is 'abab':
by swapping the neighboring characters at positions $2$ and $3$, we get the string 'aabb';
or by swapping the characters at positions $1$ and $2$, we get the string 'baab'.

In both cases, exactly one operation is performed, after which all letters of one type form a single block, so the minimum number of operations is $1$.In the fifth input test case, the string consists of a single character 'b'. The single character already forms a continuous block, no swaps are needed, so the minimum number of operations is $0$.


---

## 2158B (rating 1200)
**Title:** Split
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a$ containing $2n$ integers. Let $f(b)$ denote the number of distinct elements with an odd number of occurrences in sequence $b$. You need to split the given array into two disjoint subsequences $p$ and $q$, each of size $n$, such that $f(p) + f(q)$ is maximized. Output the maximum value.
A sequence $a$ is a subsequence of a sequence $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) element from arbitrary positions.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line contains $2n$ integers $a_1,a_2,\ldots,a_{2n}$ ($1 \le a_i \le 2n$) — the elements of sequence $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print one line.
You have to print the maximum value of $f(p) + f(q)$ that can be achieved.

Note
For the first test case:
We can divide the array such that $p = [1, 3]$ and $q = [2, 4]$.
This way, $f(p) = 2$ and $f(q) = 2$ since both have two distinct elements with odd frequency.

For the second test case:
We can divide the array such that $p = [5, 5, 5]$ and $q = [5, 5, 5]$.
This way, $f(p) = 1$ and $f(q) = 1$.

For the fifth test case:
We can divide the array such that $p = [1, 2, 3, 4, 5, 6]$ and $q = [4, 1, 4, 1, 5, 4]$.
This way, $f(p) = 6$ and $f(q) = 2$.


---

## 2161C (rating 1200)
**Title:** Loyalty
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

No Loyalty No Royalty (c)

You are a customer in a store and want to buy $n$ items. Each item $i$ has a price $a_i$ such that $1 \leq a_i \leq X$, where $X$ is a loyalty factor.
Your loyalty level in the store is defined as $\lfloor {S \over X} \rfloor$, where $S$ is the total cost of items purchased so far. Initially, $S = 0$.
If you buy an item with price $p$ and your loyalty level increases as a result of this purchase, you earn $p$ bonus points.
Your task is to find the maximum number of bonus points you can earn by choosing an optimal order of purchase for the items.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 2 \cdot 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ ($1 \leq n \leq 10^5$) and $X$ ($1 \leq X \leq 10^9$) — the number of items and the loyalty factor.
The second line of each test case contains $n$ integers $a_1$, $a_2$, $\ldots$, $a_n$ ($1 \leq a_i \leq X$) — the prices of the items.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output two lines.
The first line should contain a single integer — the maximum number of bonus points that can be earned.
The second line should contain $n$ integers — the prices of the items in an order of purchase that maximizes the number of bonus points.
If there are several orders that maximize the number of bonus points, you can output any of them.

Note
In the first test case:
After buying the first item $S = 1$, loyalty level is 0;
After buying the second item $S = 3$, this increases loyalty level to $1$ and earns $2$ bonus points;
After buying the third item $S = 5$, this increases loyalty level to $2$ and earns $2$ bonus points;
After buying the fourth item $S = 7$, this increases loyalty level to $3$ and earns $2$ bonus points;
After buying the fifth item $S = 9$, this increases loyalty level to $4$ and earns $2$ bonus points;
After buying the sixth item $S = 11$, this increases loyalty level to $5$ and earns $2$ bonus points;
After buying the seventh item $S = 12$, this increases loyalty level to $6$ and earns $1$ bonus point;
After buying the eighth item $S = 13$;
After buying the ninth item $S = 14$, this increases loyalty level to $7$ and earns $1$ bonus point;
After buying the tenth item $S = 15$.

Overall we got $12$ bonus points.
In the second test case:
After buying the first four items $S = 8$, loyalty level is 0;
After buying the last item $S = 13$, this increases loyalty level to $1$ and earns $5$ bonus points.

In the third test case:
After buying the first eight items $S = 20$, loyalty level is 0;
After buying the ninth item $S = 30$, this increases loyalty level to $1$ and earns $10$ bonus points;
After buying the tenth item $S = 51$, this increases loyalty level to $2$ and earns $21$ bonus points;
After buying the eleventh item $S = 73$, this increases loyalty level to $3$ and earns $22$ bonus points.


---

## 2170B (rating 1200)
**Title:** Addition on a Segment
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You start with an integer array $a$, which initially consists of $n$ zeros. You have to perform the following action exactly $n$ times:
choose two integers $l$ and $r$ ($1 \le l \le r \le n$) and assign $a_{i} = a_{i} + 1$ for each $i$ such that $l \le i \le r$.

You are given an array $b$, consisting of $n$ integers. Your task is to choose such values $l$ and $r$ for each action that:
after all $n$ actions are performed, it's possible to reorder the elements in such a way that $a$ becomes equal to $b$;
the maximum value of $r - l + 1$ over all actions is as large as possible.

What's the maximum possible value of $r - l + 1$?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^{5}$) — the length of the array $b$.
The second line of each test case contains $n$ integers $b_{i}$ ($0 \le b_{i} \le n$) — the elements of the array $b$.
Additional constraints on the input:
there exists at least one way to choose $l$ and $r$ for each action and reorder the elements at the end so that $a$ becomes equal to $b$;
the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the answer to the problem.

Note
Consider the first test case. If the $n$ actions were as follows:
$l = 3$ and $r = 3$
$l = 1$ and $r = 3$
$l = 3$ and $r = 3$
$l = 3$ and $r = 3$
$l = 3$ and $r = 3$

The array $a = [1, 1, 5, 0, 0]$, so you can reorder the elements to make it equal to $[0, 5, 1, 0, 1]$. As can be seen in this case, the maximum value of $r - l + 1$ is $3$. It can be shown that this is the optimal answer.
In the second test case:
$l = 1$ and $r = 3$
$l = 2$ and $r = 3$
$l = 3$ and $r = 3$

The answer is $3$.


---

## 2172E (rating 1200)
**Title:** Number Maze
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

At the "Number Maze," a mysterious code master stands guard. He blocks the path and smiles, saying: "Brave adventurer, passing through this gate will not be easy! An ancient numeric code, capable of being rearranged into numerous combinations, is in the code master's possession. The traveler must choose two numeric codes from these combinations and show their $x$A$y$B result, or the gate will trap the traveler here forever!"
The rules of $x$A$y$B are as follows:
Each A indicates that a digit in both codes matches in both value and position.
Each B indicates that a digit in both codes matches in value but not position.

For example:
Codes ComparedResultExplanation5234 vs. 57891A0BOnly the digit $5$ matches in both value and position.5634 vs. 65890A2BDigits $5$ and $6$ match only in value but are in different positions.1847 vs. 61491A1BThe digit $4$ matches in both value and position, while the digit $1$ only matches in value. You are given a base numeric code $n$, which can be one of $\{12, 123, 1234\}$. Consider all possible permutations of the digits of $n$, sorted in ascending order. Let the $j$-th and $k$-th permutations (1-indexed) be the two numeric codes chosen by the traveler.
Your task is to compare these two permutations and determine their $x$A$y$B result, according to the rules above.

Input
Each test contains multiple test cases. The first line contains a single integer $t$, representing the number of tests the code master will conduct. The description of the test cases follows.
The only line of each test case contains three integers $n$, $j$, and $k$, representing the base numeric code and the indices of the two permutations to be compared, respectively.
$1\le t \le 1000$
$n \in \{12,123,1234\}$
Both $j$ and $k$ are valid indices of permutations of the digits of $n$.

Output
For each test case, output the result in the format $x$A$y$B, where $x$ and $y$ are integers.


---

## 2174A (rating 1200)
**Title:** Needle in a Haystack
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You got lucky to know the answer to all important questions in the world. This time, the answer is the string $s$, consisting of lowercase English letters only. You want to hide this string.
You have another string $t$ also consisting of lowercase English letters only. You need to shuffle the letters in $t$ so that the string $s$ appears at least once in $t$ as a subsequence$^{\text{∗}}$. Among all possible reorderings of $t$ containing $s$ as a subsequence, find the lexicographically smallest$^{\text{†}}$ one.
$^{\text{∗}}$A sequence $a$ is a subsequence of a sequence $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) element from arbitrary positions.
$^{\text{†}}$A string $a$ is lexicographically smaller than string $b$ if and only if one of the following holds:
$a$ is a prefix of $b$, but $a \ne b$; or
in the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $T$ ($1 \le T \le 10^4$). The description of the test cases follows.
The first line of each test case contains the string $s$ ($1 \le |s| \le 10^5$), where $|s|$ is the length of the string $s$.
The second line of each test case contains the string $t$ ($|s| \le |t| \le 10^5$).
Both strings consist of lowercase English letters only.
The sum of $|t|$ over all test cases does not exceed $10^5$.

Output
For each test case, print a single string: the lexicographically smallest reordering of letters in the string $t$ that contains $s$ as a subsequence. If no such string exists, print "Impossible" instead.

Note
In the first test case, $\mathtt{abc}\,\mathtt{dcbe}\,\mathtt{ef}$ contains $\mathtt{dcbe}$.
In the second test case, $\mathtt{aaaaa}\,\mathtt{baba}\,\mathtt{bcc}\,\mathtt{dab}$ also contains $\mathtt{babadab}$.
It can be proven that these are the lexicographically smallest strings satisfying the given condition.
In the third test case, no rearrangement of letters in $t$ contains $s$.


---

## 2178C (rating 1200)
**Title:** First or Second
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ children standing in a line, where the niceness of the $i$-th child is $a_i$. Santa is deciding which children belong on the nice list and which belong on the naughty list.
An integer $X$ is initially set to $0$. Santa will perform the following operation exactly $n-1$ times:
Choose the first or second child in line and remove them from the line.
Let $w$ be the niceness of the chosen child. If the first child was chosen, add them to the nice list and add $w$ to $X$.
If the second child was chosen, add them to the naughty list and subtract $w$ from $X$.

Note that after all operations, exactly one child remains unassigned to a list.
Determine the maximum possible value of $X$ that Santa can obtain after all $n-1$ operations.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2\le n\le 2\cdot 10^5$) — the number of children.
The second line contains $n$ integers $a_1,a_2,\ldots,a_n$ ($-10^9\le a_i\le 10^9$) — the niceness of each child.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10 ^ 5$.

Output
For each test case, print a single integer — the maximum possible value of $X$ that Santa can obtain after all $n-1$ operations.

Note
In the first test case, Santa will perform exactly one operation. If he chooses the first child, he will add $a_1=2$ to $X$ to get $X=2$; if he chooses the second child, he will subtract $a_2=-3$ from $X$ to get $X=3$. Thus, the answer is $3$.
In the second test case, it is optimal to select the first child in all three operations. The value of $X$ will be $1+4+3=8$.
In the third test case, below is an optimal sequence of operations:
#TypeNiceness of remaining children$X$ after operation0—$[-4, 2, 3, -6]$$0$1First$[2, 3, -6]$$-4$2First$[3, -6]$$-2$3Second$[3]$$4$ In the fourth test case, below is an optimal sequence of operations:
#TypeNiceness of remaining children$X$ after operation0—$[-2, -3, 4, 10, -9]$$0$1Second$[-2, 4, 10, -9]$$3$2First$[4, 10, -9]$$1$3First$[10, -9]$$5$4First$[-9]$$15$


---

## 2181H (rating 1200)
**Title:** Honey Cake
*time limit: 3 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

Hannah and Henry are going to host a party for $n$ people, including themselves.
They bought a honey cake of size $w \times h \times d$ inches for the party, and want to split it into $n$ equal pieces.
The honey cake can be cut parallel to any of its faces. To make cuts precise, each edge of length $w$ is cut into the same number of equal parts, each having integer length; similarly for edges of lengths $h$ and $d$.
Given the dimensions of the honey cake, determine whether it is possible to cut it into $n$ equal pieces, and if so, how.

Input
The first line of input contains three integers: $w$, $h$, and $d$, the dimensions of the honey cake in inches ($1 \le w, h, d \le 10^9$).
The second line contains a single integer $n$ ($1 \le n \le 10^9$).

Output
Output three integers $w_c$, $h_c$, $d_c$, the number of cuts to be made along each of the dimensions $w$, $h$, and $d$, respectively, if it is possible to cut the cake, or a single integer $-1$ otherwise. Note that making zero cuts along a dimension is allowed, too.

Note
In the first example, the cake will be cut into $5 \cdot 4 \cdot 2 = 40$ pieces of size $2 \times 5 \times 3$ inches.
[img]


---

## 2182C (rating 1200)
**Title:** Production of Snowmen
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

To create a truly festive atmosphere, Santa's helpers have opened a factory for producing snowmen!
Each snowman consists of three snowballs — a head, a torso, and legs. For the snowman to be stable, the ball forming the legs must be strictly larger than the ball forming the torso; in turn, the ball forming the torso must be strictly larger than the ball forming the head. Formally, if we denote the sizes of the head, torso, and legs as $a, b, c$ respectively, the snowman will be stable if and only if $a \lt b \lt c$.
At the snowman production factory, there are three conveyors, each containing $n$ snowballs. The first conveyor contains balls of sizes $a_1, a_2, \dots, a_n$; the second contains balls of sizes $b_1, b_2, \dots, b_n$; the third contains balls of sizes $c_1, c_2, \dots, c_n$. The conveyors are cyclic; in other words, after the element numbered $n$, the element numbered $1$ follows again, and we can consider that the ball numbered $i$ and the ball numbered $i+n$ (as well as the ball numbered $i+2n$, $i+3n$, and so on) are the same ball.
To produce snowmen, it is necessary to specify three parameters $i, j, k$ ($1 \le i, j, k \le n$), indicating which balls on each conveyor the production starts from. After that, the snowmen will be assembled from the balls as follows:
the first snowman will have a head of size $a_i$, a torso of size $b_j$, and legs of size $c_k$;
the second snowman will have a head of size $a_{i+1}$, a torso of size $b_{j+1}$, and legs of size $c_{k+1}$;
and so on;
the $n$-th (last) snowman will have a head of size $a_{i+n-1}$, a torso of size $b_{j+n-1}$, and legs of size $c_{k+n-1}$.

The parameters $i, j, k$ must be chosen in such a way that all $n$ snowmen are stable. Your task is to count the number of suitable combinations of parameters.

Input
The first line contains one integer $t$ ($1 \le t \le 5000$) — the number of test cases.
Each test case consists of four lines:
the first line contains one integer $n$ ($1 \le n \le 5000$);
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 3n$);
the third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 3n$);
the fourth line contains $n$ integers $c_1, c_2, \dots, c_n$ ($1 \le c_i \le 3n$).

Additional constraint on the input: the sum of $n$ across all test cases does not exceed $5000$.

Output
For each test case, output one integer — the number of combinations of parameters $i, j, k$ for which all $n$ snowmen will be stable.

Note
In the first example, suitable sets of parameters $i, j, k$ are as follows:
$i = 1, j = 1, k = 2$: then the snowmen will be $(1, 3, 4)$ and $(2, 4, 5)$;
$i = 1, j = 2, k = 1$: then the snowmen will be $(1, 4, 5)$ and $(2, 3, 4)$;
$i = 2, j = 1, k = 2$: then the snowmen will be $(2, 3, 4)$ and $(1, 4, 5)$;
$i = 2, j = 2, k = 1$: then the snowmen will be $(2, 4, 5)$ and $(1, 3, 4)$.

In the second example, all combinations of parameters are suitable.
In the third example, for any combination of parameters, a snowman with a head size of $2$ and a torso size of $2$ will be produced, which is not stable.


---

## 2189B (rating 1200)
**Title:** The Curse of the Frog
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

On an infinite number line, at point $0$, sits a frog. After many years of meditation, the frog has mastered $n$ unique types of magical jumps. The $i$-th type of jump allows it to jump forward by no more than $a_i$ units. In other words, if it was at integer point $k$, after the jump it can land at any integer point from $k$ to $k+a_i$.
But magic always comes with a price; it has been cursed. Before each $b_i$-th attempt (before $b_i$-th, $2b_i$-th, $3b_i$-th etc. attempt among the jumps of type $i$) to use the $i$-th type of jump, the frog rolls back $c_i$ units! In other words, if it was at point $k$, it will first find itself at point $k-c_i$, and after the jump, it can land at any integer point from $k-c_i$ to $k-c_i+a_i$.
The frog's goal is to reach the point with the number $x$, using jumps while minimizing the number of rollbacks. Help the frog — find the minimum number of rollbacks it will have to endure on its way to the goal, or determine that it cannot reach point $x$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
In the first line of each test case, there are $2$ integers $n$ and $x$ ($1 \leq n \leq 10^5$, $1 \leq x \leq 10^{18}$) — the number of types of jumps the frog can make and its final target.
In the following $n$ lines, the description of the jump types is provided; the $i$-th line contains $3$ integers $a_i$, $b_i$, and $c_i$ ($1 \leq a_i, b_i, c_i \leq 10^6$).
It is guaranteed that the sum of $n$ across all test cases does not exceed $10^5$.

Output
For each test case, if the frog can reach point $x$, find the smallest number of rollbacks it must endure to do so. If it cannot reach point $x$, output $-1$.

Note
In the first test case, the frog can jump forward by $1$ unit and will end up at point $1$. Thus, the answer is $0$.
In the third test case, it can be shown that the frog cannot reach point $4$.
In the fourth test case, the frog can reach point $8$, for example, as follows: jump using the $1$-st type by $12$, jump using the $4$-th type by $1$, and jump using the $2$-nd type by $10$. Then it will sequentially be at the following points $0 \rightarrow \text{(rollback)} -11 \rightarrow 1 \rightarrow 2 \rightarrow \text{(rollback)} -2 \rightarrow 8$.
In the sixth test case, the frog can reach point $10$, for example, as follows: jump $6$ times by $2$ and $1$ time by $1$. Then it will sequentially be at the following points $0 \rightarrow 2 \rightarrow \text{(rollback)} 1 \rightarrow 3 \rightarrow 5 \rightarrow \text{(rollback)} 4 \rightarrow 6 \rightarrow 8 \rightarrow \text{(rollback)} 7 \rightarrow 9 \rightarrow 10$.


---

## 2190A (rating 1200)
**Title:** Sorting Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob play a game on a binary string $s$ of length $n$ (a string consisting only of characters $\mathtt{0}$ and $\mathtt{1}$). Alice moves first, and the players take alternate turns.
In one turn, a player chooses a sequence of indices $i_1, i_2, \ldots, i_m$ ($1 \le i_1 \lt i_2 \lt \ldots \lt i_m \le n$) such that the characters at these positions form a non-increasing sequence (that is, $s_{i_1} \ge s_{i_2} \ge \ldots \ge s_{i_m}$). The player then rearranges the characters at these positions to be sorted in non-decreasing order.
Formally, let the chosen characters consist of $z$ zeros and $o$ ones (where $z + o = m$). The move replaces the characters at positions $i_1, i_2, \ldots, i_m$ with a sequence of $z$ zeros followed by $o$ ones. A move is valid if and only if it strictly modifies the string $s$ (which implies $z \ge 1$ and $o \ge 1$).
The player who cannot make a valid move loses.
Assuming both players play optimally, determine the winner. If Alice wins, output a valid first move that is part of a winning strategy.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case consists of a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the string $s$.
The second line of each test case contains a binary string $s$ of length $n$ consisting of only characters $\mathtt{0}$ and $\mathtt{1}$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one or three lines:
If Bob wins with optimal play, print a single line containing "Bob".
Otherwise, print three lines. On the first line print "Alice". On the second line print an integer $m$ ($2 \le m \le n$), and on the third line print $m$ distinct integers $i_1, i_2, \ldots, i_m$ ($1 \le i_1 \lt i_2 \lt \ldots \lt i_m \le n$) — the indices chosen for Alice's first move.

The sequence of indices you print must form a valid move according to the rules described in the statement. The indices must be printed in increasing order. If there are multiple winning moves, you may output any of them.

Note
In the first example, there is no way to make a move after which $s$ will change, so Bob wins immediately.
In the third example, Alice can choose a subsequence $[1, 2]$ and sort it, after which $s$ will turn into $\mathtt{011}$. After that, Bob can't make a move, so Alice wins.


---

## 2196A (rating 1200)
**Title:** Game with a Fraction
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob have two integers $p$ and $q$, and they are playing a game with these numbers. The players take turns, with Alice going first. On their turn, a player can do one of two actions:
decrease $p$ by one (this action is possible if $p \gt 0$);
decrease $q$ by one (this action is possible if $q \gt 1$).

The game ends when $p = 0$ and $q = 1$.
Bob wins if at any point during the game the fraction $\frac{p}{q}$ is equal to in value the fraction $\frac{2}{3}$. Otherwise, Alice wins.
Given the initial values of $p$ and $q$, determine the winner of the game if both players play optimally.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
Each input case consists of a single line containing two integers $p$ and $q$ ($1 \le p, q \le 10^{18}$).

Output
For each input case, output:
"Alice" if Alice wins;
"Bob" if Bob wins.

Note
In the first input case, the fraction is already equal to $\frac{2}{3}$ by value, so Bob wins.
In the second input case, one possible sequence of the game is as follows:
initially $p = 10, q = 14$;
after Alice's turn $p = 9, q = 14$;
after Bob's turn $p = 9, q = 13$;
after Alice's turn $p = 9, q = 12$;
after Bob's turn $p = 8, q = 12$.

Bob wins, as $\frac{8}{12}$ is equal to $\frac{2}{3}$. It can be shown that in this example, with optimal play from both players, Bob always wins.
For the third input case, Alice's optimal strategy will be to decrease $q$ as long as possible. In this case, the game will end in favor of Alice regardless of Bob's actions.


---

## 2202B (rating 1200)
**Title:** ABAB Construction
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is a string $T$ of length $n$, such that $T_i=$ 'a' for all odd $i$ and $T_i=$ 'b' for all even $i$.
One day, Bob generated a string $S$ with the following algorithm.
Initialize $S$ to the empty string.
Remove either the first letter or the last letter from $T$, and append it to $S$.
If $T$ is empty, terminate and return the string $S$. Otherwise, go back to the second step.

Then, Bob wrote down the generated string $S$ on a note and forgot about it for a few years. The note was worn out when Bob found it, and someone might have secretly changed some letters. Of course, Bob wants to know if someone did alter the string!
You are given a string $X$ of length $n$, which consists of 'a', 'b', and '?'.
Please determine if there exists a string $A$ which satisfies the following conditions:
$|A|=n$;
$A_i$ is either 'a' or 'b' for all $1 \le i \le n$;
$A_i=X_i$ for all $1 \le i \le n$ such that $X_i$ is not '?';
The string $A$ can be generated from the algorithm described above.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 200\,000$).
The second line of each test case contains a string $X$ of length $n$, consisting of 'a', 'b', and '?'.
It is guaranteed that the sum of $n$ over all test cases does not exceed $200\,000$.

Output
If there is a string $A$ that satisfies all conditions, output "YES" on a separate line.
If there is no string $A$ that satisfies all conditions, output "NO" on a separate line.
You can output the answer in any case. For example, the strings "yEs", "yes", "Yes" will also be recognized as positive responses.

Note
For the second test case, the string "baaba" cannot be generated by the algorithm described above.
For the third test case, the string "abaab" can be generated by the algorithm described above:
Initially, $T$ is "ababa" and $S$ is empty.
Remove the first letter from $T$. $T$ becomes "baba" and $S$ becomes "a".
Remove the first letter from $T$. $T$ becomes "aba" and $S$ becomes "ab".
Remove the last letter from $T$. $T$ becomes "ab" and $S$ becomes "aba".
Remove the first letter from $T$. $T$ becomes "b" and $S$ becomes "abaa".
Remove the last letter from $T$. $T$ becomes empty and $S$ becomes "abaab".


---

## 2210C1 (rating 1200)
**Title:** A Simple GCD Problem (Easy Version)
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The difference between the versions is that in this version, $1 \leq n \leq 2 \cdot 10^{5}$ and $b_i = a_i$ for $1 \leq i \leq n$. Note that a solution for one version does not necessarily solve the other version. You can hack only if you solved all versions of this problem.
You are given two arrays $a$ and $b$ of length $n$.
For each index $i$ ($1 \le i \le n$) of array $a$, you can perform the following operation at most once:
choose an arbitrary integer $m$ ($\mathbf{m \neq a_i}$) such that $1 \leq m \le b_i$, and set $a_i := m$.

Let the array after performing all the operations be $a'$. You can only perform operations in such a way that the following condition holds:
for all $1\leq l \lt r\leq n$, $\operatorname{gcd}(a_l,a_{l+1},\ldots,{a_r})=\operatorname{gcd}(a'_l,a'_{l+1},\ldots,a'_r).$

Here, $\gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.
You have to determine the maximum number of operations that can be performed while ensuring that the condition remains satisfied.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \leq n \leq 2\cdot 10^5$) — the length of $a$.
The following line of each test case contains $n$ space-separated integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
The next line of each test case contains $n$ space-separated integers $b_1, b_2, \ldots, b_n$ ($\color{red}{b_i = a_i}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot10^5$.

Output
For each test case, output the maximum number of operations that can be done on a newline.

Note
For the first test case, the GCD of all subarrays is $1$. Hence, we can perform $6$ operations and change the array to $a' = [1, 1, 1, 1, 1, 1, 1]$. It can be shown that the maximum number of operations that can be performed in this case is $6$.
For the second test case, note that all the values are equal, and reducing any value causes the GCD of subarrays to decrease. Hence, $0$ operations can be performed.
For the third test case, it can be shown that at most $2$ operations can be performed.


---

## 2218E (rating 1200)
**Title:** The 67th XOR Problem
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The PMOI wasn't even that awful - word on the street was that the problems were decent, and even (heaven forbid) enjoyable! To Macaque's dismay, however, three unruly participants (Cloud, ChatGBT and Grook) started cheating using their perfect memory of the OEIS. What utter rapscallions! Suddenly, Macaque had to act fast, and devise a problem that these three could not feasibly cheat on. You, demoted from the rank of his companion to his wretched slave, have been enlisted to test.
You are given an array $a$, initially containing $n$ non-negative integers.
You perform the following operation exactly $n-1$ times:
Select an index $i$ of $a$ ($1 \leq i \leq |a|$, where $|a|$ denotes the current length of $a$). Let $x = a_i$.
Set $a_j = a_j \oplus x$ for all $1 \leq j \leq |a|$, where $\oplus$ denotes the bitwise XOR operation.
Remove $a_i$ from the array.

It can be shown that after $n-1$ operations, exactly one element remains in the array. Your task is to determine the maximum possible value of this final remaining element if you perform the operations optimally.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 3105$) — the initial length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3105$.

Output
For each test case, output a single integer — the maximum possible value of the final element.

Note
In the second test case, the array is $[1, 2, 3]$. One optimal sequence of operations is:
Select the element $3$. Remove it. The remaining elements become $[1 \oplus 3, 2 \oplus 3] = [2, 1]$.
Select the element $2$. Remove it. The remaining element becomes $[1 \oplus 2] = [3]$.

The final value is $3$.


---

## 2220B (rating 1200)
**Title:** OIE Excursion
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Hector is on an excursion with the Spanish Olympiad in Informatics, visiting A Coruña, but he is desperate to sneak away to meet his friends Gustavo, Esomer, and Dani. To do so, he must cross a path guarded by $n$ volunteers standing in a row, numbered from $1$ to $n$; the $i$-th volunteer watches over position $i$.
Each volunteer has an internal timer. Initially (at second $0$), the $i$-th volunteer's timer has a value $a_i$. Every second, all timers increase by $1$. Once a timer reaches $m$, it wraps around to $0$. Specifically, at second $x$, the $i$-th volunteer's timer shows the value $(a_i + x) \pmod m$.
The $i$-th volunteer is only watching over position $i$ when their timer is exactly $0$. At any other time, they are distracted and will not notice Hector.
Hector starts at position $0$, to the left of all volunteers. To escape, he must reach position $n+1$. In the end of each second, Hector can choose to stay in his current position, move one position to the left, or move one position to the right. Note that Hector can't go to the left of position $0$.
Hector is caught if and only if, at the beginning of a second, he is at position $i$ ($1 \le i \le n$) and the $i$-th volunteer's timer is $0$.
Determine whether there exists a strategy for Hector to pass all volunteers and escape without being caught.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
Each test case consists of two lines:
The first line contains two integers $n$ and $m$ ($2 \le n \le 2 \cdot 10^5$, $2 \le m \le 10^9$) — the number of volunteers and the cycle length of the timers.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \lt m$), where $a_i$ represents the initial value of the $i$-th volunteer's timer at $t=0$.

It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a line containing either "YES" or "NO", representing whether Hector can escape. You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
Case 1: Hector can move right every second without waiting or moving left and escape, because there is no $i$ such that $(a_i + i) \pmod m = 0$.

Case 2: One possible strategy is to wait for one second at the starting position and then move right every second without further waiting or moving left.


---

## 2224B (rating 1200)
**Title:** Zhily and Mex and Max
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Deeper in the wilderness, Zhily and Jily discovered a mysterious sequence of numbers. Each prefix of the sequence has an important characteristic value, known as the mex and the max. By rearranging the sequence, it can generate a special kind of magic.
You are given an array $a$ of $n$ non-negative integers. You can rearrange it arbitrarily.
Find the maximum possible value of the sum of the MEX$^{\text{∗}}$ and the maximum value over all prefixes. Formally, you need to maximize the following expression: $\sum\limits_{i=1}^n (\operatorname{mex}(a_1,a_2,\cdots,a_i)+\max(a_1,a_2,\cdots,a_i))$.
$^{\text{∗}}$The minimum excluded (MEX) of a collection of integers $c_1, c_2, \ldots, c_k$ is defined as the smallest non-negative integer $x$ which does not occur in the collection $c$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2\cdot 10^5$) — the length of the array $a$.
The second line contains $n$ integers $a_1,a_2,\cdots,a_n$ ($0\leq a_i \leq 10^9$) — the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output the maximum sum on a new line.

Note
In the first test case, no matter how you rearrange $a$, the MEX and the maximum value for each prefix will always be $1$ and $0$, respectively.
In the third test case, you can rearrange $a$ into $[0,1,1,1,1]$, so that $\sum\limits_{i=1}^n (\operatorname{mex}(a_1,a_2,\cdots,a_i)+\max(a_1,a_2,\cdots,a_i))=(1+0)+(2+1)+(2+1)+(2+1)+(2+1)=13$. It can be shown that this is the optimal solution.


---

## 2227D (rating 1200)
**Title:** Palindromex
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yousef has given you an array $a$ of $2n$ integers. Every integer $x \in [0, n - 1]$ appears exactly twice in the array.
Your task is to find a subarray $a_l, a_{l + 1}, \dots, a_r$ that is a palindrome$^{\text{∗}}$ such that its $\operatorname{mex}(a_l, a_{l + 1}, \dots, a_r)$$^{\text{†}}$ is maximized. Output this maximum possible value.
$^{\text{∗}}$A palindrome is a string that reads the same backward as forward, for example, strings "z", "aaa", "aba", "abccba" are palindromes, but strings "codeforces", "reality", "ab" are not.
$^{\text{†}}$The $\operatorname{mex}$ (minimum excludant) of an array of integers is defined as the smallest non-negative integer which does not occur in the array. For example:
The $\operatorname{mex}$ of $[2,2,1]$ is $0$, because $0$ does not belong to the array.
The $\operatorname{mex}$ of $[3,1,0,1]$ is $2$, because $0$ and $1$ belong to the array, but $2$ does not.
The $\operatorname{mex}$ of $[0,3,1,2]$ is $4$, because $0$, $1$, $2$ and $3$ belong to the array, but $4$ does not.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$).
The second line of each test case contains $2n$ integers $a_1, a_2, \dots, a_{2n}$ ($0 \le a_i \le n-1$). It is guaranteed that every integer in the range $[0, n-1]$ appears exactly twice.
It is guaranteed that the sum of $2n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the maximum $\operatorname{mex}$ of any palindromic subarray.

Note
In the first test case, the only optimal subarray to choose is $a[1, 8] = [1, 2, 0, 3, 3, 0, 2, 1]$, which is palindromic and has a $\operatorname{mex}$ of $4$.
In the second test case, one of the optimal subarrays to choose is $a[2, 4] = [1, 0, 1]$, which is palindromic and has a $\operatorname{mex}$ of $2$.
In the third test case, we can choose $a[3, 3] = [0]$, which is palindromic and has a $\operatorname{mex}$ of $1$. No other palindromic subarray has a $\operatorname{mex}$ greater than $1$.


---

## 2234C (rating 1200)
**Title:** Vessels, Heights and Two Versions (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The difference between the versions is that in this version, constraints on $n$ and on the number of test cases are smaller. You can hack only if you solved all versions of this problem.
There are $n$ communicating vessels of infinite height arranged in a circle. The base area of each vessel is $1$ cm$^2$, and between the $i$-th vessel and the $(i \bmod n) + 1$-th vessel there is a connection of negligible volume at height $h_i$ cm. For each vessel $i$, find the maximum total volume of water in cm$^3$ that can be placed in these vessels under the condition that the $i$-th vessel remains empty.
Formally, you are given an array $h_1, h_2, \ldots, h_n$. A cyclic array of non-negative integers $w_1, w_2, \ldots, w_n$ is called good if the following holds:
For every $i$ from $1$ to $n$, if $\max(w_i, w_{i \bmod n + 1}) \gt h_i$, then $w_i = w_{i \bmod n + 1}$. In other words, if the maximum of two neighboring elements of the array $w$ exceeds the corresponding element of the array $h$, then these two neighboring elements of the array $w$ must be equal.

For each $i$ from $1$ to $n$, output the maximum possible sum $w_1 + w_2 + \ldots + w_n$ among all good arrays $w_1, w_2, \ldots, w_n$, under the condition that $w_i = 0$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($3 \le n \le 3000$) — the number of vessels.
The second line of each test case contains $n$ integers $h_1, h_2, \ldots, h_n$ ($1 \le h_i \le 10^9$) — the heights of the partitions between the vessels.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3000$.

Output
For each test case, output $n$ integers — the $l$-th integer means the maximum total volume of water in cm$^3$ in the vessels under the condition that the $l$-th vessel remains empty.

Note
Consider the first test case.
To keep vessel $1$ empty, one good array is $w = [0, 1, 2, 3]$, with a total of $6$ cm$^3$ of water.
To keep vessel $2$ empty, one good array is $w = [1, 0, 2, 3]$, with a total of $6$ cm$^3$ of water.
To keep vessel $3$ empty, one good array is $w = [2, 2, 0, 3]$, with a total of $7$ cm$^3$ of water.
To keep vessel $4$ empty, one good array is $w = [3, 3, 3, 0]$, with a total of $9$ cm$^3$ of water.

For example, the array $w = [2, 2, 0, 4]$ is not good, because $\max(w_3, w_4) \gt h_3$, and therefore $w_3 = w_4$ must hold.
It can be shown that each of the arrays above has the maximum possible sum among all suitable options.

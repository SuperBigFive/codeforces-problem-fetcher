# Codeforces Rating 1400 题目集

共 455 题



---

## 8B (rating 1400)
**Title:** Obsession with Robots
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

The whole world got obsessed with robots,and to keep pace with the progress, great Berland's programmer Draude decided to build his own robot. He was working hard at the robot. He taught it to walk the shortest path from one point to another, to record all its movements, but like in many Draude's programs, there was a bug — the robot didn't always walk the shortest path. Fortunately, the robot recorded its own movements correctly. Now Draude wants to find out when his robot functions wrong. Heh, if Draude only remembered the map of the field, where he tested the robot, he would easily say if the robot walked in the right direction or not. But the field map was lost never to be found, that's why he asks you to find out if there exist at least one map, where the path recorded by the robot is the shortest.
The map is an infinite checkered field, where each square is either empty, or contains an obstruction. It is also known that the robot never tries to run into the obstruction. By the recorded robot's movements find out if there exist at least one such map, that it is possible to choose for the robot a starting square (the starting square should be empty) such that when the robot moves from this square its movements coincide with the recorded ones (the robot doesn't run into anything, moving along empty squares only), and the path from the starting square to the end one is the shortest.
In one movement the robot can move into the square (providing there are no obstrutions in this square) that has common sides with the square the robot is currently in.

Input
The first line of the input file contains the recording of the robot's movements. This recording is a non-empty string, consisting of uppercase Latin letters L, R, U and D, standing for movements left, right, up and down respectively. The length of the string does not exceed 100.

Output
In the first line output the only word OK (if the above described map exists), or BUG (if such a map does not exist).


---

## 19A (rating 1400)
**Title:** World Football Cup
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

Everyone knows that 2010 FIFA World Cup is being held in South Africa now. By the decision of BFA (Berland's Football Association) next World Cup will be held in Berland. BFA took the decision to change some World Cup regulations:
the final tournament features n teams (n is always even)
the first n / 2 teams (according to the standings) come through to the knockout stage
the standings are made on the following principle: for a victory a team gets 3 points, for a draw — 1 point, for a defeat — 0 points. In the first place, teams are ordered in the standings in decreasing order of their points; in the second place — in decreasing order of the difference between scored and missed goals; in the third place — in the decreasing order of scored goals
it's written in Berland's Constitution that the previous regulation helps to order the teams without ambiguity.

You are asked to write a program that, by the given list of the competing teams and the results of all the matches, will find the list of teams that managed to get through to the knockout stage.

Input
The first input line contains the only integer n (1 ≤ n ≤ 50) — amount of the teams, taking part in the final tournament of World Cup. The following n lines contain the names of these teams, a name is a string of lower-case and upper-case Latin letters, its length doesn't exceed 30 characters. The following n·(n - 1) / 2 lines describe the held matches in the format name1-name2 num1:num2, where name1, name2 — names of the teams; num1, num2 (0 ≤ num1, num2 ≤ 100) — amount of the goals, scored by the corresponding teams. Accuracy of the descriptions is guaranteed: there are no two team names coinciding accurate to the letters' case; there is no match, where a team plays with itself; each match is met in the descriptions only once.

Output
Output n / 2 lines — names of the teams, which managed to get through to the knockout stage in lexicographical order. Output each name in a separate line. No odd characters (including spaces) are allowed. It's guaranteed that the described regulations help to order the teams without ambiguity.


---

## 24A (rating 1400)
**Title:** Ring road
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Nowadays the one-way traffic is introduced all over the world in order to improve driving safety and reduce traffic jams. The government of Berland decided to keep up with new trends. Formerly all n cities of Berland were connected by n two-way roads in the ring, i. e. each city was connected directly to exactly two other cities, and from each city it was possible to get to any other city. Government of Berland introduced one-way traffic on all n roads, but it soon became clear that it's impossible to get from some of the cities to some others. Now for each road is known in which direction the traffic is directed at it, and the cost of redirecting the traffic. What is the smallest amount of money the government should spend on the redirecting of roads so that from every city you can get to any other?

Input
The first line contains integer n (3 ≤ n ≤ 100) — amount of cities (and roads) in Berland. Next n lines contain description of roads. Each road is described by three integers a_i, b_i, c_i (1 ≤ a_i, b_i ≤ n, a_i ≠ b_i, 1 ≤ c_i ≤ 100) — road is directed from city a_i to city b_i, redirecting the traffic costs c_i.

Output
Output single integer — the smallest amount of money the government should spend on the redirecting of roads so that from every city you can get to any other.


---

## 26B (rating 1400)
**Title:** Regular Bracket Sequence
*time limit: 5 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A bracket sequence is called regular if it is possible to obtain correct arithmetic expression by inserting characters «+» and «1» into this sequence. For example, sequences «(())()», «()» and «(()(()))» are regular, while «)(», «(()» and «(()))(» are not.
One day Johnny got bracket sequence. He decided to remove some of the brackets from it in order to obtain a regular bracket sequence. What is the maximum length of a regular bracket sequence which can be obtained?

Input
Input consists of a single line with non-empty string of «(» and «)» characters. Its length does not exceed 10^(6).

Output
Output the maximum possible length of a regular bracket sequence.


---

## 30A (rating 1400)
**Title:** Accounting
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A long time ago in some far country lived king Copa. After the recent king's reform, he got so large powers that started to keep the books by himself.
The total income A of his kingdom during 0-th year is known, as well as the total income B during n-th year (these numbers can be negative — it means that there was a loss in the correspondent year).
King wants to show financial stability. To do this, he needs to find common coefficient X — the coefficient of income growth during one year. This coefficient should satisfy the equation:
A·X^(n) = B.Surely, the king is not going to do this job by himself, and demands you to find such number X.
It is necessary to point out that the fractional numbers are not used in kingdom's economy. That's why all input numbers as well as coefficient X must be integers. The number X may be zero or negative.

Input
The input contains three integers A, B, n (|A|, |B| ≤ 1000, 1 ≤ n ≤ 10).

Output
Output the required integer coefficient X, or «No solution», if such a coefficient does not exist or it is fractional. If there are several possible solutions, output any of them.


---

## 38C (rating 1400)
**Title:** Blinds
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The blinds are known to consist of opaque horizontal stripes that can be rotated thus regulating the amount of light flowing in the room. There are n blind stripes with the width of 1 in the factory warehouse for blind production. The problem is that all of them are spare details from different orders, that is, they may not have the same length (it is even possible for them to have different lengths)
Every stripe can be cut into two or more parts. The cuttings are made perpendicularly to the side along which the length is measured. Thus the cuttings do not change the width of a stripe but each of the resulting pieces has a lesser length (the sum of which is equal to the length of the initial stripe)
After all the cuttings the blinds are constructed through consecutive joining of several parts, similar in length, along sides, along which length is measured. Also, apart from the resulting pieces an initial stripe can be used as a blind if it hasn't been cut. It is forbidden to construct blinds in any other way.
Thus, if the blinds consist of k pieces each d in length, then they are of form of a rectangle of k × d bourlemeters.
Your task is to find for what window possessing the largest possible area the blinds can be made from the given stripes if on technical grounds it is forbidden to use pieces shorter than l bourlemeter. The window is of form of a rectangle with side lengths as positive integers.

Input
The first output line contains two space-separated integers n and l (1 ≤ n, l ≤ 100). They are the number of stripes in the warehouse and the minimal acceptable length of a blind stripe in bourlemeters. The second line contains space-separated n integers a_i. They are the lengths of initial stripes in bourlemeters (1 ≤ a_i ≤ 100).

Output
Print the single number — the maximal area of the window in square bourlemeters that can be completely covered. If no window with a positive area that can be covered completely without breaking any of the given rules exist, then print the single number 0.

Note
In the first sample test the required window is 2 × 4 in size and the blinds for it consist of 4 parts, each 2 bourlemeters long. One of the parts is the initial stripe with the length of 2, the other one is a part of a cut stripe with the length of 3 and the two remaining stripes are parts of a stripe with the length of 4 cut in halves.


---

## 41B (rating 1400)
**Title:** Martian Dollar
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day Vasya got hold of information on the Martian dollar course in bourles for the next n days. The buying prices and the selling prices for one dollar on day i are the same and are equal to a_i. Vasya has b bourles. He can buy a certain number of dollars and then sell it no more than once in n days. According to Martian laws, one can buy only an integer number of dollars. Which maximal sum of money in bourles can Vasya get by the end of day n?

Input
The first line contains two integers n and b (1 ≤ n, b ≤ 2000) — the number of days and the initial number of money in bourles. The next line contains n integers a_i (1 ≤ a_i ≤ 2000) — the prices of Martian dollars.

Output
Print the single number — which maximal sum of money in bourles can Vasya get by the end of day n.


---

## 42A (rating 1400)
**Title:** Guilty --- to the kitchen!
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

It's a very unfortunate day for Volodya today. He got bad mark in algebra and was therefore forced to do some work in the kitchen, namely to cook borscht (traditional Russian soup). This should also improve his algebra skills.
According to the borscht recipe it consists of n ingredients that have to be mixed in proportion [img] litres (thus, there should be a_1 ·x, ..., a_n ·x litres of corresponding ingredients mixed for some non-negative x). In the kitchen Volodya found out that he has b_1, ..., b_n litres of these ingredients at his disposal correspondingly. In order to correct his algebra mistakes he ought to cook as much soup as possible in a V litres volume pan (which means the amount of soup cooked can be between 0 and V litres). What is the volume of borscht Volodya will cook ultimately?

Input
The first line of the input contains two space-separated integers n and V (1 ≤ n ≤ 20, 1 ≤ V ≤ 10000). The next line contains n space-separated integers a_i (1 ≤ a_i ≤ 100). Finally, the last line contains n space-separated integers b_i (0 ≤ b_i ≤ 100).

Output
Your program should output just one real number — the volume of soup that Volodya will cook. Your answer must have a relative or absolute error less than 10^( - 4).


---

## 44E (rating 1400)
**Title:** Anfisa the Monkey
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Anfisa the monkey learns to type. She is yet unfamiliar with the "space" key and can only type in lower-case Latin letters. Having typed for a fairly long line, Anfisa understood that it would be great to divide what she has written into k lines not shorter than a and not longer than b, for the text to resemble human speech more. Help Anfisa.

Input
The first line contains three integers k, a and b (1 ≤ k ≤ 200, 1 ≤ a ≤ b ≤ 200). The second line contains a sequence of lowercase Latin letters — the text typed by Anfisa. It is guaranteed that the given line is not empty and its length does not exceed 200 symbols.

Output
Print k lines, each of which contains no less than a and no more than b symbols — Anfisa's text divided into lines. It is not allowed to perform any changes in the text, such as: deleting or adding symbols, changing their order, etc. If the solution is not unique, print any of them. If there is no solution, print "No solution" (without quotes).


---

## 45I (rating 1400)
**Title:** TCMCF+++
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has gotten interested in programming contests in TCMCF+++ rules. On the contest n problems were suggested and every problem had a cost — a certain integral number of points (perhaps, negative or even equal to zero). According to TCMCF+++ rules, only accepted problems can earn points and the overall number of points of a contestant was equal to the product of the costs of all the problems he/she had completed. If a person didn't solve anything, then he/she didn't even appear in final standings and wasn't considered as participant. Vasya understood that to get the maximal number of points it is not always useful to solve all the problems. Unfortunately, he understood it only after the contest was finished. Now he asks you to help him: find out what problems he had to solve to earn the maximal number of points.

Input
The first line contains an integer n (1 ≤ n ≤ 100) — the number of the suggested problems. The next line contains n space-separated integers c_i ( - 100 ≤ c_i ≤ 100) — the cost of the i-th task. The tasks' costs may coinсide.

Output
Print space-separated the costs of the problems that needed to be solved to get the maximal possible number of points. Do not forget, please, that it was necessary to solve at least one problem. If there are several solutions to that problem, print any of them.


---

## 60B (rating 1400)
**Title:** Serial Time!
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Cereal Guy's friend Serial Guy likes to watch soap operas. An episode is about to start, and he hasn't washed his plate yet. But he decided to at least put in under the tap to be filled with water. The plate can be represented by a parallelepiped k × n × m, that is, it has k layers (the first layer is the upper one), each of which is a rectangle n × m with empty squares ('.') and obstacles ('#'). The water can only be present in the empty squares. The tap is positioned above the square (x, y) of the first layer, it is guaranteed that this square is empty. Every minute a cubical unit of water falls into the plate. Find out in how many minutes the Serial Guy should unglue himself from the soap opera and turn the water off for it not to overfill the plate. That is, you should find the moment of time when the plate is absolutely full and is going to be overfilled in the next moment.
Note: the water fills all the area within reach (see sample 4). Water flows in each of the 6 directions, through faces of 1 × 1 × 1 cubes.

Input
The first line contains three numbers k, n, m (1 ≤ k, n, m ≤ 10) which are the sizes of the plate. Then follow k rectangles consisting of n lines each containing m characters '.' or '#', which represents the "layers" of the plate in the order from the top to the bottom. The rectangles are separated by empty lines (see the samples). The last line contains x and y (1 ≤ x ≤ n, 1 ≤ y ≤ m) which are the tap's coordinates. x is the number of the line and y is the number of the column. Lines of each layer are numbered from left to right by the integers from 1 to n, columns of each layer are numbered from top to bottom by the integers from 1 to m.

Output
The answer should contain a single number, showing in how many minutes the plate will be filled.


---

## 77A (rating 1400)
**Title:** Heroes
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The year of 2012 is coming...
According to an ancient choradrican legend in this very year, in 2012, Diablo and his brothers Mephisto and Baal will escape from hell, and innumerable hordes of demons will enslave the human world. But seven brave heroes have already gathered on the top of a mountain Arreat to protect us mere mortals from the effect of this terrible evil.
The seven great heroes are: amazon Anka, barbarian Chapay, sorceress Cleo, druid Troll, necromancer Dracul, paladin Snowy and a professional hit girl Hexadecimal. Heroes already know how much experience will be given for each of the three megabosses: a for Mephisto, b for Diablo and c for Baal.
Here's the problem: heroes are as much as seven and megabosses are only three! Then our heroes decided to split into three teams, where each team will go to destroy their own megaboss. Each team member will receive a [img] of experience, rounded down, where x will be the amount of experience for the killed megaboss and y — the number of people in the team.
Heroes do not want to hurt each other's feelings, so they want to split into teams so that the difference between the hero who received the maximum number of experience and the hero who received the minimum number of experience were minimal. Since there can be several divisions into teams, then you need to find the one in which the total amount of liking in teams were maximum.
It is known that some heroes like others. But if hero p likes hero q, this does not mean that the hero q likes hero p. No hero likes himself.
The total amount of liking in teams is the amount of ordered pairs (p, q), such that heroes p and q are in the same group, and hero p likes hero q (but it is not important if hero q likes hero p). In case of heroes p and q likes each other and they are in the same group, this pair should be counted twice, as (p, q) and (q, p).
A team can consist even of a single hero, but it is important that every megaboss was destroyed. All heroes must be involved in the campaign against evil. None of the heroes can be in more than one team.
It is guaranteed that every hero is able to destroy any megaboss alone.

Input
The first line contains a single non-negative integer n (0 ≤ n ≤ 42) — amount of liking between the heroes. Next n lines describe liking in the form "p likes q", meaning that the hero p likes the hero q (p ≠ q). Every liking is described in the input exactly once, no hero likes himself.
In the last line are given three integers a, b and c (1 ≤ a, b, c ≤ 2·10^(9)), separated by spaces: the experience for Mephisto, the experience for Diablo and experience for Baal.
In all the pretests, except for examples from the statement, the following condition is satisfied: a = b = c.

Output
Print two integers — the minimal difference in the experience between two heroes who will receive the maximum and minimum number of experience points, and the maximal total amount of liking in teams (the number of friendships between heroes that end up in one team).
When calculating the second answer, the team division should satisfy the difference-minimizing contraint. I.e. primary you should minimize the difference in the experience and secondary you should maximize the total amount of liking.

Note
A note to first example: it the first team should be Dracul, Troll and Anka, in the second one Hexadecimal and Snowy, and in the third Cleo и Chapay.


---

## 79B (rating 1400)
**Title:** Colorful Field
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Fox Ciel saw a large field while she was on a bus. The field was a n × m rectangle divided into 1 × 1 cells. Some cells were wasteland, and other each cell contained crop plants: either carrots or kiwis or grapes.
After seeing the field carefully, Ciel found that the crop plants of each cell were planted in following procedure:
Assume that the rows are numbered 1 to n from top to bottom and the columns are numbered 1 to m from left to right, and a cell in row i and column j is represented as (i, j).
First, each field is either cultivated or waste. Crop plants will be planted in the cultivated cells in the order of (1, 1) → ... → (1, m) → (2, 1) → ... → (2, m) → ... → (n, 1) → ... → (n, m). Waste cells will be ignored.
Crop plants (either carrots or kiwis or grapes) will be planted in each cell one after another cyclically. Carrots will be planted in the first cell, then kiwis in the second one, grapes in the third one, carrots in the forth one, kiwis in the fifth one, and so on.

The following figure will show you the example of this procedure. Here, a white square represents a cultivated cell, and a black square represents a waste cell.
[img] Now she is wondering how to determine the crop plants in some certain cells.

Input
In the first line there are four positive integers n, m, k, t (1 ≤ n ≤ 4·10^(4), 1 ≤ m ≤ 4·10^(4), 1 ≤ k ≤ 10^(3), 1 ≤ t ≤ 10^(3)), each of which represents the height of the field, the width of the field, the number of waste cells and the number of queries that ask the kind of crop plants in a certain cell.
Following each k lines contains two integers a, b (1 ≤ a ≤ n, 1 ≤ b ≤ m), which denotes a cell (a, b) is waste. It is guaranteed that the same cell will not appear twice in this section.
Following each t lines contains two integers i, j (1 ≤ i ≤ n, 1 ≤ j ≤ m), which is a query that asks you the kind of crop plants of a cell (i, j).

Output
For each query, if the cell is waste, print Waste. Otherwise, print the name of crop plants in the cell: either Carrots or Kiwis or Grapes.

Note
The sample corresponds to the figure in the statement.


---

## 81A (rating 1400)
**Title:** Plug-in
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarp thinks about the meaning of life very often. He does this constantly, even when typing in the editor. Every time he starts brooding he can no longer fully concentrate and repeatedly presses the keys that need to be pressed only once. For example, instead of the phrase "how are you" he can type "hhoow aaaare yyoouu".
Polycarp decided to automate the process of correcting such errors. He decided to write a plug-in to the text editor that will remove pairs of identical consecutive letters (if there are any in the text). Of course, this is not exactly what Polycarp needs, but he's got to start from something!
Help Polycarp and write the main plug-in module. Your program should remove from a string all pairs of identical letters, which are consecutive. If after the removal there appear new pairs, the program should remove them as well. Technically, its work should be equivalent to the following: while the string contains a pair of consecutive identical letters, the pair should be deleted. Note that deleting of the consecutive identical letters can be done in any order, as any order leads to the same result.

Input
The input data consists of a single line to be processed. The length of the line is from 1 to 2·10^(5) characters inclusive. The string contains only lowercase Latin letters.

Output
Print the given string after it is processed. It is guaranteed that the result will contain at least one character.


---

## 100C (rating 1400)
**Title:** A+B
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

Bijan is new to programming. He learned recently that programmers do not code every bit of their apps from scratch.
For example they never write a code to sum two integers, because their languages have the ability to do the sum. But can they use it? Can an experienced coder who has attended more than 100 contests, sum two integers?
Bijan is not sure about this. What's your opinion?

Input
You are given two integers a and b, one per line (1 ≤ a, b < 10^(500)). These numbers will not have any leading zeros.

Output
Write sum of the two integers. Do not put any leading zeros.


---

## 107A (rating 1400)
**Title:** Dorm Water Supply
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The German University in Cairo (GUC) dorm houses are numbered from 1 to n. Underground water pipes connect these houses together. Each pipe has certain direction (water can flow only in this direction and not vice versa), and diameter (which characterizes the maximal amount of water it can handle).
For each house, there is at most one pipe going into it and at most one pipe going out of it. With the new semester starting, GUC student and dorm resident, Lulu, wants to install tanks and taps at the dorms. For every house with an outgoing water pipe and without an incoming water pipe, Lulu should install a water tank at that house. For every house with an incoming water pipe and without an outgoing water pipe, Lulu should install a water tap at that house. Each tank house will convey water to all houses that have a sequence of pipes from the tank to it. Accordingly, each tap house will receive water originating from some tank house.
In order to avoid pipes from bursting one week later (like what happened last semester), Lulu also has to consider the diameter of the pipes. The amount of water each tank conveys should not exceed the diameter of the pipes connecting a tank to its corresponding tap. Lulu wants to find the maximal amount of water that can be safely conveyed from each tank to its corresponding tap.

Input
The first line contains two space-separated integers n and p (1 ≤ n ≤ 1000, 0 ≤ p ≤ n) — the number of houses and the number of pipes correspondingly.
Then p lines follow — the description of p pipes. The i-th line contains three integers a_i b_i d_i, indicating a pipe of diameter d_i going from house a_i to house b_i (1 ≤ a_i, b_i ≤ n, a_i ≠ b_i, 1 ≤ d_i ≤ 10^(6)).
It is guaranteed that for each house there is at most one pipe going into it and at most one pipe going out of it.

Output
Print integer t in the first line — the number of tank-tap pairs of houses.
For the next t lines, print 3 integers per line, separated by spaces: tank_i, tap_i, and diameter_i, where tank_i ≠ tap_i (1 ≤ i ≤ t). Here tank_i and tap_i are indexes of tank and tap houses respectively, and diameter_i is the maximum amount of water that can be conveyed. All the t lines should be ordered (increasingly) by tank_i.


---

## 108B (rating 1400)
**Title:** Datatypes
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Tattah's youngest brother, Tuftuf, is new to programming.
Since his older brother is such a good programmer, his biggest dream is to outshine him. Tuftuf is a student at the German University in Cairo (GUC) where he learns to write programs in Gava.
Today, Tuftuf was introduced to Gava's unsigned integer datatypes. Gava has n unsigned integer datatypes of sizes (in bits) a_1, a_2, ... a_n. The i-th datatype have size a_i bits, so it can represent every integer between 0 and 2^(a_i) - 1 inclusive.
Tuftuf is thinking of learning a better programming language. If there exists an integer x, such that x fits in some type i (in a_i bits) and x·x does not fit in some other type j (in a_j bits) where a_i < a_j, then Tuftuf will stop using Gava.
Your task is to determine Tuftuf's destiny.

Input
The first line contains integer n (2 ≤ n ≤ 10^(5)) — the number of Gava's unsigned integer datatypes' sizes. The second line contains a single-space-separated list of n integers (1 ≤ a_i ≤ 10^(9)) — sizes of datatypes in bits. Some datatypes may have equal sizes.

Output
Print "YES" if Tuftuf will stop using Gava, and "NO" otherwise.

Note
In the second example, x = 7 (111_2) fits in 3 bits, but x^(2) = 49 (110001_2) does not fit in 4 bits.


---

## 111A (rating 1400)
**Title:** Petya and Inequiations
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Petya loves inequations. Help him find n positive integers a_1, a_2, ..., a_n, such that the following two conditions are satisfied:
a_1^(2) + a_2^(2) + ... + a_n^(2) ≥ x
a_1 + a_2 + ... + a_n ≤ y

Input
The first line contains three space-separated integers n, x and y (1 ≤ n ≤ 10^(5), 1 ≤ x ≤ 10^(12), 1 ≤ y ≤ 10^(6)).
Please do not use the %lld specificator to read or write 64-bit integers in С++. It is recommended to use cin, cout streams or the %I64d specificator.

Output
Print n positive integers that satisfy the conditions, one integer per line. If such numbers do not exist, print a single number "-1". If there are several solutions, print any of them.


---

## 120D (rating 1400)
**Title:** Three Sons
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

Three sons inherited from their father a rectangular corn fiend divided into n × m squares. For each square we know how many tons of corn grows on it. The father, an old farmer did not love all three sons equally, which is why he bequeathed to divide his field into three parts containing A, B and C tons of corn.
The field should be divided by two parallel lines. The lines should be parallel to one side of the field and to each other. The lines should go strictly between the squares of the field. Each resulting part of the field should consist of at least one square.
Your task is to find the number of ways to divide the field as is described above, that is, to mark two lines, dividing the field in three parts so that on one of the resulting parts grew A tons of corn, B on another one and C on the remaining one.

Input
The first line contains space-separated integers n and m — the sizes of the original (1 ≤ n, m ≤ 50, max(n, m) ≥ 3). Then the field's description follows: n lines, each containing m space-separated integers c_ij, (0 ≤ c_ij ≤ 100) — the number of tons of corn each square contains. The last line contains space-separated integers A, B, C (0 ≤ A, B, C ≤ 10^(6)).

Output
Print the answer to the problem: the number of ways to divide the father's field so that one of the resulting parts contained A tons of corn, another one contained B tons, and the remaining one contained C tons. If no such way exists, print 0.

Note
The lines dividing the field can be horizontal or vertical, but they should be parallel to each other.


---

## 120E (rating 1400)
**Title:** Put Knight!
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

Petya and Gena play a very interesting game "Put a Knight!" on a chessboard n × n in size. In this game they take turns to put chess pieces called "knights" on the board so that no two knights could threat each other. A knight located in square (r, c) can threat squares (r - 1, c + 2), (r - 1, c - 2), (r + 1, c + 2), (r + 1, c - 2), (r - 2, c + 1), (r - 2, c - 1), (r + 2, c + 1) and (r + 2, c - 1) (some of the squares may be located outside the chessboard). The player who can't put a new knight during his move loses. Determine which player wins considering that both players play optimally well and Petya starts.

Input
The first line contains integer T (1 ≤ T ≤ 100) — the number of boards, for which you should determine the winning player. Next T lines contain T integers n_i (1 ≤ n_i ≤ 10000) — the sizes of the chessboards.

Output
For each n_i × n_i board print on a single line "0" if Petya wins considering both players play optimally well. Otherwise, print "1".


---

## 120F (rating 1400)
**Title:** Spiders
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

One day mum asked Petya to sort his toys and get rid of some of them. Petya found a whole box of toy spiders. They were quite dear to him and the boy didn't want to throw them away. Petya conjured a cunning plan: he will glue all the spiders together and attach them to the ceiling. Besides, Petya knows that the lower the spiders will hang, the more mum is going to like it and then she won't throw his favourite toys away. Help Petya carry out the plan.
A spider consists of k beads tied together by k - 1 threads. Each thread connects two different beads, at that any pair of beads that make up a spider is either directly connected by a thread, or is connected via some chain of threads and beads.
Petya may glue spiders together directly gluing their beads. The length of each thread equals 1. The sizes of the beads can be neglected. That's why we can consider that gluing spiders happens by identifying some of the beads (see the picture). Besides, the construction resulting from the gluing process should also represent a spider, that is, it should have the given features.
After Petya glues all spiders together, he measures the length of the resulting toy. The distance between a pair of beads is identified as the total length of the threads that connect these two beads. The length of the resulting construction is the largest distance between all pairs of beads. Petya wants to make the spider whose length is as much as possible.
[img] [img] The picture two shows two spiders from the second sample. We can glue to the bead number 2 of the first spider the bead number 1 of the second spider. The threads in the spiders that form the sequence of threads of maximum lengths are highlighted on the picture.

Input
The first input file line contains one integer n (1 ≤ n ≤ 100) — the number of spiders. Next n lines contain the descriptions of each spider: integer n_i (2 ≤ n_i ≤ 100) — the number of beads, then n_i - 1 pairs of numbers denoting the numbers of the beads connected by threads. The beads that make up each spider are numbered from 1 to n_i.

Output
Print a single number — the length of the required construction.


---

## 124B (rating 1400)
**Title:** Permutations
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given n k-digit integers. You have to rearrange the digits in the integers so that the difference between the largest and the smallest number was minimum. Digits should be rearranged by the same rule in all integers.

Input
The first line contains integers n and k — the number and digit capacity of numbers correspondingly (1 ≤ n, k ≤ 8). Next n lines contain k-digit positive integers. Leading zeroes are allowed both in the initial integers and the integers resulting from the rearranging of digits.

Output
Print a single number: the minimally possible difference between the largest and the smallest number after the digits are rearranged in all integers by the same rule.

Note
In the first sample, if we rearrange the digits in numbers as (3,1,4,2), then the 2-nd and the 4-th numbers will equal 5237 and 2537 correspondingly (they will be maximum and minimum for such order of digits).
In the second sample, if we swap the second digits and the first ones, we get integers 100, 99 and 102.


---

## 125A (rating 1400)
**Title:** Measuring Lengths in Baden
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Lengths are measures in Baden in inches and feet. To a length from centimeters it is enough to know that an inch equals three centimeters in Baden and one foot contains 12 inches.
You are given a length equal to n centimeters. Your task is to convert it to feet and inches so that the number of feet was maximum. The result should be an integer rounded to the closest value containing an integral number of inches.
Note that when you round up, 1 cm rounds up to 0 inches and 2 cm round up to 1 inch.

Input
The only line contains an integer n (1 ≤ n ≤ 10000).

Output
Print two non-negative space-separated integers a and b, where a is the numbers of feet and b is the number of inches.


---

## 130B (rating 1400)
**Title:** Gnikool Ssalg
*time limit: 2 seconds | memory limit: 64 megabytes | input: stdin | output: stdout*

You are given a string. Reverse its characters.

Input
The only line of input contains a string between 1 and 100 characters long. Each character of the string has ASCII-code between 33 (exclamation mark) and 126 (tilde), inclusive.

Output
Output the characters of this string in reverse order.


---

## 131C (rating 1400)
**Title:** The World is a Theatre
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

There are n boys and m girls attending a theatre club. To set a play "The Big Bang Theory", they need to choose a group containing exactly t actors containing no less than 4 boys and no less than one girl. How many ways are there to choose a group? Of course, the variants that only differ in the composition of the troupe are considered different.
Perform all calculations in the 64-bit type: long long for С/С++, int64 for Delphi and long for Java.

Input
The only line of the input data contains three integers n, m, t (4 ≤ n ≤ 30, 1 ≤ m ≤ 30, 5 ≤ t ≤ n + m).

Output
Find the required number of ways.
Please do not use the %lld specificator to read or write 64-bit integers in С++. It is preferred to use cin, cout streams or the %I64d specificator.


---

## 141B (rating 1400)
**Title:** Hopscotch
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

So nearly half of the winter is over and Maria is dreaming about summer. She's fed up with skates and sleds, she was dreaming about Hopscotch all night long. It's a very popular children's game. The game field, the court, looks as is shown in the figure (all blocks are square and are numbered from bottom to top, blocks in the same row are numbered from left to right). Let us describe the hopscotch with numbers that denote the number of squares in the row, staring from the lowest one: 1-1-2-1-2-1-2-(1-2)..., where then the period is repeated (1-2).
[img] The coordinate system is defined as shown in the figure. Side of all the squares are equal and have length a.
Maria is a very smart and clever girl, and she is concerned with quite serious issues: if she throws a stone into a point with coordinates (x, y), then will she hit some square? If the answer is positive, you are also required to determine the number of the square.
It is believed that the stone has fallen into the square if it is located strictly inside it. In other words a stone that has fallen on the square border is not considered a to hit a square.

Input
The only input line contains three integers: a, x, y, where a (1 ≤ a ≤ 100) is the side of the square, x and y ( - 10^(6) ≤ x ≤ 10^(6), 0 ≤ y ≤ 10^(6)) are coordinates of the stone.

Output
Print the number of the square, inside which the stone fell. If the stone is on a border of some stone or outside the court, print "-1" without the quotes.


---

## 150A (rating 1400)
**Title:** Win or Freeze
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You can't possibly imagine how cold our friends are this winter in Nvodsk! Two of them play the following game to warm up: initially a piece of paper has an integer q. During a move a player should write any integer number that is a non-trivial divisor of the last written number. Then he should run this number of circles around the hotel. Let us remind you that a number's divisor is called non-trivial if it is different from one and from the divided number itself.
The first person who can't make a move wins as he continues to lie in his warm bed under three blankets while the other one keeps running. Determine which player wins considering that both players play optimally. If the first player wins, print any winning first move.

Input
The first line contains the only integer q (1 ≤ q ≤ 10^(13)).
Please do not use the %lld specificator to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specificator.

Output
In the first line print the number of the winning player (1 or 2). If the first player wins then the second line should contain another integer — his first move (if the first player can't even make the first move, print 0). If there are multiple solutions, print any of them.

Note
Number 6 has only two non-trivial divisors: 2 and 3. It is impossible to make a move after the numbers 2 and 3 are written, so both of them are winning, thus, number 6 is the losing number. A player can make a move and write number 6 after number 30; 6, as we know, is a losing number. Thus, this move will bring us the victory.


---

## 152C (rating 1400)
**Title:** Pocket Book
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One day little Vasya found mom's pocket book. The book had n names of her friends and unusually enough, each name was exactly m letters long. Let's number the names from 1 to n in the order in which they are written.
As mom wasn't home, Vasya decided to play with names: he chose three integers i, j, k (1 ≤ i < j ≤ n, 1 ≤ k ≤ m), then he took names number i and j and swapped their prefixes of length k. For example, if we take names "CBDAD" and "AABRD" and swap their prefixes with the length of 3, the result will be names "AABAD" and "CBDRD".
You wonder how many different names Vasya can write instead of name number 1, if Vasya is allowed to perform any number of the described actions. As Vasya performs each action, he chooses numbers i, j, k independently from the previous moves and his choice is based entirely on his will. The sought number can be very large, so you should only find it modulo 1000000007 (10^(9) + 7).

Input
The first input line contains two integers n and m (1 ≤ n, m ≤ 100) — the number of names and the length of each name, correspondingly. Then n lines contain names, each name consists of exactly m uppercase Latin letters.

Output
Print the single number — the number of different names that could end up in position number 1 in the pocket book after the applying the procedures described above. Print the number modulo 1000000007 (10^(9) + 7).

Note
In the first sample Vasya can get the following names in the position number 1: "AAB", "AAA", "BAA" and "BAB".


---

## 158C (rating 1400)
**Title:** Cd and pwd commands
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya is writing an operating system shell, and it should have commands for working with directories. To begin with, he decided to go with just two commands: cd (change the current directory) and pwd (display the current directory).
Directories in Vasya's operating system form a traditional hierarchical tree structure. There is a single root directory, denoted by the slash character "/". Every other directory has a name — a non-empty string consisting of lowercase Latin letters. Each directory (except for the root) has a parent directory — the one that contains the given directory. It is denoted as "..".
The command cd takes a single parameter, which is a path in the file system. The command changes the current directory to the directory specified by the path. The path consists of the names of directories separated by slashes. The name of the directory can be "..", which means a step up to the parent directory. «..» can be used in any place of the path, maybe several times. If the path begins with a slash, it is considered to be an absolute path, that is, the directory changes to the specified one, starting from the root. If the parameter begins with a directory name (or ".."), it is considered to be a relative path, that is, the directory changes to the specified directory, starting from the current one.
The command pwd should display the absolute path to the current directory. This path must not contain "..".
Initially, the current directory is the root. All directories mentioned explicitly or passed indirectly within any command cd are considered to exist. It is guaranteed that there is no attempt of transition to the parent directory of the root directory.

Input
The first line of the input data contains the single integer n (1 ≤ n ≤ 50) — the number of commands.
Then follow n lines, each contains one command. Each of these lines contains either command pwd, or command cd, followed by a space-separated non-empty parameter.
The command parameter cd only contains lower case Latin letters, slashes and dots, two slashes cannot go consecutively, dots occur only as the name of a parent pseudo-directory. The command parameter cd does not end with a slash, except when it is the only symbol that points to the root directory. The command parameter has a length from 1 to 200 characters, inclusive.
Directories in the file system can have the same names.

Output
For each command pwd you should print the full absolute path of the given directory, ending with a slash. It should start with a slash and contain the list of slash-separated directories in the order of being nested from the root to the current folder. It should contain no dots.


---

## 159A (rating 1400)
**Title:** Friends or Not
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarpus has a hobby — he develops an unusual social network. His work is almost completed, and there is only one more module to implement — the module which determines friends. Oh yes, in this social network one won't have to add friends manually! Pairs of friends are deduced in the following way. Let's assume that user A sent user B a message at time t_1, and user B sent user A a message at time t_2. If 0 < t_2 - t_1 ≤ d, then user B's message was an answer to user A's one. Users A and B are considered to be friends if A answered at least one B's message or B answered at least one A's message.
You are given the log of messages in chronological order and a number d. Find all pairs of users who will be considered to be friends.

Input
The first line of the input contains two integers n and d (1 ≤ n, d ≤ 1000). The next n lines contain the messages log. The i-th line contains one line of the log formatted as "A_i B_i t_i" (without the quotes), which means that user A_i sent a message to user B_i at time t_i (1 ≤ i ≤ n). A_i and B_i are non-empty strings at most 20 characters long, consisting of lowercase letters ('a' ... 'z'), and t_i is an integer (0 ≤ t_i ≤ 10000). It is guaranteed that the lines are given in non-decreasing order of t_i's and that no user sent a message to himself. The elements in the lines are separated by single spaces.

Output
In the first line print integer k — the number of pairs of friends. In the next k lines print pairs of friends as "A_i B_i" (without the quotes). You can print users in pairs and the pairs themselves in any order. Each pair must be printed exactly once.

Note
In the first sample test case Vasya and Petya are friends because their messages' sending times are one second apart. Anya and Ivan are not, because their messages' sending times differ by more than one second.


---

## 159C (rating 1400)
**Title:** String Manipulation 1.0
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

One popular website developed an unusual username editing procedure. One can change the username only by deleting some characters from it: to change the current name s, a user can pick number p and character c and delete the p-th occurrence of character c from the name. After the user changed his name, he can't undo the change.
For example, one can change name "arca" by removing the second occurrence of character "a" to get "arc".
Polycarpus learned that some user initially registered under nickname t, where t is a concatenation of k copies of string s. Also, Polycarpus knows the sequence of this user's name changes. Help Polycarpus figure out the user's final name.

Input
The first line contains an integer k (1 ≤ k ≤ 2000). The second line contains a non-empty string s, consisting of lowercase Latin letters, at most 100 characters long. The third line contains an integer n (0 ≤ n ≤ 20000) — the number of username changes. Each of the next n lines contains the actual changes, one per line. The changes are written as "p_i c_i" (without the quotes), where p_i (1 ≤ p_i ≤ 200000) is the number of occurrences of letter c_i, c_i is a lowercase Latin letter. It is guaranteed that the operations are correct, that is, the letter to be deleted always exists, and after all operations not all letters are deleted from the name. The letters' occurrences are numbered starting from 1.

Output
Print a single string — the user's final name after all changes are applied to it.

Note
Let's consider the first sample. Initially we have name "bacbac"; the first operation transforms it into "bacbc", the second one — to "acbc", and finally, the third one transforms it into "acb".


---

## 174B (rating 1400)
**Title:** File List
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Eudokimus, a system administrator is in trouble again. As a result of an error in some script, a list of names of very important files has been damaged. Since they were files in the BerFS file system, it is known that each file name has a form "name.ext", where:
name is a string consisting of lowercase Latin letters, its length is from 1 to 8 characters;
ext is a string consisting of lowercase Latin letters, its length is from 1 to 3 characters.

For example, "read.me", "example.txt" and "b.cpp" are valid file names and "version.info", "ntldr" and "contestdata.zip" are not.
Damage to the list meant that all the file names were recorded one after another, without any separators. So now Eudokimus has a single string.
Eudokimus needs to set everything right as soon as possible. He should divide the resulting string into parts so that each part would be a valid file name in BerFS. Since Eudokimus has already proved that he is not good at programming, help him. The resulting file list can contain the same file names.

Input
The input data consists of a single string s, its length is from 1 to 4·10^(5) characters. The string can contain only lowercase Latin letters ('a' - 'z') and periods ('.').

Output
In the first line print "YES" (without the quotes), if it is possible to divide s into parts as required. In this case, the following lines should contain the parts of the required partition, one per line in the order in which they appear in s. The required partition can contain the same file names. If there are multiple solutions, print any of them.
If the solution does not exist, then print in a single line "NO" (without the quotes).


---

## 175A (rating 1400)
**Title:** Robot Bicorn Attack
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya plays Robot Bicorn Attack.
The game consists of three rounds. For each one a non-negative integer amount of points is given. The result of the game is the sum of obtained points. Vasya has already played three rounds and wrote obtained points one by one (without leading zeros) into the string s. Vasya decided to brag about his achievement to the friends. However, he has forgotten how many points he got for each round. The only thing he remembers is the string s.
Help Vasya to find out what is the maximum amount of points he could get. Take into account that Vasya played Robot Bicorn Attack for the first time, so he could not get more than 1000000 (10^(6)) points for one round.

Input
The only line of input contains non-empty string s obtained by Vasya. The string consists of digits only. The string length does not exceed 30 characters.

Output
Print the only number — the maximum amount of points Vasya could get. If Vasya is wrong and the string could not be obtained according to the rules then output number -1.

Note
In the first example the string must be split into numbers 1, 2 and 34.
In the second example the string must be split into numbers 90, 0 and 0.
In the third example the string is incorrect, because after splitting the string into 3 numbers number 00 or 09 will be obtained, but numbers cannot have leading zeroes.


---

## 175B (rating 1400)
**Title:** Plane of Tanks: Pro
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has been playing Plane of Tanks with his friends the whole year. Now it is time to divide the participants into several categories depending on their results.
A player is given a non-negative integer number of points in each round of the Plane of Tanks. Vasya wrote results for each round of the last year. He has n records in total.
In order to determine a player's category consider the best result obtained by the player and the best results of other players. The player belongs to category:
"noob" — if more than 50% of players have better results;
"random" — if his result is not worse than the result that 50% of players have, but more than 20% of players have better results;
"average" — if his result is not worse than the result that 80% of players have, but more than 10% of players have better results;
"hardcore" — if his result is not worse than the result that 90% of players have, but more than 1% of players have better results;
"pro" — if his result is not worse than the result that 99% of players have.

When the percentage is calculated the player himself is taken into account. That means that if two players played the game and the first one gained 100 points and the second one 1000 points, then the first player's result is not worse than the result that 50% of players have, and the second one is not worse than the result that 100% of players have.
Vasya gave you the last year Plane of Tanks results. Help Vasya determine each player's category.

Input
The first line contains the only integer number n (1 ≤ n ≤ 1000) — a number of records with the players' results.
Each of the next n lines contains a player's name and the amount of points, obtained by the player for the round, separated with a space. The name contains not less than 1 and no more than 10 characters. The name consists of lowercase Latin letters only. It is guaranteed that any two different players have different names. The amount of points, obtained by the player for the round, is a non-negative integer number and does not exceed 1000.

Output
Print on the first line the number m — the number of players, who participated in one round at least.
Each one of the next m lines should contain a player name and a category he belongs to, separated with space. Category can be one of the following: "noob", "random", "average", "hardcore" or "pro" (without quotes). The name of each player should be printed only once. Player names with respective categories can be printed in an arbitrary order.

Note
In the first example the best result, obtained by artem is not worse than the result that 25% of players have (his own result), so he belongs to category "noob". vasya and kolya have best results not worse than the results that 75% players have (both of them and artem), so they belong to category "random". igor has best result not worse than the result that 100% of players have (all other players and himself), so he belongs to category "pro".
In the second example both players have the same amount of points, so they have results not worse than 100% players have, so they belong to category "pro".


---

## 180C (rating 1400)
**Title:** Letter
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Patrick has just finished writing a message to his sweetheart Stacey when he noticed that the message didn't look fancy. Patrick was nervous while writing the message, so some of the letters there were lowercase and some of them were uppercase.
Patrick believes that a message is fancy if any uppercase letter stands to the left of any lowercase one. In other words, this rule describes the strings where first go zero or more uppercase letters, and then — zero or more lowercase letters.
To make the message fancy, Patrick can erase some letter and add the same letter in the same place in the opposite case (that is, he can replace an uppercase letter with the lowercase one and vice versa). Patrick got interested in the following question: what minimum number of actions do we need to make a message fancy? Changing a letter's case in the message counts as one action. Patrick cannot perform any other actions.

Input
The only line of the input contains a non-empty string consisting of uppercase and lowercase letters. The string's length does not exceed 10^(5).

Output
Print a single number — the least number of actions needed to make the message fancy.


---

## 182D (rating 1400)
**Title:** Common Divisors
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has recently learned at school what a number's divisor is and decided to determine a string's divisor. Here is what he came up with.
String a is the divisor of string b if and only if there exists a positive integer x such that if we write out string a consecutively x times, we get string b. For example, string "abab" has two divisors — "ab" and "abab".
Now Vasya wants to write a program that calculates the number of common divisors of two strings. Please help him.

Input
The first input line contains a non-empty string s_1.
The second input line contains a non-empty string s_2.
Lengths of strings s_1 and s_2 are positive and do not exceed 10^(5). The strings only consist of lowercase Latin letters.

Output
Print the number of common divisors of strings s_1 and s_2.

Note
In first sample the common divisors are strings "abcd" and "abcdabcd".
In the second sample the common divisor is a single string "a". String "aa" isn't included in the answer as it isn't a divisor of string "aaa".


---

## 188C (rating 1400)
**Title:** LCM
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Least common multiple (LCM) of two numbers is the smallest positive integer which is divisible by both of them. You are given integers a and b. Calculate their LCM.

Input
The input contains two integers a and b (1 ≤ a, b ≤ 10^(3)), separated by a single space.

Output
Output LCM(a, b).


---

## 188E (rating 1400)
**Title:** HQ9+
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

HQ9+ is a joke programming language which has only four one-character instructions:
"H" prints "Hello, World!",
"Q" prints the whole source code of the program itself (at each call),
"9" prints the lyrics of "99 Bottles of Beer" song,
"+" increments the value stored in the internal accumulator.

Instructions "H" and "Q" are case-sensitive and must be uppercase. The characters of the program which are not instructions are ignored.
You are given a program written in HQ9+. You have to figure out whether executing this program will produce any output.

Input
The input will consist of a single line p which will give a program in HQ9+. String p will contain between 1 and 100 characters, inclusive. ASCII-code of each character of p will be between 33 (exclamation mark) and 126 (tilde), inclusive.

Output
Output "YES", if executing the program will produce any output, and "NO" otherwise (quotes for clarity only).

Note
In the first case the program contains only one instruction — "H", which prints "Hello, World!".
In the second case none of the program characters are language instructions.


---

## 188F (rating 1400)
**Title:** Binary Notation
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given a positive integer n. Output its binary notation.

Input
The only line of input data contains an integer n (1 ≤ n ≤ 10^(6)).

Output
Output the binary notation of n (without any leading zeros).

Note
In the first example 5 = 1 * 2^(2) + 0 * 2^(1) + 1 * 2^(0).


---

## 197B (rating 1400)
**Title:** Limit
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given two polynomials:
P(x) = a_0·x^(n) + a_1·x^(n - 1) + ... + a_n - 1·x + a_n and
Q(x) = b_0·x^(m) + b_1·x^(m - 1) + ... + b_m - 1·x + b_m.

Calculate limit [img].

Input
The first line contains two space-separated integers n and m (0 ≤ n, m ≤ 100) — degrees of polynomials P(x) and Q(x) correspondingly.
The second line contains n + 1 space-separated integers — the factors of polynomial P(x): a_0, a_1, ..., a_n - 1, a_n ( - 100 ≤ a_i ≤ 100, a_0 ≠ 0).
The third line contains m + 1 space-separated integers — the factors of polynomial Q(x): b_0, b_1, ..., b_m - 1, b_m ( - 100 ≤ b_i ≤ 100, b_0 ≠ 0).

Output
If the limit equals + ∞, print "Infinity" (without quotes). If the limit equals - ∞, print "-Infinity" (without the quotes).
If the value of the limit equals zero, print "0/1" (without the quotes).
Otherwise, print an irreducible fraction — the value of limit [img], in the format "p/q" (without the quotes), where p is the — numerator, q (q > 0) is the denominator of the fraction.

Note
Let's consider all samples:
[img]
[img]
[img]
[img]
[img]

You can learn more about the definition and properties of limits if you follow the link: http://en.wikipedia.org/wiki/Limit_of_a_function


---

## 198B (rating 1400)
**Title:** Jumping on Walls
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya plays a computer game with ninjas. At this stage Vasya's ninja should get out of a deep canyon.
The canyon consists of two vertical parallel walls, their height is n meters. Let's imagine that we split these walls into 1 meter-long areas and number them with positive integers from 1 to n from bottom to top. Some areas are safe and the ninja can climb them. Others are spiky and ninja can't be there. Let's call such areas dangerous.
Initially the ninja is on the lower area of the left wall. He can use each second to perform one of the following actions:
climb one area up;
climb one area down;
jump to the opposite wall. That gets the ninja to the area that is exactly k meters higher than the area he jumped from. More formally, if before the jump the ninja is located at area x of one wall, then after the jump he is located at area x + k of the other wall.

If at some point of time the ninja tries to get to an area with a number larger than n, then we can assume that the ninja got out of the canyon.
The canyon gets flooded and each second the water level raises one meter. Initially the water level is at the lower border of the first area. Ninja cannot be on the area covered by water. We can assume that the ninja and the water "move in turns" — first the ninja performs some action, then the water raises for one meter, then the ninja performs one more action and so on.
The level is considered completed if the ninja manages to get out of the canyon.
After several failed attempts Vasya started to doubt whether it is possible to complete the level at all. Help him answer the question.

Input
The first line contains two integers n and k (1 ≤ n, k ≤ 10^(5)) — the height of the canyon and the height of ninja's jump, correspondingly.
The second line contains the description of the left wall — a string with the length of n characters. The i-th character represents the state of the i-th wall area: character "X" represents a dangerous area and character "-" represents a safe area.
The third line describes the right wall in the same format.
It is guaranteed that the first area of the left wall is not dangerous.

Output
Print "YES" (without the quotes) if the ninja can get out from the canyon, otherwise, print "NO" (without the quotes).

Note
In the first sample the ninja should first jump to the right wall, then go one meter down along the right wall, then jump to the left wall. The next jump can get the ninja from the canyon.
In the second sample there's no way the ninja can get out of the canyon.


---

## 203C (rating 1400)
**Title:** Photographer
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera's lifelong ambition was to be a photographer, so he bought a new camera. Every day he got more and more clients asking for photos, and one day Valera needed a program that would determine the maximum number of people he can serve.
The camera's memory is d megabytes. Valera's camera can take photos of high and low quality. One low quality photo takes a megabytes of memory, one high quality photo take b megabytes of memory. For unknown reasons, each client asks him to make several low quality photos and several high quality photos. More formally, the i-th client asks to make x_i low quality photos and y_i high quality photos.
Valera wants to serve as many clients per day as possible, provided that they will be pleased with his work. To please the i-th client, Valera needs to give him everything he wants, that is, to make x_i low quality photos and y_i high quality photos. To make one low quality photo, the camera must have at least a megabytes of free memory space. Similarly, to make one high quality photo, the camera must have at least b megabytes of free memory space. Initially the camera's memory is empty. Valera also does not delete photos from the camera so that the camera's memory gradually fills up.
Calculate the maximum number of clients Valera can successfully serve and print the numbers of these clients.

Input
The first line contains two integers n and d (1 ≤ n ≤ 10^(5), 1 ≤ d ≤ 10^(9)) — the number of clients and the camera memory size, correspondingly. The second line contains two integers a and b (1 ≤ a ≤ b ≤ 10^(4)) — the size of one low quality photo and of one high quality photo, correspondingly.
Next n lines describe the clients. The i-th line contains two integers x_i and y_i (0 ≤ x_i, y_i ≤ 10^(5)) — the number of low quality photos and high quality photos the i-th client wants, correspondingly.
All numbers on all lines are separated by single spaces.

Output
On the first line print the answer to the problem — the maximum number of clients that Valera can successfully serve. Print on the second line the numbers of the client in any order. All numbers must be distinct. If there are multiple answers, print any of them. The clients are numbered starting with 1 in the order in which they are defined in the input data.


---

## 205B (rating 1400)
**Title:** Little Elephant and Sorting
*time limit: 0.5 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The Little Elephant loves sortings.
He has an array a consisting of n integers. Let's number the array elements from 1 to n, then the i-th element will be denoted as a_i. The Little Elephant can make one move to choose an arbitrary pair of integers l and r (1 ≤ l ≤ r ≤ n) and increase a_i by 1 for all i such that l ≤ i ≤ r.
Help the Little Elephant find the minimum number of moves he needs to convert array a to an arbitrary array sorted in the non-decreasing order. Array a, consisting of n elements, is sorted in the non-decreasing order if for any i (1 ≤ i < n) a_i ≤ a_i + 1 holds.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(5)) — the size of array a. The next line contains n integers, separated by single spaces — array a (1 ≤ a_i ≤ 10^(9)). The array elements are listed in the line in the order of their index's increasing.

Output
In a single line print a single integer — the answer to the problem.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specifier.

Note
In the first sample the array is already sorted in the non-decreasing order, so the answer is 0.
In the second sample you need to perform two operations: first increase numbers from second to third (after that the array will be: [3, 3, 2]), and second increase only the last element (the array will be: [3, 3, 3]).
In the third sample you should make at least 6 steps. The possible sequence of the operations is: (2; 3), (2; 3), (2; 3), (3; 3), (3; 3), (3; 3). After that the array converts to [7, 7, 7, 47].


---

## 219B (rating 1400)
**Title:** Special Offer! Super Price 999 Bourles!
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarpus is an amateur businessman. Recently he was surprised to find out that the market for paper scissors is completely free! Without further ado, Polycarpus decided to start producing and selling such scissors.
Polycaprus calculated that the optimal celling price for such scissors would be p bourles. However, he read somewhere that customers are attracted by prices that say something like "Special Offer! Super price 999 bourles!". So Polycarpus decided to lower the price a little if it leads to the desired effect.
Polycarpus agrees to lower the price by no more than d bourles so that the number of nines at the end of the resulting price is maximum. If there are several ways to do it, he chooses the maximum possible price.
Note, Polycarpus counts only the trailing nines in a price.

Input
The first line contains two integers p and d (1 ≤ p ≤ 10^(18); 0 ≤ d < p) — the initial price of scissors and the maximum possible price reduction.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use cin, cout streams or the %I64d specifier.

Output
Print the required price — the maximum price that ends with the largest number of nines and that is less than p by no more than d.
The required number shouldn't have leading zeroes.


---

## 226A (rating 1400)
**Title:** Flying Saucer Segments
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

An expedition group flew from planet ACM-1 to Earth in order to study the bipedal species (its representatives don't even have antennas on their heads!).
The flying saucer, on which the brave pioneers set off, consists of three sections. These sections are connected by a chain: the 1-st section is adjacent only to the 2-nd one, the 2-nd one — to the 1-st and the 3-rd ones, the 3-rd one — only to the 2-nd one. The transitions are possible only between the adjacent sections.
The spacecraft team consists of n aliens. Each of them is given a rank — an integer from 1 to n. The ranks of all astronauts are distinct. The rules established on the Saucer, state that an alien may move from section a to section b only if it is senior in rank to all aliens who are in the segments a and b (besides, the segments a and b are of course required to be adjacent). Any alien requires exactly 1 minute to make a move. Besides, safety regulations require that no more than one alien moved at the same minute along the ship.
Alien A is senior in rank to alien B, if the number indicating rank A, is more than the corresponding number for B.
At the moment the whole saucer team is in the 3-rd segment. They all need to move to the 1-st segment. One member of the crew, the alien with the identification number CFR-140, decided to calculate the minimum time (in minutes) they will need to perform this task.
Help CFR-140, figure out the minimum time (in minutes) that all the astronauts will need to move from the 3-rd segment to the 1-st one. Since this number can be rather large, count it modulo m.

Input
The first line contains two space-separated integers: n and m (1 ≤ n, m ≤ 10^(9)) — the number of aliens on the saucer and the number, modulo which you should print the answer, correspondingly.

Output
Print a single number — the answer to the problem modulo m.

Note
In the first sample the only crew member moves from segment 3 to segment 2, and then from segment 2 to segment 1 without any problems. Thus, the whole moving will take two minutes.
To briefly describe the movements in the second sample we will use value [img], which would correspond to an alien with rank i moving from the segment in which it is at the moment, to the segment number j. Using these values, we will describe the movements between the segments in the second sample: [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img], [img]; In total: the aliens need 26 moves. The remainder after dividing 26 by 8 equals 2, so the answer to this test is 2.


---

## 228B (rating 1400)
**Title:** Two Tables
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You've got two rectangular tables with sizes n_a × m_a and n_b × m_b cells. The tables consist of zeroes and ones. We will consider the rows and columns of both tables indexed starting from 1. Then we will define the element of the first table, located at the intersection of the i-th row and the j-th column, as a_i, j; we will define the element of the second table, located at the intersection of the i-th row and the j-th column, as b_i, j.
We will call the pair of integers (x, y) a shift of the second table relative to the first one. We'll call the overlap factor of the shift (x, y) value:
[img]where the variables i, j take only such values, in which the expression a_i, j·b_i + x, j + y makes sense. More formally, inequalities 1 ≤ i ≤ n_a, 1 ≤ j ≤ m_a, 1 ≤ i + x ≤ n_b, 1 ≤ j + y ≤ m_b must hold. If there are no values of variables i, j, that satisfy the given inequalities, the value of the sum is considered equal to 0.
Your task is to find the shift with the maximum overlap factor among all possible shifts.

Input
The first line contains two space-separated integers n_a, m_a (1 ≤ n_a, m_a ≤ 50) — the number of rows and columns in the first table. Then n_a lines contain m_a characters each — the elements of the first table. Each character is either a "0", or a "1".
The next line contains two space-separated integers n_b, m_b (1 ≤ n_b, m_b ≤ 50) — the number of rows and columns in the second table. Then follow the elements of the second table in the format, similar to the first table.
It is guaranteed that the first table has at least one number "1". It is guaranteed that the second table has at least one number "1".

Output
Print two space-separated integers x, y (|x|, |y| ≤ 10^(9)) — a shift with maximum overlap factor. If there are multiple solutions, print any of them.


---

## 233B (rating 1400)
**Title:** Non-square Equation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Let's consider equation:
x^(2) + s(x)·x - n = 0, where x, n are positive integers, s(x) is the function, equal to the sum of digits of number x in the decimal number system.
You are given an integer n, find the smallest positive integer root of equation x, or else determine that there are no such roots.

Input
A single line contains integer n (1 ≤ n ≤ 10^(18)) — the equation parameter.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use cin, cout streams or the %I64d specifier.

Output
Print -1, if the equation doesn't have integer positive roots. Otherwise print such smallest integer x (x > 0), that the equation given in the statement holds.

Note
In the first test case x = 1 is the minimum root. As s(1) = 1 and 1^(2) + 1·1 - 2 = 0.
In the second test case x = 10 is the minimum root. As s(10) = 1 + 0 = 1 and 10^(2) + 1·10 - 110 = 0.
In the third test case the equation has no roots.


---

## 245E (rating 1400)
**Title:** Mishap in Club
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Polycarpus just has been out of luck lately! As soon as he found a job in the "Binary Cat" cafe, the club got burgled. All ice-cream was stolen.
On the burglary night Polycarpus kept a careful record of all club visitors. Each time a visitor entered the club, Polycarpus put down character "+" in his notes. Similarly, each time a visitor left the club, Polycarpus put character "-" in his notes. We know that all cases of going in and out happened consecutively, that is, no two events happened at the same time. Polycarpus doesn't remember whether there was somebody in the club at the moment when his shift begun and at the moment when it ended.
Right now the police wonders what minimum number of distinct people Polycarpus could have seen. Assume that he sees anybody coming in or out of the club. Each person could have come in or out an arbitrary number of times.

Input
The only line of the input contains a sequence of characters "+" and "-", the characters are written one after another without any separators. The characters are written in the order, in which the corresponding events occurred. The given sequence has length from 1 to 300 characters, inclusive.

Output
Print the sought minimum number of people


---

## 248B (rating 1400)
**Title:** Chilly Willy
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Chilly Willy loves playing with numbers. He only knows prime numbers that are digits yet. These numbers are 2, 3, 5 and 7. But Willy grew rather bored of such numbers, so he came up with a few games that were connected with them.
Chilly Willy wants to find the minimum number of length n, such that it is simultaneously divisible by all numbers Willy already knows (2, 3, 5 and 7). Help him with that.
A number's length is the number of digits in its decimal representation without leading zeros.

Input
A single input line contains a single integer n (1 ≤ n ≤ 10^(5)).

Output
Print a single integer — the answer to the problem without leading zeroes, or "-1" (without the quotes), if the number that meet the problem condition does not exist.


---

## 253B (rating 1400)
**Title:** Physics Practical
*time limit: 1 second | memory limit: 256 megabytes | input: input.txt | output: output.txt*

One day Vasya was on a physics practical, performing the task on measuring the capacitance. He followed the teacher's advice and did as much as n measurements, and recorded the results in the notebook. After that he was about to show the results to the teacher, but he remembered that at the last lesson, the teacher had made his friend Petya redo the experiment because the largest and the smallest results differed by more than two times. Vasya is lazy, and he does not want to redo the experiment. He wants to do the task and go home play computer games. So he decided to cheat: before Vasya shows the measurements to the teacher, he will erase some of them, so as to make the largest and the smallest results of the remaining measurements differ in no more than two times. In other words, if the remaining measurements have the smallest result x, and the largest result y, then the inequality y ≤ 2·x must fulfill. Of course, to avoid the teacher's suspicion, Vasya wants to remove as few measurement results as possible from his notes.
Help Vasya, find what minimum number of measurement results he will have to erase from his notes so that the largest and the smallest of the remaining results of the measurements differed in no more than two times.

Input
The first line contains integer n (2 ≤ n ≤ 10^(5)) — the number of measurements Vasya made. The second line contains n integers c_1, c_2, ..., c_n (1 ≤ c_i ≤ 5000) — the results of the measurements. The numbers on the second line are separated by single spaces.

Output
Print a single integer — the minimum number of results Vasya will have to remove.

Note
In the first sample you can remove the fourth and the sixth measurement results (values 8 and 7). Then the maximum of the remaining values will be 5, and the minimum one will be 3. Or else, you can remove the third and fifth results (both equal 3). After that the largest remaining result will be 8, and the smallest one will be 4.


---

## 260A (rating 1400)
**Title:** Adding Digits
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has got two number: a and b. However, Vasya finds number a too short. So he decided to repeat the operation of lengthening number a n times.
One operation of lengthening a number means adding exactly one digit to the number (in the decimal notation) to the right provided that the resulting number is divisible by Vasya's number b. If it is impossible to obtain the number which is divisible by b, then the lengthening operation cannot be performed.
Your task is to help Vasya and print the number he can get after applying the lengthening operation to number a n times.

Input
The first line contains three integers: a, b, n (1 ≤ a, b, n ≤ 10^(5)).

Output
In a single line print the integer without leading zeros, which Vasya can get when he applies the lengthening operations to number a n times. If no such number exists, then print number -1. If there are multiple possible answers, print any of them.


---

## 261A (rating 1400)
**Title:** Maxim and Discounts
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Maxim always goes to the supermarket on Sundays. Today the supermarket has a special offer of discount systems.
There are m types of discounts. We assume that the discounts are indexed from 1 to m. To use the discount number i, the customer takes a special basket, where he puts exactly q_i items he buys. Under the terms of the discount system, in addition to the items in the cart the customer can receive at most two items from the supermarket for free. The number of the "free items" (0, 1 or 2) to give is selected by the customer. The only condition imposed on the selected "free items" is as follows: each of them mustn't be more expensive than the cheapest item out of the q_i items in the cart.
Maxim now needs to buy n items in the shop. Count the minimum sum of money that Maxim needs to buy them, if he use the discount system optimally well.
Please assume that the supermarket has enough carts for any actions. Maxim can use the same discount multiple times. Of course, Maxim can buy items without any discounts.

Input
The first line contains integer m (1 ≤ m ≤ 10^(5)) — the number of discount types. The second line contains m integers: q_1, q_2, ..., q_m (1 ≤ q_i ≤ 10^(5)).
The third line contains integer n (1 ≤ n ≤ 10^(5)) — the number of items Maxim needs. The fourth line contains n integers: a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(4)) — the items' prices.
The numbers in the lines are separated by single spaces.

Output
In a single line print a single integer — the answer to the problem.

Note
In the first sample Maxim needs to buy two items that cost 100 and get a discount for two free items that cost 50. In that case, Maxim is going to pay 200.
In the second sample the best strategy for Maxim is to buy 3 items and get 2 items for free using the discount. In that case, Maxim is going to pay 150.


---

## 270B (rating 1400)
**Title:** Multithreading
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Emuskald is addicted to Codeforces, and keeps refreshing the main page not to miss any changes in the "recent actions" list. He likes to read thread conversations where each thread consists of multiple messages.
Recent actions shows a list of n different threads ordered by the time of the latest message in the thread. When a new message is posted in a thread that thread jumps on the top of the list. No two messages of different threads are ever posted at the same time.
Emuskald has just finished reading all his opened threads and refreshes the main page for some more messages to feed his addiction. He notices that no new threads have appeared in the list and at the i-th place in the list there is a thread that was at the a_i-th place before the refresh. He doesn't want to waste any time reading old messages so he wants to open only threads with new messages.
Help Emuskald find out the number of threads that surely have new messages. A thread x surely has a new message if there is no such sequence of thread updates (posting messages) that both conditions hold:
thread x is not updated (it has no new messages);
the list order 1, 2, ..., n changes to a_1, a_2, ..., a_n.

Input
The first line of input contains an integer n, the number of threads (1 ≤ n ≤ 10^(5)). The next line contains a list of n space-separated integers a_1, a_2, ..., a_n where a_i (1 ≤ a_i ≤ n) is the old position of the i-th thread in the new list. It is guaranteed that all of the a_i are distinct.

Output
Output a single integer — the number of threads that surely contain a new message.

Note
In the first test case, threads 2 and 5 are placed before the thread 1, so these threads must contain new messages. Threads 1, 3 and 4 may contain no new messages, if only threads 2 and 5 have new messages.
In the second test case, there may be no new messages at all, since the thread order hasn't changed.
In the third test case, only thread 1 can contain no new messages.


---

## 272B (rating 1400)
**Title:** Dima and Sequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Dima got into number sequences. Now he's got sequence a_1, a_2, ..., a_n, consisting of n positive integers. Also, Dima has got a function f(x), which can be defined with the following recurrence:
f(0) = 0;
f(2·x) = f(x);
f(2·x + 1) = f(x) + 1.

Dima wonders, how many pairs of indexes (i, j) (1 ≤ i < j ≤ n) are there, such that f(a_i) = f(a_j). Help him, count the number of such pairs.

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)). The second line contains n positive integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)).
The numbers in the lines are separated by single spaces.

Output
In a single line print the answer to the problem.
Please, don't use the %lld specifier to read or write 64-bit integers in C++. It is preferred to use the cin, cout streams or the %I64d specifier.

Note
In the first sample any pair (i, j) will do, so the answer is 3.
In the second sample only pair (1, 2) will do.


---

## 277A (rating 1400)
**Title:** Learning Languages
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The "BerCorp" company has got n employees. These employees can use m approved official languages for the formal correspondence. The languages are numbered with integers from 1 to m. For each employee we have the list of languages, which he knows. This list could be empty, i. e. an employee may know no official languages. But the employees are willing to learn any number of official languages, as long as the company pays their lessons. A study course in one language for one employee costs 1 berdollar.
Find the minimum sum of money the company needs to spend so as any employee could correspond to any other one (their correspondence can be indirect, i. e. other employees can help out translating).

Input
The first line contains two integers n and m (2 ≤ n, m ≤ 100) — the number of employees and the number of languages.
Then n lines follow — each employee's language list. At the beginning of the i-th line is integer k_i (0 ≤ k_i ≤ m) — the number of languages the i-th employee knows. Next, the i-th line contains k_i integers — a_ij (1 ≤ a_ij ≤ m) — the identifiers of languages the i-th employee knows. It is guaranteed that all the identifiers in one list are distinct. Note that an employee may know zero languages.
The numbers in the lines are separated by single spaces.

Output
Print a single integer — the minimum amount of money to pay so that in the end every employee could write a letter to every other one (other employees can help out translating).

Note
In the second sample the employee 1 can learn language 2, and employee 8 can learn language 4.
In the third sample employee 2 must learn language 2.


---

## 279A (rating 1400)
**Title:** Point on Spiral
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera the horse lives on a plane. The Cartesian coordinate system is defined on this plane. Also an infinite spiral is painted on the plane. The spiral consists of segments: [(0, 0), (1, 0)], [(1, 0), (1, 1)], [(1, 1), ( - 1, 1)], [( - 1, 1), ( - 1, - 1)], [( - 1, - 1), (2, - 1)], [(2, - 1), (2, 2)] and so on. Thus, this infinite spiral passes through each integer point of the plane.
Valera the horse lives on the plane at coordinates (0, 0). He wants to walk along the spiral to point (x, y). Valera the horse has four legs, so he finds turning very difficult. Count how many times he will have to turn if he goes along a spiral from point (0, 0) to point (x, y).

Input
The first line contains two space-separated integers x and y (|x|, |y| ≤ 100).

Output
Print a single integer, showing how many times Valera has to turn.


---

## 279B (rating 1400)
**Title:** Books
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

When Valera has got some free time, he goes to the library to read some books. Today he's got t free minutes to read. That's why Valera took n books in the library and for each book he estimated the time he is going to need to read it. Let's number the books by integers from 1 to n. Valera needs a_i minutes to read the i-th book.
Valera decided to choose an arbitrary book with number i and read the books one by one, starting from this book. In other words, he will first read book number i, then book number i + 1, then book number i + 2 and so on. He continues the process until he either runs out of the free time or finishes reading the n-th book. Valera reads each book up to the end, that is, he doesn't start reading the book if he doesn't have enough free time to finish reading it.
Print the maximum number of books Valera can read.

Input
The first line contains two integers n and t (1 ≤ n ≤ 10^(5); 1 ≤ t ≤ 10^(9)) — the number of books and the number of free minutes Valera's got. The second line contains a sequence of n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(4)), where number a_i shows the number of minutes that the boy needs to read the i-th book.

Output
Print a single integer — the maximum number of books Valera can read.


---

## 284A (rating 1400)
**Title:** Cows and Primitive Roots
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

The cows have just learned what a primitive root is! Given a prime p, a primitive root [img] is an integer x (1 ≤ x < p) such that none of integers x - 1, x^(2) - 1, ..., x^(p - 2) - 1 are divisible by p, but x^(p - 1) - 1 is.
Unfortunately, computing primitive roots can be time consuming, so the cows need your help. Given a prime p, help the cows find the number of primitive roots [img].

Input
The input contains a single line containing an integer p (2 ≤ p < 2000). It is guaranteed that p is a prime.

Output
Output on a single line the number of primitive roots [img].

Note
The only primitive root [img] is 2.
The primitive roots [img] are 2 and 3.


---

## 286A (rating 1400)
**Title:** Lucky Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A permutation p of size n is the sequence p_1, p_2, ..., p_n, consisting of n distinct integers, each of them is from 1 to n (1 ≤ p_i ≤ n).
A lucky permutation is such permutation p, that any integer i (1 ≤ i ≤ n) meets this condition p_p_i = n - i + 1.
You have integer n. Find some lucky permutation p of size n.

Input
The first line contains integer n (1 ≤ n ≤ 10^(5)) — the required permutation size.

Output
Print "-1" (without the quotes) if the lucky permutation p of size n doesn't exist.
Otherwise, print n distinct integers p_1, p_2, ..., p_n (1 ≤ p_i ≤ n) after a space — the required permutation.
If there are multiple answers, you can print any of them.


---

## 289B (rating 1400)
**Title:** Polo the Penguin and Matrix
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little penguin Polo has an n × m matrix, consisting of integers. Let's index the matrix rows from 1 to n from top to bottom and let's index the columns from 1 to m from left to right. Let's represent the matrix element on the intersection of row i and column j as a_ij.
In one move the penguin can add or subtract number d from some matrix element. Find the minimum number of moves needed to make all matrix elements equal. If the described plan is impossible to carry out, say so.

Input
The first line contains three integers n, m and d (1 ≤ n, m ≤ 100, 1 ≤ d ≤ 10^(4)) — the matrix sizes and the d parameter. Next n lines contain the matrix: the j-th integer in the i-th row is the matrix element a_ij (1 ≤ a_ij ≤ 10^(4)).

Output
In a single line print a single integer — the minimum number of moves the penguin needs to make all matrix elements equal. If that is impossible, print "-1" (without the quotes).


---

## 290A (rating 1400)
**Title:** Mysterious strings
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Input
The input contains a single integer a (1 ≤ a ≤ 40).

Output
Output a single string.


---

## 290D (rating 1400)
**Title:** Orange
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

[img]
Input
The first line of the input is a string (between 1 and 50 characters long, inclusive). Each character will be a letter of English alphabet, lowercase or uppercase.
The second line of the input is an integer between 0 and 26, inclusive.

Output
Output the required string.


---

## 295A (rating 1400)
**Title:** Greg and Array
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Greg has an array a = a_1, a_2, ..., a_n and m operations. Each operation looks as: l_i, r_i, d_i, (1 ≤ l_i ≤ r_i ≤ n). To apply operation i to the array means to increase all array elements with numbers l_i, l_i + 1, ..., r_i by value d_i.
Greg wrote down k queries on a piece of paper. Each query has the following form: x_i, y_i, (1 ≤ x_i ≤ y_i ≤ m). That means that one should apply operations with numbers x_i, x_i + 1, ..., y_i to the array.
Now Greg is wondering, what the array a will be after all the queries are executed. Help Greg.

Input
The first line contains integers n, m, k (1 ≤ n, m, k ≤ 10^(5)). The second line contains n integers: a_1, a_2, ..., a_n (0 ≤ a_i ≤ 10^(5)) — the initial array.
Next m lines contain operations, the operation number i is written as three integers: l_i, r_i, d_i, (1 ≤ l_i ≤ r_i ≤ n), (0 ≤ d_i ≤ 10^(5)).
Next k lines contain the queries, the query number i is written as two integers: x_i, y_i, (1 ≤ x_i ≤ y_i ≤ m).
The numbers in the lines are separated by single spaces.

Output
On a single line print n integers a_1, a_2, ..., a_n — the array after executing all the queries. Separate the printed numbers by spaces.
Please, do not use the %lld specifier to read or write 64-bit integers in C++. It is preferred to use the cin, cout streams of the %I64d specifier.


---

## 313C (rating 1400)
**Title:** Ilya and Matrix
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Ilya is a very good-natured lion. He likes maths. Of all mathematical objects, his favourite one is matrices. Now he's faced a complicated matrix problem he needs to solve.
He's got a square 2^(n) × 2^(n)-sized matrix and 4^(n) integers. You need to arrange all these numbers in the matrix (put each number in a single individual cell) so that the beauty of the resulting matrix with numbers is maximum.
The beauty of a 2^(n) × 2^(n)-sized matrix is an integer, obtained by the following algorithm:
Find the maximum element in the matrix. Let's denote it as m.
If n = 0, then the beauty of the matrix equals m. Otherwise, a matrix can be split into 4 non-intersecting 2^(n - 1) × 2^(n - 1)-sized submatrices, then the beauty of the matrix equals the sum of number m and other four beauties of the described submatrices.

As you can see, the algorithm is recursive.
Help Ilya, solve the problem and print the resulting maximum beauty of the matrix.

Input
The first line contains integer 4^(n) (1 ≤ 4^(n) ≤ 2·10^(6)). The next line contains 4^(n) integers a_i (1 ≤ a_i ≤ 10^(9)) — the numbers you need to arrange in the 2^(n) × 2^(n)-sized matrix.

Output
On a single line print the maximum value of the beauty of the described matrix.
Please, do not use the %lld specifier to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specifier.

Note
Consider the second sample. You need to arrange the numbers in the matrix as follows:

1 2
3 4
Then the beauty of the matrix will equal: 4 + 1 + 2 + 3 + 4 = 14.


---

## 315A (rating 1400)
**Title:** Sereja and Bottles
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Sereja and his friends went to a picnic. The guys had n soda bottles just for it. Sereja forgot the bottle opener as usual, so the guys had to come up with another way to open bottles.
Sereja knows that the i-th bottle is from brand a_i, besides, you can use it to open other bottles of brand b_i. You can use one bottle to open multiple other bottles. Sereja can open bottle with opened bottle or closed bottle.
Knowing this, Sereja wants to find out the number of bottles they've got that they won't be able to open in any way. Help him and find this number.

Input
The first line contains integer n (1 ≤ n ≤ 100) — the number of bottles. The next n lines contain the bottles' description. The i-th line contains two integers a_i, b_i (1 ≤ a_i, b_i ≤ 1000) — the description of the i-th bottle.

Output
In a single line print a single integer — the answer to the problem.


---

## 316A2 (rating 1400)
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

## 331A1 (rating 1400)
**Title:** Oh Sweet Beaverette
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

— Oh my sweet Beaverette, would you fancy a walk along a wonderful woodland belt with me?
— Of course, my Smart Beaver! Let us enjoy the splendid view together. How about Friday night?
At this point the Smart Beaver got rushing. Everything should be perfect by Friday, so he needed to prepare the belt to the upcoming walk. He needed to cut down several trees.
Let's consider the woodland belt as a sequence of trees. Each tree i is described by the esthetic appeal a_i — some trees are very esthetically pleasing, others are 'so-so', and some trees are positively ugly!
The Smart Beaver calculated that he needed the following effects to win the Beaverette's heart:
The first objective is to please the Beaverette: the sum of esthetic appeal of the remaining trees must be maximum possible;
the second objective is to surprise the Beaverette: the esthetic appeal of the first and the last trees in the resulting belt must be the same;
and of course, the walk should be successful: there must be at least two trees in the woodland belt left.

Now help the Smart Beaver! Which trees does he need to cut down to win the Beaverette's heart?

Input
The first line contains a single integer n — the initial number of trees in the woodland belt, 2 ≤ n. The second line contains space-separated integers a_i — the esthetic appeals of each tree. All esthetic appeals do not exceed 10^(9) in their absolute value.
to get 30 points, you need to solve the problem with constraints: n ≤ 100 (subproblem A1);
to get 100 points, you need to solve the problem with constraints: n ≤ 3·10^(5) (subproblems A1+A2).

Output
In the first line print two integers — the total esthetic appeal of the woodland belt after the Smart Beaver's intervention and the number of the cut down trees k.
In the next line print k integers — the numbers of the trees the Beaver needs to cut down. Assume that the trees are numbered from 1 to n from left to right.
If there are multiple solutions, print any of them. It is guaranteed that at least two trees have equal esthetic appeal.


---

## 334B (rating 1400)
**Title:** Eight Point Sets
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Gerald is very particular to eight point sets. He thinks that any decent eight point set must consist of all pairwise intersections of three distinct integer vertical straight lines and three distinct integer horizontal straight lines, except for the average of these nine points. In other words, there must be three integers x_1, x_2, x_3 and three more integers y_1, y_2, y_3, such that x_1 < x_2 < x_3, y_1 < y_2 < y_3 and the eight point set consists of all points (x_i, y_j) (1 ≤ i, j ≤ 3), except for point (x_2, y_2).
You have a set of eight points. Find out if Gerald can use this set?

Input
The input consists of eight lines, the i-th line contains two space-separated integers x_i and y_i (0 ≤ x_i, y_i ≤ 10^(6)). You do not have any other conditions for these points.

Output
In a single line print word "respectable", if the given set of points corresponds to Gerald's decency rules, and "ugly" otherwise.


---

## 335A (rating 1400)
**Title:** Banana
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Piegirl is buying stickers for a project. Stickers come on sheets, and each sheet of stickers contains exactly n stickers. Each sticker has exactly one character printed on it, so a sheet of stickers can be described by a string of length n. Piegirl wants to create a string s using stickers. She may buy as many sheets of stickers as she wants, and may specify any string of length n for the sheets, but all the sheets must be identical, so the string is the same for all sheets. Once she attains the sheets of stickers, she will take some of the stickers from the sheets and arrange (in any order) them to form s. Determine the minimum number of sheets she has to buy, and provide a string describing a possible sheet of stickers she should buy.

Input
The first line contains string s (1 ≤ |s| ≤ 1000), consisting of lowercase English characters only. The second line contains an integer n (1 ≤ n ≤ 1000).

Output
On the first line, print the minimum number of sheets Piegirl has to buy. On the second line, print a string consisting of n lower case English characters. This string should describe a sheet of stickers that Piegirl can buy in order to minimize the number of sheets. If Piegirl cannot possibly form the string s, print instead a single line with the number -1.

Note
In the second example, Piegirl can order 3 sheets of stickers with the characters "nab". She can take characters "nab" from the first sheet, "na" from the second, and "a" from the third, and arrange them to from "banana".


---

## 337B (rating 1400)
**Title:** Routine Problem
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Manao has a monitor. The screen of the monitor has horizontal to vertical length ratio a:b. Now he is going to watch a movie. The movie's frame has horizontal to vertical length ratio c:d. Manao adjusts the view in such a way that the movie preserves the original frame ratio, but also occupies as much space on the screen as possible and fits within it completely. Thus, he may have to zoom the movie in or out, but Manao will always change the frame proportionally in both dimensions.
Calculate the ratio of empty screen (the part of the screen not occupied by the movie) to the total screen size. Print the answer as an irreducible fraction p / q.

Input
A single line contains four space-separated integers a, b, c, d (1 ≤ a, b, c, d ≤ 1000).

Output
Print the answer to the problem as "p/q", where p is a non-negative integer, q is a positive integer and numbers p and q don't have a common divisor larger than 1.

Note
Sample 1. Manao's monitor has a square screen. The movie has 3:2 horizontal to vertical length ratio. Obviously, the movie occupies most of the screen if the width of the picture coincides with the width of the screen. In this case, only 2/3 of the monitor will project the movie in the horizontal dimension: [img]
Sample 2. This time the monitor's width is 4/3 times larger than its height and the movie's frame is square. In this case, the picture must take up the whole monitor in the vertical dimension and only 3/4 in the horizontal dimension: [img]


---

## 357B (rating 1400)
**Title:** Flag Day
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

In Berland, there is the national holiday coming — the Flag Day. In the honor of this event the president of the country decided to make a big dance party and asked your agency to organize it. He has several conditions:
overall, there must be m dances;
exactly three people must take part in each dance;
each dance must have one dancer in white clothes, one dancer in red clothes and one dancer in blue clothes (these are the colors of the national flag of Berland).

The agency has n dancers, and their number can be less than 3m. That is, some dancers will probably have to dance in more than one dance. All of your dancers must dance on the party. However, if some dance has two or more dancers from a previous dance, then the current dance stops being spectacular. Your agency cannot allow that to happen, so each dance has at most one dancer who has danced in some previous dance.
You considered all the criteria and made the plan for the m dances: each dance had three dancers participating in it. Your task is to determine the clothes color for each of the n dancers so that the President's third condition fulfilled: each dance must have a dancer in white, a dancer in red and a dancer in blue. The dancers cannot change clothes between the dances.

Input
The first line contains two space-separated integers n (3 ≤ n ≤ 10^(5)) and m (1 ≤ m ≤ 10^(5)) — the number of dancers and the number of dances, correspondingly. Then m lines follow, describing the dances in the order of dancing them. The i-th line contains three distinct integers — the numbers of the dancers that take part in the i-th dance. The dancers are numbered from 1 to n. Each dancer takes part in at least one dance.

Output
Print n space-separated integers: the i-th number must represent the color of the i-th dancer's clothes (1 for white, 2 for red, 3 for blue). If there are multiple valid solutions, print any of them. It is guaranteed that at least one solution exists.


---

## 358A (rating 1400)
**Title:** Dima and Continuous Line
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Dima and Seryozha live in an ordinary dormitory room for two. One day Dima had a date with his girl and he asked Seryozha to leave the room. As a compensation, Seryozha made Dima do his homework.
The teacher gave Seryozha the coordinates of n distinct points on the abscissa axis and asked to consecutively connect them by semi-circus in a certain order: first connect the first point with the second one, then connect the second point with the third one, then the third one with the fourth one and so on to the n-th point. Two points with coordinates (x_1, 0) and (x_2, 0) should be connected by a semi-circle that passes above the abscissa axis with the diameter that coincides with the segment between points. Seryozha needs to find out if the line on the picture intersects itself. For clarifications, see the picture Seryozha showed to Dima (the left picture has self-intersections, the right picture doesn't have any).
[img] Seryozha is not a small boy, so the coordinates of the points can be rather large. Help Dima cope with the problem.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(3)). The second line contains n distinct integers x_1, x_2, ..., x_n ( - 10^(6) ≤ x_i ≤ 10^(6)) — the i-th point has coordinates (x_i, 0). The points are not necessarily sorted by their x coordinate.

Output
In the single line print "yes" (without the quotes), if the line has self-intersections. Otherwise, print "no" (without the quotes).

Note
The first test from the statement is on the picture to the left, the second test is on the picture to the right.


---

## 359B (rating 1400)
**Title:** Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

A permutation p is an ordered group of numbers p_1, p_2, ..., p_n, consisting of n distinct positive integers, each is no more than n. We'll define number n as the length of permutation p_1, p_2, ..., p_n.
Simon has a positive integer n and a non-negative integer k, such that 2k ≤ n. Help him find permutation a of length 2n, such that it meets this equation: [img].

Input
The first line contains two integers n and k (1 ≤ n ≤ 50000, 0 ≤ 2k ≤ n).

Output
Print 2n integers a_1, a_2, ..., a_2n — the required permutation a. It is guaranteed that the solution exists. If there are multiple solutions, you can print any of them.

Note
Record |x| represents the absolute value of number x.
In the first sample |1 - 2| - |1 - 2| = 0.
In the second sample |3 - 2| + |1 - 4| - |3 - 2 + 1 - 4| = 1 + 3 - 2 = 2.
In the third sample |2 - 7| + |4 - 6| + |1 - 3| + |5 - 8| - |2 - 7 + 4 - 6 + 1 - 3 + 5 - 8| = 12 - 12 = 0.


---

## 363C (rating 1400)
**Title:** Fixing Typos
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Many modern text editors automatically check the spelling of the user's text. Some editors even suggest how to correct typos.
In this problem your task to implement a small functionality to correct two types of typos in a word. We will assume that three identical letters together is a typo (for example, word "helllo" contains a typo). Besides, a couple of identical letters immediately followed by another couple of identical letters is a typo too (for example, words "helloo" and "wwaatt" contain typos).
Write a code that deletes the minimum number of letters from a word, correcting described typos in the word. You are allowed to delete letters from both ends and from the middle of the word.

Input
The single line of the input contains word s, its length is from 1 to 200000 characters. The given word s consists of lowercase English letters.

Output
Print such word t that it doesn't contain any typos described in the problem statement and is obtained from s by deleting the least number of letters.
If there are multiple solutions, print any of them.

Note
The second valid answer to the test from the statement is "heloo".


---

## 369B (rating 1400)
**Title:** Valera and Contest
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera loves to participate in competitions. Especially in programming contests. Today he has participated in the contest with his team, consisting of n students (including Valera). This contest was an individual competition, so each student in the team solved problems individually.
After the contest was over, Valera was interested in results. He found out that:
each student in the team scored at least l points and at most r points;
in total, all members of the team scored exactly s_all points;
the total score of the k members of the team who scored the most points is equal to exactly s_k; more formally, if a_1, a_2, ..., a_n is the sequence of points earned by the team of students in the non-increasing order (a_1 ≥ a_2 ≥ ... ≥ a_n), then s_k = a_1 + a_2 + ... + a_k.

However, Valera did not find out exactly how many points each of n students scored. Valera asked you to recover any distribution of scores between the students of the team, such that all the conditions above are met.

Input
The first line of the input contains exactly six integers n, k, l, r, s_all, s_k (1 ≤ n, k, l, r ≤ 1000; l ≤ r; k ≤ n; 1 ≤ s_k ≤ s_all ≤ 10^(6)).
It's guaranteed that the input is such that the answer exists.

Output
Print exactly n integers a_1, a_2, ..., a_n — the number of points each student scored. If there are multiple solutions, you can print any of them. You can print the distribution of points in any order.


---

## 379C (rating 1400)
**Title:** New Year Ratings Change
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

One very well-known internet resource site (let's call it X) has come up with a New Year adventure. Specifically, they decided to give ratings to all visitors.
There are n users on the site, for each user we know the rating value he wants to get as a New Year Present. We know that user i wants to get at least a_i rating units as a present.
The X site is administered by very creative and thrifty people. On the one hand, they want to give distinct ratings and on the other hand, the total sum of the ratings in the present must be as small as possible.
Help site X cope with the challenging task of rating distribution. Find the optimal distribution.

Input
The first line contains integer n (1 ≤ n ≤ 3·10^(5)) — the number of users on the site. The next line contains integer sequence a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(9)).

Output
Print a sequence of integers b_1, b_2, ..., b_n. Number b_i means that user i gets b_i of rating as a present. The printed sequence must meet the problem conditions.
If there are multiple optimal solutions, print any of them.


---

## 386B (rating 1400)
**Title:** Fly, freebies, fly!
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Everyone loves a freebie. Especially students.
It is well-known that if in the night before exam a student opens window, opens the student's record-book and shouts loudly three times "Fly, freebie, fly!" — then flown freebie helps him to pass the upcoming exam.
In the night before the exam on mathematical analysis n students living in dormitory shouted treasured words. The i-th student made a sacrament at the time t_i, where t_i is the number of seconds elapsed since the beginning of the night.
It is known that the freebie is a capricious and willful lady. That night the freebie was near dormitory only for T seconds. Therefore, if for two students their sacrament times differ for more than T, then the freebie didn't visit at least one of them.
Since all students are optimists, they really want to know what is the maximal number of students visited by the freebie can be.

Input
The first line of the input contains integer n (1 ≤ n ≤ 100), where n — the number of students shouted "Fly, freebie, fly!" The second line contains n positive integers t_i (1 ≤ t_i ≤ 1000).
The last line contains integer T (1 ≤ T ≤ 1000) — the time interval during which the freebie was near the dormitory.

Output
Print a single integer — the largest number of people who will pass exam tomorrow because of the freebie visit.


---

## 388A (rating 1400)
**Title:** Fox and Box Accumulation
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Fox Ciel has n boxes in her room. They have the same size and weight, but they might have different strength. The i-th box can hold at most x_i boxes on its top (we'll call x_i the strength of the box).
Since all the boxes have the same size, Ciel cannot put more than one box directly on the top of some box. For example, imagine Ciel has three boxes: the first has strength 2, the second has strength 1 and the third has strength 1. She cannot put the second and the third box simultaneously directly on the top of the first one. But she can put the second box directly on the top of the first one, and then the third box directly on the top of the second one. We will call such a construction of boxes a pile.
[img]Fox Ciel wants to construct piles from all the boxes. Each pile will contain some boxes from top to bottom, and there cannot be more than x_i boxes on the top of i-th box. What is the minimal number of piles she needs to construct?

Input
The first line contains an integer n (1 ≤ n ≤ 100). The next line contains n integers x_1, x_2, ..., x_n (0 ≤ x_i ≤ 100).

Output
Output a single integer — the minimal possible number of piles.

Note
In example 1, one optimal way is to build 2 piles: the first pile contains boxes 1 and 3 (from top to bottom), the second pile contains only box 2.
[img]In example 2, we can build only 1 pile that contains boxes 1, 2, 3, 4, 5 (from top to bottom).
[img]


---

## 401C (rating 1400)
**Title:** Team
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Now it's time of Olympiads. Vanya and Egor decided to make his own team to take part in a programming Olympiad. They've been best friends ever since primary school and hopefully, that can somehow help them in teamwork.
For each team Olympiad, Vanya takes his play cards with numbers. He takes only the cards containing numbers 1 and 0. The boys are very superstitious. They think that they can do well at the Olympiad if they begin with laying all the cards in a row so that:
there wouldn't be a pair of any side-adjacent cards with zeroes in a row;
there wouldn't be a group of three consecutive cards containing numbers one.

Today Vanya brought n cards with zeroes and m cards with numbers one. The number of cards was so much that the friends do not know how to put all those cards in the described way. Help them find the required arrangement of the cards or else tell the guys that it is impossible to arrange cards in such a way.

Input
The first line contains two integers: n (1 ≤ n ≤ 10^(6)) — the number of cards containing number 0; m (1 ≤ m ≤ 10^(6)) — the number of cards containing number 1.

Output
In a single line print the required sequence of zeroes and ones without any spaces. If such sequence is impossible to obtain, print -1.


---

## 402B (rating 1400)
**Title:** Trees in a Row
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

The Queen of England has n trees growing in a row in her garden. At that, the i-th (1 ≤ i ≤ n) tree from the left has height a_i meters. Today the Queen decided to update the scenery of her garden. She wants the trees' heights to meet the condition: for all i (1 ≤ i < n), a_i + 1 - a_i = k, where k is the number the Queen chose.
Unfortunately, the royal gardener is not a machine and he cannot fulfill the desire of the Queen instantly! In one minute, the gardener can either decrease the height of a tree to any positive integer height or increase the height of a tree to any positive integer height. How should the royal gardener act to fulfill a whim of Her Majesty in the minimum number of minutes?

Input
The first line contains two space-separated integers: n, k (1 ≤ n, k ≤ 1000). The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000) — the heights of the trees in the row.

Output
In the first line print a single integer p — the minimum number of minutes the gardener needs. In the next p lines print the description of his actions.
If the gardener needs to increase the height of the j-th (1 ≤ j ≤ n) tree from the left by x (x ≥ 1) meters, then print in the corresponding line "+ j x". If the gardener needs to decrease the height of the j-th (1 ≤ j ≤ n) tree from the left by x (x ≥ 1) meters, print on the corresponding line "- j x".
If there are multiple ways to make a row of trees beautiful in the minimum number of actions, you are allowed to print any of them.


---

## 413C (rating 1400)
**Title:** Jeopardy!
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

'Jeopardy!' is an intellectual game where players answer questions and earn points. Company Q conducts a simplified 'Jeopardy!' tournament among the best IT companies. By a lucky coincidence, the old rivals made it to the finals: company R1 and company R2.
The finals will have n questions, m of them are auction questions and n - m of them are regular questions. Each question has a price. The price of the i-th question is a_i points. During the game the players chose the questions. At that, if the question is an auction, then the player who chose it can change the price if the number of his current points is strictly larger than the price of the question. The new price of the question cannot be less than the original price and cannot be greater than the current number of points of the player who chose the question. The correct answer brings the player the points equal to the price of the question. The wrong answer to the question reduces the number of the player's points by the value of the question price.
The game will go as follows. First, the R2 company selects a question, then the questions are chosen by the one who answered the previous question correctly. If no one answered the question, then the person who chose last chooses again.
All R2 employees support their team. They want to calculate what maximum possible number of points the R2 team can get if luck is on their side during the whole game (they will always be the first to correctly answer questions). Perhaps you are not going to be surprised, but this problem was again entrusted for you to solve.

Input
The first line contains two space-separated integers n and m (1 ≤ n, m ≤ 100; m ≤ min(n, 30)) — the total number of questions and the number of auction questions, correspondingly. The second line contains n space-separated integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(7)) — the prices of the questions. The third line contains m distinct integers b_i (1 ≤ b_i ≤ n) — the numbers of auction questions. Assume that the questions are numbered from 1 to n.

Output
In the single line, print the answer to the problem — the maximum points the R2 company can get if it plays optimally well. It is guaranteed that the answer fits into the integer 64-bit signed type.


---

## 414B (rating 1400)
**Title:** Mashmokh and ACM
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Mashmokh's boss, Bimokh, didn't like Mashmokh. So he fired him. Mashmokh decided to go to university and participate in ACM instead of finding a new job. He wants to become a member of Bamokh's team. In order to join he was given some programming tasks and one week to solve them. Mashmokh is not a very experienced programmer. Actually he is not a programmer at all. So he wasn't able to solve them. That's why he asked you to help him with these tasks. One of these tasks is the following.
A sequence of l integers b_1, b_2, ..., b_l (1 ≤ b_1 ≤ b_2 ≤ ... ≤ b_l ≤ n) is called good if each number divides (without a remainder) by the next number in the sequence. More formally [img] for all i (1 ≤ i ≤ l - 1).
Given n and k find the number of good sequences of length k. As the answer can be rather large print it modulo 1000000007 (10^(9) + 7).

Input
The first line of input contains two space-separated integers n, k (1 ≤ n, k ≤ 2000).

Output
Output a single integer — the number of good sequences of length k modulo 1000000007 (10^(9) + 7).

Note
In the first sample the good sequences are: [1, 1], [2, 2], [3, 3], [1, 2], [1, 3].


---

## 416A (rating 1400)
**Title:** Guess a number!
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

A TV show called "Guess a number!" is gathering popularity. The whole Berland, the old and the young, are watching the show.
The rules are simple. The host thinks of an integer y and the participants guess it by asking questions to the host. There are four types of acceptable questions:
Is it true that y is strictly larger than number x?
Is it true that y is strictly smaller than number x?
Is it true that y is larger than or equal to number x?
Is it true that y is smaller than or equal to number x?

On each question the host answers truthfully, "yes" or "no".
Given the sequence of questions and answers, find any integer value of y that meets the criteria of all answers. If there isn't such value, print "Impossible".

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 10000) — the number of questions (and answers). Next n lines each contain one question and one answer to it. The format of each line is like that: "sign x answer", where the sign is:
">" (for the first type queries),
"<" (for the second type queries),
">=" (for the third type queries),
"<=" (for the fourth type queries).

All values of x are integer and meet the inequation - 10^(9) ≤ x ≤ 10^(9). The answer is an English letter "Y" (for "yes") or "N" (for "no").
Consequtive elements in lines are separated by a single space.

Output
Print any of such integers y, that the answers to all the queries are correct. The printed number y must meet the inequation - 2·10^(9) ≤ y ≤ 2·10^(9). If there are many answers, print any of them. If such value doesn't exist, print word "Impossible" (without the quotes).


---

## 417B (rating 1400)
**Title:** Crash
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

During the "Russian Code Cup" programming competition, the testing system stores all sent solutions for each participant. We know that many participants use random numbers in their programs and are often sent several solutions with the same source code to check.
Each participant is identified by some unique positive integer k, and each sent solution A is characterized by two numbers: x — the number of different solutions that are sent before the first solution identical to A, and k — the number of the participant, who is the author of the solution. Consequently, all identical solutions have the same x.
It is known that the data in the testing system are stored in the chronological order, that is, if the testing system has a solution with number x (x > 0) of the participant with number k, then the testing system has a solution with number x - 1 of the same participant stored somewhere before.
During the competition the checking system crashed, but then the data of the submissions of all participants have been restored. Now the jury wants to verify that the recovered data is in chronological order. Help the jury to do so.

Input
The first line of the input contains an integer n (1 ≤ n ≤ 10^(5)) — the number of solutions. Each of the following n lines contains two integers separated by space x and k (0 ≤ x ≤ 10^(5); 1 ≤ k ≤ 10^(5)) — the number of previous unique solutions and the identifier of the participant.

Output
A single line of the output should contain «YES» if the data is in chronological order, and «NO» otherwise.


---

## 417C (rating 1400)
**Title:** Football
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

One day, at the "Russian Code Cup" event it was decided to play football as an out of competition event. All participants was divided into n teams and played several matches, two teams could not play against each other more than once.
The appointed Judge was the most experienced member — Pavel. But since he was the wisest of all, he soon got bored of the game and fell asleep. Waking up, he discovered that the tournament is over and the teams want to know the results of all the matches.
Pavel didn't want anyone to discover about him sleeping and not keeping an eye on the results, so he decided to recover the results of all games. To do this, he asked all the teams and learned that the real winner was friendship, that is, each team beat the other teams exactly k times. Help Pavel come up with chronology of the tournir that meets all the conditions, or otherwise report that there is no such table.

Input
The first line contains two integers — n and k (1 ≤ n, k ≤ 1000).

Output
In the first line print an integer m — number of the played games. The following m lines should contain the information about all the matches, one match per line. The i-th line should contain two integers a_i and b_i (1 ≤ a_i, b_i ≤ n; a_i ≠ b_i). The numbers a_i and b_i mean, that in the i-th match the team with number a_i won against the team with number b_i. You can assume, that the teams are numbered from 1 to n.
If a tournir that meets the conditions of the problem does not exist, then print -1.


---

## 430B (rating 1400)
**Title:** Balls Game
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Iahub is training for the IOI. What is a better way to train than playing a Zuma-like game?
There are n balls put in a row. Each ball is colored in one of k colors. Initially the row doesn't contain three or more contiguous balls with the same color. Iahub has a single ball of color x. He can insert his ball at any position in the row (probably, between two other balls). If at any moment there are three or more contiguous balls of the same color in the row, they are destroyed immediately. This rule is applied multiple times, until there are no more sets of 3 or more contiguous balls of the same color.
For example, if Iahub has the row of balls [black, black, white, white, black, black] and a white ball, he can insert the ball between two white balls. Thus three white balls are destroyed, and then four black balls become contiguous, so all four balls are destroyed. The row will not contain any ball in the end, so Iahub can destroy all 6 balls.
Iahub wants to destroy as many balls as possible. You are given the description of the row of balls, and the color of Iahub's ball. Help Iahub train for the IOI by telling him the maximum number of balls from the row he can destroy.

Input
The first line of input contains three integers: n (1 ≤ n ≤ 100), k (1 ≤ k ≤ 100) and x (1 ≤ x ≤ k). The next line contains n space-separated integers c_1, c_2, ..., c_n (1 ≤ c_i ≤ k). Number c_i means that the i-th ball in the row has color c_i.
It is guaranteed that the initial row of balls will never contain three or more contiguous balls of the same color.

Output
Print a single integer — the maximum number of balls Iahub can destroy.


---

## 435B (rating 1400)
**Title:** Pasha Maximizes
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Pasha has a positive integer a without leading zeroes. Today he decided that the number is too small and he should make it larger. Unfortunately, the only operation Pasha can do is to swap two adjacent decimal digits of the integer.
Help Pasha count the maximum number he can get if he has the time to make at most k swaps.

Input
The single line contains two integers a and k (1 ≤ a ≤ 10^(18); 0 ≤ k ≤ 100).

Output
Print the maximum number that Pasha can get if he makes at most k swaps.


---

## 436B (rating 1400)
**Title:** Om Nom and Spiders
*time limit: 3 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Om Nom really likes candies and doesn't like spiders as they frequently steal candies. One day Om Nom fancied a walk in a park. Unfortunately, the park has some spiders and Om Nom doesn't want to see them at all.
[img] The park can be represented as a rectangular n × m field. The park has k spiders, each spider at time 0 is at some cell of the field. The spiders move all the time, and each spider always moves in one of the four directions (left, right, down, up). In a unit of time, a spider crawls from his cell to the side-adjacent cell in the corresponding direction. If there is no cell in the given direction, then the spider leaves the park. The spiders do not interfere with each other as they move. Specifically, one cell can have multiple spiders at the same time.
Om Nom isn't yet sure where to start his walk from but he definitely wants:
to start walking at time 0 at an upper row cell of the field (it is guaranteed that the cells in this row do not contain any spiders);
to walk by moving down the field towards the lowest row (the walk ends when Om Nom leaves the boundaries of the park).

We know that Om Nom moves by jumping. One jump takes one time unit and transports the little monster from his cell to either a side-adjacent cell on the lower row or outside the park boundaries.
Each time Om Nom lands in a cell he sees all the spiders that have come to that cell at this moment of time. Om Nom wants to choose the optimal cell to start the walk from. That's why he wonders: for each possible starting cell, how many spiders will he see during the walk if he starts from this cell? Help him and calculate the required value for each possible starting cell.

Input
The first line contains three integers n, m, k (2 ≤ n, m ≤ 2000; 0 ≤ k ≤ m(n - 1)).
Each of the next n lines contains m characters — the description of the park. The characters in the i-th line describe the i-th row of the park field. If the character in the line equals ".", that means that the corresponding cell of the field is empty; otherwise, the character in the line will equal one of the four characters: "L" (meaning that this cell has a spider at time 0, moving left), "R" (a spider moving right), "U" (a spider moving up), "D" (a spider moving down).
It is guaranteed that the first row doesn't contain any spiders. It is guaranteed that the description of the field contains no extra characters. It is guaranteed that at time 0 the field contains exactly k spiders.

Output
Print m integers: the j-th integer must show the number of spiders Om Nom will see if he starts his walk from the j-th cell of the first row. The cells in any row of the field are numbered from left to right.

Note
Consider the first sample. The notes below show how the spider arrangement changes on the field over time:

... ... ..U ...
R.L -> .*U -> L.R -> ...
R.U .R. ..R ...

Character "*" represents a cell that contains two spiders at the same time.
If Om Nom starts from the first cell of the first row, he won't see any spiders.
If he starts from the second cell, he will see two spiders at time 1.
If he starts from the third cell, he will see two spiders: one at time 1, the other one at time 2.


---

## 437C (rating 1400)
**Title:** The Child and Toy
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

On Children's Day, the child got a toy from Delayyy as a present. However, the child is so naughty that he can't wait to destroy the toy.
The toy consists of n parts and m ropes. Each rope links two parts, but every pair of parts is linked by at most one rope. To split the toy, the child must remove all its parts. The child can remove a single part at a time, and each remove consume an energy. Let's define an energy value of part i as v_i. The child spend v_f_1 + v_f_2 + ... + v_f_k energy for removing part i where f_1, f_2, ..., f_k are the parts that are directly connected to the i-th and haven't been removed.
Help the child to find out, what is the minimum total energy he should spend to remove all n parts.

Input
The first line contains two integers n and m (1 ≤ n ≤ 1000; 0 ≤ m ≤ 2000). The second line contains n integers: v_1, v_2, ..., v_n (0 ≤ v_i ≤ 10^(5)). Then followed m lines, each line contains two integers x_i and y_i, representing a rope from part x_i to part y_i (1 ≤ x_i, y_i ≤ n; x_i ≠ y_i).
Consider all the parts are numbered from 1 to n.

Output
Output the minimum total energy the child should spend to remove all n parts of the toy.

Note
One of the optimal sequence of actions in the first sample is:
First, remove part 3, cost of the action is 20.
Then, remove part 2, cost of the action is 10.
Next, remove part 4, cost of the action is 10.
At last, remove part 1, cost of the action is 0.

So the total energy the child paid is 20 + 10 + 10 + 0 = 40, which is the minimum.
In the second sample, the child will spend 400 no matter in what order he will remove the parts.


---

## 441B (rating 1400)
**Title:** Valera and Fruits
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Valera loves his garden, where n fruit trees grow.
This year he will enjoy a great harvest! On the i-th tree b_i fruit grow, they will ripen on a day number a_i. Unfortunately, the fruit on the tree get withered, so they can only be collected on day a_i and day a_i + 1 (all fruits that are not collected in these two days, become unfit to eat).
Valera is not very fast, but there are some positive points. Valera is ready to work every day. In one day, Valera can collect no more than v fruits. The fruits may be either from the same tree, or from different ones. What is the maximum amount of fruit Valera can collect for all time, if he operates optimally well?

Input
The first line contains two space-separated integers n and v (1 ≤ n, v ≤ 3000) — the number of fruit trees in the garden and the number of fruits that Valera can collect in a day.
Next n lines contain the description of trees in the garden. The i-th line contains two space-separated integers a_i and b_i (1 ≤ a_i, b_i ≤ 3000) — the day the fruits ripen on the i-th tree and the number of fruits on the i-th tree.

Output
Print a single integer — the maximum number of fruit that Valera can collect.

Note
In the first sample, in order to obtain the optimal answer, you should act as follows.
On the first day collect 3 fruits from the 1-st tree.
On the second day collect 1 fruit from the 2-nd tree and 2 fruits from the 1-st tree.
On the third day collect the remaining fruits from the 2-nd tree.

In the second sample, you can only collect 60 fruits, the remaining fruit will simply wither.


---

## 445B (rating 1400)
**Title:** DZY Loves Chemistry
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

DZY loves chemistry, and he enjoys mixing chemicals.
DZY has n chemicals, and m pairs of them will react. He wants to pour these chemicals into a test tube, and he needs to pour them in one by one, in any order.
Let's consider the danger of a test tube. Danger of an empty test tube is 1. And every time when DZY pours a chemical, if there are already one or more chemicals in the test tube that can react with it, the danger of the test tube will be multiplied by 2. Otherwise the danger remains as it is.
Find the maximum possible danger after pouring all the chemicals one by one in optimal order.

Input
The first line contains two space-separated integers n and m [img].
Each of the next m lines contains two space-separated integers x_i and y_i (1 ≤ x_i < y_i ≤ n). These integers mean that the chemical x_i will react with the chemical y_i. Each pair of chemicals will appear at most once in the input.
Consider all the chemicals numbered from 1 to n in some order.

Output
Print a single integer — the maximum possible danger.

Note
In the first sample, there's only one way to pour, and the danger won't increase.
In the second sample, no matter we pour the 1st chemical first, or pour the 2nd chemical first, the answer is always 2.
In the third sample, there are four ways to achieve the maximum possible danger: 2-1-3, 2-3-1, 1-2-3 and 3-2-1 (that is the numbers of the chemicals in order of pouring).


---

## 448B (rating 1400)
**Title:** Suffix Structures
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Bizon the Champion isn't just a bison. He also is a favorite of the "Bizons" team.
At a competition the "Bizons" got the following problem: "You are given two distinct words (strings of English letters), s and t. You need to transform word s into word t". The task looked simple to the guys because they know the suffix data structures well. Bizon Senior loves suffix automaton. By applying it once to a string, he can remove from this string any single character. Bizon Middle knows suffix array well. By applying it once to a string, he can swap any two characters of this string. The guys do not know anything about the suffix tree, but it can help them do much more.
Bizon the Champion wonders whether the "Bizons" can solve the problem. Perhaps, the solution do not require both data structures. Find out whether the guys can solve the problem and if they can, how do they do it? Can they solve it either only with use of suffix automaton or only with use of suffix array or they need both structures? Note that any structure may be used an unlimited number of times, the structures may be used in any order.

Input
The first line contains a non-empty word s. The second line contains a non-empty word t. Words s and t are different. Each word consists only of lowercase English letters. Each word contains at most 100 letters.

Output
In the single line print the answer to the problem. Print "need tree" (without the quotes) if word s cannot be transformed into word t even with use of both suffix array and suffix automaton. Print "automaton" (without the quotes) if you need only the suffix automaton to solve the problem. Print "array" (without the quotes) if you need only the suffix array to solve the problem. Print "both" (without the quotes), if you need both data structures to solve the problem.
It's guaranteed that if you can solve the problem only with use of suffix array, then it is impossible to solve it only with use of suffix automaton. This is also true for suffix automaton.

Note
In the third sample you can act like that: first transform "both" into "oth" by removing the first character using the suffix automaton and then make two swaps of the string using the suffix array and get "hot".


---

## 470A (rating 1400)
**Title:** Crystal Ball Sequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Crystal ball sequence on hexagonal lattice is defined as follows: n-th element is the number of lattice points inside a hexagon with (n + 1) points on each side. The formula is H_n = 3·n·(n + 1) + 1. You are given n; calculate n-th element of the sequence.

Input
The only line of input contains an integer n (0 ≤ n ≤ 9).

Output
Output the n-th element of crystal ball sequence.


---

## 472C (rating 1400)
**Title:** Design Tutorial: Make It Nondeterministic
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

A way to make a new task is to make it nondeterministic or probabilistic. For example, the hard task of Topcoder SRM 595, Constellation, is the probabilistic version of a convex hull.
Let's try to make a new task. Firstly we will use the following task. There are n people, sort them by their name. It is just an ordinary sorting problem, but we can make it more interesting by adding nondeterministic element. There are n people, each person will use either his/her first name or last name as a handle. Can the lexicographical order of the handles be exactly equal to the given permutation p?
More formally, if we denote the handle of the i-th person as h_i, then the following condition must hold: [img].

Input
The first line contains an integer n (1 ≤ n ≤ 10^(5)) — the number of people.
The next n lines each contains two strings. The i-th line contains strings f_i and s_i (1 ≤ |f_i|, |s_i| ≤ 50) — the first name and last name of the i-th person. Each string consists only of lowercase English letters. All of the given 2n strings will be distinct.
The next line contains n distinct integers: p_1, p_2, ..., p_n (1 ≤ p_i ≤ n).

Output
If it is possible, output "YES", otherwise output "NO".

Note
In example 1 and 2, we have 3 people: tourist, Petr and me (cgy4ever). You can see that whatever handle is chosen, I must be the first, then tourist and Petr must be the last.
In example 3, if Copernicus uses "copernicus" as his handle, everything will be alright.


---

## 475B (rating 1400)
**Title:** Strongly Connected City
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Imagine a city with n horizontal streets crossing m vertical streets, forming an (n - 1) × (m - 1) grid. In order to increase the traffic flow, mayor of the city has decided to make each street one way. This means in each horizontal street, the traffic moves only from west to east or only from east to west. Also, traffic moves only from north to south or only from south to north in each vertical street. It is possible to enter a horizontal street from a vertical street, or vice versa, at their intersection.
[img] The mayor has received some street direction patterns. Your task is to check whether it is possible to reach any junction from any other junction in the proposed street direction pattern.

Input
The first line of input contains two integers n and m, (2 ≤ n, m ≤ 20), denoting the number of horizontal streets and the number of vertical streets.
The second line contains a string of length n, made of characters '<' and '>', denoting direction of each horizontal street. If the i-th character is equal to '<', the street is directed from east to west otherwise, the street is directed from west to east. Streets are listed in order from north to south.
The third line contains a string of length m, made of characters '^' and 'v', denoting direction of each vertical street. If the i-th character is equal to '^', the street is directed from south to north, otherwise the street is directed from north to south. Streets are listed in order from west to east.

Output
If the given pattern meets the mayor's criteria, print a single line containing "YES", otherwise print a single line containing "NO".

Note
The figure above shows street directions in the second sample test case.


---

## 479B (rating 1400)
**Title:** Towers
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

As you know, all the kids in Berland love playing with cubes. Little Petya has n towers consisting of cubes of the same size. Tower with number i consists of a_i cubes stacked one on top of the other. Petya defines the instability of a set of towers as a value equal to the difference between the heights of the highest and the lowest of the towers. For example, if Petya built five cube towers with heights (8, 3, 2, 6, 3), the instability of this set is equal to 6 (the highest tower has height 8, the lowest one has height 2).
The boy wants the instability of his set of towers to be as low as possible. All he can do is to perform the following operation several times: take the top cube from some tower and put it on top of some other tower of his set. Please note that Petya would never put the cube on the same tower from which it was removed because he thinks it's a waste of time.
Before going to school, the boy will have time to perform no more than k such operations. Petya does not want to be late for class, so you have to help him accomplish this task.

Input
The first line contains two space-separated positive integers n and k (1 ≤ n ≤ 100, 1 ≤ k ≤ 1000) — the number of towers in the given set and the maximum number of operations Petya can perform. The second line contains n space-separated positive integers a_i (1 ≤ a_i ≤ 10^(4)) — the towers' initial heights.

Output
In the first line print two space-separated non-negative integers s and m (m ≤ k). The first number is the value of the minimum possible instability that can be obtained after performing at most k operations, the second number is the number of operations needed for that.
In the next m lines print the description of each operation as two positive integers i and j, each of them lies within limits from 1 to n. They represent that Petya took the top cube from the i-th tower and put in on the j-th one (i ≠ j). Note that in the process of performing operations the heights of some towers can become equal to zero.
If there are multiple correct sequences at which the minimum possible instability is achieved, you are allowed to print any of them.

Note
In the first sample you need to move the cubes two times, from the second tower to the third one and from the second one to the first one. Then the heights of the towers are all the same and equal to 6.


---

## 479C (rating 1400)
**Title:** Exams
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Student Valera is an undergraduate student at the University. His end of term exams are approaching and he is to pass exactly n exams. Valera is a smart guy, so he will be able to pass any exam he takes on his first try. Besides, he can take several exams on one day, and in any order.
According to the schedule, a student can take the exam for the i-th subject on the day number a_i. However, Valera has made an arrangement with each teacher and the teacher of the i-th subject allowed him to take an exam before the schedule time on day b_i (b_i < a_i). Thus, Valera can take an exam for the i-th subject either on day a_i, or on day b_i. All the teachers put the record of the exam in the student's record book on the day of the actual exam and write down the date of the mark as number a_i.
Valera believes that it would be rather strange if the entries in the record book did not go in the order of non-decreasing date. Therefore Valera asks you to help him. Find the minimum possible value of the day when Valera can take the final exam if he takes exams so that all the records in his record book go in the order of non-decreasing date.

Input
The first line contains a single positive integer n (1 ≤ n ≤ 5000) — the number of exams Valera will take.
Each of the next n lines contains two positive space-separated integers a_i and b_i (1 ≤ b_i < a_i ≤ 10^(9)) — the date of the exam in the schedule and the early date of passing the i-th exam, correspondingly.

Output
Print a single integer — the minimum possible number of the day when Valera can take the last exam if he takes all the exams so that all the records in his record book go in the order of non-decreasing date.

Note
In the first sample Valera first takes an exam in the second subject on the first day (the teacher writes down the schedule date that is 3). On the next day he takes an exam in the third subject (the teacher writes down the schedule date, 4), then he takes an exam in the first subject (the teacher writes down the mark with date 5). Thus, Valera takes the last exam on the second day and the dates will go in the non-decreasing order: 3, 4, 5.
In the second sample Valera first takes an exam in the third subject on the fourth day. Then he takes an exam in the second subject on the fifth day. After that on the sixth day Valera takes an exam in the first subject.


---

## 485A (rating 1400)
**Title:** Factory
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

One industrial factory is reforming working plan. The director suggested to set a mythical detail production norm. If at the beginning of the day there were x details in the factory storage, then by the end of the day the factory has to produce [img] (remainder after dividing x by m) more details. Unfortunately, no customer has ever bought any mythical detail, so all the details produced stay on the factory.
The board of directors are worried that the production by the given plan may eventually stop (that means that there will be а moment when the current number of details on the factory is divisible by m).
Given the number of details a on the first day and number m check if the production stops at some moment.

Input
The first line contains two integers a and m (1 ≤ a, m ≤ 10^(5)).

Output
Print "Yes" (without quotes) if the production will eventually stop, otherwise print "No".


---

## 489C (rating 1400)
**Title:** Given Length and Sum of Digits...
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

You have a positive integer m and a non-negative integer s. Your task is to find the smallest and the largest of the numbers that have length m and sum of digits s. The required numbers should be non-negative integers written in the decimal base without leading zeroes.

Input
The single line of the input contains a pair of integers m, s (1 ≤ m ≤ 100, 0 ≤ s ≤ 900) — the length and the sum of the digits of the required numbers.

Output
In the output print the pair of the required non-negative integer numbers — first the minimum possible number, then — the maximum possible number. If no numbers satisfying conditions required exist, print the pair of numbers "-1 -1" (without the quotes).


---

## 492C (rating 1400)
**Title:** Vanya and Exams
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Vanya wants to pass n exams and get the academic scholarship. He will get the scholarship if the average grade mark for all the exams is at least avg. The exam grade cannot exceed r. Vanya has passed the exams and got grade a_i for the i-th exam. To increase the grade for the i-th exam by 1 point, Vanya must write b_i essays. He can raise the exam grade multiple times.
What is the minimum number of essays that Vanya needs to write to get scholarship?

Input
The first line contains three integers n, r, avg (1 ≤ n ≤ 10^(5), 1 ≤ r ≤ 10^(9), 1 ≤ avg ≤ min(r, 10^(6))) — the number of exams, the maximum grade and the required grade point average, respectively.
Each of the following n lines contains space-separated integers a_i and b_i (1 ≤ a_i ≤ r, 1 ≤ b_i ≤ 10^(6)).

Output
In the first line print the minimum number of essays.

Note
In the first sample Vanya can write 2 essays for the 3rd exam to raise his grade by 2 points and 2 essays for the 4th exam to raise his grade by 1 point.
In the second sample, Vanya doesn't need to write any essays as his general point average already is above average.


---

## 493B (rating 1400)
**Title:** Vasya and Wrestling
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Vasya has become interested in wrestling. In wrestling wrestlers use techniques for which they are awarded points by judges. The wrestler who gets the most points wins.
When the numbers of points of both wrestlers are equal, the wrestler whose sequence of points is lexicographically greater, wins.
If the sequences of the awarded points coincide, the wrestler who performed the last technique wins. Your task is to determine which wrestler won.

Input
The first line contains number n — the number of techniques that the wrestlers have used (1 ≤ n ≤ 2·10^(5)).
The following n lines contain integer numbers a_i (|a_i| ≤ 10^(9), a_i ≠ 0). If a_i is positive, that means that the first wrestler performed the technique that was awarded with a_i points. And if a_i is negative, that means that the second wrestler performed the technique that was awarded with ( - a_i) points.
The techniques are given in chronological order.

Output
If the first wrestler wins, print string "first", otherwise print "second"

Note
Sequence x = x_1x_2... x_|x| is lexicographically larger than sequence y = y_1y_2... y_|y|, if either |x| > |y| and x_1 = y_1, x_2 = y_2, ... , x_|y| = y_|y|, or there is such number r (r < |x|, r < |y|), that x_1 = y_1, x_2 = y_2, ... , x_r = y_r and x_r + 1 > y_r + 1.
We use notation |a| to denote length of sequence a.


---

## 505B (rating 1400)
**Title:** Mr. Kitayuta's Colorful Graph
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Mr. Kitayuta has just bought an undirected graph consisting of n vertices and m edges. The vertices of the graph are numbered from 1 to n. Each edge, namely edge i, has a color c_i, connecting vertex a_i and b_i.
Mr. Kitayuta wants you to process the following q queries.
In the i-th query, he gives you two integers — u_i and v_i.
Find the number of the colors that satisfy the following condition: the edges of that color connect vertex u_i and vertex v_i directly or indirectly.

Input
The first line of the input contains space-separated two integers — n and m (2 ≤ n ≤ 100, 1 ≤ m ≤ 100), denoting the number of the vertices and the number of the edges, respectively.
The next m lines contain space-separated three integers — a_i, b_i (1 ≤ a_i < b_i ≤ n) and c_i (1 ≤ c_i ≤ m). Note that there can be multiple edges between two vertices. However, there are no multiple edges of the same color between two vertices, that is, if i ≠ j, (a_i, b_i, c_i) ≠ (a_j, b_j, c_j).
The next line contains a integer — q (1 ≤ q ≤ 100), denoting the number of the queries.
Then follows q lines, containing space-separated two integers — u_i and v_i (1 ≤ u_i, v_i ≤ n). It is guaranteed that u_i ≠ v_i.

Output
For each query, print the answer in a separate line.

Note
Let's consider the first sample.
[img] The figure above shows the first sample. Vertex 1 and vertex 2 are connected by color 1 and 2.
Vertex 3 and vertex 4 are connected by color 3.
Vertex 1 and vertex 4 are not connected by any single color.


---

## 507B (rating 1400)
**Title:** Amr and Pins
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

Amr loves Geometry. One day he came up with a very interesting problem.
Amr has a circle of radius r and center in point (x, y). He wants the circle center to be in new position (x', y').
In one step Amr can put a pin to the border of the circle in a certain point, then rotate the circle around that pin by any angle and finally remove the pin.
Help Amr to achieve his goal in minimum number of steps.

Input
Input consists of 5 space-separated integers r, x, y, x' y' (1 ≤ r ≤ 10^(5), - 10^(5) ≤ x, y, x', y' ≤ 10^(5)), circle radius, coordinates of original center of the circle and coordinates of destination center of the circle respectively.

Output
Output a single integer — minimum number of steps required to move the center of the circle to the destination point.

Note
In the first sample test the optimal way is to put a pin at point (0, 2) and rotate the circle by 180 degrees counter-clockwise (or clockwise, no matter).
[img]


---

## 513B1 (rating 1400)
**Title:** Permutations
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You are given a permutation p of numbers 1, 2, ..., n. Let's define f(p) as the following sum:
[img]Find the lexicographically m-th permutation of length n in the set of permutations having the maximum possible value of f(p).

Input
The single line of input contains two integers n and m (1 ≤ m ≤ cnt_n), where cnt_n is the number of permutations of length n with maximum possible value of f(p).
The problem consists of two subproblems. The subproblems have different constraints on the input. You will get some score for the correct submission of the subproblem. The description of the subproblems follows.
In subproblem B1 (3 points), the constraint 1 ≤ n ≤ 8 will hold.
In subproblem B2 (4 points), the constraint 1 ≤ n ≤ 50 will hold.

Output
Output n number forming the required permutation.

Note
In the first example, both permutations of numbers {1, 2} yield maximum possible f(p) which is equal to 4. Among them, (2, 1) comes second in lexicographical order.


---

## 514B (rating 1400)
**Title:** Han Solo and Lazer Gun
*time limit: 1 second | memory limit: 256 megabytes | input: stdin | output: stdout*

There are n Imperial stormtroopers on the field. The battle field is a plane with Cartesian coordinate system. Each stormtrooper is associated with his coordinates (x, y) on this plane.
Han Solo has the newest duplex lazer gun to fight these stormtroopers. It is situated at the point (x_0, y_0). In one shot it can can destroy all the stormtroopers, situated on some line that crosses point (x_0, y_0).
Your task is to determine what minimum number of shots Han Solo needs to defeat all the stormtroopers.
The gun is the newest invention, it shoots very quickly and even after a very large number of shots the stormtroopers don't have enough time to realize what's happening and change their location.

Input
The first line contains three integers n, x_0 и y_0 (1 ≤ n ≤ 1000, - 10^(4) ≤ x_0, y_0 ≤ 10^(4)) — the number of stormtroopers on the battle field and the coordinates of your gun.
Next n lines contain two integers each x_i, y_i ( - 10^(4) ≤ x_i, y_i ≤ 10^(4)) — the coordinates of the stormtroopers on the battlefield. It is guaranteed that no stormtrooper stands at the same point with the gun. Multiple stormtroopers can stand at the same point.

Output
Print a single integer — the minimum number of shots Han Solo needs to destroy all the stormtroopers.

Note
Explanation to the first and second samples from the statement, respectively:
[img]


---

## 515C (rating 1400)
**Title:** Drazil and Factorial
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Drazil is playing a math game with Varda.
Let's define [img] for positive integer x as a product of factorials of its digits. For example, [img].
First, they choose a decimal number a consisting of n digits that contains at least one digit larger than 1. This number may possibly start with leading zeroes. Then they should find maximum positive number x satisfying following two conditions:
1. x doesn't contain neither digit 0 nor digit 1.
2. [img] = [img].
Help friends find such number.

Input
The first line contains an integer n (1 ≤ n ≤ 15) — the number of digits in a.
The second line contains n digits of a. There is at least one digit in a that is larger than 1. Number a may possibly contain leading zeroes.

Output
Output a maximum possible integer satisfying the conditions above. There should be no zeroes and ones in this number decimal representation.

Note
In the first case, [img]


---

## 518B (rating 1400)
**Title:** Tanya and Postcard
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Tanya decided to present her dad a postcard on his Birthday. She has already created a message — string s of length n, consisting of uppercase and lowercase English letters. Tanya can't write yet, so she found a newspaper and decided to cut out the letters and glue them into the postcard to achieve string s. The newspaper contains string t, consisting of uppercase and lowercase English letters. We know that the length of string t greater or equal to the length of the string s.
The newspaper may possibly have too few of some letters needed to make the text and too many of some other letters. That's why Tanya wants to cut some n letters out of the newspaper and make a message of length exactly n, so that it looked as much as possible like s. If the letter in some position has correct value and correct letter case (in the string s and in the string that Tanya will make), then she shouts joyfully "YAY!", and if the letter in the given position has only the correct value but it is in the wrong case, then the girl says "WHOOPS".
Tanya wants to make such message that lets her shout "YAY!" as much as possible. If there are multiple ways to do this, then her second priority is to maximize the number of times she says "WHOOPS". Your task is to help Tanya make the message.

Input
The first line contains line s (1 ≤ |s| ≤ 2·10^(5)), consisting of uppercase and lowercase English letters — the text of Tanya's message.
The second line contains line t (|s| ≤ |t| ≤ 2·10^(5)), consisting of uppercase and lowercase English letters — the text written in the newspaper.
Here |a| means the length of the string a.

Output
Print two integers separated by a space:
the first number is the number of times Tanya shouts "YAY!" while making the message,
the second number is the number of times Tanya says "WHOOPS" while making the message.


---

## 520B (rating 1400)
**Title:** Two Buttons
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has found a strange device. On the front panel of a device there are: a red button, a blue button and a display showing some positive integer. After clicking the red button, device multiplies the displayed number by two. After clicking the blue button, device subtracts one from the number on the display. If at some point the number stops being positive, the device breaks down. The display can show arbitrarily large numbers. Initially, the display shows number n.
Bob wants to get number m on the display. What minimum number of clicks he has to make in order to achieve this result?

Input
The first and the only line of the input contains two distinct integers n and m (1 ≤ n, m ≤ 10^(4)), separated by a space .

Output
Print a single number — the minimum number of times one needs to push the button required to get the number m out of number n.

Note
In the first example you need to push the blue button once, and then push the red button once.
In the second example, doubling the number is unnecessary, so we need to push the blue button nine times.


---

## 523C (rating 1400)
**Title:** Name Quest
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A Martian boy is named s — he has got this name quite recently from his parents for his coming of age birthday. Now he enjoys looking for his name everywhere. If he sees that he can obtain his name from some string by removing zero or more letters (at that, the remaining letters remain in the same order), he gets happy. For example, if s=«aba», then strings «baobab», «aabbaa», «helloabahello» make him very happy and strings «aab», «baaa» and «helloabhello» do not.
However rather than being happy once, he loves twice as much being happy twice! So, when he got string t as a present, he wanted to cut it in two parts (the left part and the right part) so that each part made him happy.
Help s determine the number of distinct ways to cut the given string t into two parts in the required manner.

Input
The first line contains string s, consisting of lowercase English letters. The length of string s is from 1 to 1000 letters.
The second line contains string t, that also consists of lowercase English letters. The length of string t is from 1 to 10^(6) letters.

Output
Print the sought number of ways to cut string t in two so that each part made s happy.


---

## 525B (rating 1400)
**Title:** Pasha and String
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Pasha got a very beautiful string s for his birthday, the string consists of lowercase Latin letters. The letters in the string are numbered from 1 to |s| from left to right, where |s| is the length of the given string.
Pasha didn't like his present very much so he decided to change it. After his birthday Pasha spent m days performing the following transformations on his string — each day he chose integer a_i and reversed a piece of string (a segment) from position a_i to position |s| - a_i + 1. It is guaranteed that 2·a_i ≤ |s|.
You face the following task: determine what Pasha's string will look like after m days.

Input
The first line of the input contains Pasha's string s of length from 2 to 2·10^(5) characters, consisting of lowercase Latin letters.
The second line contains a single integer m (1 ≤ m ≤ 10^(5)) — the number of days when Pasha changed his string.
The third line contains m space-separated elements a_i (1 ≤ a_i; 2·a_i ≤ |s|) — the position from which Pasha started transforming the string on the i-th day.

Output
In the first line of the output print what Pasha's string s will look like after m days.


---

## 526B (rating 1400)
**Title:** Om Nom and Dark Park
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Om Nom is the main character of a game "Cut the Rope". He is a bright little monster who likes visiting friends living at the other side of the park. However the dark old parks can scare even somebody as fearless as Om Nom, so he asks you to help him.
[img] The park consists of 2^(n + 1) - 1 squares connected by roads so that the scheme of the park is a full binary tree of depth n. More formally, the entrance to the park is located at the square 1. The exits out of the park are located at squares 2^(n), 2^(n) + 1, ..., 2^(n + 1) - 1 and these exits lead straight to the Om Nom friends' houses. From each square i (2 ≤ i < 2^(n + 1)) there is a road to the square [img]. Thus, it is possible to go from the park entrance to each of the exits by walking along exactly n roads.
[img] To light the path roads in the evening, the park keeper installed street lights along each road. The road that leads from square i to square [img] has a_i lights.Om Nom loves counting lights on the way to his friend. Om Nom is afraid of spiders who live in the park, so he doesn't like to walk along roads that are not enough lit. What he wants is that the way to any of his friends should have in total the same number of lights. That will make him feel safe.
He asked you to help him install additional lights. Determine what minimum number of lights it is needed to additionally place on the park roads so that a path from the entrance to any exit of the park contains the same number of street lights. You may add an arbitrary number of street lights to each of the roads.

Input
The first line contains integer n (1 ≤ n ≤ 10) — the number of roads on the path from the entrance to any exit.
The next line contains 2^(n + 1) - 2 numbers a_2, a_3, ... a_2^(n + 1) - 1 — the initial numbers of street lights on each road of the park. Here a_i is the number of street lights on the road between squares i and [img]. All numbers a_i are positive integers, not exceeding 100.

Output
Print the minimum number of street lights that we should add to the roads of the park to make Om Nom feel safe.

Note
Picture for the sample test. Green color denotes the additional street lights.
[img]


---

## 534B (rating 1400)
**Title:** Covered Path
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The on-board computer on Polycarp's car measured that the car speed at the beginning of some section of the path equals v_1 meters per second, and in the end it is v_2 meters per second. We know that this section of the route took exactly t seconds to pass.
Assuming that at each of the seconds the speed is constant, and between seconds the speed can change at most by d meters per second in absolute value (i.e., the difference in the speed of any two adjacent seconds does not exceed d in absolute value), find the maximum possible length of the path section in meters.

Input
The first line contains two integers v_1 and v_2 (1 ≤ v_1, v_2 ≤ 100) — the speeds in meters per second at the beginning of the segment and at the end of the segment, respectively.
The second line contains two integers t (2 ≤ t ≤ 100) — the time when the car moves along the segment in seconds, d (0 ≤ d ≤ 10) — the maximum value of the speed change between adjacent seconds.
It is guaranteed that there is a way to complete the segment so that:
the speed in the first second equals v_1,
the speed in the last second equals v_2,
the absolute value of difference of speeds between any two adjacent seconds doesn't exceed d.

Output
Print the maximum possible length of the path segment in meters.

Note
In the first sample the sequence of speeds of Polycarpus' car can look as follows: 5, 7, 8, 6. Thus, the total path is 5 + 7 + 8 + 6 = 26 meters.
In the second sample, as d = 0, the car covers the whole segment at constant speed v = 10. In t = 10 seconds it covers the distance of 100 meters.


---

## 538A (rating 1400)
**Title:** Cutting Banner
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A large banner with word CODEFORCES was ordered for the 1000-th onsite round of Codeforces^(ω) that takes place on the Miami beach. Unfortunately, the company that made the banner mixed up two orders and delivered somebody else's banner that contains someone else's word. The word on the banner consists only of upper-case English letters.
There is very little time to correct the mistake. All that we can manage to do is to cut out some substring from the banner, i.e. several consecutive letters. After that all the resulting parts of the banner will be glued into a single piece (if the beginning or the end of the original banner was cut out, only one part remains); it is not allowed change the relative order of parts of the banner (i.e. after a substring is cut, several first and last letters are left, it is allowed only to glue the last letters to the right of the first letters). Thus, for example, for example, you can cut a substring out from string 'TEMPLATE' and get string 'TEMPLE' (if you cut out string AT), 'PLATE' (if you cut out TEM), 'T' (if you cut out EMPLATE), etc.
Help the organizers of the round determine whether it is possible to cut out of the banner some substring in such a way that the remaining parts formed word CODEFORCES.

Input
The single line of the input contains the word written on the banner. The word only consists of upper-case English letters. The word is non-empty and its length doesn't exceed 100 characters. It is guaranteed that the word isn't word CODEFORCES.

Output
Print 'YES', if there exists a way to cut out the substring, and 'NO' otherwise (without the quotes).


---

## 538B (rating 1400)
**Title:** Quasi Binary
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A number is called quasibinary if its decimal representation contains only digits 0 or 1. For example, numbers 0, 1, 101, 110011 — are quasibinary and numbers 2, 12, 900 are not.
You are given a positive integer n. Represent it as a sum of minimum number of quasibinary numbers.

Input
The first line contains a single integer n (1 ≤ n ≤ 10^(6)).

Output
In the first line print a single integer k — the minimum number of numbers in the representation of number n as a sum of quasibinary numbers.
In the second line print k numbers — the elements of the sum. All these numbers should be quasibinary according to the definition above, their sum should equal n. Do not have to print the leading zeroes in the numbers. The order of numbers doesn't matter. If there are multiple possible representations, you are allowed to print any of them.


---

## 544B (rating 1400)
**Title:** Sea and Islands
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A map of some object is a rectangular field consisting of n rows and n columns. Each cell is initially occupied by the sea but you can cover some some cells of the map with sand so that exactly k islands appear on the map. We will call a set of sand cells to be island if it is possible to get from each of them to each of them by moving only through sand cells and by moving from a cell only to a side-adjacent cell. The cells are called to be side-adjacent if they share a vertical or horizontal side. It is easy to see that islands do not share cells (otherwise they together form a bigger island).
Find a way to cover some cells with sand so that exactly k islands appear on the n × n map, or determine that no such way exists.

Input
The single line contains two positive integers n, k (1 ≤ n ≤ 100, 0 ≤ k ≤ n^(2)) — the size of the map and the number of islands you should form.

Output
If the answer doesn't exist, print "NO" (without the quotes) in a single line.
Otherwise, print "YES" in the first line. In the next n lines print the description of the map. Each of the lines of the description must consist only of characters 'S' and 'L', where 'S' is a cell that is occupied by the sea and 'L' is the cell covered with sand. The length of each line of the description must equal n.
If there are multiple answers, you may print any of them.
You should not maximize the sizes of islands.


---

## 546C (rating 1400)
**Title:** Soldier and Cards
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Two bored soldiers are playing card war. Their card deck consists of exactly n cards, numbered from 1 to n, all values are different. They divide cards between them in some manner, it's possible that they have different number of cards. Then they play a "war"-like card game.
The rules are following. On each turn a fight happens. Each of them picks card from the top of his stack and puts on the table. The one whose card value is bigger wins this fight and takes both cards from the table to the bottom of his stack. More precisely, he first takes his opponent's card and puts to the bottom of his stack, and then he puts his card to the bottom of his stack. If after some turn one of the player's stack becomes empty, he loses and the other one wins.
You have to calculate how many fights will happen and who will win the game, or state that game won't end.

Input
First line contains a single integer n (2 ≤ n ≤ 10), the number of cards.
Second line contains integer k_1 (1 ≤ k_1 ≤ n - 1), the number of the first soldier's cards. Then follow k_1 integers that are the values on the first soldier's cards, from top to bottom of his stack.
Third line contains integer k_2 (k_1 + k_2 = n), the number of the second soldier's cards. Then follow k_2 integers that are the values on the second soldier's cards, from top to bottom of his stack.
All card values are different.

Output
If somebody wins in this game, print 2 integers where the first one stands for the number of fights before end of game and the second one is 1 or 2 showing which player has won.
If the game won't end and will continue forever output - 1.

Note
First sample:
[img] Second sample:
[img]


---

## 548B (rating 1400)
**Title:** Mike and Fun
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mike and some bears are playing a game just for fun. Mike is the judge. All bears except Mike are standing in an n × m grid, there's exactly one bear in each cell. We denote the bear standing in column number j of row number i by (i, j). Mike's hands are on his ears (since he's the judge) and each bear standing in the grid has hands either on his mouth or his eyes.
[img] They play for q rounds. In each round, Mike chooses a bear (i, j) and tells him to change his state i. e. if his hands are on his mouth, then he'll put his hands on his eyes or he'll put his hands on his mouth otherwise. After that, Mike wants to know the score of the bears.
Score of the bears is the maximum over all rows of number of consecutive bears with hands on their eyes in that row.
Since bears are lazy, Mike asked you for help. For each round, tell him the score of these bears after changing the state of a bear selected in that round.

Input
The first line of input contains three integers n, m and q (1 ≤ n, m ≤ 500 and 1 ≤ q ≤ 5000).
The next n lines contain the grid description. There are m integers separated by spaces in each line. Each of these numbers is either 0 (for mouth) or 1 (for eyes).
The next q lines contain the information about the rounds. Each of them contains two integers i and j (1 ≤ i ≤ n and 1 ≤ j ≤ m), the row number and the column number of the bear changing his state.

Output
After each round, print the current score of the bears.


---

## 550B (rating 1400)
**Title:** Preparing Olympiad
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have n problems. You have estimated the difficulty of the i-th one as integer c_i. Now you want to prepare a problemset for a contest, using some of the problems you've made.
A problemset for the contest must consist of at least two problems. You think that the total difficulty of the problems of the contest must be at least l and at most r. Also, you think that the difference between difficulties of the easiest and the hardest of the chosen problems must be at least x.
Find the number of ways to choose a problemset for the contest.

Input
The first line contains four integers n, l, r, x (1 ≤ n ≤ 15, 1 ≤ l ≤ r ≤ 10^(9), 1 ≤ x ≤ 10^(6)) — the number of problems you have, the minimum and maximum value of total difficulty of the problemset and the minimum difference in difficulty between the hardest problem in the pack and the easiest one, respectively.
The second line contains n integers c_1, c_2, ..., c_n (1 ≤ c_i ≤ 10^(6)) — the difficulty of each problem.

Output
Print the number of ways to choose a suitable problemset for the contest.

Note
In the first example two sets are suitable, one consisting of the second and third problem, another one consisting of all three problems.
In the second example, two sets of problems are suitable — the set of problems with difficulties 10 and 30 as well as the set of problems with difficulties 20 and 30.
In the third example any set consisting of one problem of difficulty 10 and one problem of difficulty 20 is suitable.


---

## 581C (rating 1400)
**Title:** Developing Skills
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Petya loves computer games. Finally a game that he's been waiting for so long came out!
The main character of this game has n different skills, each of which is characterized by an integer a_i from 0 to 100. The higher the number a_i is, the higher is the i-th skill of the character. The total rating of the character is calculated as the sum of the values ​​of [img] for all i from 1 to n. The expression ⌊ x⌋ denotes the result of rounding the number x down to the nearest integer.
At the beginning of the game Petya got k improvement units as a bonus that he can use to increase the skills of his character and his total rating. One improvement unit can increase any skill of Petya's character by exactly one. For example, if a_4 = 46, after using one imporvement unit to this skill, it becomes equal to 47. A hero's skill cannot rise higher more than 100. Thus, it is permissible that some of the units will remain unused.
Your task is to determine the optimal way of using the improvement units so as to maximize the overall rating of the character. It is not necessary to use all the improvement units.

Input
The first line of the input contains two positive integers n and k (1 ≤ n ≤ 10^(5), 0 ≤ k ≤ 10^(7)) — the number of skills of the character and the number of units of improvements at Petya's disposal.
The second line of the input contains a sequence of n integers a_i (0 ≤ a_i ≤ 100), where a_i characterizes the level of the i-th skill of the character.

Output
The first line of the output should contain a single non-negative integer — the maximum total rating of the character that Petya can get using k or less improvement units.

Note
In the first test case the optimal strategy is as follows. Petya has to improve the first skill to 10 by spending 3 improvement units, and the second skill to 10, by spending one improvement unit. Thus, Petya spends all his improvement units and the total rating of the character becomes equal to lfloor frac{100}{10} rfloor + lfloor frac{100}{10} rfloor = 10 + 10 = 20.
In the second test the optimal strategy for Petya is to improve the first skill to 20 (by spending 3 improvement units) and to improve the third skill to 20 (in this case by spending 1 improvement units). Thus, Petya is left with 4 improvement units and he will be able to increase the second skill to 19 (which does not change the overall rating, so Petya does not necessarily have to do it). Therefore, the highest possible total rating in this example is [img].
In the third test case the optimal strategy for Petya is to increase the first skill to 100 by spending 1 improvement unit. Thereafter, both skills of the character will be equal to 100, so Petya will not be able to spend the remaining improvement unit. So the answer is equal to [img].


---

## 602B (rating 1400)
**Title:** Approximating a Constant Range
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

When Xellos was doing a practice course in university, he once had to measure the intensity of an effect that slowly approached equilibrium. A good way to determine the equilibrium intensity would be choosing a sufficiently large number of consecutive data points that seems as constant as possible and taking their average. Of course, with the usual sizes of data, it's nothing challenging — but why not make a similar programming contest problem while we're at it?
You're given a sequence of n data points a_1, ..., a_n. There aren't any big jumps between consecutive data points — for each 1 ≤ i < n, it's guaranteed that |a_i + 1 - a_i| ≤ 1.
A range [l, r] of data points is said to be almost constant if the difference between the largest and the smallest value in that range is at most 1. Formally, let M be the maximum and m the minimum value of a_i for l ≤ i ≤ r; the range [l, r] is almost constant if M - m ≤ 1.
Find the length of the longest almost constant range.

Input
The first line of the input contains a single integer n (2 ≤ n ≤ 100 000) — the number of data points.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100 000).

Output
Print a single number — the maximum length of an almost constant range of the given sequence.

Note
In the first sample, the longest almost constant range is [2, 5]; its length (the number of data points in it) is 4.
In the second sample, there are three almost constant ranges of length 4: [1, 4], [6, 9] and [7, 10]; the only almost constant range of the maximum length 5 is [6, 10].


---

## 604B (rating 1400)
**Title:** More Cowbell
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Kevin Sun wants to move his precious collection of n cowbells from Naperthrill to Exeter, where there is actually grass instead of corn. Before moving, he must pack his cowbells into k boxes of a fixed size. In order to keep his collection safe during transportation, he won't place more than two cowbells into a single box. Since Kevin wishes to minimize expenses, he is curious about the smallest size box he can use to pack his entire collection.
Kevin is a meticulous cowbell collector and knows that the size of his i-th (1 ≤ i ≤ n) cowbell is an integer s_i. In fact, he keeps his cowbells sorted by size, so s_i - 1 ≤ s_i for any i > 1. Also an expert packer, Kevin can fit one or two cowbells into a box of size s if and only if the sum of their sizes does not exceed s. Given this information, help Kevin determine the smallest s for which it is possible to put all of his cowbells into k boxes of size s.

Input
The first line of the input contains two space-separated integers n and k (1 ≤ n ≤ 2·k ≤ 100 000), denoting the number of cowbells and the number of boxes, respectively.
The next line contains n space-separated integers s_1, s_2, ..., s_n (1 ≤ s_1 ≤ s_2 ≤ ... ≤ s_n ≤ 1 000 000), the sizes of Kevin's cowbells. It is guaranteed that the sizes s_i are given in non-decreasing order.

Output
Print a single integer, the smallest s for which it is possible for Kevin to put all of his cowbells into k boxes of size s.

Note
In the first sample, Kevin must pack his two cowbells into the same box.
In the second sample, Kevin can pack together the following sets of cowbells: {2, 3}, {5} and {9}.
In the third sample, the optimal solution is {3, 5} and {7}.


---

## 612C (rating 1400)
**Title:** Replace To Make Regular Bracket Sequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given string s consists of opening and closing brackets of four kinds <>, {}, [], (). There are two types of brackets: opening and closing. You can replace any bracket by another of the same type. For example, you can replace < by the bracket {, but you can't replace it by ) or >.
The following definition of a regular bracket sequence is well-known, so you can be familiar with it.
Let's define a regular bracket sequence (RBS). Empty string is RBS. Let s_1 and s_2 be a RBS then the strings <s_1>s_2, {s_1}s_2, [s_1]s_2, (s_1)s_2 are also RBS.
For example the string "[[(){}]<>]" is RBS, but the strings "[)()" and "][()()" are not.
Determine the least number of replaces to make the string s RBS.

Input
The only line contains a non empty string s, consisting of only opening and closing brackets of four kinds. The length of s does not exceed 10^(6).

Output
If it's impossible to get RBS from s print Impossible.
Otherwise print the least number of replaces needed to get RBS from s.


---

## 614B (rating 1400)
**Title:** Gena's Code
*time limit: 0.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

It's the year 4527 and the tanks game that we all know and love still exists. There also exists Great Gena's code, written in 2016. The problem this code solves is: given the number of tanks that go into the battle from each country, find their product. If it is turns to be too large, then the servers might have not enough time to assign tanks into teams and the whole game will collapse!
There are exactly n distinct countries in the world and the i-th country added a_i tanks to the game. As the developers of the game are perfectionists, the number of tanks from each country is beautiful. A beautiful number, according to the developers, is such number that its decimal representation consists only of digits '1' and '0', moreover it contains at most one digit '1'. However, due to complaints from players, some number of tanks of one country was removed from the game, hence the number of tanks of this country may not remain beautiful.
Your task is to write the program that solves exactly the same problem in order to verify Gena's code correctness. Just in case.

Input
The first line of the input contains the number of countries n (1 ≤ n ≤ 100 000). The second line contains n non-negative integers a_i without leading zeroes — the number of tanks of the i-th country.
It is guaranteed that the second line contains at least n - 1 beautiful numbers and the total length of all these number's representations doesn't exceed 100 000.

Output
Print a single number without leading zeroes — the product of the number of tanks presented by each country.

Note
In sample 1 numbers 10 and 1 are beautiful, number 5 is not not.
In sample 2 number 11 is not beautiful (contains two '1's), all others are beautiful.
In sample 3 number 3 is not beautiful, all others are beautiful.


---

## 630H (rating 1400)
**Title:** Benches
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

The city park of IT City contains n east to west paths and n north to south paths. Each east to west path crosses each north to south path, so there are n^(2) intersections.
The city funded purchase of five benches. To make it seems that there are many benches it was decided to place them on as many paths as possible. Obviously this requirement is satisfied by the following scheme: each bench is placed on a cross of paths and each path contains not more than one bench.
Help the park administration count the number of ways to place the benches.

Input
The only line of the input contains one integer n (5 ≤ n ≤ 100) — the number of east to west paths and north to south paths.

Output
Output one integer — the number of ways to place the benches.


---

## 630L (rating 1400)
**Title:** Cracking the Code
*time limit: 0.5 seconds | memory limit: 64 megabytes | input: standard input | output: standard output*

The protection of a popular program developed by one of IT City companies is organized the following way. After installation it outputs a random five digit number which should be sent in SMS to a particular phone number. In response an SMS activation code arrives.
A young hacker Vasya disassembled the program and found the algorithm that transforms the shown number into the activation code. Note: it is clear that Vasya is a law-abiding hacker, and made it for a noble purpose — to show the developer the imperfection of their protection.
The found algorithm looks the following way. At first the digits of the number are shuffled in the following order <first digit><third digit><fifth digit><fourth digit><second digit>. For example the shuffle of 12345 should lead to 13542. On the second stage the number is raised to the fifth power. The result of the shuffle and exponentiation of the number 12345 is 455 422 043 125 550 171 232. The answer is the 5 last digits of this result. For the number 12345 the answer should be 71232.
Vasya is going to write a keygen program implementing this algorithm. Can you do the same?

Input
The only line of the input contains a positive integer five digit number for which the activation code should be found.

Output
Output exactly 5 digits without spaces between them — the found activation code of the program.


---

## 632B (rating 1400)
**Title:** Alice, Bob, Two Teams
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. The game involves splitting up game pieces into two teams. There are n pieces, and the i-th piece has a strength p_i.
The way to split up game pieces is split into several steps:
First, Alice will split the pieces into two different groups A and B. This can be seen as writing the assignment of teams of a piece in an n character string, where each character is A or B.
Bob will then choose an arbitrary prefix or suffix of the string, and flip each character in that suffix (i.e. change A to B and B to A). He can do this step at most once.
Alice will get all the pieces marked A and Bob will get all the pieces marked B.

The strength of a player is then the sum of strengths of the pieces in the group.
Given Alice's initial split into two teams, help Bob determine an optimal strategy. Return the maximum strength he can achieve.

Input
The first line contains integer n (1 ≤ n ≤ 5·10^(5)) — the number of game pieces.
The second line contains n integers p_i (1 ≤ p_i ≤ 10^(9)) — the strength of the i-th piece.
The third line contains n characters A or B — the assignment of teams after the first step (after Alice's step).

Output
Print the only integer a — the maximum strength Bob can achieve.

Note
In the first sample Bob should flip the suffix of length one.
In the second sample Bob should flip the prefix or the suffix (here it is the same) of length 5.
In the third sample Bob should do nothing.


---

## 637C (rating 1400)
**Title:** Promocodes with Mistakes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

During a New Year special offer the "Sudislavl Bars" offered n promo codes. Each promo code consists of exactly six digits and gives right to one free cocktail at the bar "Mosquito Shelter". Of course, all the promocodes differ.
As the "Mosquito Shelter" opens only at 9, and partying in Sudislavl usually begins at as early as 6, many problems may arise as to how to type a promotional code without errors. It is necessary to calculate such maximum k, that the promotional code could be uniquely identified if it was typed with no more than k errors. At that, k = 0 means that the promotional codes must be entered exactly.
A mistake in this problem should be considered as entering the wrong numbers. For example, value "123465" contains two errors relative to promocode "123456". Regardless of the number of errors the entered value consists of exactly six digits.

Input
The first line of the output contains number n (1 ≤ n ≤ 1000) — the number of promocodes.
Each of the next n lines contains a single promocode, consisting of exactly 6 digits. It is guaranteed that all the promocodes are distinct. Promocodes can start from digit "0".

Output
Print the maximum k (naturally, not exceeding the length of the promocode), such that any promocode can be uniquely identified if it is typed with at most k mistakes.

Note
In the first sample k < 3, so if a bar customer types in value "090909", then it will be impossible to define which promocode exactly corresponds to it.


---

## 641B (rating 1400)
**Title:** Little Artem and Matrix
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

Little Artem likes electronics. He can spend lots of time making different schemas and looking for novelties in the nearest electronics store. The new control element was delivered to the store recently and Artem immediately bought it.
That element can store information about the matrix of integers size n × m. There are n + m inputs in that element, i.e. each row and each column can get the signal. When signal comes to the input corresponding to some row, this row cyclically shifts to the left, that is the first element of the row becomes last element, second element becomes first and so on. When signal comes to the input corresponding to some column, that column shifts cyclically to the top, that is first element of the column becomes last element, second element becomes first and so on. Rows are numbered with integers from 1 to n from top to bottom, while columns are numbered with integers from 1 to m from left to right.
Artem wants to carefully study this element before using it. For that purpose he is going to set up an experiment consisting of q turns. On each turn he either sends the signal to some input or checks what number is stored at some position of the matrix.
Artem has completed his experiment and has written down the results, but he has lost the chip! Help Artem find any initial matrix that will match the experiment results. It is guaranteed that experiment data is consistent, which means at least one valid matrix exists.

Input
The first line of the input contains three integers n, m and q (1 ≤ n, m ≤ 100, 1 ≤ q ≤ 10 000) — dimensions of the matrix and the number of turns in the experiment, respectively.
Next q lines contain turns descriptions, one per line. Each description starts with an integer t_i (1 ≤ t_i ≤ 3) that defines the type of the operation. For the operation of first and second type integer r_i (1 ≤ r_i ≤ n) or c_i (1 ≤ c_i ≤ m) follows, while for the operations of the third type three integers r_i, c_i and x_i (1 ≤ r_i ≤ n, 1 ≤ c_i ≤ m, - 10^(9) ≤ x_i ≤ 10^(9)) are given.
Operation of the first type (t_i = 1) means that signal comes to the input corresponding to row r_i, that is it will shift cyclically. Operation of the second type (t_i = 2) means that column c_i will shift cyclically. Finally, operation of the third type means that at this moment of time cell located in the row r_i and column c_i stores value x_i.

Output
Print the description of any valid initial matrix as n lines containing m integers each. All output integers should not exceed 10^(9) by their absolute value.
If there are multiple valid solutions, output any of them.


---

## 649B (rating 1400)
**Title:** Этажи
*time limit: 2 секунды | memory limit: 256 мегабайт | input: стандартный ввод | output: стандартный вывод*

Есть n-подъездный дом, в каждом подъезде по m этажей, и на каждом этаже каждого подъезда ровно k квартир. Таким образом, в доме всего n·m·k квартир. Они пронумерованы естественным образом от 1 до n·m·k, то есть первая квартира на первом этаже в первом подъезде имеет номер 1, первая квартира на втором этаже первого подъезда имеет номер k + 1 и так далее. Особенность этого дома состоит в том, что он круглый. То есть если обходить его по часовой стрелке, то после подъезда номер 1 следует подъезд номер 2, затем подъезд номер 3 и так далее до подъезда номер n. После подъезда номер n снова идёт подъезд номер 1.
Эдвард живёт в квартире номер a, а Наташа — в квартире номер b. Переход на 1 этаж вверх или вниз по лестнице занимает 5 секунд, переход от двери подъезда к двери соседнего подъезда — 15 секунд, а переход в пределах одного этажа одного подъезда происходит мгновенно. Также в каждом подъезде дома есть лифт. Он устроен следующим образом: он всегда приезжает ровно через 10 секунд после вызова, а чтобы переместить пассажира на один этаж вверх или вниз, лифт тратит ровно 1 секунду. Посадка и высадка происходят мгновенно.
Помогите Эдварду найти минимальное время, за которое он сможет добраться до квартиры Наташи. Считайте, что Эдвард может выйти из подъезда только с первого этажа соответствующего подъезда (это происходит мгновенно). Если Эдвард стоит перед дверью какого-то подъезда, он может зайти в него и сразу окажется на первом этаже этого подъезда (это также происходит мгновенно). Эдвард может выбирать, в каком направлении идти вокруг дома.

Входные данные
В первой строке входных данных следуют три числа n, m, k (1 ≤ n, m, k ≤ 1000) — количество подъездов в доме, количество этажей в каждом подъезде и количество квартир на каждом этаже каждого подъезда соответственно.
Во второй строке входных данных записаны два числа a и b (1 ≤ a, b ≤ n·m·k) — номера квартир, в которых живут Эдвард и Наташа, соответственно. Гарантируется, что эти номера различны.

Выходные данные
Выведите единственное целое число — минимальное время (в секундах), за которое Эдвард сможет добраться от своей квартиры до квартиры Наташи.

Примечание
В первом тестовом примере Эдвард находится в 4 подъезде на 10 этаже, а Наташа находится в 1 подъезде на 2 этаже. Поэтому Эдварду выгодно сначала спуститься на лифте на первый этаж (на это он потратит 19 секунд, из которых 10 — на ожидание и 9 — на поездку на лифте), затем обойти дом против часовой стрелки до подъезда номер 1 (на это он потратит 15 секунд), и наконец подняться по лестнице на этаж номер 2 (на это он потратит 5 секунд). Таким образом, ответ равен 19 + 15 + 5 = 39.
Во втором тестовом примере Эдвард живёт в подъезде 2 на этаже 1, а Наташа находится в подъезде 1 на этаже 1. Поэтому Эдварду выгодно просто обойти дом по часовой стрелке до подъезда 1, на это он потратит 15 секунд.


---

## 650A (rating 1400)
**Title:** Watchmen
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Watchmen are in a danger and Doctor Manhattan together with his friend Daniel Dreiberg should warn them as soon as possible. There are n watchmen on a plane, the i-th watchman is located at point (x_i, y_i).
They need to arrange a plan, but there are some difficulties on their way. As you know, Doctor Manhattan considers the distance between watchmen i and j to be |x_i - x_j| + |y_i - y_j|. Daniel, as an ordinary person, calculates the distance using the formula [img].
The success of the operation relies on the number of pairs (i, j) (1 ≤ i < j ≤ n), such that the distance between watchman i and watchmen j calculated by Doctor Manhattan is equal to the distance between them calculated by Daniel. You were asked to compute the number of such pairs.

Input
The first line of the input contains the single integer n (1 ≤ n ≤ 200 000) — the number of watchmen.
Each of the following n lines contains two integers x_i and y_i (|x_i|, |y_i| ≤ 10^(9)).
Some positions may coincide.

Output
Print the number of pairs of watchmen such that the distance between them calculated by Doctor Manhattan is equal to the distance calculated by Daniel.

Note
In the first sample, the distance between watchman 1 and watchman 2 is equal to |1 - 7| + |1 - 5| = 10 for Doctor Manhattan and [img] for Daniel. For pairs (1, 1), (1, 5) and (7, 5), (1, 5) Doctor Manhattan and Daniel will calculate the same distances.


---

## 652A (rating 1400)
**Title:** Gabriel and Caterpillar
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The 9-th grade student Gabriel noticed a caterpillar on a tree when walking around in a forest after the classes. The caterpillar was on the height h_1 cm from the ground. On the height h_2 cm (h_2 > h_1) on the same tree hung an apple and the caterpillar was crawling to the apple.
Gabriel is interested when the caterpillar gets the apple. He noted that the caterpillar goes up by a cm per hour by day and slips down by b cm per hour by night.
In how many days Gabriel should return to the forest to see the caterpillar get the apple. You can consider that the day starts at 10 am and finishes at 10 pm. Gabriel's classes finish at 2 pm. You can consider that Gabriel noticed the caterpillar just after the classes at 2 pm.
Note that the forest is magic so the caterpillar can slip down under the ground and then lift to the apple.

Input
The first line contains two integers h_1, h_2 (1 ≤ h_1 < h_2 ≤ 10^(5)) — the heights of the position of the caterpillar and the apple in centimeters.
The second line contains two integers a, b (1 ≤ a, b ≤ 10^(5)) — the distance the caterpillar goes up by day and slips down by night, in centimeters per hour.

Output
Print the only integer k — the number of days Gabriel should wait to return to the forest and see the caterpillar getting the apple.
If the caterpillar can't get the apple print the only integer - 1.

Note
In the first example at 10 pm of the first day the caterpillar gets the height 26. At 10 am of the next day it slips down to the height 14. And finally at 6 pm of the same day the caterpillar gets the apple.
Note that in the last example the caterpillar was slipping down under the ground and getting the apple on the next day.


---

## 665B (rating 1400)
**Title:** Shopping
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ayush is a cashier at the shopping center. Recently his department has started a ''click and collect" service which allows users to shop online.
The store contains k items. n customers have already used the above service. Each user paid for m items. Let a_ij denote the j-th item in the i-th person's order.
Due to the space limitations all the items are arranged in one single row. When Ayush receives the i-th order he will find one by one all the items a_ij (1 ≤ j ≤ m) in the row. Let pos(x) denote the position of the item x in the row at the moment of its collection. Then Ayush takes time equal to pos(a_i1) + pos(a_i2) + ... + pos(a_im) for the i-th customer.
When Ayush accesses the x-th element he keeps a new stock in the front of the row and takes away the x-th element. Thus the values are updating.
Your task is to calculate the total time it takes for Ayush to process all the orders.
You can assume that the market has endless stock.

Input
The first line contains three integers n, m and k (1 ≤ n, k ≤ 100, 1 ≤ m ≤ k) — the number of users, the number of items each user wants to buy and the total number of items at the market.
The next line contains k distinct integers p_l (1 ≤ p_l ≤ k) denoting the initial positions of the items in the store. The items are numbered with integers from 1 to k.
Each of the next n lines contains m distinct integers a_ij (1 ≤ a_ij ≤ k) — the order of the i-th person.

Output
Print the only integer t — the total time needed for Ayush to process all the orders.

Note
Customer 1 wants the items 1 and 5.
pos(1) = 3, so the new positions are: [1, 3, 4, 2, 5].
pos(5) = 5, so the new positions are: [5, 1, 3, 4, 2].
Time taken for the first customer is 3 + 5 = 8.
Customer 2 wants the items 3 and 1.
pos(3) = 3, so the new positions are: [3, 5, 1, 4, 2].
pos(1) = 3, so the new positions are: [1, 3, 5, 4, 2].
Time taken for the second customer is 3 + 3 = 6.
Total time is 8 + 6 = 14.
Formally pos(x) is the index of x in the current row.


---

## 670D1 (rating 1400)
**Title:** Magic Powder - 1
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This problem is given in two versions that differ only by constraints. If you can solve this problem in large constraints, then you can just write a single solution to the both versions. If you find the problem too difficult in large constraints, you can write solution to the simplified version only.
Waking up in the morning, Apollinaria decided to bake cookies. To bake one cookie, she needs n ingredients, and for each ingredient she knows the value a_i — how many grams of this ingredient one needs to bake a cookie. To prepare one cookie Apollinaria needs to use all n ingredients.
Apollinaria has b_i gram of the i-th ingredient. Also she has k grams of a magic powder. Each gram of magic powder can be turned to exactly 1 gram of any of the n ingredients and can be used for baking cookies.
Your task is to determine the maximum number of cookies, which Apollinaria is able to bake using the ingredients that she has and the magic powder.

Input
The first line of the input contains two positive integers n and k (1 ≤ n, k ≤ 1000) — the number of ingredients and the number of grams of the magic powder.
The second line contains the sequence a_1, a_2, ..., a_n (1 ≤ a_i ≤ 1000), where the i-th number is equal to the number of grams of the i-th ingredient, needed to bake one cookie.
The third line contains the sequence b_1, b_2, ..., b_n (1 ≤ b_i ≤ 1000), where the i-th number is equal to the number of grams of the i-th ingredient, which Apollinaria has.

Output
Print the maximum number of cookies, which Apollinaria will be able to bake using the ingredients that she has and the magic powder.

Note
In the first sample it is profitably for Apollinaria to make the existing 1 gram of her magic powder to ingredient with the index 2, then Apollinaria will be able to bake 4 cookies.
In the second sample Apollinaria should turn 1 gram of magic powder to ingredient with the index 1 and 1 gram of magic powder to ingredient with the index 3. Then Apollinaria will be able to bake 3 cookies. The remaining 1 gram of the magic powder can be left, because it can't be used to increase the answer.


---

## 675B (rating 1400)
**Title:** Restoring Painting
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya works as a watchman in the gallery. Unfortunately, one of the most expensive paintings was stolen while he was on duty. He doesn't want to be fired, so he has to quickly restore the painting. He remembers some facts about it.
The painting is a square 3 × 3, each cell contains a single integer from 1 to n, and different cells may contain either different or equal integers.
The sum of integers in each of four squares 2 × 2 is equal to the sum of integers in the top left square 2 × 2.
Four elements a, b, c and d are known and are located as shown on the picture below.

[img]Help Vasya find out the number of distinct squares the satisfy all the conditions above. Note, that this number may be equal to 0, meaning Vasya remembers something wrong.
Two squares are considered to be different, if there exists a cell that contains two different integers in different squares.

Input
The first line of the input contains five integers n, a, b, c and d (1 ≤ n ≤ 100 000, 1 ≤ a, b, c, d ≤ n) — maximum possible value of an integer in the cell and four integers that Vasya remembers.

Output
Print one integer — the number of distinct valid squares.

Note
Below are all the possible paintings for the first sample. [img] [img]
In the second sample, only paintings displayed below satisfy all the rules. [img] [img] [img] [img] [img] [img]


---

## 677B (rating 1400)
**Title:** Vanya and Food Processor
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vanya smashes potato in a vertical food processor. At each moment of time the height of the potato in the processor doesn't exceed h and the processor smashes k centimeters of potato each second. If there are less than k centimeters remaining, than during this second processor smashes all the remaining potato.
Vanya has n pieces of potato, the height of the i-th piece is equal to a_i. He puts them in the food processor one by one starting from the piece number 1 and finishing with piece number n. Formally, each second the following happens:
If there is at least one piece of potato remaining, Vanya puts them in the processor one by one, until there is not enough space for the next piece.
Processor smashes k centimeters of potato (or just everything that is inside).

Provided the information about the parameter of the food processor and the size of each potato in a row, compute how long will it take for all the potato to become smashed.

Input
The first line of the input contains integers n, h and k (1 ≤ n ≤ 100 000, 1 ≤ k ≤ h ≤ 10^(9)) — the number of pieces of potato, the height of the food processor and the amount of potato being smashed each second, respectively.
The second line contains n integers a_i (1 ≤ a_i ≤ h) — the heights of the pieces.

Output
Print a single integer — the number of seconds required to smash all the potatoes following the process described in the problem statement.

Note
Consider the first sample.
First Vanya puts the piece of potato of height 5 into processor. At the end of the second there is only amount of height 2 remaining inside.
Now Vanya puts the piece of potato of height 4. At the end of the second there is amount of height 3 remaining.
Vanya puts the piece of height 3 inside and again there are only 3 centimeters remaining at the end of this second.
Vanya finally puts the pieces of height 2 and 1 inside. At the end of the second the height of potato in the processor is equal to 3.
During this second processor finally smashes all the remaining potato and the process finishes.

In the second sample, Vanya puts the piece of height 5 inside and waits for 2 seconds while it is completely smashed. Then he repeats the same process for 4 other pieces. The total time is equal to 2·5 = 10 seconds.
In the third sample, Vanya simply puts all the potato inside the processor and waits 2 seconds.


---

## 679A (rating 1400)
**Title:** Bear and Prime 100
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem. In the output section below you will see the information about flushing the output.
Bear Limak thinks of some hidden number — an integer from interval [2, 100]. Your task is to say if the hidden number is prime or composite.
Integer x > 1 is called prime if it has exactly two distinct divisors, 1 and x. If integer x > 1 is not prime, it's called composite.
You can ask up to 20 queries about divisors of the hidden number. In each query you should print an integer from interval [2, 100]. The system will answer "yes" if your integer is a divisor of the hidden number. Otherwise, the answer will be "no".
For example, if the hidden number is 14 then the system will answer "yes" only if you print 2, 7 or 14.
When you are done asking queries, print "prime" or "composite" and terminate your program.
You will get the Wrong Answer verdict if you ask more than 20 queries, or if you print an integer not from the range [2, 100]. Also, you will get the Wrong Answer verdict if the printed answer isn't correct.
You will get the Idleness Limit Exceeded verdict if you don't print anything (but you should) or if you forget about flushing the output (more info below).

Input
After each query you should read one string from the input. It will be "yes" if the printed integer is a divisor of the hidden number, and "no" otherwise.

Output
Up to 20 times you can ask a query — print an integer from interval [2, 100] in one line. You have to both print the end-of-line character and flush the output. After flushing you should read a response from the input.
In any moment you can print the answer "prime" or "composite" (without the quotes). After that, flush the output and terminate your program.
To flush you can use (just after printing an integer and end-of-line):
fflush(stdout) in C++;
System.out.flush() in Java;
stdout.flush() in Python;
flush(output) in Pascal;
See the documentation for other languages.

Hacking. To hack someone, as the input you should print the hidden number — one integer from the interval [2, 100]. Of course, his/her solution won't be able to read the hidden number from the input.

Note
The hidden number in the first query is 30. In a table below you can see a better form of the provided example of the communication process.
[img]
The hidden number is divisible by both 2 and 5. Thus, it must be composite. Note that it isn't necessary to know the exact value of the hidden number. In this test, the hidden number is 30.
[img]
59 is a divisor of the hidden number. In the interval [2, 100] there is only one number with this divisor. The hidden number must be 59, which is prime. Note that the answer is known even after the second query and you could print it then and terminate. Though, it isn't forbidden to ask unnecessary queries (unless you exceed the limit of 20 queries).


---

## 683D (rating 1400)
**Title:** Chocolate Bar
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A chocolate bar has a rectangular shape and consists of n × m slices. In other words, a bar consists of n rows with m slices of chocolate in each row.
Each slice of chocolate is known to weigh 1 gram. Your task is to determine for each of the q chocolate bars whether it is possible to obtain a piece weighing p grams by breaking the bar several (possibly zero) times. The final piece of the chocolate bar should be whole, and breaks are made along the line of slices' section for the whole length of the current piece.

Input
The first line contains the positive integer q (1 ≤ q ≤ 100) — the number of chocolate bars.
Each of the following q lines contains three positive integers n, m and p (1 ≤ n, m, p ≤ 1000) — the size of the chocolate bar, and the weight of the piece which should be obtained.

Output
The output should contain q lines and the i-th line must contain "Yes" (without the quotes), if it is possible to perform the task for i-th chocolate bar, or "No" otherwise.


---

## 689A (rating 1400)
**Title:** Mike and Cellphone
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

While swimming at the beach, Mike has accidentally dropped his cellphone into the water. There was no worry as he bought a cheap replacement phone with an old-fashioned keyboard. The keyboard has only ten digital equal-sized keys, located in the following way:
[img] Together with his old phone, he lost all his contacts and now he can only remember the way his fingers moved when he put some number in. One can formally consider finger movements as a sequence of vectors connecting centers of keys pressed consecutively to put in a number. For example, the finger movements for number "586" are the same as finger movements for number "253":
[img] [img] Mike has already put in a number by his "finger memory" and started calling it, so he is now worrying, can he be sure that he is calling the correct number? In other words, is there any other number, that has the same finger movements?

Input
The first line of the input contains the only integer n (1 ≤ n ≤ 9) — the number of digits in the phone number that Mike put in.
The second line contains the string consisting of n digits (characters from '0' to '9') representing the number that Mike put in.

Output
If there is no other phone number with the same finger movements and Mike can be sure he is calling the correct number, print "YES" (without quotes) in the only line.
Otherwise print "NO" (without quotes) in the first line.

Note
You can find the picture clarifying the first sample case in the statement above.


---

## 697B (rating 1400)
**Title:** Barnicle
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Barney is standing in a bar and starring at a pretty girl. He wants to shoot her with his heart arrow but he needs to know the distance between him and the girl to make his shot accurate.
[img] Barney asked the bar tender Carl about this distance value, but Carl was so busy talking to the customers so he wrote the distance value (it's a real number) on a napkin. The problem is that he wrote it in scientific notation. The scientific notation of some real number x is the notation of form AeB, where A is a real number and B is an integer and x = A × 10^(B) is true. In our case A is between 0 and 9 and B is non-negative.
Barney doesn't know anything about scientific notation (as well as anything scientific at all). So he asked you to tell him the distance value in usual decimal representation with minimal number of digits after the decimal point (and no decimal point if it is an integer). See the output format for better understanding.

Input
The first and only line of input contains a single string of form a.deb where a, d and b are integers and e is usual character 'e' (0 ≤ a ≤ 9, 0 ≤ d < 10^(100), 0 ≤ b ≤ 100) — the scientific notation of the desired distance value.
a and b contain no leading zeros and d contains no trailing zeros (but may be equal to 0). Also, b can not be non-zero if a is zero.

Output
Print the only real number x (the desired distance value) in the only line in its decimal notation.
Thus if x is an integer, print it's integer value without decimal part and decimal point and without leading zeroes.
Otherwise print x in a form of p.q such that p is an integer that have no leading zeroes (but may be equal to zero), and q is an integer that have no trailing zeroes (and may not be equal to zero).


---

## 698A (rating 1400)
**Title:** Vacations
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has n days of vacations! So he decided to improve his IT skills and do sport. Vasya knows the following information about each of this n days: whether that gym opened and whether a contest was carried out in the Internet on that day. For the i-th day there are four options:
on this day the gym is closed and the contest is not carried out;
on this day the gym is closed and the contest is carried out;
on this day the gym is open and the contest is not carried out;
on this day the gym is open and the contest is carried out.

On each of days Vasya can either have a rest or write the contest (if it is carried out on this day), or do sport (if the gym is open on this day).
Find the minimum number of days on which Vasya will have a rest (it means, he will not do sport and write the contest at the same time). The only limitation that Vasya has — he does not want to do the same activity on two consecutive days: it means, he will not do sport on two consecutive days, and write the contest on two consecutive days.

Input
The first line contains a positive integer n (1 ≤ n ≤ 100) — the number of days of Vasya's vacations.
The second line contains the sequence of integers a_1, a_2, ..., a_n (0 ≤ a_i ≤ 3) separated by space, where:
a_i equals 0, if on the i-th day of vacations the gym is closed and the contest is not carried out;
a_i equals 1, if on the i-th day of vacations the gym is closed, but the contest is carried out;
a_i equals 2, if on the i-th day of vacations the gym is open and the contest is not carried out;
a_i equals 3, if on the i-th day of vacations the gym is open and the contest is carried out.

Output
Print the minimum possible number of days on which Vasya will have a rest. Remember that Vasya refuses:
to do sport on any two consecutive days,
to write the contest on any two consecutive days.

Note
In the first test Vasya can write the contest on the day number 1 and do sport on the day number 3. Thus, he will have a rest for only 2 days.
In the second test Vasya should write contests on days number 1, 3, 5 and 7, in other days do sport. Thus, he will not have a rest for a single day.
In the third test Vasya can do sport either on a day number 1 or number 2. He can not do sport in two days, because it will be contrary to the his limitation. Thus, he will have a rest for only one day.


---

## 699B (rating 1400)
**Title:** One Bomb
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a description of a depot. It is a rectangular checkered field of n × m size. Each cell in a field can be empty (".") or it can be occupied by a wall ("*").
You have one bomb. If you lay the bomb at the cell (x, y), then after triggering it will wipe out all walls in the row x and all walls in the column y.
You are to determine if it is possible to wipe out all walls in the depot by placing and triggering exactly one bomb. The bomb can be laid both in an empty cell or in a cell occupied by a wall.

Input
The first line contains two positive integers n and m (1 ≤ n, m ≤ 1000) — the number of rows and columns in the depot field.
The next n lines contain m symbols "." and "*" each — the description of the field. j-th symbol in i-th of them stands for cell (i, j). If the symbol is equal to ".", then the corresponding cell is empty, otherwise it equals "*" and the corresponding cell is occupied by a wall.

Output
If it is impossible to wipe out all walls by placing and triggering exactly one bomb, then print "NO" in the first line (without quotes).
Otherwise print "YES" (without quotes) in the first line and two integers in the second line — the coordinates of the cell at which the bomb should be laid. If there are multiple answers, print any of them.


---

## 703B (rating 1400)
**Title:** Mishka and trip
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Little Mishka is a great traveller and she visited many countries. After thinking about where to travel this time, she chose XXX — beautiful, but little-known northern country.
Here are some interesting facts about XXX:
XXX consists of n cities, k of whose (just imagine!) are capital cities.
All of cities in the country are beautiful, but each is beautiful in its own way. Beauty value of i-th city equals to c_i.
All the cities are consecutively connected by the roads, including 1-st and n-th city, forming a cyclic route 1 — 2 — ... — n — 1. Formally, for every 1 ≤ i < n there is a road between i-th and i + 1-th city, and another one between 1-st and n-th city.
Each capital city is connected with each other city directly by the roads. Formally, if city x is a capital city, then for every 1 ≤ i ≤ n, i ≠ x, there is a road between cities x and i.
There is at most one road between any two cities.
Price of passing a road directly depends on beauty values of cities it connects. Thus if there is a road between cities i and j, price of passing it equals c_i·c_j.

Mishka started to gather her things for a trip, but didn't still decide which route to follow and thus she asked you to help her determine summary price of passing each of the roads in XXX. Formally, for every pair of cities a and b (a < b), such that there is a road between a and b you are to find sum of products c_a·c_b. Will you help her?

Input
The first line of the input contains two integers n and k (3 ≤ n ≤ 100 000, 1 ≤ k ≤ n) — the number of cities in XXX and the number of capital cities among them.
The second line of the input contains n integers c_1, c_2, ..., c_n (1 ≤ c_i ≤ 10 000) — beauty values of the cities.
The third line of the input contains k distinct integers id_1, id_2, ..., id_k (1 ≤ id_i ≤ n) — indices of capital cities. Indices are given in ascending order.

Output
Print the only integer — summary price of passing each of the roads in XXX.

Note
This image describes first sample case:
[img]
It is easy to see that summary price is equal to 17.
This image describes second sample case:
[img]
It is easy to see that summary price is equal to 71.


---

## 710B (rating 1400)
**Title:** Optimal Point on a Line
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given n points on a line with their coordinates x_i. Find the point x so the sum of distances to the given points is minimal.

Input
The first line contains integer n (1 ≤ n ≤ 3·10^(5)) — the number of points on the line.
The second line contains n integers x_i ( - 10^(9) ≤ x_i ≤ 10^(9)) — the coordinates of the given n points.

Output
Print the only integer x — the position of the optimal point on the line. If there are several optimal points print the position of the leftmost one. It is guaranteed that the answer is always the integer.


---

## 711B (rating 1400)
**Title:** Chris and Magic Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

ZS the Coder and Chris the Baboon arrived at the entrance of Udayland. There is a n × n magic grid on the entrance which is filled with integers. Chris noticed that exactly one of the cells in the grid is empty, and to enter Udayland, they need to fill a positive integer into the empty cell.
Chris tried filling in random numbers but it didn't work. ZS the Coder realizes that they need to fill in a positive integer such that the numbers in the grid form a magic square. This means that he has to fill in a positive integer so that the sum of the numbers in each row of the grid ([img]), each column of the grid ([img]), and the two long diagonals of the grid (the main diagonal — [img] and the secondary diagonal — [img]) are equal.
Chris doesn't know what number to fill in. Can you help Chris find the correct positive integer to fill in or determine that it is impossible?

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 500) — the number of rows and columns of the magic grid.
n lines follow, each of them contains n integers. The j-th number in the i-th of them denotes a_i, j (1 ≤ a_i, j ≤ 10^(9) or a_i, j = 0), the number in the i-th row and j-th column of the magic grid. If the corresponding cell is empty, a_i, j will be equal to 0. Otherwise, a_i, j is positive.
It is guaranteed that there is exactly one pair of integers i, j (1 ≤ i, j ≤ n) such that a_i, j = 0.

Output
Output a single integer, the positive integer x (1 ≤ x ≤ 10^(18)) that should be filled in the empty cell so that the whole grid becomes a magic square. If such positive integer x does not exist, output - 1 instead.
If there are multiple solutions, you may print any of them.

Note
In the first sample case, we can fill in 9 into the empty cell to make the resulting grid a magic square. Indeed,
The sum of numbers in each row is:
4 + 9 + 2 = 3 + 5 + 7 = 8 + 1 + 6 = 15.
The sum of numbers in each column is:
4 + 3 + 8 = 9 + 5 + 1 = 2 + 7 + 6 = 15.
The sum of numbers in the two diagonals is:
4 + 5 + 6 = 2 + 5 + 8 = 15.
In the third sample case, it is impossible to fill a number in the empty square such that the resulting grid is a magic square.


---

## 713A (rating 1400)
**Title:** Sonya and Queries
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Today Sonya learned about long integers and invited all her friends to share the fun. Sonya has an initially empty multiset with integers. Friends give her t queries, each of one of the following type:
+ a_i — add non-negative integer a_i to the multiset. Note, that she has a multiset, thus there may be many occurrences of the same integer.
- a_i — delete a single occurrence of non-negative integer a_i from the multiset. It's guaranteed, that there is at least one a_i in the multiset.
? s — count the number of integers in the multiset (with repetitions) that match some pattern s consisting of 0 and 1. In the pattern, 0 stands for the even digits, while 1 stands for the odd. Integer x matches the pattern s, if the parity of the i-th from the right digit in decimal notation matches the i-th from the right digit of the pattern. If the pattern is shorter than this integer, it's supplemented with 0-s from the left. Similarly, if the integer is shorter than the pattern its decimal notation is supplemented with the 0-s from the left.

For example, if the pattern is s = 010, than integers 92, 2212, 50 and 414 match the pattern, while integers 3, 110, 25 and 1030 do not.

Input
The first line of the input contains an integer t (1 ≤ t ≤ 100 000) — the number of operation Sonya has to perform.
Next t lines provide the descriptions of the queries in order they appear in the input file. The i-th row starts with a character c_i — the type of the corresponding operation. If c_i is equal to '+' or '-' then it's followed by a space and an integer a_i (0 ≤ a_i < 10^(18)) given without leading zeroes (unless it's 0). If c_i equals '?' then it's followed by a space and a sequence of zeroes and onse, giving the pattern of length no more than 18.
It's guaranteed that there will be at least one query of type '?'.
It's guaranteed that any time some integer is removed from the multiset, there will be at least one occurrence of this integer in it.

Output
For each query of the third type print the number of integers matching the given pattern. Each integer is counted as many times, as it appears in the multiset at this moment of time.

Note
Consider the integers matching the patterns from the queries of the third type. Queries are numbered in the order they appear in the input.
1 and 241.
361.
101 and 361.
361.
4000.


---

## 719B (rating 1400)
**Title:** Anatoly and Cockroaches
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Anatoly lives in the university dorm as many other students do. As you know, cockroaches are also living there together with students. Cockroaches might be of two colors: black and red. There are n cockroaches living in Anatoly's room.
Anatoly just made all his cockroaches to form a single line. As he is a perfectionist, he would like the colors of cockroaches in the line to alternate. He has a can of black paint and a can of red paint. In one turn he can either swap any two cockroaches, or take any single cockroach and change it's color.
Help Anatoly find out the minimum number of turns he needs to make the colors of cockroaches in the line alternate.

Input
The first line of the input contains a single integer n (1 ≤ n ≤ 100 000) — the number of cockroaches.
The second line contains a string of length n, consisting of characters 'b' and 'r' that denote black cockroach and red cockroach respectively.

Output
Print one integer — the minimum number of moves Anatoly has to perform in order to make the colors of cockroaches in the line to alternate.

Note
In the first sample, Anatoly has to swap third and fourth cockroaches. He needs 1 turn to do this.
In the second sample, the optimum answer is to paint the second and the fourth cockroaches red. This requires 2 turns.
In the third sample, the colors of cockroaches in the line are alternating already, thus the answer is 0.


---

## 727C (rating 1400)
**Title:** Guess the Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem. You should use flush operation after each printed line. For example, in C++ you should use fflush(stdout), in Java you should use System.out.flush(), and in Pascal — flush(output).
In this problem you should guess an array a which is unknown for you. The only information you have initially is the length n of the array a.
The only allowed action is to ask the sum of two elements by their indices. Formally, you can print two indices i and j (the indices should be distinct). Then your program should read the response: the single integer equals to a_i + a_j.
It is easy to prove that it is always possible to guess the array using at most n requests.
Write a program that will guess the array a by making at most n requests.

Interaction
In each test your program should guess a single array.
The input starts with a line containing integer n (3 ≤ n ≤ 5000) — the length of the array. Your program should read it at first.
After that your program should print to the standard output the requests about the sum of two elements or inform that the array is guessed.
In case your program is making a request to ask the sum of two elements, it should print line in the format "? i j" (i and j are distinct integers between 1 and n), where i and j are indices in the array a.
In case your program informs that the array is guessed, it should print line in the format "! a_1 a_2 ... a_n" (it is guaranteed that all a_i are positive integers not exceeding 10^(5)), where a_i is the i-th element of the array a.

The response on a request is a single integer equal to a_i + a_j, printed on a separate line.
Your program can do at most n requests. Note that the final line «! a_1 a_2 ... a_n» is not counted as a request.
Do not forget about flush operation after each printed line.
After you program prints the guessed array, it should terminate normally.

Note
The format of a test to make a hack is:
The first line contains an integer number n (3 ≤ n ≤ 5000) — the length of the array.
The second line contains n numbers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^(5)) — the elements of the array to guess.


---

## 745B (rating 1400)
**Title:** Hongcow Solves A Puzzle
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Hongcow likes solving puzzles.
One day, Hongcow finds two identical puzzle pieces, with the instructions "make a rectangle" next to them. The pieces can be described by an n by m grid of characters, where the character 'X' denotes a part of the puzzle and '.' denotes an empty part of the grid. It is guaranteed that the puzzle pieces are one 4-connected piece. See the input format and samples for the exact details on how a jigsaw piece will be specified.
The puzzle pieces are very heavy, so Hongcow cannot rotate or flip the puzzle pieces. However, he is allowed to move them in any directions. The puzzle pieces also cannot overlap.
You are given as input the description of one of the pieces. Determine if it is possible to make a rectangle from two identical copies of the given input. The rectangle should be solid, i.e. there should be no empty holes inside it or on its border. Keep in mind that Hongcow is not allowed to flip or rotate pieces and they cannot overlap, i.e. no two 'X' from different pieces can share the same position.

Input
The first line of input will contain two integers n and m (1 ≤ n, m ≤ 500), the dimensions of the puzzle piece.
The next n lines will describe the jigsaw piece. Each line will have length m and will consist of characters '.' and 'X' only. 'X' corresponds to a part of the puzzle piece, '.' is an empty space.
It is guaranteed there is at least one 'X' character in the input and that the 'X' characters form a 4-connected region.

Output
Output "YES" if it is possible for Hongcow to make a rectangle. Output "NO" otherwise.

Note
For the first sample, one example of a rectangle we can form is as follows

111222
111222
For the second sample, it is impossible to put two of those pieces without rotating or flipping to form a rectangle.
In the third sample, we can shift the first tile by one to the right, and then compose the following rectangle:

.....
..XX.
.....
.....
.....


---

## 748C (rating 1400)
**Title:** Santa Claus and Robot
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Santa Claus has Robot which lives on the infinite grid and can move along its lines. He can also, having a sequence of m points p_1, p_2, ..., p_m with integer coordinates, do the following: denote its initial location by p_0. First, the robot will move from p_0 to p_1 along one of the shortest paths between them (please notice that since the robot moves only along the grid lines, there can be several shortest paths). Then, after it reaches p_1, it'll move to p_2, again, choosing one of the shortest ways, then to p_3, and so on, until he has visited all points in the given order. Some of the points in the sequence may coincide, in that case Robot will visit that point several times according to the sequence order.
While Santa was away, someone gave a sequence of points to Robot. This sequence is now lost, but Robot saved the protocol of its unit movements. Please, find the minimum possible length of the sequence.

Input
The first line of input contains the only positive integer n (1 ≤ n ≤ 2·10^(5)) which equals the number of unit segments the robot traveled. The second line contains the movements protocol, which consists of n letters, each being equal either L, or R, or U, or D. k-th letter stands for the direction which Robot traveled the k-th unit segment in: L means that it moved to the left, R — to the right, U — to the top and D — to the bottom. Have a look at the illustrations for better explanation.

Output
The only line of input should contain the minimum possible length of the sequence.

Note
The illustrations to the first three tests are given below.
[img] [img] [img]
The last example illustrates that each point in the sequence should be counted as many times as it is presented in the sequence.


---

## 757B (rating 1400)
**Title:** Bash's Big Day
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Bash has set out on a journey to become the greatest Pokemon master. To get his first Pokemon, he went to Professor Zulu's Lab. Since Bash is Professor Zulu's favourite student, Zulu allows him to take as many Pokemon from his lab as he pleases.
But Zulu warns him that a group of k > 1 Pokemon with strengths {s_1, s_2, s_3, ..., s_k} tend to fight among each other if gcd(s_1, s_2, s_3, ..., s_k) = 1 (see notes for gcd definition).
Bash, being smart, does not want his Pokemon to fight among each other. However, he also wants to maximize the number of Pokemon he takes from the lab. Can you help Bash find out the maximum number of Pokemon he can take?
Note: A Pokemon cannot fight with itself.

Input
The input consists of two lines.
The first line contains an integer n (1 ≤ n ≤ 10^(5)), the number of Pokemon in the lab.
The next line contains n space separated integers, where the i-th of them denotes s_i (1 ≤ s_i ≤ 10^(5)), the strength of the i-th Pokemon.

Output
Print single integer — the maximum number of Pokemons Bash can take.

Note
gcd (greatest common divisor) of positive integers set {a_1, a_2, ..., a_n} is the maximum positive integer that divides all the integers {a_1, a_2, ..., a_n}.
In the first sample, we can take Pokemons with strengths {2, 4} since gcd(2, 4) = 2.
In the second sample, we can take Pokemons with strengths {2, 4, 6}, and there is no larger group with gcd ≠ 1.


---

## 762A (rating 1400)
**Title:** k-th divisor
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers n and k. Find k-th smallest divisor of n, or report that it doesn't exist.
Divisor of n is any such natural number, that n can be divided by it without remainder.

Input
The first line contains two integers n and k (1 ≤ n ≤ 10^(15), 1 ≤ k ≤ 10^(9)).

Output
If n has less than k divisors, output -1.
Otherwise, output the k-th smallest divisor of n.

Note
In the first example, number 4 has three divisors: 1, 2 and 4. The second one is 2.
In the second example, number 5 has only two divisors: 1 and 5. The third divisor doesn't exist, so the answer is -1.


---

## 762B (rating 1400)
**Title:** USB vs. PS/2
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Due to the increase in the number of students of Berland State University it was decided to equip a new computer room. You were given the task of buying mouses, and you have to spend as little as possible. After all, the country is in crisis!
The computers bought for the room were different. Some of them had only USB ports, some — only PS/2 ports, and some had both options.
You have found a price list of a certain computer shop. In it, for m mouses it is specified the cost and the type of the port that is required to plug the mouse in (USB or PS/2). Each mouse from the list can be bought at most once.
You want to buy some set of mouses from the given price list in such a way so that you maximize the number of computers equipped with mouses (it is not guaranteed that you will be able to equip all of the computers), and in case of equality of this value you want to minimize the total cost of mouses you will buy.

Input
The first line contains three integers a, b and c (0 ≤ a, b, c ≤ 10^(5)) — the number of computers that only have USB ports, the number of computers, that only have PS/2 ports, and the number of computers, that have both options, respectively.
The next line contains one integer m (0 ≤ m ≤ 3·10^(5)) — the number of mouses in the price list.
The next m lines each describe another mouse. The i-th line contains first integer val_i (1 ≤ val_i ≤ 10^(9)) — the cost of the i-th mouse, then the type of port (USB or PS/2) that is required to plug the mouse in.

Output
Output two integers separated by space — the number of equipped computers and the total cost of the mouses you will buy.

Note
In the first example you can buy the first three mouses. This way you will equip one of the computers that has only a USB port with a USB mouse, and the two PS/2 mouses you will plug into the computer with PS/2 port and the computer with both ports.


---

## 770D (rating 1400)
**Title:** Draw Brackets!
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A sequence of square brackets is regular if by inserting symbols "+" and "1" into it, you can get a regular mathematical expression from it. For example, sequences "[[]][]", "[]" and "[[][[]]]" — are regular, at the same time "][", "[[]" and "[[]]][" — are irregular.
Draw the given sequence using a minimalistic pseudographics in the strip of the lowest possible height — use symbols '+', '-' and '|'. For example, the sequence "[[][]][]" should be represented as:

+- -++- -+
|+- -++- -+|| |
|| || ||| |
|+- -++- -+|| |
+- -++- -+
Each bracket should be represented with the hepl of one or more symbols '|' (the vertical part) and symbols '+' and '-' as on the example which is given above.
Brackets should be drawn without spaces one by one, only dividing pairs of consecutive pairwise brackets with a single-space bar (so that the two brackets do not visually merge into one symbol). The image should have the minimum possible height.
The enclosed bracket is always smaller than the surrounding bracket, but each bracket separately strives to maximize the height of the image. So the pair of final brackets in the example above occupies the entire height of the image.
Study carefully the examples below, they adequately explain the condition of the problem. Pay attention that in this problem the answer (the image) is unique.

Input
The first line contains an even integer n (2 ≤ n ≤ 100) — the length of the sequence of brackets.
The second line contains the sequence of brackets — these are n symbols "[" and "]". It is guaranteed that the given sequence of brackets is regular.

Output
Print the drawn bracket sequence in the format which is given in the condition. Don't print extra (unnecessary) spaces.


---

## 797B (rating 1400)
**Title:** Odd sum
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given sequence a_1, a_2, ..., a_n of integer numbers of length n. Your task is to find such subsequence that its sum is odd and maximum among all such subsequences. It's guaranteed that given sequence contains subsequence with odd sum.
Subsequence is a sequence that can be derived from another sequence by deleting some elements without changing the order of the remaining elements.
You should write a program which finds sum of the best subsequence.

Input
The first line contains integer number n (1 ≤ n ≤ 10^(5)).
The second line contains n integer numbers a_1, a_2, ..., a_n ( - 10^(4) ≤ a_i ≤ 10^(4)). The sequence contains at least one subsequence with odd sum.

Output
Print sum of resulting subseqeuence.

Note
In the first example sum of the second and the fourth elements is 3.


---

## 799B (rating 1400)
**Title:** T-shirt buying
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A new pack of n t-shirts came to a shop. Each of the t-shirts is characterized by three integers p_i, a_i and b_i, where p_i is the price of the i-th t-shirt, a_i is front color of the i-th t-shirt and b_i is back color of the i-th t-shirt. All values p_i are distinct, and values a_i and b_i are integers from 1 to 3.
m buyers will come to the shop. Each of them wants to buy exactly one t-shirt. For the j-th buyer we know his favorite color c_j.
A buyer agrees to buy a t-shirt, if at least one side (front or back) is painted in his favorite color. Among all t-shirts that have colors acceptable to this buyer he will choose the cheapest one. If there are no such t-shirts, the buyer won't buy anything. Assume that the buyers come one by one, and each buyer is served only after the previous one is served.
You are to compute the prices each buyer will pay for t-shirts.

Input
The first line contains single integer n (1 ≤ n ≤ 200 000) — the number of t-shirts.
The following line contains sequence of integers p_1, p_2, ..., p_n (1 ≤ p_i ≤ 1 000 000 000), where p_i equals to the price of the i-th t-shirt.
The following line contains sequence of integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 3), where a_i equals to the front color of the i-th t-shirt.
The following line contains sequence of integers b_1, b_2, ..., b_n (1 ≤ b_i ≤ 3), where b_i equals to the back color of the i-th t-shirt.
The next line contains single integer m (1 ≤ m ≤ 200 000) — the number of buyers.
The following line contains sequence c_1, c_2, ..., c_m (1 ≤ c_j ≤ 3), where c_j equals to the favorite color of the j-th buyer. The buyers will come to the shop in the order they are given in the input. Each buyer is served only after the previous one is served.

Output
Print to the first line m integers — the j-th integer should be equal to the price of the t-shirt which the j-th buyer will buy. If the j-th buyer won't buy anything, print -1.


---

## 802J1 (rating 1400)
**Title:** Send the Fool Further! (easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Heidi's friend Jenny is asking Heidi to deliver an important letter to one of their common friends. Since Jenny is Irish, Heidi thinks that this might be a prank. More precisely, she suspects that the message she is asked to deliver states: "Send the fool further!", and upon reading it the recipient will ask Heidi to deliver the same message to yet another friend (that the recipient has in common with Heidi), and so on.
Heidi believes that her friends want to avoid awkward situations, so she will not be made to visit the same person (including Jenny) twice. She also knows how much it costs to travel between any two of her friends who know each other. She wants to know: what is the maximal amount of money she will waste on travel if it really is a prank?
Heidi's n friends are labeled 0 through n - 1, and their network of connections forms a tree. In other words, every two of her friends a, b know each other, possibly indirectly (there is a sequence of friends starting from a and ending on b and such that each two consecutive friends in the sequence know each other directly), and there are exactly n - 1 pairs of friends who know each other directly.
Jenny is given the number 0.

Input
The first line of the input contains the number of friends n (3 ≤ n ≤ 100). The next n - 1 lines each contain three space-separated integers u, v and c (0 ≤ u, v ≤ n - 1, 1 ≤ c ≤ 10^(4)), meaning that u and v are friends (know each other directly) and the cost for travelling between u and v is c.
It is guaranteed that the social network of the input forms a tree.

Output
Output a single integer – the maximum sum of costs.

Note
In the second example, the worst-case scenario goes like this: Jenny sends Heidi to the friend labeled by number 2 (incurring a cost of 100), then friend 2 sends her to friend 1 (costing Heidi 3), and finally friend 1 relays her to friend 4 (incurring an additional cost of 2).


---

## 803A (rating 1400)
**Title:** Maximal Binary Matrix
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given matrix with n rows and n columns filled with zeroes. You should put k ones in it in such a way that the resulting matrix is symmetrical with respect to the main diagonal (the diagonal that goes from the top left to the bottom right corner) and is lexicographically maximal.
One matrix is lexicographically greater than the other if the first different number in the first different row from the top in the first matrix is greater than the corresponding number in the second one.
If there exists no such matrix then output -1.

Input
The first line consists of two numbers n and k (1 ≤ n ≤ 100, 0 ≤ k ≤ 10^(6)).

Output
If the answer exists then output resulting matrix. Otherwise output -1.


---

## 804B (rating 1400)
**Title:** Minimum number of steps
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

We have a string of letters 'a' and 'b'. We want to perform some operations on it. On each step we choose one of substrings "ab" in the string and replace it with the string "bba". If we have no "ab" as a substring, our job is done. Print the minimum number of steps we should perform to make our job done modulo 10^(9) + 7.
The string "ab" appears as a substring if there is a letter 'b' right after the letter 'a' somewhere in the string.

Input
The first line contains the initial string consisting of letters 'a' and 'b' only with length from 1 to 10^(6).

Output
Print the minimum number of steps modulo 10^(9) + 7.

Note
The first example: "ab" → "bba".
The second example: "aab" → "abba" → "bbaba" → "bbbbaa".


---

## 808C (rating 1400)
**Title:** Tea Party
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp invited all his friends to the tea party to celebrate the holiday. He has n cups, one for each of his n friends, with volumes a_1, a_2, ..., a_n. His teapot stores w milliliters of tea (w ≤ a_1 + a_2 + ... + a_n). Polycarp wants to pour tea in cups in such a way that:
Every cup will contain tea for at least half of its volume
Every cup will contain integer number of milliliters of tea
All the tea from the teapot will be poured into cups
All friends will be satisfied.

Friend with cup i won't be satisfied, if there exists such cup j that cup i contains less tea than cup j but a_i > a_j.
For each cup output how many milliliters of tea should be poured in it. If it's impossible to pour all the tea and satisfy all conditions then output -1.

Input
The first line contains two integer numbers n and w (1 ≤ n ≤ 100, [img]).
The second line contains n numbers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 100).

Output
Output how many milliliters of tea every cup should contain. If there are multiple answers, print any of them.
If it's impossible to pour all the tea and satisfy all conditions then output -1.

Note
In the third example you should pour to the first cup at least 5 milliliters, to the second one at least 4, to the third one at least 5. It sums up to 14, which is greater than 10 milliliters available.


---

## 816B (rating 1400)
**Title:** Karen and Coffee
*time limit: 2.5 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

To stay woke and attentive during classes, Karen needs some coffee!
[img] Karen, a coffee aficionado, wants to know the optimal temperature for brewing the perfect cup of coffee. Indeed, she has spent some time reading several recipe books, including the universally acclaimed "The Art of the Covfefe".
She knows n coffee recipes. The i-th recipe suggests that coffee should be brewed between l_i and r_i degrees, inclusive, to achieve the optimal taste.
Karen thinks that a temperature is admissible if at least k recipes recommend it.
Karen has a rather fickle mind, and so she asks q questions. In each question, given that she only wants to prepare coffee with a temperature between a and b, inclusive, can you tell her how many admissible integer temperatures fall within the range?

Input
The first line of input contains three integers, n, k (1 ≤ k ≤ n ≤ 200000), and q (1 ≤ q ≤ 200000), the number of recipes, the minimum number of recipes a certain temperature must be recommended by to be admissible, and the number of questions Karen has, respectively.
The next n lines describe the recipes. Specifically, the i-th line among these contains two integers l_i and r_i (1 ≤ l_i ≤ r_i ≤ 200000), describing that the i-th recipe suggests that the coffee be brewed between l_i and r_i degrees, inclusive.
The next q lines describe the questions. Each of these lines contains a and b, (1 ≤ a ≤ b ≤ 200000), describing that she wants to know the number of admissible integer temperatures between a and b degrees, inclusive.

Output
For each question, output a single integer on a line by itself, the number of admissible integer temperatures between a and b degrees, inclusive.

Note
In the first test case, Karen knows 3 recipes.
The first one recommends brewing the coffee between 91 and 94 degrees, inclusive.
The second one recommends brewing the coffee between 92 and 97 degrees, inclusive.
The third one recommends brewing the coffee between 97 and 99 degrees, inclusive.

A temperature is admissible if at least 2 recipes recommend it.
She asks 4 questions.
In her first question, she wants to know the number of admissible integer temperatures between 92 and 94 degrees, inclusive. There are 3: 92, 93 and 94 degrees are all admissible.
In her second question, she wants to know the number of admissible integer temperatures between 93 and 97 degrees, inclusive. There are 3: 93, 94 and 97 degrees are all admissible.
In her third question, she wants to know the number of admissible integer temperatures between 95 and 96 degrees, inclusive. There are none.
In her final question, she wants to know the number of admissible integer temperatures between 90 and 100 degrees, inclusive. There are 4: 92, 93, 94 and 97 degrees are all admissible.
In the second test case, Karen knows 2 recipes.
The first one, "wikiHow to make Cold Brew Coffee", recommends brewing the coffee at exactly 1 degree.
The second one, "What good is coffee that isn't brewed at at least 36.3306 times the temperature of the surface of the sun?", recommends brewing the coffee at exactly 200000 degrees.

A temperature is admissible if at least 1 recipe recommends it.
In her first and only question, she wants to know the number of admissible integer temperatures that are actually reasonable. There are none.


---

## 838A (rating 1400)
**Title:** Binary Blocks
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an image, that can be represented with a 2-d n by m grid of pixels. Each pixel of the image is either on or off, denoted by the characters "0" or "1", respectively. You would like to compress this image. You want to choose an integer k > 1 and split the image into k by k blocks. If n and m are not divisible by k, the image is padded with only zeros on the right and bottom so that they are divisible by k. Each pixel in each individual block must have the same value. The given image may not be compressible in its current state. Find the minimum number of pixels you need to toggle (after padding) in order for the image to be compressible for some k. More specifically, the steps are to first choose k, then the image is padded with zeros, then, we can toggle the pixels so it is compressible for this k. The image must be compressible in that state.

Input
The first line of input will contain two integers n, m (2 ≤ n, m ≤ 2 500), the dimensions of the image.
The next n lines of input will contain a binary string with exactly m characters, representing the image.

Output
Print a single integer, the minimum number of pixels needed to toggle to make the image compressible.

Note
We first choose k = 2.
The image is padded as follows:

001000
101100
110010
000000
We can toggle the image to look as follows:

001100
001100
000000
000000
We can see that this image is compressible for k = 2.


---

## 843A (rating 1400)
**Title:** Sorting by Subsequences
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence a_1, a_2, ..., a_n consisting of different integers. It is required to split this sequence into the maximum number of subsequences such that after sorting integers in each of them in increasing order, the total sequence also will be sorted in increasing order.
Sorting integers in a subsequence is a process such that the numbers included in a subsequence are ordered in increasing order, and the numbers which are not included in a subsequence don't change their places.
Every element of the sequence must appear in exactly one subsequence.

Input
The first line of input data contains integer n (1 ≤ n ≤ 10^(5)) — the length of the sequence.
The second line of input data contains n different integers a_1, a_2, ..., a_n ( - 10^(9) ≤ a_i ≤ 10^(9)) — the elements of the sequence. It is guaranteed that all elements of the sequence are distinct.

Output
In the first line print the maximum number of subsequences k, which the original sequence can be split into while fulfilling the requirements.
In the next k lines print the description of subsequences in the following format: the number of elements in subsequence c_i (0 < c_i ≤ n), then c_i integers l_1, l_2, ..., l_c_i (1 ≤ l_j ≤ n) — indices of these elements in the original sequence.
Indices could be printed in any order. Every index from 1 to n must appear in output exactly once.
If there are several possible answers, print any of them.

Note
In the first sample output:
After sorting the first subsequence we will get sequence 1 2 3 6 5 4.
Sorting the second subsequence changes nothing.
After sorting the third subsequence we will get sequence 1 2 3 4 5 6.
Sorting the last subsequence changes nothing.


---

## 851B (rating 1400)
**Title:** Arpa and an exam about geometry
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Arpa is taking a geometry exam. Here is the last problem of the exam.
You are given three points a, b, c.
Find a point and an angle such that if we rotate the page around the point by the angle, the new position of a is the same as the old position of b, and the new position of b is the same as the old position of c.
Arpa is doubting if the problem has a solution or not (i.e. if there exists a point and an angle satisfying the condition). Help Arpa determine if the question has a solution or not.

Input
The only line contains six integers a_x, a_y, b_x, b_y, c_x, c_y (|a_x|, |a_y|, |b_x|, |b_y|, |c_x|, |c_y| ≤ 10^(9)). It's guaranteed that the points are distinct.

Output
Print "Yes" if the problem has a solution, "No" otherwise.
You can print each letter in any case (upper or lower).

Note
In the first sample test, rotate the page around (0.5, 0.5) by [img].
In the second sample test, you can't find any solution.


---

## 865A (rating 1400)
**Title:** Save the problem!
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Attention: we lost all the test cases for this problem, so instead of solving the problem, we need you to generate test cases. We're going to give you the answer, and you need to print a test case that produces the given answer. The original problem is in the following paragraph.
People don't use cash as often as they used to. Having a credit card solves some of the hassles of cash, such as having to receive change when you can't form the exact amount of money needed to purchase an item. Typically cashiers will give you as few coins as possible in change, but they don't have to. For example, if your change is 30 cents, a cashier could give you a 5 cent piece and a 25 cent piece, or they could give you three 10 cent pieces, or ten 1 cent pieces, two 5 cent pieces, and one 10 cent piece. Altogether there are 18 different ways to make 30 cents using only 1 cent pieces, 5 cent pieces, 10 cent pieces, and 25 cent pieces. Two ways are considered different if they contain a different number of at least one type of coin. Given the denominations of the coins and an amount of change to be made, how many different ways are there to make change?
As we mentioned before, we lost all the test cases for this problem, so we're actually going to give you the number of ways, and want you to produce a test case for which the number of ways is the given number. There could be many ways to achieve this (we guarantee there's always at least one), so you can print any, as long as it meets the constraints described below.

Input
Input will consist of a single integer A (1 ≤ A ≤ 10^(5)), the desired number of ways.

Output
In the first line print integers N and M (1 ≤ N ≤ 10^(6), 1 ≤ M ≤ 10), the amount of change to be made, and the number of denominations, respectively.
Then print M integers D_1, D_2, ..., D_M (1 ≤ D_i ≤ 10^(6)), the denominations of the coins. All denominations must be distinct: for any i ≠ j we must have D_i ≠ D_j.
If there are multiple tests, print any of them. You can print denominations in atbitrary order.


---

## 868B (rating 1400)
**Title:** Race Against Time
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Have you ever tried to explain to the coordinator, why it is eight hours to the contest and not a single problem has been prepared yet? Misha had. And this time he has a really strong excuse: he faced a space-time paradox! Space and time replaced each other.
The entire universe turned into an enormous clock face with three hands — hour, minute, and second. Time froze, and clocks now show the time h hours, m minutes, s seconds.
Last time Misha talked with the coordinator at t_1 o'clock, so now he stands on the number t_1 on the clock face. The contest should be ready by t_2 o'clock. In the terms of paradox it means that Misha has to go to number t_2 somehow. Note that he doesn't have to move forward only: in these circumstances time has no direction.
Clock hands are very long, and Misha cannot get round them. He also cannot step over as it leads to the collapse of space-time. That is, if hour clock points 12 and Misha stands at 11 then he cannot move to 1 along the top arc. He has to follow all the way round the clock center (of course, if there are no other hands on his way).
Given the hands' positions, t_1, and t_2, find if Misha can prepare the contest on time (or should we say on space?). That is, find if he can move from t_1 to t_2 by the clock face.

Input
Five integers h, m, s, t_1, t_2 (1 ≤ h ≤ 12, 0 ≤ m, s ≤ 59, 1 ≤ t_1, t_2 ≤ 12, t_1 ≠ t_2).
Misha's position and the target time do not coincide with the position of any hand.

Output
Print "YES" (quotes for clarity), if Misha can prepare the contest on time, and "NO" otherwise.
You can print each character either upper- or lowercase ("YeS" and "yes" are valid when the answer is "YES").

Note
The three examples are shown on the pictures below from left to right. The starting position of Misha is shown with green, the ending position is shown with pink. Note that the positions of the hands on the pictures are not exact, but are close to the exact and the answer is the same.
[img]


---

## 888C (rating 1400)
**Title:** K-Dominant Character
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string s consisting of lowercase Latin letters. Character c is called k-dominant iff each substring of s with length at least k contains this character c.
You have to find minimum k such that there exists at least one k-dominant character.

Input
The first line contains string s consisting of lowercase Latin letters (1 ≤ |s| ≤ 100000).

Output
Print one number — the minimum value of k such that there exists at least one k-dominant character.


---

## 898C (rating 1400)
**Title:** Phone Numbers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has several phone books, in which he recorded the telephone numbers of his friends. Each of his friends can have one or several phone numbers.
Vasya decided to organize information about the phone numbers of friends. You will be given n strings — all entries from Vasya's phone books. Each entry starts with a friend's name. Then follows the number of phone numbers in the current entry, and then the phone numbers themselves. It is possible that several identical phones are recorded in the same record.
Vasya also believes that if the phone number a is a suffix of the phone number b (that is, the number b ends up with a), and both numbers are written by Vasya as the phone numbers of the same person, then a is recorded without the city code and it should not be taken into account.
The task is to print organized information about the phone numbers of Vasya's friends. It is possible that two different people have the same number. If one person has two numbers x and y, and x is a suffix of y (that is, y ends in x), then you shouldn't print number x. If the number of a friend in the Vasya's phone books is recorded several times in the same format, it is necessary to take it into account exactly once.
Read the examples to understand statement and format of the output better.

Input
First line contains the integer n (1 ≤ n ≤ 20) — number of entries in Vasya's phone books.
The following n lines are followed by descriptions of the records in the format described in statement. Names of Vasya's friends are non-empty strings whose length does not exceed 10. They consists only of lowercase English letters. Number of phone numbers in one entry is not less than 1 is not more than 10. The telephone numbers consist of digits only. If you represent a phone number as a string, then its length will be in range from 1 to 10. Phone numbers can contain leading zeros.

Output
Print out the ordered information about the phone numbers of Vasya's friends. First output m — number of friends that are found in Vasya's phone books.
The following m lines must contain entries in the following format "name number_of_phone_numbers phone_numbers". Phone numbers should be separated by a space. Each record must contain all the phone numbers of current friend.
Entries can be displayed in arbitrary order, phone numbers for one record can also be printed in arbitrary order.


---

## 907B (rating 1400)
**Title:** Tic-Tac-Toe
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Two bears are playing tic-tac-toe via mail. It's boring for them to play usual tic-tac-toe game, so they are a playing modified version of this game. Here are its rules.
The game is played on the following field.
[img] Players are making moves by turns. At first move a player can put his chip in any cell of any small field. For following moves, there are some restrictions: if during last move the opposite player put his chip to cell with coordinates (x_l, y_l) in some small field, the next move should be done in one of the cells of the small field with coordinates (x_l, y_l). For example, if in the first move a player puts his chip to lower left cell of central field, then the second player on his next move should put his chip into some cell of lower left field (pay attention to the first test case). If there are no free cells in the required field, the player can put his chip to any empty cell on any field.
You are given current state of the game and coordinates of cell in which the last move was done. You should find all cells in which the current player can put his chip.
A hare works as a postman in the forest, he likes to foul bears. Sometimes he changes the game field a bit, so the current state of the game could be unreachable. However, after his changes the cell where the last move was done is not empty. You don't need to find if the state is unreachable or not, just output possible next moves according to the rules.

Input
First 11 lines contains descriptions of table with 9 rows and 9 columns which are divided into 9 small fields by spaces and empty lines. Each small field is described by 9 characters without spaces and empty lines. character "x" (ASCII-code 120) means that the cell is occupied with chip of the first player, character "o" (ASCII-code 111) denotes a field occupied with chip of the second player, character "." (ASCII-code 46) describes empty cell.
The line after the table contains two integers x and y (1 ≤ x, y ≤ 9). They describe coordinates of the cell in table where the last move was done. Rows in the table are numbered from up to down and columns are numbered from left to right.
It's guaranteed that cell where the last move was done is filled with "x" or "o". Also, it's guaranteed that there is at least one empty cell. It's not guaranteed that current state of game is reachable.

Output
Output the field in same format with characters "!" (ASCII-code 33) on positions where the current player can put his chip. All other cells should not be modified.

Note
In the first test case the first player made a move to lower left cell of central field, so the second player can put a chip only to cells of lower left field.
In the second test case the last move was done to upper left cell of lower central field, however all cells in upper left field are occupied, so the second player can put his chip to any empty cell.
In the third test case the last move was done to central cell of central field, so current player can put his chip to any cell of central field, which is already occupied, so he can move anywhere. Pay attention that this state of the game is unreachable.


---

## 911C (rating 1400)
**Title:** Three Garlands
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mishka is decorating the Christmas tree. He has got three garlands, and all of them will be put on the tree. After that Mishka will switch these garlands on.
When a garland is switched on, it periodically changes its state — sometimes it is lit, sometimes not. Formally, if i-th garland is switched on during x-th second, then it is lit only during seconds x, x + k_i, x + 2k_i, x + 3k_i and so on.
Mishka wants to switch on the garlands in such a way that during each second after switching the garlands on there would be at least one lit garland. Formally, Mishka wants to choose three integers x_1, x_2 and x_3 (not necessarily distinct) so that he will switch on the first garland during x_1-th second, the second one — during x_2-th second, and the third one — during x_3-th second, respectively, and during each second starting from max(x_1, x_2, x_3) at least one garland will be lit.
Help Mishka by telling him if it is possible to do this!

Input
The first line contains three integers k_1, k_2 and k_3 (1 ≤ k_i ≤ 1500) — time intervals of the garlands.

Output
If Mishka can choose moments of time to switch on the garlands in such a way that each second after switching the garlands on at least one garland will be lit, print YES.
Otherwise, print NO.

Note
In the first example Mishka can choose x_1 = 1, x_2 = 2, x_3 = 1. The first garland will be lit during seconds 1, 3, 5, 7, ..., the second — 2, 4, 6, 8, ..., which already cover all the seconds after the 2-nd one. It doesn't even matter what x_3 is chosen. Our choice will lead third to be lit during seconds 1, 4, 7, 10, ..., though.
In the second example there is no way to choose such moments of time, there always be some seconds when no garland is lit.


---

## 920C (rating 1400)
**Title:** Swap Adjacent Elements
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have an array a consisting of n integers. Each integer from 1 to n appears exactly once in this array.
For some indices i (1 ≤ i ≤ n - 1) it is possible to swap i-th element with (i + 1)-th, for other indices it is not possible. You may perform any number of swapping operations any order. There is no limit on the number of times you swap i-th element with (i + 1)-th (if the position is not forbidden).
Can you make this array sorted in ascending order performing some sequence of swapping operations?

Input
The first line contains one integer n (2 ≤ n ≤ 200000) — the number of elements in the array.
The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 200000) — the elements of the array. Each integer from 1 to n appears exactly once.
The third line contains a string of n - 1 characters, each character is either 0 or 1. If i-th character is 1, then you can swap i-th element with (i + 1)-th any number of times, otherwise it is forbidden to swap i-th element with (i + 1)-th.

Output
If it is possible to sort the array in ascending order using any sequence of swaps you are allowed to make, print YES. Otherwise, print NO.

Note
In the first example you may swap a_3 and a_4, and then swap a_4 and a_5.


---

## 928B (rating 1400)
**Title:** Chat
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are times you recall a good old friend and everything you've come through together. Luckily there are social networks — they store all your message history making it easy to know what you argued over 10 years ago.
More formal, your message history is a sequence of messages ordered by time sent numbered from 1 to n where n is the total number of messages in the chat.
Each message might contain a link to an earlier message which it is a reply to. When opening a message x or getting a link to it, the dialogue is shown in such a way that k previous messages, message x and k next messages are visible (with respect to message x). In case there are less than k messages somewhere, they are yet all shown.
Digging deep into your message history, you always read all visible messages and then go by the link in the current message x (if there is one) and continue reading in the same manner.
Determine the number of messages you'll read if your start from message number t for all t from 1 to n. Calculate these numbers independently. If you start with message x, the initial configuration is x itself, k previous and k next messages. Messages read multiple times are considered as one.

Input
The first line contains two integers n and k (1 ≤ n ≤ 10^(5), 0 ≤ k ≤ n) — the total amount of messages and the number of previous and next messages visible.
The second line features a sequence of integers a_1, a_2, ..., a_n (0 ≤ a_i < i), where a_i denotes the i-th message link destination or zero, if there's no link from i. All messages are listed in chronological order. It's guaranteed that the link from message x goes to message with number strictly less than x.

Output
Print n integers with i-th denoting the number of distinct messages you can read starting from message i and traversing the links while possible.

Note
Consider i = 6 in sample case one. You will read message 6, then 2, then 1 and then there will be no link to go.
In the second sample case i = 6 gives you messages 5, 6, 7 since k = 1, then 4, 5, 6, then 2, 3, 4 and then the link sequence breaks. The number of distinct messages here is equal to 6.


---

## 929A (rating 1400)
**Title:** Прокат велосипедов
*time limit: 1 секунда | memory limit: 256 мегабайт | input: стандартный ввод | output: стандартный вывод*

Как известно, в теплую погоду многие жители крупных городов пользуются сервисами городского велопроката. Вот и Аркадий сегодня будет добираться от школы до дома, используя городские велосипеды.
Школа и дом находятся на одной прямой улице, кроме того, на той же улице есть n точек, где можно взять велосипед в прокат или сдать его. Первый велопрокат находится в точке x_1 километров вдоль улицы, второй — в точке x_2 и так далее, n-й велопрокат находится в точке x_n. Школа Аркадия находится в точке x_1 (то есть там же, где и первый велопрокат), а дом — в точке x_n (то есть там же, где и n-й велопрокат). Известно, что x_i < x_i + 1 для всех 1 ≤ i < n.
Согласно правилам пользования велопроката, Аркадий может брать велосипед в прокат только на ограниченное время, после этого он должен обязательно вернуть его в одной из точек велопроката, однако, он тут же может взять новый велосипед, и отсчет времени пойдет заново. Аркадий может брать не более одного велосипеда в прокат одновременно. Если Аркадий решает взять велосипед в какой-то точке проката, то он сдаёт тот велосипед, на котором он до него доехал, берёт ровно один новый велосипед и продолжает на нём своё движение.
За отведенное время, независимо от выбранного велосипеда, Аркадий успевает проехать не больше k километров вдоль улицы.
Определите, сможет ли Аркадий доехать на велосипедах от школы до дома, и если да, то какое минимальное число раз ему необходимо будет взять велосипед в прокат, включая первый велосипед? Учтите, что Аркадий не намерен сегодня ходить пешком.

Входные данные
В первой строке следуют два целых числа n и k (2 ≤ n ≤ 1 000, 1 ≤ k ≤ 100 000) — количество велопрокатов и максимальное расстояние, которое Аркадий может проехать на одном велосипеде.
В следующей строке следует последовательность целых чисел x_1, x_2, ..., x_n (0 ≤ x_1 < x_2 < ... < x_n ≤ 100 000) — координаты точек, в которых находятся велопрокаты. Гарантируется, что координаты велопрокатов заданы в порядке возрастания.

Выходные данные
Если Аркадий не сможет добраться от школы до дома только на велосипедах, выведите -1. В противном случае, выведите минимальное количество велосипедов, которые Аркадию нужно взять в точках проката.

Примечание
В первом примере Аркадий должен взять первый велосипед в первом велопрокате и доехать на нём до второго велопроката. Во втором велопрокате он должен взять новый велосипед, на котором он сможет добраться до четвертого велопроката, рядом с которым и находится его дом. Поэтому Аркадию нужно всего два велосипеда, чтобы добраться от школы до дома.
Во втором примере всего два велопроката, расстояние между которыми 10. Но максимальное расстояние, которое можно проехать на одном велосипеде, равно 9. Поэтому Аркадий не сможет добраться от школы до дома только на велосипедах.


---

## 934A (rating 1400)
**Title:** A Compatible Pair
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Nian is a monster which lives deep in the oceans. Once a year, it shows up on the land, devouring livestock and even people. In order to keep the monster away, people fill their villages with red colour, light, and cracking noise, all of which frighten the monster out of coming.
Little Tommy has n lanterns and Big Banban has m lanterns. Tommy's lanterns have brightness a_1, a_2, ..., a_n, and Banban's have brightness b_1, b_2, ..., b_m respectively.
Tommy intends to hide one of his lanterns, then Banban picks one of Tommy's non-hidden lanterns and one of his own lanterns to form a pair. The pair's brightness will be the product of the brightness of two lanterns.
Tommy wants to make the product as small as possible, while Banban tries to make it as large as possible.
You are asked to find the brightness of the chosen pair if both of them choose optimally.

Input
The first line contains two space-separated integers n and m (2 ≤ n, m ≤ 50).
The second line contains n space-separated integers a_1, a_2, ..., a_n.
The third line contains m space-separated integers b_1, b_2, ..., b_m.
All the integers range from - 10^(9) to 10^(9).

Output
Print a single integer — the brightness of the chosen pair.

Note
In the first example, Tommy will hide 20 and Banban will choose 18 from Tommy and 14 from himself.
In the second example, Tommy will hide 3 and Banban will choose 2 from Tommy and 1 from himself.


---

## 937B (rating 1400)
**Title:** Vile Grasshoppers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The weather is fine today and hence it's high time to climb the nearby pine and enjoy the landscape.
The pine's trunk includes several branches, located one above another and numbered from 2 to y. Some of them (more precise, from 2 to p) are occupied by tiny vile grasshoppers which you're at war with. These grasshoppers are known for their awesome jumping skills: the grasshopper at branch x can jump to branches [img].
Keeping this in mind, you wisely decided to choose such a branch that none of the grasshoppers could interrupt you. At the same time you wanna settle as high as possible since the view from up there is simply breathtaking.
In other words, your goal is to find the highest branch that cannot be reached by any of the grasshoppers or report that it's impossible.

Input
The only line contains two integers p and y (2 ≤ p ≤ y ≤ 10^(9)).

Output
Output the number of the highest suitable branch. If there are none, print -1 instead.

Note
In the first sample case grasshopper from branch 2 reaches branches 2, 4 and 6 while branch 3 is initially settled by another grasshopper. Therefore the answer is 5.
It immediately follows that there are no valid branches in second sample case.


---

## 940B (rating 1400)
**Title:** Our Tanya is Crying Out Loud
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Right now she actually isn't. But she will be, if you don't solve this problem.
You are given integers n, k, A and B. There is a number x, which is initially equal to n. You are allowed to perform two types of operations:
Subtract 1 from x. This operation costs you A coins.
Divide x by k. Can be performed only if x is divisible by k. This operation costs you B coins.

What is the minimum amount of coins you have to pay to make x equal to 1?
Input
The first line contains a single integer n (1 ≤ n ≤ 2·10^(9)).
The second line contains a single integer k (1 ≤ k ≤ 2·10^(9)).
The third line contains a single integer A (1 ≤ A ≤ 2·10^(9)).
The fourth line contains a single integer B (1 ≤ B ≤ 2·10^(9)).

Output
Output a single integer — the minimum amount of coins you have to pay to make x equal to 1.

Note
In the first testcase, the optimal strategy is as follows:
Subtract 1 from x (9 → 8) paying 3 coins.
Divide x by 2 (8 → 4) paying 1 coin.
Divide x by 2 (4 → 2) paying 1 coin.
Divide x by 2 (2 → 1) paying 1 coin.

The total cost is 6 coins.
In the second test case the optimal strategy is to subtract 1 from x 4 times paying 8 coins in total.


---

## 954B (rating 1400)
**Title:** String Typing
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string s consisting of n lowercase Latin letters. You have to type this string using your keyboard.
Initially, you have an empty string. Until you type the whole string, you may perform the following operation:
add a character to the end of the string.

Besides, at most once you may perform one additional operation: copy the string and append it to itself.
For example, if you have to type string abcabca, you can type it in 7 operations if you type all the characters one by one. However, you can type it in 5 operations if you type the string abc first and then copy it and type the last character.
If you have to type string aaaaaaaaa, the best option is to type 4 characters one by one, then copy the string, and then type the remaining character.
Print the minimum number of operations you need to type the given string.

Input
The first line of the input containing only one integer number n (1 ≤ n ≤ 100) — the length of the string you have to type. The second line containing the string s consisting of n lowercase Latin letters.

Output
Print one integer number — the minimum number of operations you need to type the given string.

Note
The first test described in the problem statement.
In the second test you can only type all the characters one by one.


---

## 955B (rating 1400)
**Title:** Not simply beatiful strings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call a string adorable if its letters can be realigned in such a way that they form two consequent groups of equal symbols (note that different groups must contain different symbols). For example, ababa is adorable (you can transform it to aaabb, where the first three letters form a group of a-s and others — a group of b-s), but cccc is not since in each possible consequent partition letters in these two groups coincide.
You're given a string s. Check whether it can be split into two non-empty subsequences such that the strings formed by these subsequences are adorable. Here a subsequence is an arbitrary set of indexes of the string.

Input
The only line contains s (1 ≤ |s| ≤ 10^(5)) consisting of lowercase latin letters.

Output
Print «Yes» if the string can be split according to the criteria above or «No» otherwise.
Each letter can be printed in arbitrary case.

Note
In sample case two zzcxx can be split into subsequences zc and zxx each of which is adorable.
There's no suitable partition in sample case three.


---

## 958A1 (rating 1400)
**Title:** Death Stars (easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The stardate is 1977 and the science and art of detecting Death Stars is in its infancy. Princess Heidi has received information about the stars in the nearby solar system from the Rebel spies and now, to help her identify the exact location of the Death Star, she needs to know whether this information is correct.
Two rebel spies have provided her with the maps of the solar system. Each map is an N × N grid, where each cell is either occupied by a star or empty. To see whether the information is correct, Heidi needs to know whether the two maps are of the same solar system, or if possibly one of the spies is actually an Empire double agent, feeding her false information.
Unfortunately, spies may have accidentally rotated a map by 90, 180, or 270 degrees, or flipped it along the vertical or the horizontal axis, before delivering it to Heidi. If Heidi can rotate or flip the maps so that two of them become identical, then those maps are of the same solar system. Otherwise, there are traitors in the Rebel ranks! Help Heidi find out.

Input
The first line of the input contains one number N (1 ≤ N ≤ 10) – the dimension of each map. Next N lines each contain N characters, depicting the first map: 'X' indicates a star, while 'O' indicates an empty quadrant of space. Next N lines each contain N characters, depicting the second map in the same format.

Output
The only line of output should contain the word Yes if the maps are identical, or No if it is impossible to match them by performing rotations and translations.

Note
In the first test, you can match the first map to the second map by first flipping the first map along the vertical axis, and then by rotating it 90 degrees clockwise.


---

## 958D1 (rating 1400)
**Title:** Hyperspace Jump (easy)
*time limit: 5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The Rebel fleet is on the run. It consists of m ships currently gathered around a single planet. Just a few seconds ago, the vastly more powerful Empire fleet has appeared in the same solar system, and the Rebels will need to escape into hyperspace. In order to spread the fleet, the captain of each ship has independently come up with the coordinate to which that ship will jump. In the obsolete navigation system used by the Rebels, this coordinate is given as the value of an arithmetic expression of the form [img].
To plan the future of the resistance movement, Princess Heidi needs to know, for each ship, how many ships are going to end up at the same coordinate after the jump. You are her only hope!

Input
The first line of the input contains a single integer m (1 ≤ m ≤ 200 000) – the number of ships. The next m lines describe one jump coordinate each, given as an arithmetic expression. An expression has the form (a+b)/c. Namely, it consists of: an opening parenthesis (, a positive integer a of up to two decimal digits, a plus sign +, a positive integer b of up to two decimal digits, a closing parenthesis ), a slash /, and a positive integer c of up to two decimal digits.

Output
Print a single line consisting of m space-separated integers. The i-th integer should be equal to the number of ships whose coordinate is equal to that of the i-th ship (including the i-th ship itself).

Note
In the sample testcase, the second and the third ship will both end up at the coordinate 3.
Note that this problem has only two versions – easy and hard.


---

## 961C (rating 1400)
**Title:** Chessboard
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Magnus decided to play a classic chess game. Though what he saw in his locker shocked him! His favourite chessboard got broken into 4 pieces, each of size n by n, n is always odd. And what's even worse, some squares were of wrong color. j-th square of the i-th row of k-th piece of the board has color a_k, i, j; 1 being black and 0 being white.
Now Magnus wants to change color of some squares in such a way that he recolors minimum number of squares and obtained pieces form a valid chessboard. Every square has its color different to each of the neightbouring by side squares in a valid board. Its size should be 2n by 2n. You are allowed to move pieces but not allowed to rotate or flip them.

Input
The first line contains odd integer n (1 ≤ n ≤ 100) — the size of all pieces of the board.
Then 4 segments follow, each describes one piece of the board. Each consists of n lines of n characters; j-th one of i-th line is equal to 1 if the square is black initially and 0 otherwise. Segments are separated by an empty line.

Output
Print one number — minimum number of squares Magnus should recolor to be able to obtain a valid chessboard.


---

## 962C (rating 1400)
**Title:** Make a Square
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a positive integer $n$, written without leading zeroes (for example, the number 04 is incorrect).
In one operation you can delete any digit of the given integer so that the result remains a positive integer without leading zeros.
Determine the minimum number of operations that you need to consistently apply to the given integer $n$ to make from it the square of some positive integer or report that it is impossible.
An integer $x$ is the square of some positive integer if and only if $x=y^2$ for some positive integer $y$.

Input
The first line contains a single integer $n$ ($1 \le n \le 2 \cdot 10^{9}$). The number is given without leading zeroes.

Output
If it is impossible to make the square of some positive integer from $n$, print -1. In the other case, print the minimal number of operations required to do it.

Note
In the first example we should delete from $8314$ the digits $3$ and $4$. After that $8314$ become equals to $81$, which is the square of the integer $9$.
In the second example the given $625$ is the square of the integer $25$, so you should not delete anything.
In the third example it is impossible to make the square from $333$, so the answer is -1.


---

## 975C (rating 1400)
**Title:** Valhalla Siege
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ivar the Boneless is a great leader. He is trying to capture Kattegat from Lagertha. The war has begun and wave after wave Ivar's warriors are falling in battle.
Ivar has $n$ warriors, he places them on a straight line in front of the main gate, in a way that the $i$-th warrior stands right after $(i-1)$-th warrior. The first warrior leads the attack.
Each attacker can take up to $a_i$ arrows before he falls to the ground, where $a_i$ is the $i$-th warrior's strength.
Lagertha orders her warriors to shoot $k_i$ arrows during the $i$-th minute, the arrows one by one hit the first still standing warrior. After all Ivar's warriors fall and all the currently flying arrows fly by, Thor smashes his hammer and all Ivar's warriors get their previous strengths back and stand up to fight again. In other words, if all warriors die in minute $t$, they will all be standing to fight at the end of minute $t$.
The battle will last for $q$ minutes, after each minute you should tell Ivar what is the number of his standing warriors.

Input
The first line contains two integers $n$ and $q$ ($1 \le n, q \leq 200\,000$) — the number of warriors and the number of minutes in the battle.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$) that represent the warriors' strengths.
The third line contains $q$ integers $k_1, k_2, \ldots, k_q$ ($1 \leq k_i \leq 10^{14}$), the $i$-th of them represents Lagertha's order at the $i$-th minute: $k_i$ arrows will attack the warriors.

Output
Output $q$ lines, the $i$-th of them is the number of standing warriors after the $i$-th minute.

Note
In the first example:
after the 1-st minute, the 1-st and 2-nd warriors die.
after the 2-nd minute all warriors die (and all arrows left over are wasted), then they will be revived thus answer is 5 — all warriors are alive.
after the 3-rd minute, the 1-st warrior dies.
after the 4-th minute, the 2-nd warrior takes a hit and his strength decreases by 1.
after the 5-th minute, the 2-nd warrior dies.


---

## 977D (rating 1400)
**Title:** Divide by three, multiply by two
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp likes to play with numbers. He takes some integer number $x$, writes it down on the board, and then performs with it $n - 1$ operations of the two kinds:
divide the number $x$ by $3$ ($x$ must be divisible by $3$);
multiply the number $x$ by $2$.

After each operation, Polycarp writes down the result on the board and replaces $x$ by the result. So there will be $n$ numbers on the board after all.
You are given a sequence of length $n$ — the numbers that Polycarp wrote down. This sequence is given in arbitrary order, i.e. the order of the sequence can mismatch the order of the numbers written on the board.
Your problem is to rearrange (reorder) elements of this sequence in such a way that it can match possible Polycarp's game in the order of the numbers written on the board. I.e. each next number will be exactly two times of the previous number or exactly one third of previous number.
It is guaranteed that the answer exists.

Input
The first line of the input contatins an integer number $n$ ($2 \le n \le 100$) — the number of the elements in the sequence. The second line of the input contains $n$ integer numbers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 3 \cdot 10^{18}$) — rearranged (reordered) sequence that Polycarp can wrote down on the board.

Output
Print $n$ integer numbers — rearranged (reordered) input sequence that can be the sequence that Polycarp could write down on the board.
It is guaranteed that the answer exists.

Note
In the first example the given sequence can be rearranged in the following way: $[9, 3, 6, 12, 4, 8]$. It can match possible Polycarp's game which started with $x = 9$.


---

## 978E (rating 1400)
**Title:** Bus Video System
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The busses in Berland are equipped with a video surveillance system. The system records information about changes in the number of passengers in a bus after stops.
If $x$ is the number of passengers in a bus just before the current bus stop and $y$ is the number of passengers in the bus just after current bus stop, the system records the number $y-x$. So the system records show how number of passengers changed.
The test run was made for single bus and $n$ bus stops. Thus, the system recorded the sequence of integers $a_1, a_2, \dots, a_n$ (exactly one number for each bus stop), where $a_i$ is the record for the bus stop $i$. The bus stops are numbered from $1$ to $n$ in chronological order.
Determine the number of possible ways how many people could be in the bus before the first bus stop, if the bus has a capacity equals to $w$ (that is, at any time in the bus there should be from $0$ to $w$ passengers inclusive).

Input
The first line contains two integers $n$ and $w$ $(1 \le n \le 1\,000, 1 \le w \le 10^{9})$ — the number of bus stops and the capacity of the bus.
The second line contains a sequence $a_1, a_2, \dots, a_n$ $(-10^{6} \le a_i \le 10^{6})$, where $a_i$ equals to the number, which has been recorded by the video system after the $i$-th bus stop.

Output
Print the number of possible ways how many people could be in the bus before the first bus stop, if the bus has a capacity equals to $w$. If the situation is contradictory (i.e. for any initial number of passengers there will be a contradiction), print 0.

Note
In the first example initially in the bus could be $0$, $1$ or $2$ passengers.
In the second example initially in the bus could be $1$, $2$, $3$ or $4$ passengers.
In the third example initially in the bus could be $0$ or $1$ passenger.


---

## 981C (rating 1400)
**Title:** Useful Decomposition
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ramesses knows a lot about problems involving trees (undirected connected graphs without cycles)!
He created a new useful tree decomposition, but he does not know how to construct it, so he asked you for help!
The decomposition is the splitting the edges of the tree in some simple paths in such a way that each two paths have at least one common vertex. Each edge of the tree should be in exactly one path.
Help Remesses, find such a decomposition of the tree or derermine that there is no such decomposition.

Input
The first line contains a single integer $n$ ($2 \leq n \leq 10^{5}$) the number of nodes in the tree.
Each of the next $n - 1$ lines contains two integers $a_i$ and $b_i$ ($1 \leq a_i, b_i \leq n$, $a_i \neq b_i$) — the edges of the tree. It is guaranteed that the given edges form a tree.

Output
If there are no decompositions, print the only line containing "No".
Otherwise in the first line print "Yes", and in the second line print the number of paths in the decomposition $m$.
Each of the next $m$ lines should contain two integers $u_i$, $v_i$ ($1 \leq u_i, v_i \leq n$, $u_i \neq v_i$) denoting that one of the paths in the decomposition is the simple path between nodes $u_i$ and $v_i$.
Each pair of paths in the decomposition should have at least one common vertex, and each edge of the tree should be presented in exactly one path. You can print the paths and the ends of each path in arbitrary order.
If there are multiple decompositions, print any.

Note
The tree from the first example is shown on the picture below: [img] The number next to each edge corresponds to the path number in the decomposition. It is easy to see that this decomposition suits the required conditions.
The tree from the second example is shown on the picture below: [img] We can show that there are no valid decompositions of this tree.
The tree from the third example is shown on the picture below: [img] The number next to each edge corresponds to the path number in the decomposition. It is easy to see that this decomposition suits the required conditions.


---

## 987C (rating 1400)
**Title:** Three displays
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

It is the middle of 2018 and Maria Stepanovna, who lives outside Krasnokamensk (a town in Zabaikalsky region), wants to rent three displays to highlight an important problem.
There are $n$ displays placed along a road, and the $i$-th of them can display a text with font size $s_i$ only. Maria Stepanovna wants to rent such three displays with indices $i \lt j \lt k$ that the font size increases if you move along the road in a particular direction. Namely, the condition $s_i \lt s_j \lt s_k$ should be held.
The rent cost is for the $i$-th display is $c_i$. Please determine the smallest cost Maria Stepanovna should pay.

Input
The first line contains a single integer $n$ ($3 \le n \le 3\,000$) — the number of displays.
The second line contains $n$ integers $s_1, s_2, \ldots, s_n$ ($1 \le s_i \le 10^9$) — the font sizes on the displays in the order they stand along the road.
The third line contains $n$ integers $c_1, c_2, \ldots, c_n$ ($1 \le c_i \le 10^8$) — the rent costs for each display.

Output
If there are no three displays that satisfy the criteria, print -1. Otherwise print a single integer — the minimum total rent cost of three displays with indices $i \lt j \lt k$ such that $s_i \lt s_j \lt s_k$.

Note
In the first example you can, for example, choose displays $1$, $4$ and $5$, because $s_1 \lt s_4 \lt s_5$ ($2 \lt 4 \lt 10$), and the rent cost is $40 + 10 + 40 = 90$.
In the second example you can't select a valid triple of indices, so the answer is -1.


---

## 988C (rating 1400)
**Title:** Equal Sums
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given $k$ sequences of integers. The length of the $i$-th sequence equals to $n_i$.
You have to choose exactly two sequences $i$ and $j$ ($i \ne j$) such that you can remove exactly one element in each of them in such a way that the sum of the changed sequence $i$ (its length will be equal to $n_i - 1$) equals to the sum of the changed sequence $j$ (its length will be equal to $n_j - 1$).
Note that it's required to remove exactly one element in each of the two chosen sequences.
Assume that the sum of the empty (of the length equals $0$) sequence is $0$.

Input
The first line contains an integer $k$ ($2 \le k \le 2 \cdot 10^5$) — the number of sequences.
Then $k$ pairs of lines follow, each pair containing a sequence.
The first line in the $i$-th pair contains one integer $n_i$ ($1 \le n_i \lt 2 \cdot 10^5$) — the length of the $i$-th sequence. The second line of the $i$-th pair contains a sequence of $n_i$ integers $a_{i, 1}, a_{i, 2}, \dots, a_{i, n_i}$.
The elements of sequences are integer numbers from $-10^4$ to $10^4$.
The sum of lengths of all given sequences don't exceed $2 \cdot 10^5$, i.e. $n_1 + n_2 + \dots + n_k \le 2 \cdot 10^5$.

Output
If it is impossible to choose two sequences such that they satisfy given conditions, print "NO" (without quotes). Otherwise in the first line print "YES" (without quotes), in the second line — two integers $i$, $x$ ($1 \le i \le k, 1 \le x \le n_i$), in the third line — two integers $j$, $y$ ($1 \le j \le k, 1 \le y \le n_j$). It means that the sum of the elements of the $i$-th sequence without the element with index $x$ equals to the sum of the elements of the $j$-th sequence without the element with index $y$.
Two chosen sequences must be distinct, i.e. $i \ne j$. You can print them in any order.
If there are multiple possible answers, print any of them.

Note
In the first example there are two sequences $[2, 3, 1, 3, 2]$ and $[1, 1, 2, 2, 2, 1]$. You can remove the second element from the first sequence to get $[2, 1, 3, 2]$ and you can remove the sixth element from the second sequence to get $[1, 1, 2, 2, 2]$. The sums of the both resulting sequences equal to $8$, i.e. the sums are equal.


---

## 994B (rating 1400)
**Title:** Knights of a Polygonal Table
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Unlike Knights of a Round Table, Knights of a Polygonal Table deprived of nobility and happy to kill each other. But each knight has some power and a knight can kill another knight if and only if his power is greater than the power of victim. However, even such a knight will torment his conscience, so he can kill no more than $k$ other knights. Also, each knight has some number of coins. After a kill, a knight can pick up all victim's coins.
Now each knight ponders: how many coins he can have if only he kills other knights?
You should answer this question for each knight.

Input
The first line contains two integers $n$ and $k$ $(1 \le n \le 10^5, 0 \le k \le \min(n-1,10))$ — the number of knights and the number $k$ from the statement.
The second line contains $n$ integers $p_1, p_2 ,\ldots,p_n$ $(1 \le p_i \le 10^9)$ — powers of the knights. All $p_i$ are distinct.
The third line contains $n$ integers $c_1, c_2 ,\ldots,c_n$ $(0 \le c_i \le 10^9)$ — the number of coins each knight has.

Output
Print $n$ integers — the maximum number of coins each knight can have it only he kills other knights.

Note
Consider the first example.
The first knight is the weakest, so he can't kill anyone. That leaves him with the only coin he initially has.
The second knight can kill the first knight and add his coin to his own two.
The third knight is the strongest, but he can't kill more than $k = 2$ other knights. It is optimal to kill the second and the fourth knights: $2+11+33 = 46$.
The fourth knight should kill the first and the second knights: $33+1+2 = 36$.

In the second example the first knight can't kill anyone, while all the others should kill the one with the index less by one than their own.
In the third example there is only one knight, so he can't kill anyone.


---

## 995B (rating 1400)
**Title:** Suit and Tie
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Allen is hosting a formal dinner party. $2n$ people come to the event in $n$ pairs (couples). After a night of fun, Allen wants to line everyone up for a final picture. The $2n$ people line up, but Allen doesn't like the ordering. Allen prefers if each pair occupies adjacent positions in the line, as this makes the picture more aesthetic.
Help Allen find the minimum number of swaps of adjacent positions he must perform to make it so that each couple occupies adjacent positions in the line.

Input
The first line contains a single integer $n$ ($1 \le n \le 100$), the number of pairs of people.
The second line contains $2n$ integers $a_1, a_2, \dots, a_{2n}$. For each $i$ with $1 \le i \le n$, $i$ appears exactly twice. If $a_j = a_k = i$, that means that the $j$-th and $k$-th people in the line form a couple.

Output
Output a single integer, representing the minimum number of adjacent swaps needed to line the people up so that each pair occupies adjacent positions.

Note
In the first sample case, we can transform $1 1 2 3 3 2 4 4 \rightarrow 1 1 2 3 2 3 4 4 \rightarrow 1 1 2 2 3 3 4 4$ in two steps. Note that the sequence $1 1 2 3 3 2 4 4 \rightarrow 1 1 3 2 3 2 4 4 \rightarrow 1 1 3 3 2 2 4 4$ also works in the same number of steps.
The second sample case already satisfies the constraints; therefore we need $0$ swaps.


---

## 1001B (rating 1400)
**Title:** Generate Bell state
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two qubits in state [img] and an integer index. Your task is to create one of the Bell states on them according to the index:
[img]
[img]
[img]
[img]

Input
You have to implement an operation which takes an array of 2 qubits and an integer as an input and has no output. The "output" of your solution is the state in which it left the input qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (qs : Qubit[], index : Int) : ()
{
body
{
// your code here
}
}
}


---

## 1001C (rating 1400)
**Title:** Generate GHZ state
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given N qubits (1 ≤ N ≤ 8) in zero state [img]. Your task is to create Greenberger–Horne–Zeilinger (GHZ) state on them:
[img]Note that for N = 1 and N = 2 GHZ state becomes states [img] and [img] from the previous tasks, respectively.

Input
You have to implement an operation which takes an array of N qubits as an input and has no output. The "output" of your solution is the state in which it left the input qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (qs : Qubit[]) : ()
{
body
{
// your code here
}
}
}


---

## 1001D (rating 1400)
**Title:** Distinguish plus state and minus state
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a qubit which is guaranteed to be either in [img] or in [img] state.
Your task is to perform necessary operations and measurements to figure out which state it was and to return 1 if it was a [img] state or -1 if it was [img] state. The state of the qubit after the operations does not matter.

Input
You have to implement an operation which takes a qubit as an input and returns an integer.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (q : Qubit) : Int
{
body
{
// your code here
}
}
}


---

## 1001G (rating 1400)
**Title:** Oracle for f(x) = k-th element of x
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Implement a quantum oracle on N qubits which implements a function f(x) = x_k, i.e. the value of the function is the value of the k-th qubit.
For an explanation on how the quantum oracles work, see the tutorial blog post.

Input
You have to implement an operation which takes the following inputs:
an array of qubits x (input register),
a qubit y (output qubit),
0-based index of the qubit from input register K ([img]).

The operation doesn't have an output; the "output" of your solution is the state in which it left the qubits.
Your code should have the following signature:
namespace Solution {
open Microsoft.Quantum.Primitive;
open Microsoft.Quantum.Canon;

operation Solve (x : Qubit[], y : Qubit, k : Int) : ()
{
body
{
// your code here
}
}
}


---

## 1004C (rating 1400)
**Title:** Sonya and Robots
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Since Sonya is interested in robotics too, she decided to construct robots that will read and recognize numbers.
Sonya has drawn $n$ numbers in a row, $a_i$ is located in the $i$-th position. She also has put a robot at each end of the row (to the left of the first number and to the right of the last number). Sonya will give a number to each robot (they can be either same or different) and run them. When a robot is running, it is moving toward to another robot, reading numbers in the row. When a robot is reading a number that is equal to the number that was given to that robot, it will turn off and stay in the same position.
Sonya does not want robots to break, so she will give such numbers that robots will stop before they meet. That is, the girl wants them to stop at different positions so that the first robot is to the left of the second one.
For example, if the numbers $[1, 5, 4, 1, 3]$ are written, and Sonya gives the number $1$ to the first robot and the number $4$ to the second one, the first robot will stop in the $1$-st position while the second one in the $3$-rd position. In that case, robots will not meet each other. As a result, robots will not be broken. But if Sonya gives the number $4$ to the first robot and the number $5$ to the second one, they will meet since the first robot will stop in the $3$-rd position while the second one is in the $2$-nd position.
Sonya understands that it does not make sense to give a number that is not written in the row because a robot will not find this number and will meet the other robot.
Sonya is now interested in finding the number of different pairs that she can give to robots so that they will not meet. In other words, she wants to know the number of pairs ($p$, $q$), where she will give $p$ to the first robot and $q$ to the second one. Pairs ($p_i$, $q_i$) and ($p_j$, $q_j$) are different if $p_i\neq p_j$ or $q_i\neq q_j$.
Unfortunately, Sonya is busy fixing robots that broke after a failed launch. That is why she is asking you to find the number of pairs that she can give to robots so that they will not meet.

Input
The first line contains a single integer $n$ ($1\leq n\leq 10^5$) — the number of numbers in a row.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1\leq a_i\leq 10^5$) — the numbers in a row.

Output
Print one number — the number of possible pairs that Sonya can give to robots so that they will not meet.

Note
In the first example, Sonya can give pairs ($1$, $1$), ($1$, $3$), ($1$, $4$), ($1$, $5$), ($4$, $1$), ($4$, $3$), ($5$, $1$), ($5$, $3$), and ($5$, $4$).
In the second example, Sonya can give pairs ($1$, $1$), ($1$, $2$), ($1$, $3$), ($2$, $1$), ($2$, $2$), ($2$, $3$), and ($3$, $2$).


---

## 1009B (rating 1400)
**Title:** Minimum Ternary String
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a ternary string (it is a string which consists only of characters '0', '1' and '2').
You can swap any two adjacent (consecutive) characters '0' and '1' (i.e. replace "01" with "10" or vice versa) or any two adjacent (consecutive) characters '1' and '2' (i.e. replace "12" with "21" or vice versa).
For example, for string "010210" we can perform the following moves:
"010210" $\rightarrow$ "100210";
"010210" $\rightarrow$ "001210";
"010210" $\rightarrow$ "010120";
"010210" $\rightarrow$ "010201".

Note than you cannot swap "02" $\rightarrow$ "20" and vice versa. You cannot perform any other operations with the given string excluding described above.
You task is to obtain the minimum possible (lexicographically) string by using these swaps arbitrary number of times (possibly, zero).
String $a$ is lexicographically less than string $b$ (if strings $a$ and $b$ have the same length) if there exists some position $i$ ($1 \le i \le |a|$, where $|s|$ is the length of the string $s$) such that for every $j \lt i$ holds $a_j = b_j$, and $a_i \lt b_i$.

Input
The first line of the input contains the string $s$ consisting only of characters '0', '1' and '2', its length is between $1$ and $10^5$ (inclusive).

Output
Print a single string — the minimum possible (lexicographically) string you can obtain by using the swaps described above arbitrary number of times (possibly, zero).


---

## 1046C (rating 1400)
**Title:** Space Formula
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Formula 1 officials decided to introduce new competition. Cars are replaced by space ships and number of points awarded can differ per race.
Given the current ranking in the competition and points distribution for the next race, your task is to calculate the best possible ranking for a given astronaut after the next race. It's guaranteed that given astronaut will have unique number of points before the race.

Input
The first line contains two integer numbers $N$ ($1 \leq N \leq 200000$) representing number of F1 astronauts, and current position of astronaut $D$ ($1 \leq D \leq N$) you want to calculate best ranking for (no other competitor will have the same number of points before the race).
The second line contains $N$ integer numbers $S_k$ ($0 \leq S_k \leq 10^8$, $k=1...N$), separated by a single space, representing current ranking of astronauts. Points are sorted in non-increasing order.
The third line contains $N$ integer numbers $P_k$ ($0 \leq P_k \leq 10^8$, $k=1...N$), separated by a single space, representing point awards for the next race. Points are sorted in non-increasing order, so winner of the race gets the maximum number of points.

Output
Output contains one integer number — the best possible ranking for astronaut after the race. If multiple astronauts have the same score after the race, they all share the best ranking.

Note
If the third ranked astronaut wins the race, he will have 35 points. He cannot take the leading position, but he can overtake the second position if the second ranked astronaut finishes the race at the last position.


---

## 1046F (rating 1400)
**Title:** Splitting money
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After finding and moving to the new planet that supports human life, discussions started on which currency should be used. After long negotiations, Bitcoin was ultimately chosen as the universal currency.
These were the great news for Alice, whose grandfather got into Bitcoin mining in 2013, and accumulated a lot of them throughout the years. Unfortunately, when paying something in bitcoin everyone can see how many bitcoins you have in your public address wallet.
This worried Alice, so she decided to split her bitcoins among multiple different addresses, so that every address has at most $x$ satoshi (1 bitcoin = $10^8$ satoshi). She can create new public address wallets for free and is willing to pay $f$ fee in satoshi per transaction to ensure acceptable speed of transfer. The fee is deducted from the address the transaction was sent from. Tell Alice how much total fee in satoshi she will need to pay to achieve her goal.

Input
First line contains number $N$ ($1 \leq N \leq 200\,000$) representing total number of public addresses Alice has.
Next line contains $N$ integer numbers $a_i$ ($1 \leq a_i \leq 10^9$) separated by a single space, representing how many satoshi Alice has in her public addresses.
Last line contains two numbers $x$, $f$ ($1 \leq f \lt x \leq 10^9$) representing maximum number of satoshies Alice can have in one address, as well as fee in satoshies she is willing to pay per transaction.

Output
Output one integer number representing total fee in satoshi Alice will need to pay to achieve her goal.

Note
Alice can make two transactions in a following way:
0. 13 7 6 (initial state)
1. 6 7 6 5 (create new address and transfer from first public address 5 satoshies)
2. 6 4 6 5 1 (create new address and transfer from second address 1 satoshi)
Since cost per transaction is 2 satoshies, total fee is 4.


---

## 1057B (rating 1400)
**Title:** DDoS
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

We get more and more news about DDoS-attacks of popular websites.
Arseny is an admin and he thinks that a website is under a DDoS-attack if the total number of requests for a some period of time exceeds $100 \cdot t$, where $t$ — the number of seconds in this time segment.
Arseny knows statistics on the number of requests per second since the server is booted. He knows the sequence $r_1, r_2, \dots, r_n$, where $r_i$ — the number of requests in the $i$-th second after boot.
Determine the length of the longest continuous period of time, which Arseny considers to be a DDoS-attack. A seeking time period should not go beyond the boundaries of the segment $[1, n]$.

Input
The first line contains $n$ ($1 \le n \le 5000$) — number of seconds since server has been booted. The second line contains sequence of integers $r_1, r_2, \dots, r_n$ ($0 \le r_i \le 5000$), $r_i$ — number of requests in the $i$-th second.

Output
Print the only integer number — the length of the longest time period which is considered to be a DDoS-attack by Arseny. If it doesn't exist print 0.


---

## 1061B (rating 1400)
**Title:** Views Matter
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You came to the exhibition and one exhibit has drawn your attention. It consists of $n$ stacks of blocks, where the $i$-th stack consists of $a_i$ blocks resting on the surface.
The height of the exhibit is equal to $m$. Consequently, the number of blocks in each stack is less than or equal to $m$.
There is a camera on the ceiling that sees the top view of the blocks and a camera on the right wall that sees the side view of the blocks.
[img] Find the maximum number of blocks you can remove such that the views for both the cameras would not change.
Note, that while originally all blocks are stacked on the floor, it is not required for them to stay connected to the floor after some blocks are removed. There is no gravity in the whole exhibition, so no block would fall down, even if the block underneath is removed. It is not allowed to move blocks by hand either.

Input
The first line contains two integers $n$ and $m$ ($1 \le n \le 100\,000$, $1 \le m \le 10^9$) — the number of stacks and the height of the exhibit.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le m$) — the number of blocks in each stack from left to right.

Output
Print exactly one integer — the maximum number of blocks that can be removed.

Note
The following pictures illustrate the first example and its possible solution.
Blue cells indicate removed blocks. There are $10$ blue cells, so the answer is $10$.
[img]


---

## 1066C (rating 1400)
**Title:** Books Queries
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have got a shelf and want to put some books on it.
You are given $q$ queries of three types:
L $id$ — put a book having index $id$ on the shelf to the left from the leftmost existing book;
R $id$ — put a book having index $id$ on the shelf to the right from the rightmost existing book;
? $id$ — calculate the minimum number of books you need to pop from the left or from the right in such a way that the book with index $id$ will be leftmost or rightmost.

You can assume that the first book you will put can have any position (it does not matter) and queries of type $3$ are always valid (it is guaranteed that the book in each such query is already placed). You can also assume that you don't put the same book on the shelf twice, so $id$s don't repeat in queries of first two types.
Your problem is to answer all the queries of type $3$ in order they appear in the input.
Note that after answering the query of type $3$ all the books remain on the shelf and the relative order of books does not change.
If you are Python programmer, consider using PyPy instead of Python when you submit your code.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 2 \cdot 10^5$) — the number of queries.
Then $q$ lines follow. The $i$-th line contains the $i$-th query in format as in the problem statement. It is guaranteed that queries are always valid (for query type $3$, it is guaranteed that the book in each such query is already placed, and for other types, it is guaranteed that the book was not placed before).
It is guaranteed that there is at least one query of type $3$ in the input.
In each query the constraint $1 \le id \le 2 \cdot 10^5$ is met.

Output
Print answers to queries of the type $3$ in order they appear in the input.

Note
Let's take a look at the first example and let's consider queries:
The shelf will look like $[1]$;
The shelf will look like $[1, 2]$;
The shelf will look like $[1, 2, 3]$;
The shelf looks like $[1, \textbf{2}, 3]$ so the answer is $1$;
The shelf will look like $[4, 1, 2, 3]$;
The shelf looks like $[4, \textbf{1}, 2, 3]$ so the answer is $1$;
The shelf will look like $[5, 4, 1, 2, 3]$;
The shelf looks like $[5, 4, \textbf{1}, 2, 3]$ so the answer is $2$.

Let's take a look at the second example and let's consider queries:
The shelf will look like $[100]$;
The shelf will look like $[100, 100000]$;
The shelf will look like $[100, 100000, 123]$;
The shelf will look like $[101, 100, 100000, 123]$;
The shelf looks like $[101, 100, 100000, \textbf{123}]$ so the answer is $0$;
The shelf will look like $[10, 101, 100, 100000, 123]$;
The shelf will look like $[10, 101, 100, 100000, 123, 115]$;
The shelf looks like $[10, 101, \textbf{100}, 100000, 123, 115]$ so the answer is $2$;
The shelf will look like $[10, 101, 100, 100000, 123, 115, 110]$;
The shelf looks like $[10, 101, 100, 100000, 123, \textbf{115}, 110]$ so the answer is $1$.


---

## 1068A (rating 1400)
**Title:** Birthday
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ivan is collecting coins. There are only $N$ different collectible coins, Ivan has $K$ of them. He will be celebrating his birthday soon, so all his $M$ freinds decided to gift him coins. They all agreed to three terms:
Everyone must gift as many coins as others.
All coins given to Ivan must be different.
Not less than $L$ coins from gifts altogether, must be new in Ivan's collection.

But his friends don't know which coins have Ivan already got in his collection. They don't want to spend money so they want to buy minimum quantity of coins, that satisfy all terms, irrespective of the Ivan's collection. Help them to find this minimum number of coins or define it's not possible to meet all the terms.

Input
The only line of input contains 4 integers $N$, $M$, $K$, $L$ ($1 \le K \le N \le 10^{18}$; $1 \le M, \,\, L \le 10^{18}$) — quantity of different coins, number of Ivan's friends, size of Ivan's collection and quantity of coins, that must be new in Ivan's collection.

Output
Print one number — minimal number of coins one friend can gift to satisfy all the conditions. If it is impossible to satisfy all three conditions print "-1" (without quotes).

Note
In the first test, one coin from each friend is enough, as he will be presented with 15 different coins and 13 of them will definitely be new.
In the second test, Ivan has 11 friends, but there are only 10 different coins. So all friends can't present him different coins.


---

## 1088C (rating 1400)
**Title:** Ehab and a 2-operation task
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You're given an array $a$ of length $n$. You can perform the following operations on it:
choose an index $i$ $(1 \le i \le n)$, an integer $x$ $(0 \le x \le 10^6)$, and replace $a_j$ with $a_j+x$ for all $(1 \le j \le i)$, which means add $x$ to all the elements in the prefix ending at $i$.
choose an index $i$ $(1 \le i \le n)$, an integer $x$ $(1 \le x \le 10^6)$, and replace $a_j$ with $a_j \% x$ for all $(1 \le j \le i)$, which means replace every element in the prefix ending at $i$ with the remainder after dividing it by $x$.

Can you make the array strictly increasing in no more than $n+1$ operations?

Input
The first line contains an integer $n$ $(1 \le n \le 2000)$, the number of elements in the array $a$.
The second line contains $n$ space-separated integers $a_1$, $a_2$, $\dots$, $a_n$ $(0 \le a_i \le 10^5)$, the elements of the array $a$.

Output
On the first line, print the number of operations you wish to perform. On the next lines, you should print the operations.
To print an adding operation, use the format "$1$ $i$ $x$"; to print a modding operation, use the format "$2$ $i$ $x$". If $i$ or $x$ don't satisfy the limitations above, or you use more than $n+1$ operations, you'll get wrong answer verdict.

Note
In the first sample, the array is already increasing so we don't need any operations.
In the second sample:
In the first step: the array becomes $[8,6,3]$.
In the second step: the array becomes $[0,2,3]$.


---

## 1091C (rating 1400)
**Title:** New Year and the Sphere Transmission
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ people sitting in a circle, numbered from $1$ to $n$ in the order in which they are seated. That is, for all $i$ from $1$ to $n-1$, the people with id $i$ and $i+1$ are adjacent. People with id $n$ and $1$ are adjacent as well.
The person with id $1$ initially has a ball. He picks a positive integer $k$ at most $n$, and passes the ball to his $k$-th neighbour in the direction of increasing ids, that person passes the ball to his $k$-th neighbour in the same direction, and so on until the person with the id $1$ gets the ball back. When he gets it back, people do not pass the ball any more.
For instance, if $n = 6$ and $k = 4$, the ball is passed in order $[1, 5, 3, 1]$.
Consider the set of all people that touched the ball. The fun value of the game is the sum of the ids of people that touched it. In the above example, the fun value would be $1 + 5 + 3 = 9$.
Find and report the set of possible fun values for all choices of positive integer $k$. It can be shown that under the constraints of the problem, the ball always gets back to the $1$-st player after finitely many steps, and there are no more than $10^5$ possible fun values for given $n$.

Input
The only line consists of a single integer $n$ ($2 \leq n \leq 10^9$) — the number of people playing with the ball.

Output
Suppose the set of all fun values is $f_1, f_2, \dots, f_m$.
Output a single line containing $m$ space separated integers $f_1$ through $f_m$ in increasing order.

Note
In the first sample, we've already shown that picking $k = 4$ yields fun value $9$, as does $k = 2$. Picking $k = 6$ results in fun value of $1$. For $k = 3$ we get fun value $5$ and with $k = 1$ or $k = 5$ we get $21$.
[img] In the second sample, the values $1$, $10$, $28$, $64$ and $136$ are achieved for instance for $k = 16$, $8$, $4$, $10$ and $11$, respectively.


---

## 1095C (rating 1400)
**Title:** Powers Of Two
*time limit: 4 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A positive integer $x$ is called a power of two if it can be represented as $x = 2^y$, where $y$ is a non-negative integer. So, the powers of two are $1, 2, 4, 8, 16, \dots$.
You are given two positive integers $n$ and $k$. Your task is to represent $n$ as the sum of exactly $k$ powers of two.

Input
The only line of the input contains two integers $n$ and $k$ ($1 \le n \le 10^9$, $1 \le k \le 2 \cdot 10^5$).

Output
If it is impossible to represent $n$ as the sum of $k$ powers of two, print NO.
Otherwise, print YES, and then print $k$ positive integers $b_1, b_2, \dots, b_k$ such that each of $b_i$ is a power of two, and $\sum \limits_{i = 1}^{k} b_i = n$. If there are multiple answers, you may print any of them.


---

## 1097C (rating 1400)
**Title:** Yuhao and a Parenthesis
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One day, Yuhao came across a problem about checking if some bracket sequences are correct bracket sequences.
A bracket sequence is any non-empty sequence of opening and closing parentheses. A bracket sequence is called a correct bracket sequence if it's possible to obtain a correct arithmetic expression by inserting characters "+" and "1" into this sequence. For example, the sequences "(())()", "()" and "(()(()))" are correct, while the bracket sequences ")(", "(()" and "(()))(" are not correct.
Yuhao found this problem too simple for him so he decided to make the problem harder. You are given many (not necessarily correct) bracket sequences. The task is to connect some of them into ordered pairs so that each bracket sequence occurs in at most one pair and the concatenation of the bracket sequences in each pair is a correct bracket sequence. The goal is to create as many pairs as possible.
This problem unfortunately turned out to be too difficult for Yuhao. Can you help him and solve it?

Input
The first line contains one integer $n$ ($1 \leq n \leq 10^5$) — the number of bracket sequences.
Each of the following $n$ lines contains one bracket sequence — a non-empty string which consists only of characters "(" and ")".
The sum of lengths of all bracket sequences in the input is at most $5 \cdot 10^5$.
Note that a bracket sequence may appear in the input multiple times. In this case, you can use each copy of the sequence separately. Also note that the order in which strings appear in the input doesn't matter.

Output
Print a single integer — the maximum number of pairs which can be made, adhering to the conditions in the statement.

Note
In the first example, it's optimal to construct two pairs: "(( )())" and "( )".


---

## 1102B (rating 1400)
**Title:** Array K-Coloring
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integer numbers.
You have to color this array in $k$ colors in such a way that:
Each element of the array should be colored in some color;
For each $i$ from $1$ to $k$ there should be at least one element colored in the $i$-th color in the array;
For each $i$ from $1$ to $k$ all elements colored in the $i$-th color should be distinct.

Obviously, such coloring might be impossible. In this case, print "NO". Otherwise print "YES" and any coloring (i.e. numbers $c_1, c_2, \dots c_n$, where $1 \le c_i \le k$ and $c_i$ is the color of the $i$-th element of the given array) satisfying the conditions above. If there are multiple answers, you can print any.

Input
The first line of the input contains two integers $n$ and $k$ ($1 \le k \le n \le 5000$) — the length of the array $a$ and the number of colors, respectively.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 5000$) — elements of the array $a$.

Output
If there is no answer, print "NO". Otherwise print "YES" and any coloring (i.e. numbers $c_1, c_2, \dots c_n$, where $1 \le c_i \le k$ and $c_i$ is the color of the $i$-th element of the given array) satisfying the conditions described in the problem statement. If there are multiple answers, you can print any.

Note
In the first example the answer $2~ 1~ 2~ 1$ is also acceptable.
In the second example the answer $1~ 1~ 1~ 2~ 2$ is also acceptable.
There exist other acceptable answers for both examples.


---

## 1103A (rating 1400)
**Title:** Grid game
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a 4x4 grid. You play a game — there is a sequence of tiles, each of them is either 2x1 or 1x2. Your task is to consequently place all tiles from the given sequence in the grid. When tile is placed, each cell which is located in fully occupied row or column is deleted (cells are deleted at the same time independently). You can place tile in the grid at any position, the only condition is that tiles (and tile parts) should not overlap. Your goal is to proceed all given figures and avoid crossing at any time.

Input
The only line contains a string $s$ consisting of zeroes and ones ($1 \le |s| \le 1000$). Zero describes vertical tile, one describes horizontal tile.

Output
Output $|s|$ lines — for each tile you should output two positive integers $r,c$, not exceeding $4$, representing numbers of smallest row and column intersecting with it.
If there exist multiple solutions, print any of them.

Note
Following image illustrates the example after placing all three tiles:
[img] Then the first row is deleted: [img]


---

## 1108D (rating 1400)
**Title:** Diverse Garland
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a garland consisting of $n$ lamps. Each lamp is colored red, green or blue. The color of the $i$-th lamp is $s_i$ ('R', 'G' and 'B' — colors of lamps in the garland).
You have to recolor some lamps in this garland (recoloring a lamp means changing its initial color to another) in such a way that the obtained garland is diverse.
A garland is called diverse if any two adjacent (consecutive) lamps (i. e. such lamps that the distance between their positions is $1$) have distinct colors.
In other words, if the obtained garland is $t$ then for each $i$ from $1$ to $n-1$ the condition $t_i \ne t_{i + 1}$ should be satisfied.
Among all ways to recolor the initial garland to make it diverse you have to choose one with the minimum number of recolored lamps. If there are multiple optimal solutions, print any of them.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of lamps.
The second line of the input contains the string $s$ consisting of $n$ characters 'R', 'G' and 'B' — colors of lamps in the garland.

Output
In the first line of the output print one integer $r$ — the minimum number of recolors needed to obtain a diverse garland from the given one.
In the second line of the output print one string $t$ of length $n$ — a diverse garland obtained from the initial one with minimum number of recolors. If there are multiple optimal solutions, print any of them.


---

## 1110B (rating 1400)
**Title:** Tape
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a long stick, consisting of $m$ segments enumerated from $1$ to $m$. Each segment is $1$ centimeter long. Sadly, some segments are broken and need to be repaired.
You have an infinitely long repair tape. You want to cut some pieces from the tape and use them to cover all of the broken segments. To be precise, a piece of tape of integer length $t$ placed at some position $s$ will cover segments $s, s+1, \ldots, s+t-1$.
You are allowed to cover non-broken segments; it is also possible that some pieces of tape will overlap.
Time is money, so you want to cut at most $k$ continuous pieces of tape to cover all the broken segments. What is the minimum total length of these pieces?

Input
The first line contains three integers $n$, $m$ and $k$ ($1 \le n \le 10^5$, $n \le m \le 10^9$, $1 \le k \le n$) — the number of broken segments, the length of the stick and the maximum number of pieces you can use.
The second line contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le m$) — the positions of the broken segments. These integers are given in increasing order, that is, $b_1 \lt b_2 \lt \ldots \lt b_n$.

Output
Print the minimum total length of the pieces.

Note
In the first example, you can use a piece of length $11$ to cover the broken segments $20$ and $30$, and another piece of length $6$ to cover $75$ and $80$, for a total length of $17$.
In the second example, you can use a piece of length $4$ to cover broken segments $1$, $2$ and $4$, and two pieces of length $1$ to cover broken segments $60$ and $87$.


---

## 1130C (rating 1400)
**Title:** Connect
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice lives on a flat planet that can be modeled as a square grid of size $n \times n$, with rows and columns enumerated from $1$ to $n$. We represent the cell at the intersection of row $r$ and column $c$ with ordered pair $(r, c)$. Each cell in the grid is either land or water.
[img] An example planet with $n = 5$. It also appears in the first sample test. Alice resides in land cell $(r_1, c_1)$. She wishes to travel to land cell $(r_2, c_2)$. At any moment, she may move to one of the cells adjacent to where she is—in one of the four directions (i.e., up, down, left, or right).
Unfortunately, Alice cannot swim, and there is no viable transportation means other than by foot (i.e., she can walk only on land). As a result, Alice's trip may be impossible.
To help Alice, you plan to create at most one tunnel between some two land cells. The tunnel will allow Alice to freely travel between the two endpoints. Indeed, creating a tunnel is a lot of effort: the cost of creating a tunnel between cells $(r_s, c_s)$ and $(r_t, c_t)$ is $(r_s-r_t)^2 + (c_s-c_t)^2$.
For now, your task is to find the minimum possible cost of creating at most one tunnel so that Alice could travel from $(r_1, c_1)$ to $(r_2, c_2)$. If no tunnel needs to be created, the cost is $0$.

Input
The first line contains one integer $n$ ($1 \leq n \leq 50$) — the width of the square grid.
The second line contains two space-separated integers $r_1$ and $c_1$ ($1 \leq r_1, c_1 \leq n$) — denoting the cell where Alice resides.
The third line contains two space-separated integers $r_2$ and $c_2$ ($1 \leq r_2, c_2 \leq n$) — denoting the cell to which Alice wishes to travel.
Each of the following $n$ lines contains a string of $n$ characters. The $j$-th character of the $i$-th such line ($1 \leq i, j \leq n$) is 0 if $(i, j)$ is land or 1 if $(i, j)$ is water.
It is guaranteed that $(r_1, c_1)$ and $(r_2, c_2)$ are land.

Output
Print an integer that is the minimum possible cost of creating at most one tunnel so that Alice could travel from $(r_1, c_1)$ to $(r_2, c_2)$.

Note
In the first sample, a tunnel between cells $(1, 4)$ and $(4, 5)$ should be created. The cost of doing so is $(1-4)^2 + (4-5)^2 = 10$, which is optimal. This way, Alice could walk from $(1, 1)$ to $(1, 4)$, use the tunnel from $(1, 4)$ to $(4, 5)$, and lastly walk from $(4, 5)$ to $(5, 5)$.
In the second sample, clearly a tunnel between cells $(1, 3)$ and $(3, 1)$ needs to be created. The cost of doing so is $(1-3)^2 + (3-1)^2 = 8$.


---

## 1131B (rating 1400)
**Title:** Draw!
*time limit: 2 seconds | memory limit: 256 megabytes | input: stdin | output: stdout*

You still have partial information about the score during the historic football match. You are given a set of pairs $(a_i, b_i)$, indicating that at some point during the match the score was "$a_i$: $b_i$". It is known that if the current score is «$x$:$y$», then after the goal it will change to "$x+1$:$y$" or "$x$:$y+1$". What is the largest number of times a draw could appear on the scoreboard?
The pairs "$a_i$:$b_i$" are given in chronological order (time increases), but you are given score only for some moments of time. The last pair corresponds to the end of the match.

Input
The first line contains a single integer $n$ ($1 \le n \le 10000$) — the number of known moments in the match.
Each of the next $n$ lines contains integers $a_i$ and $b_i$ ($0 \le a_i, b_i \le 10^9$), denoting the score of the match at that moment (that is, the number of goals by the first team and the number of goals by the second team).
All moments are given in chronological order, that is, sequences $x_i$ and $y_j$ are non-decreasing. The last score denotes the final result of the match.

Output
Print the maximum number of moments of time, during which the score was a draw. The starting moment of the match (with a score 0:0) is also counted.

Note
In the example one of the possible score sequences leading to the maximum number of draws is as follows: 0:0, 1:0, 2:0, 2:1, 3:1, 3:2, 3:3, 3:4.


---

## 1143C (rating 1400)
**Title:** Queen
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a rooted tree with vertices numerated from $1$ to $n$. A tree is a connected graph without cycles. A rooted tree has a special vertex named root.
Ancestors of the vertex $i$ are all vertices on the path from the root to the vertex $i$, except the vertex $i$ itself. The parent of the vertex $i$ is the nearest to the vertex $i$ ancestor of $i$. Each vertex is a child of its parent. In the given tree the parent of the vertex $i$ is the vertex $p_i$. For the root, the value $p_i$ is $-1$.
[img] An example of a tree with $n=8$, the root is vertex $5$. The parent of the vertex $2$ is vertex $3$, the parent of the vertex $1$ is vertex $5$. The ancestors of the vertex $6$ are vertices $4$ and $5$, the ancestors of the vertex $7$ are vertices $8$, $3$ and $5$ You noticed that some vertices do not respect others. In particular, if $c_i = 1$, then the vertex $i$ does not respect any of its ancestors, and if $c_i = 0$, it respects all of them.
You decided to delete vertices from the tree one by one. On each step you select such a non-root vertex that it does not respect its parent and none of its children respects it. If there are several such vertices, you select the one with the smallest number. When you delete this vertex $v$, all children of $v$ become connected with the parent of $v$.
[img] An example of deletion of the vertex $7$. Once there are no vertices matching the criteria for deletion, you stop the process. Print the order in which you will delete the vertices. Note that this order is unique.

Input
The first line contains a single integer $n$ ($1 \le n \le 10^5$) — the number of vertices in the tree.
The next $n$ lines describe the tree: the $i$-th line contains two integers $p_i$ and $c_i$ ($1 \le p_i \le n$, $0 \le c_i \le 1$), where $p_i$ is the parent of the vertex $i$, and $c_i = 0$, if the vertex $i$ respects its parents, and $c_i = 1$, if the vertex $i$ does not respect any of its parents. The root of the tree has $-1$ instead of the parent index, also, $c_i=0$ for the root. It is guaranteed that the values $p_i$ define a rooted tree with $n$ vertices.

Output
In case there is at least one vertex to delete, print the only line containing the indices of the vertices you will delete in the order you delete them. Otherwise print a single integer $-1$.

Note
The deletion process in the first example is as follows (see the picture below, the vertices with $c_i=1$ are in yellow):
first you will delete the vertex $1$, because it does not respect ancestors and all its children (the vertex $2$) do not respect it, and $1$ is the smallest index among such vertices;
the vertex $2$ will be connected with the vertex $3$ after deletion;
then you will delete the vertex $2$, because it does not respect ancestors and all its children (the only vertex $4$) do not respect it;
the vertex $4$ will be connected with the vertex $3$;
then you will delete the vertex $4$, because it does not respect ancestors and all its children (there are none) do not respect it (vacuous truth);
you will just delete the vertex $4$;
there are no more vertices to delete.

[img] In the second example you don't need to delete any vertex:
vertices $2$ and $3$ have children that respect them;
vertices $4$ and $5$ respect ancestors.

[img] In the third example the tree will change this way:
[img]


---

## 1144D (rating 1400)
**Title:** Equalize Them All
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers. You can perform the following operations arbitrary number of times (possibly, zero):
Choose a pair of indices $(i, j)$ such that $|i-j|=1$ (indices $i$ and $j$ are adjacent) and set $a_i := a_i + |a_i - a_j|$;
Choose a pair of indices $(i, j)$ such that $|i-j|=1$ (indices $i$ and $j$ are adjacent) and set $a_i := a_i - |a_i - a_j|$.

The value $|x|$ means the absolute value of $x$. For example, $|4| = 4$, $|-3| = 3$.
Your task is to find the minimum number of operations required to obtain the array of equal elements and print the order of operations to do it.
It is guaranteed that you always can obtain the array of equal elements using such operations.
Note that after each operation each element of the current array should not exceed $10^{18}$ by absolute value.

Input
The first line of the input contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in $a$.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 2 \cdot 10^5$), where $a_i$ is the $i$-th element of $a$.

Output
In the first line print one integer $k$ — the minimum number of operations required to obtain the array of equal elements.
In the next $k$ lines print operations itself. The $p$-th operation should be printed as a triple of integers $(t_p, i_p, j_p)$, where $t_p$ is either $1$ or $2$ ($1$ means that you perform the operation of the first type, and $2$ means that you perform the operation of the second type), and $i_p$ and $j_p$ are indices of adjacent elements of the array such that $1 \le i_p, j_p \le n$, $|i_p - j_p| = 1$. See the examples for better understanding.
Note that after each operation each element of the current array should not exceed $10^{18}$ by absolute value.
If there are many possible answers, you can print any.


---

## 1154C (rating 1400)
**Title:** Gourmet Cat
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp has a cat and his cat is a real gourmet! Dependent on a day of the week he eats certain type of food:
on Mondays, Thursdays and Sundays he eats fish food;
on Tuesdays and Saturdays he eats rabbit stew;
on other days of week he eats chicken stake.

Polycarp plans to go on a trip and already packed his backpack. His backpack contains:
$a$ daily rations of fish food;
$b$ daily rations of rabbit stew;
$c$ daily rations of chicken stakes.

Polycarp has to choose such day of the week to start his trip that his cat can eat without additional food purchases as long as possible. Print the maximum number of days the cat can eat in a trip without additional food purchases, if Polycarp chooses the day of the week to start his trip optimally.

Input
The first line of the input contains three positive integers $a$, $b$ and $c$ ($1 \le a, b, c \le 7\cdot10^8$) — the number of daily rations of fish food, rabbit stew and chicken stakes in Polycarps backpack correspondingly.

Output
Print the maximum number of days the cat can eat in a trip without additional food purchases, if Polycarp chooses the day of the week to start his trip optimally.

Note
In the first example the best day for start of the trip is Sunday. In this case, during Sunday and Monday the cat will eat fish food, during Tuesday — rabbit stew and during Wednesday — chicken stake. So, after four days of the trip all food will be eaten.
In the second example Polycarp can start his trip in any day of the week. In any case there are food supplies only for one week in Polycarps backpack.
In the third example Polycarp can start his trip in any day, excluding Wednesday, Saturday and Sunday. In this case, the cat will eat three different dishes in three days. Nevertheless that after three days of a trip there will be $99$ portions of rabbit stew in a backpack, can cannot eat anything in fourth day of a trip.


---

## 1156A (rating 1400)
**Title:** Inscribed Figures
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The math faculty of Berland State University has suffered the sudden drop in the math skills of enrolling students. This year the highest grade on the entrance math test was 8. Out of 100! Thus, the decision was made to make the test easier.
Future students will be asked just a single question. They are given a sequence of integer numbers $a_1, a_2, \dots, a_n$, each number is from $1$ to $3$ and $a_i \ne a_{i + 1}$ for each valid $i$. The $i$-th number represents a type of the $i$-th figure:
circle;
isosceles triangle with the length of height equal to the length of base;
square.

The figures of the given sequence are placed somewhere on a Cartesian plane in such a way that:
$(i + 1)$-th figure is inscribed into the $i$-th one;
each triangle base is parallel to OX;
the triangle is oriented in such a way that the vertex opposite to its base is at the top;
each square sides are parallel to the axes;
for each $i$ from $2$ to $n$ figure $i$ has the maximum possible length of side for triangle and square and maximum radius for circle.

Note that the construction is unique for some fixed position and size of just the first figure.
The task is to calculate the number of distinct points (not necessarily with integer coordinates) where figures touch. The trick is, however, that the number is sometimes infinite. But that won't make the task difficult for you, will it?
So can you pass the math test and enroll into Berland State University?

Input
The first line contains a single integer $n$ ($2 \le n \le 100$) — the number of figures.
The second line contains $n$ integer numbers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 3$, $a_i \ne a_{i + 1}$) — types of the figures.

Output
The first line should contain either the word "Infinite" if the number of distinct points where figures touch is infinite or "Finite" otherwise.
If the number is finite than print it in the second line. It's guaranteed that the number fits into 32-bit integer type.

Note
Here are the glorious pictures for the examples. Note that the triangle is not equilateral but just isosceles with the length of height equal to the length of base. Thus it fits into a square in a unique way.
The distinct points where figures touch are marked red.
In the second example the triangle and the square touch each other for the whole segment, it contains infinite number of points.
[img]


---

## 1162B (rating 1400)
**Title:** Double Matrix
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two $n \times m$ matrices containing integers. A sequence of integers is strictly increasing if each next number is greater than the previous one. A row is strictly increasing if all numbers from left to right are strictly increasing. A column is strictly increasing if all numbers from top to bottom are strictly increasing. A matrix is increasing if all rows are strictly increasing and all columns are strictly increasing.
For example, the matrix $\begin{bmatrix} 9&10&11\\ 11&12&14\\ \end{bmatrix}$ is increasing because each individual row and column is strictly increasing. On the other hand, the matrix $\begin{bmatrix} 1&1\\ 2&3\\ \end{bmatrix}$ is not increasing because the first row is not strictly increasing.
Let a position in the $i$-th row (from top) and $j$-th column (from left) in a matrix be denoted as $(i, j)$.
In one operation, you can choose any two numbers $i$ and $j$ and swap the number located in $(i, j)$ in the first matrix with the number in $(i, j)$ in the second matrix. In other words, you can swap two numbers in different matrices if they are located in the corresponding positions.
You would like to make both matrices increasing by performing some number of operations (possibly none). Determine if it is possible to do this. If it is, print "Possible", otherwise, print "Impossible".

Input
The first line contains two integers $n$ and $m$ ($1 \leq n,m \leq 50$) — the dimensions of each matrix.
Each of the next $n$ lines contains $m$ integers $a_{i1}, a_{i2}, \ldots, a_{im}$ ($1 \leq a_{ij} \leq 10^9$) — the number located in position $(i, j)$ in the first matrix.
Each of the next $n$ lines contains $m$ integers $b_{i1}, b_{i2}, \ldots, b_{im}$ ($1 \leq b_{ij} \leq 10^9$) — the number located in position $(i, j)$ in the second matrix.

Output
Print a string "Impossible" or "Possible".

Note
The first example, we can do an operation on the top left and bottom right cells of the matrices. The resulting matrices will be $\begin{bmatrix} 9&10\\ 11&12\\ \end{bmatrix}$ and $\begin{bmatrix} 2&4\\ 3&5\\ \end{bmatrix}$.
In the second example, we don't need to do any operations.
In the third example, no matter what we swap, we can't fix the first row to be strictly increasing in both matrices.


---

## 1167B (rating 1400)
**Title:** Lost Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem. Remember to flush your output while communicating with the testing program. You may use fflush(stdout) in C++, system.out.flush() in Java, stdout.flush() in Python or flush(output) in Pascal to flush the output. If you use some other programming language, consult its documentation. You may also refer to the guide on interactive problems: https://codeforces.com/blog/entry/45307.
The jury guessed some array $a$ consisting of $6$ integers. There are $6$ special numbers — $4$, $8$, $15$, $16$, $23$, $42$ — and each of these numbers occurs in $a$ exactly once (so, $a$ is some permutation of these numbers).
You don't know anything about their order, but you are allowed to ask up to $4$ queries. In each query, you may choose two indices $i$ and $j$ ($1 \le i, j \le 6$, $i$ and $j$ are not necessarily distinct), and you will get the value of $a_i \cdot a_j$ in return.
Can you guess the array $a$?
The array $a$ is fixed beforehand in each test, the interaction program doesn't try to adapt to your queries.

Interaction
Before submitting the answer, you may ask up to $4$ queries. To ask a query, print one line in the following format: $?$ $i$ $j$, where $i$ and $j$ should be two integers such that $1 \le i, j \le 6$. The line should be ended with a line break character. After submitting a query, flush the output and read the answer to your query — one line containing one integer $a_i \cdot a_j$. If you submit an incorrect query (or ask more than $4$ queries), the answer to it will be one string 0. After receiving such an answer, your program should terminate immediately — otherwise you may receive verdict "Runtime error", "Time limit exceeded" or some other verdict instead of "Wrong answer".
To give the answer, your program should print one line $!$ $a_1$ $a_2$ $a_3$ $a_4$ $a_5$ $a_6$ with a line break in the end. After that, it should flush the output and terminate gracefully.

Note
If you want to submit a hack for this problem, your test should contain exactly six space-separated integers $a_1$, $a_2$, ..., $a_6$. Each of $6$ special numbers should occur exactly once in the test. The test should be ended with a line break character.


---

## 1167C (rating 1400)
**Title:** News Distribution
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In some social network, there are $n$ users communicating with each other in $m$ groups of friends. Let's analyze the process of distributing some news between users.
Initially, some user $x$ receives the news from some source. Then he or she sends the news to his or her friends (two users are friends if there is at least one group such that both of them belong to this group). Friends continue sending the news to their friends, and so on. The process ends when there is no pair of friends such that one of them knows the news, and another one doesn't know.
For each user $x$ you have to determine what is the number of users that will know the news if initially only user $x$ starts distributing it.

Input
The first line contains two integers $n$ and $m$ ($1 \le n, m \le 5 \cdot 10^5$) — the number of users and the number of groups of friends, respectively.
Then $m$ lines follow, each describing a group of friends. The $i$-th line begins with integer $k_i$ ($0 \le k_i \le n$) — the number of users in the $i$-th group. Then $k_i$ distinct integers follow, denoting the users belonging to the $i$-th group.
It is guaranteed that $\sum \limits_{i = 1}^{m} k_i \le 5 \cdot 10^5$.

Output
Print $n$ integers. The $i$-th integer should be equal to the number of users that will know the news if user $i$ starts distributing it.


---

## 1183C (rating 1400)
**Title:** Computer Game
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vova is playing a computer game. There are in total $n$ turns in the game and Vova really wants to play all of them. The initial charge of his laptop battery (i.e. the charge before the start of the game) is $k$.
During each turn Vova can choose what to do:
If the current charge of his laptop battery is strictly greater than $a$, Vova can just play, and then the charge of his laptop battery will decrease by $a$;
if the current charge of his laptop battery is strictly greater than $b$ ($b \lt a$), Vova can play and charge his laptop, and then the charge of his laptop battery will decrease by $b$;
if the current charge of his laptop battery is less than or equal to $a$ and $b$ at the same time then Vova cannot do anything and loses the game.

Regardless of Vova's turns the charge of the laptop battery is always decreases.
Vova wants to complete the game (Vova can complete the game if after each of $n$ turns the charge of the laptop battery is strictly greater than $0$). Vova has to play exactly $n$ turns. Among all possible ways to complete the game, Vova wants to choose the one where the number of turns when he just plays (first type turn) is the maximum possible. It is possible that Vova cannot complete the game at all.
Your task is to find out the maximum possible number of turns Vova can just play (make the first type turn) or report that Vova cannot complete the game.
You have to answer $q$ independent queries.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 10^5$) — the number of queries. Each query is presented by a single line.
The only line of the query contains four integers $k, n, a$ and $b$ ($1 \le k, n \le 10^9, 1 \le b \lt a \le 10^9$) — the initial charge of Vova's laptop battery, the number of turns in the game and values $a$ and $b$, correspondingly.

Output
For each query print one integer: -1 if Vova cannot complete the game or the maximum number of turns Vova can just play (make the first type turn) otherwise.

Note
In the first example query Vova can just play $4$ turns and spend $12$ units of charge and then one turn play and charge and spend $2$ more units. So the remaining charge of the battery will be $1$.
In the second example query Vova cannot complete the game because even if he will play and charge the battery during each turn then the charge of the laptop battery will be $0$ after the last turn.


---

## 1183D (rating 1400)
**Title:** Candy Box (easy version)
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This problem is actually a subproblem of problem G from the same contest.
There are $n$ candies in a candy box. The type of the $i$-th candy is $a_i$ ($1 \le a_i \le n$).
You have to prepare a gift using some of these candies with the following restriction: the numbers of candies of each type presented in a gift should be all distinct (i. e. for example, a gift having two candies of type $1$ and two candies of type $2$ is bad).
It is possible that multiple types of candies are completely absent from the gift. It is also possible that not all candies of some types will be taken to a gift.
Your task is to find out the maximum possible size of the single gift you can prepare using the candies you have.
You have to answer $q$ independent queries.
If you are Python programmer, consider using PyPy instead of Python when you submit your code.

Input
The first line of the input contains one integer $q$ ($1 \le q \le 2 \cdot 10^5$) — the number of queries. Each query is represented by two lines.
The first line of each query contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of candies.
The second line of each query contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$), where $a_i$ is the type of the $i$-th candy in the box.
It is guaranteed that the sum of $n$ over all queries does not exceed $2 \cdot 10^5$.

Output
For each query print one integer — the maximum possible size of the single gift you can compose using candies you got in this query with the restriction described in the problem statement.

Note
In the first query, you can prepare a gift with two candies of type $8$ and one candy of type $5$, totalling to $3$ candies.
Note that this is not the only possible solution — taking two candies of type $4$ and one candy of type $6$ is also valid.


---

## 1184B1 (rating 1400)
**Title:** The Doctor Meets Vader (Easy)
*time limit: 4 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Heidi and Doctor Who hopped out of the TARDIS and found themselves at EPFL in 2018. They were surrounded by stormtroopers and Darth Vader was approaching. Miraculously, they managed to escape to a nearby rebel base but the Doctor was very confused. Heidi reminded him that last year's HC2 theme was Star Wars. Now he understood, and he's ready to face the evils of the Empire!
The rebels have $s$ spaceships, each with a certain attacking power $a$.
They want to send their spaceships to destroy the empire bases and steal enough gold and supplies in order to keep the rebellion alive.
The empire has $b$ bases, each with a certain defensive power $d$, and a certain amount of gold $g$.
A spaceship can attack all the bases which have a defensive power less than or equal to its attacking power.
If a spaceship attacks a base, it steals all the gold in that base.
The rebels are still undecided which spaceship to send out first, so they asked for the Doctor's help. They would like to know, for each spaceship, the maximum amount of gold it can steal.

Input
The first line contains integers $s$ and $b$ ($1 \leq s, b \leq 10^5$), the number of spaceships and the number of bases, respectively.
The second line contains $s$ integers $a$ ($0 \leq a \leq 10^9$), the attacking power of each spaceship.
The next $b$ lines contain integers $d, g$ ($0 \leq d \leq 10^9$, $0 \leq g \leq 10^4$), the defensive power and the gold of each base, respectively.

Output
Print $s$ integers, the maximum amount of gold each spaceship can steal, in the same order as the spaceships are given in the input.

Note
The first spaceship can only attack the first base.
The second spaceship can attack the first and third bases.
The third spaceship can attack the first, second and third bases.


---

## 1189C (rating 1400)
**Title:** Candies!
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Consider a sequence of digits of length $2^k$ $[a_1, a_2, \ldots, a_{2^k}]$. We perform the following operation with it: replace pairs $(a_{2i+1}, a_{2i+2})$ with $(a_{2i+1} + a_{2i+2})\bmod 10$ for $0\le i \lt 2^{k-1}$. For every $i$ where $a_{2i+1} + a_{2i+2}\ge 10$ we get a candy! As a result, we will get a sequence of length $2^{k-1}$.
Less formally, we partition sequence of length $2^k$ into $2^{k-1}$ pairs, each consisting of 2 numbers: the first pair consists of the first and second numbers, the second of the third and fourth $\ldots$, the last pair consists of the ($2^k-1$)-th and ($2^k$)-th numbers. For every pair such that sum of numbers in it is at least $10$, we get a candy. After that, we replace every pair of numbers with a remainder of the division of their sum by $10$ (and don't change the order of the numbers).
Perform this operation with a resulting array until it becomes of length $1$. Let $f([a_1, a_2, \ldots, a_{2^k}])$ denote the number of candies we get in this process.
For example: if the starting sequence is $[8, 7, 3, 1, 7, 0, 9, 4]$ then:
After the first operation the sequence becomes $[(8 + 7)\bmod 10, (3 + 1)\bmod 10, (7 + 0)\bmod 10, (9 + 4)\bmod 10]$ $=$ $[5, 4, 7, 3]$, and we get $2$ candies as $8 + 7 \ge 10$ and $9 + 4 \ge 10$.
After the second operation the sequence becomes $[(5 + 4)\bmod 10, (7 + 3)\bmod 10]$ $=$ $[9, 0]$, and we get one more candy as $7 + 3 \ge 10$.
After the final operation sequence becomes $[(9 + 0) \bmod 10]$ $=$ $[9]$.
Therefore, $f([8, 7, 3, 1, 7, 0, 9, 4]) = 3$ as we got $3$ candies in total.
You are given a sequence of digits of length $n$ $s_1, s_2, \ldots s_n$. You have to answer $q$ queries of the form $(l_i, r_i)$, where for $i$-th query you have to output $f([s_{l_i}, s_{l_i+1}, \ldots, s_{r_i}])$. It is guaranteed that $r_i-l_i+1$ is of form $2^k$ for some nonnegative integer $k$.

Input
The first line contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the sequence.
The second line contains $n$ digits $s_1, s_2, \ldots, s_n$ ($0 \le s_i \le 9$).
The third line contains a single integer $q$ ($1 \le q \le 10^5$) — the number of queries.
Each of the next $q$ lines contains two integers $l_i$, $r_i$ ($1 \le l_i \le r_i \le n$) — $i$-th query. It is guaranteed that $r_i-l_i+1$ is a nonnegative integer power of $2$.

Output
Output $q$ lines, in $i$-th line output single integer — $f([s_{l_i}, s_{l_i + 1}, \ldots, s_{r_i}])$, answer to the $i$-th query.

Note
The first example illustrates an example from the statement.
$f([7, 3, 1, 7]) = 1$: sequence of operations is $[7, 3, 1, 7] \to [(7 + 3)\bmod 10, (1 + 7)\bmod 10]$ $=$ $[0, 8]$ and one candy as $7 + 3 \ge 10$ $\to$ $[(0 + 8) \bmod 10]$ $=$ $[8]$, so we get only $1$ candy.
$f([9]) = 0$ as we don't perform operations with it.


---

## 1190A (rating 1400)
**Title:** Tokitsukaze and Discard Items
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently, Tokitsukaze found an interesting game. Tokitsukaze had $n$ items at the beginning of this game. However, she thought there were too many items, so now she wants to discard $m$ ($1 \le m \le n$) special items of them.
These $n$ items are marked with indices from $1$ to $n$. In the beginning, the item with index $i$ is placed on the $i$-th position. Items are divided into several pages orderly, such that each page contains exactly $k$ positions and the last positions on the last page may be left empty.
Tokitsukaze would do the following operation: focus on the first special page that contains at least one special item, and at one time, Tokitsukaze would discard all special items on this page. After an item is discarded or moved, its old position would be empty, and then the item below it, if exists, would move up to this empty position. The movement may bring many items forward and even into previous pages, so Tokitsukaze would keep waiting until all the items stop moving, and then do the operation (i.e. check the special page and discard the special items) repeatedly until there is no item need to be discarded.
[img] Consider the first example from the statement: $n=10$, $m=4$, $k=5$, $p=[3, 5, 7, 10]$. The are two pages. Initially, the first page is special (since it is the first page containing a special item). So Tokitsukaze discards the special items with indices $3$ and $5$. After, the first page remains to be special. It contains $[1, 2, 4, 6, 7]$, Tokitsukaze discards the special item with index $7$. After, the second page is special (since it is the first page containing a special item). It contains $[9, 10]$, Tokitsukaze discards the special item with index $10$. Tokitsukaze wants to know the number of operations she would do in total.

Input
The first line contains three integers $n$, $m$ and $k$ ($1 \le n \le 10^{18}$, $1 \le m \le 10^5$, $1 \le m, k \le n$) — the number of items, the number of special items to be discarded and the number of positions in each page.
The second line contains $m$ distinct integers $p_1, p_2, \ldots, p_m$ ($1 \le p_1 \lt p_2 \lt \ldots \lt p_m \le n$) — the indices of special items which should be discarded.

Output
Print a single integer — the number of operations that Tokitsukaze would do in total.

Note
For the first example:
In the first operation, Tokitsukaze would focus on the first page $[1, 2, 3, 4, 5]$ and discard items with indices $3$ and $5$;
In the second operation, Tokitsukaze would focus on the first page $[1, 2, 4, 6, 7]$ and discard item with index $7$;
In the third operation, Tokitsukaze would focus on the second page $[9, 10]$ and discard item with index $10$.

For the second example, Tokitsukaze would focus on the second page $[6, 7, 8, 9, 10]$ and discard all special items at once.


---

## 1195C (rating 1400)
**Title:** Basketball Exercise
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Finally, a basketball court has been opened in SIS, so Demid has decided to hold a basketball exercise session. $2 \cdot n$ students have come to Demid's exercise session, and he lined up them into two rows of the same size (there are exactly $n$ people in each row). Students are numbered from $1$ to $n$ in each row in order from left to right.
[img] Now Demid wants to choose a team to play basketball. He will choose players from left to right, and the index of each chosen player (excluding the first one taken) will be strictly greater than the index of the previously chosen player. To avoid giving preference to one of the rows, Demid chooses students in such a way that no consecutive chosen students belong to the same row. The first student can be chosen among all $2n$ students (there are no additional constraints), and a team can consist of any number of students.
Demid thinks, that in order to compose a perfect team, he should choose students in such a way, that the total height of all chosen students is maximum possible. Help Demid to find the maximum possible total height of players in a team he can choose.

Input
The first line of the input contains a single integer $n$ ($1 \le n \le 10^5$) — the number of students in each row.
The second line of the input contains $n$ integers $h_{1, 1}, h_{1, 2}, \ldots, h_{1, n}$ ($1 \le h_{1, i} \le 10^9$), where $h_{1, i}$ is the height of the $i$-th student in the first row.
The third line of the input contains $n$ integers $h_{2, 1}, h_{2, 2}, \ldots, h_{2, n}$ ($1 \le h_{2, i} \le 10^9$), where $h_{2, i}$ is the height of the $i$-th student in the second row.

Output
Print a single integer — the maximum possible total height of players in a team Demid can choose.

Note
In the first example Demid can choose the following team as follows:
[img] In the second example Demid can choose the following team as follows:
[img]


---

## 1197C (rating 1400)
**Title:** Array Splitting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sorted array $a_1, a_2, \dots, a_n$ (for each index $i \gt 1$ condition $a_i \ge a_{i-1}$ holds) and an integer $k$.
You are asked to divide this array into $k$ non-empty consecutive subarrays. Every element in the array should be included in exactly one subarray.
Let $max(i)$ be equal to the maximum in the $i$-th subarray, and $min(i)$ be equal to the minimum in the $i$-th subarray. The cost of division is equal to $\sum\limits_{i=1}^{k} (max(i) - min(i))$. For example, if $a = [2, 4, 5, 5, 8, 11, 19]$ and we divide it into $3$ subarrays in the following way: $[2, 4], [5, 5], [8, 11, 19]$, then the cost of division is equal to $(4 - 2) + (5 - 5) + (19 - 8) = 13$.
Calculate the minimum cost you can obtain by dividing the array $a$ into $k$ non-empty consecutive subarrays.

Input
The first line contains two integers $n$ and $k$ ($1 \le k \le n \le 3 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($ 1 \le a_i \le 10^9$, $a_i \ge a_{i-1}$).

Output
Print the minimum cost you can obtain by dividing the array $a$ into $k$ nonempty consecutive subarrays.

Note
In the first test we can divide array $a$ in the following way: $[4, 8, 15, 16], [23], [42]$.


---

## 1200C (rating 1400)
**Title:** Round Corridor
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Amugae is in a very large round corridor. The corridor consists of two areas. The inner area is equally divided by $n$ sectors, and the outer area is equally divided by $m$ sectors. A wall exists between each pair of sectors of same area (inner or outer), but there is no wall between the inner area and the outer area. A wall always exists at the 12 o'clock position.
[img] The inner area's sectors are denoted as $(1,1), (1,2), \dots, (1,n)$ in clockwise direction. The outer area's sectors are denoted as $(2,1), (2,2), \dots, (2,m)$ in the same manner. For a clear understanding, see the example image above.
Amugae wants to know if he can move from one sector to another sector. He has $q$ questions.
For each question, check if he can move between two given sectors.

Input
The first line contains three integers $n$, $m$ and $q$ ($1 \le n, m \le 10^{18}$, $1 \le q \le 10^4$) — the number of sectors in the inner area, the number of sectors in the outer area and the number of questions.
Each of the next $q$ lines contains four integers $s_x$, $s_y$, $e_x$, $e_y$ ($1 \le s_x, e_x \le 2$; if $s_x = 1$, then $1 \le s_y \le n$, otherwise $1 \le s_y \le m$; constraints on $e_y$ are similar). Amague wants to know if it is possible to move from sector $(s_x, s_y)$ to sector $(e_x, e_y)$.

Output
For each question, print "YES" if Amugae can move from $(s_x, s_y)$ to $(e_x, e_y)$, and "NO" otherwise.
You can print each letter in any case (upper or lower).

Note
Example is shown on the picture in the statement.


---

## 1201C (rating 1400)
**Title:** Maximum Median
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ integers, where $n$ is odd. You can make the following operation with it:
Choose one of the elements of the array (for example $a_i$) and increase it by $1$ (that is, replace it with $a_i + 1$).

You want to make the median of the array the largest possible using at most $k$ operations.
The median of the odd-sized array is the middle element after the array is sorted in non-decreasing order. For example, the median of the array $[1, 5, 2, 3, 5]$ is $3$.

Input
The first line contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$, $n$ is odd, $1 \le k \le 10^9$) — the number of elements in the array and the largest number of operations you can make.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).

Output
Print a single integer — the maximum possible median after the operations.

Note
In the first example, you can increase the second element twice. Than array will be $[1, 5, 5]$ and it's median is $5$.
In the second example, it is optimal to increase the second number and than increase third and fifth. This way the answer is $3$.
In the third example, you can make four operations: increase first, fourth, sixth, seventh element. This way the array will be $[5, 1, 2, 5, 3, 5, 5]$ and the median will be $5$.


---

## 1214A (rating 1400)
**Title:** Optimal Currency Exchange
*time limit: 1.5 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Andrew was very excited to participate in Olympiad of Metropolises. Days flew by quickly, and Andrew is already at the airport, ready to go home. He has $n$ rubles left, and would like to exchange them to euro and dollar bills. Andrew can mix dollar bills and euro bills in whatever way he wants. The price of one dollar is $d$ rubles, and one euro costs $e$ rubles.
Recall that there exist the following dollar bills: $1$, $2$, $5$, $10$, $20$, $50$, $100$, and the following euro bills — $5$, $10$, $20$, $50$, $100$, $200$ (note that, in this problem we do not consider the $500$ euro bill, it is hard to find such bills in the currency exchange points). Andrew can buy any combination of bills, and his goal is to minimize the total number of rubles he will have after the exchange.
Help him — write a program that given integers $n$, $e$ and $d$, finds the minimum number of rubles Andrew can get after buying dollar and euro bills.

Input
The first line of the input contains one integer $n$ ($1 \leq n \leq 10^8$) — the initial sum in rubles Andrew has.
The second line of the input contains one integer $d$ ($30 \leq d \leq 100$) — the price of one dollar in rubles.
The third line of the input contains integer $e$ ($30 \leq e \leq 100$) — the price of one euro in rubles.

Output
Output one integer — the minimum number of rubles Andrew can have after buying dollar and euro bills optimally.

Note
In the first example, we can buy just $1$ dollar because there is no $1$ euro bill.
In the second example, optimal exchange is to buy $5$ euro and $1$ dollar.
In the third example, optimal exchange is to buy $10$ dollars in one bill.


---

## 1215B (rating 1400)
**Title:** The Number of Products
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a sequence $a_1, a_2, \dots, a_n$ consisting of $n$ non-zero integers (i.e. $a_i \ne 0$).
You have to calculate two following values:
the number of pairs of indices $(l, r)$ $(l \le r)$ such that $a_l \cdot a_{l + 1} \dots a_{r - 1} \cdot a_r$ is negative;
the number of pairs of indices $(l, r)$ $(l \le r)$ such that $a_l \cdot a_{l + 1} \dots a_{r - 1} \cdot a_r$ is positive;

Input
The first line contains one integer $n$ $(1 \le n \le 2 \cdot 10^{5})$ — the number of elements in the sequence.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ $(-10^{9} \le a_i \le 10^{9}; a_i \neq 0)$ — the elements of the sequence.

Output
Print two integers — the number of subsegments with negative product and the number of subsegments with positive product, respectively.


---

## 1228B (rating 1400)
**Title:** Filling the Grid
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Suppose there is a $h \times w$ grid consisting of empty or full cells. Let's make some definitions:
$r_{i}$ is the number of consecutive full cells connected to the left side in the $i$-th row ($1 \le i \le h$). In particular, $r_i=0$ if the leftmost cell of the $i$-th row is empty.
$c_{j}$ is the number of consecutive full cells connected to the top end in the $j$-th column ($1 \le j \le w$). In particular, $c_j=0$ if the topmost cell of the $j$-th column is empty.

In other words, the $i$-th row starts exactly with $r_i$ full cells. Similarly, the $j$-th column starts exactly with $c_j$ full cells.
[img] These are the $r$ and $c$ values of some $3 \times 4$ grid. Black cells are full and white cells are empty. You have values of $r$ and $c$. Initially, all cells are empty. Find the number of ways to fill grid cells to satisfy values of $r$ and $c$. Since the answer can be very large, find the answer modulo $1000000007\,(10^{9} + 7)$. In other words, find the remainder after division of the answer by $1000000007\,(10^{9} + 7)$.

Input
The first line contains two integers $h$ and $w$ ($1 \le h, w \le 10^{3}$) — the height and width of the grid.
The second line contains $h$ integers $r_{1}, r_{2}, \ldots, r_{h}$ ($0 \le r_{i} \le w$) — the values of $r$.
The third line contains $w$ integers $c_{1}, c_{2}, \ldots, c_{w}$ ($0 \le c_{j} \le h$) — the values of $c$.

Output
Print the answer modulo $1000000007\,(10^{9} + 7)$.

Note
In the first example, this is the other possible case.
[img] In the second example, it's impossible to make a grid to satisfy such $r$, $c$ values.
In the third example, make sure to print answer modulo $(10^9 + 7)$.


---

## 1245C (rating 1400)
**Title:** Constanze's Machine
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Constanze is the smartest girl in her village but she has bad eyesight.
One day, she was able to invent an incredible machine! When you pronounce letters, the machine will inscribe them onto a piece of paper. For example, if you pronounce 'c', 'o', 'd', and 'e' in that order, then the machine will inscribe "code" onto the paper. Thanks to this machine, she can finally write messages without using her glasses.
However, her dumb friend Akko decided to play a prank on her. Akko tinkered with the machine so that if you pronounce 'w', it will inscribe "uu" instead of "w", and if you pronounce 'm', it will inscribe "nn" instead of "m"! Since Constanze had bad eyesight, she was not able to realize what Akko did.
The rest of the letters behave the same as before: if you pronounce any letter besides 'w' and 'm', the machine will just inscribe it onto a piece of paper.
The next day, I received a letter in my mailbox. I can't understand it so I think it's either just some gibberish from Akko, or Constanze made it using her machine. But since I know what Akko did, I can just list down all possible strings that Constanze's machine would have turned into the message I got and see if anything makes sense.
But I need to know how much paper I will need, and that's why I'm asking you for help. Tell me the number of strings that Constanze's machine would've turned into the message I got.
But since this number can be quite large, tell me instead its remainder when divided by $10^9+7$.
If there are no strings that Constanze's machine would've turned into the message I got, then print $0$.

Input
Input consists of a single line containing a string $s$ ($1 \leq |s| \leq 10^5$) — the received message. $s$ contains only lowercase Latin letters.

Output
Print a single integer — the number of strings that Constanze's machine would've turned into the message $s$, modulo $10^9+7$.

Note
For the first example, the candidate strings are the following: "ouuokarinn", "ouuokarim", "owokarim", and "owokarinn".
For the second example, there is only one: "banana".
For the third example, the candidate strings are the following: "nm", "mn" and "nnn".
For the last example, there are no candidate strings that the machine can turn into "amanda", since the machine won't inscribe 'm'.


---

## 1250A (rating 1400)
**Title:** Berstagram
*time limit: 3 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Polycarp recently signed up to a new social network Berstagram. He immediately published $n$ posts there. He assigned numbers from $1$ to $n$ to all posts and published them one by one. So, just after publishing Polycarp's news feed contained posts from $1$ to $n$ — the highest post had number $1$, the next one had number $2$, ..., the lowest post had number $n$.
After that he wrote down all likes from his friends. Likes were coming consecutively from the $1$-st one till the $m$-th one. You are given a sequence $a_1, a_2, \dots, a_m$ ($1 \le a_j \le n$), where $a_j$ is the post that received the $j$-th like.
News feed in Berstagram works in the following manner. Let's assume the $j$-th like was given to post $a_j$. If this post is not the highest (first) one then it changes its position with the one above. If $a_j$ is the highest post nothing changes.
For example, if $n=3$, $m=5$ and $a=[3,2,1,3,3]$, then Polycarp's news feed had the following states:
before the first like: $[1, 2, 3]$;
after the first like: $[1, 3, 2]$;
after the second like: $[1, 2, 3]$;
after the third like: $[1, 2, 3]$;
after the fourth like: $[1, 3, 2]$;
after the fifth like: $[3, 1, 2]$.

Polycarp wants to know the highest (minimum) and the lowest (maximum) positions for each post. Polycarp considers all moments of time, including the moment "before all likes".

Input
The first line contains two integer numbers $n$ and $m$ ($1 \le n \le 10^5$, $1 \le m \le 4 \cdot10^5$) — number of posts and number of likes.
The second line contains integers $a_1, a_2, \dots, a_m$ ($1 \le a_j \le n$), where $a_j$ is the post that received the $j$-th like.

Output
Print $n$ pairs of integer numbers. The $i$-th line should contain the highest (minimum) and the lowest (maximum) positions of the $i$-th post. You should take into account positions at all moments of time: before all likes, after each like and after all likes. Positions are numbered from $1$ (highest) to $n$ (lowest).


---

## 1251B (rating 1400)
**Title:** Binary Palindromes
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A palindrome is a string $t$ which reads the same backward as forward (formally, $t[i] = t[|t| + 1 - i]$ for all $i \in [1, |t|]$). Here $|t|$ denotes the length of a string $t$. For example, the strings 010, 1001 and 0 are palindromes.
You have $n$ binary strings $s_1, s_2, \dots, s_n$ (each $s_i$ consists of zeroes and/or ones). You can swap any pair of characters any number of times (possibly, zero). Characters can be either from the same string or from different strings — there are no restrictions.
Formally, in one move you:
choose four integer numbers $x, a, y, b$ such that $1 \le x, y \le n$ and $1 \le a \le |s_x|$ and $1 \le b \le |s_y|$ (where $x$ and $y$ are string indices and $a$ and $b$ are positions in strings $s_x$ and $s_y$ respectively),
swap (exchange) the characters $s_x[a]$ and $s_y[b]$.

What is the maximum number of strings you can make palindromic simultaneously?

Input
The first line contains single integer $Q$ ($1 \le Q \le 50$) — the number of test cases.
The first line on each test case contains single integer $n$ ($1 \le n \le 50$) — the number of binary strings you have.
Next $n$ lines contains binary strings $s_1, s_2, \dots, s_n$ — one per line. It's guaranteed that $1 \le |s_i| \le 50$ and all strings constist of zeroes and/or ones.

Output
Print $Q$ integers — one per test case. The $i$-th integer should be the maximum number of palindromic strings you can achieve simultaneously performing zero or more swaps on strings from the $i$-th test case.

Note
In the first test case, $s_1$ is palindrome, so the answer is $1$.
In the second test case you can't make all three strings palindromic at the same time, but you can make any pair of strings palindromic. For example, let's make $s_1 = \text{0110}$, $s_2 = \text{111111}$ and $s_3 = \text{010000}$.
In the third test case we can make both strings palindromic. For example, $s_1 = \text{11011}$ and $s_2 = \text{100001}$.
In the last test case $s_2$ is palindrome and you can make $s_1$ palindrome, for example, by swapping $s_1[2]$ and $s_1[3]$.


---

## 1253B (rating 1400)
**Title:** Silly Mistake
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The Central Company has an office with a sophisticated security system. There are $10^6$ employees, numbered from $1$ to $10^6$.
The security system logs entrances and departures. The entrance of the $i$-th employee is denoted by the integer $i$, while the departure of the $i$-th employee is denoted by the integer $-i$.
The company has some strict rules about access to its office:
An employee can enter the office at most once per day.
He obviously can't leave the office if he didn't enter it earlier that day.
In the beginning and at the end of every day, the office is empty (employees can't stay at night). It may also be empty at any moment of the day.

Any array of events satisfying these conditions is called a valid day.
Some examples of valid or invalid days:
$[1, 7, -7, 3, -1, -3]$ is a valid day ($1$ enters, $7$ enters, $7$ leaves, $3$ enters, $1$ leaves, $3$ leaves).
$[2, -2, 3, -3]$ is also a valid day.
$[2, 5, -5, 5, -5, -2]$ is not a valid day, because $5$ entered the office twice during the same day.
$[-4, 4]$ is not a valid day, because $4$ left the office without being in it.
$[4]$ is not a valid day, because $4$ entered the office and didn't leave it before the end of the day.

There are $n$ events $a_1, a_2, \ldots, a_n$, in the order they occurred. This array corresponds to one or more consecutive days. The system administrator erased the dates of events by mistake, but he didn't change the order of the events.
You must partition (to cut) the array $a$ of events into contiguous subarrays, which must represent non-empty valid days (or say that it's impossible). Each array element should belong to exactly one contiguous subarray of a partition. Each contiguous subarray of a partition should be a valid day.
For example, if $n=8$ and $a=[1, -1, 1, 2, -1, -2, 3, -3]$ then he can partition it into two contiguous subarrays which are valid days: $a = [1, -1~ \boldsymbol{|}~ 1, 2, -1, -2, 3, -3]$.
Help the administrator to partition the given array $a$ in the required way or report that it is impossible to do. Find any required partition, you should not minimize or maximize the number of parts.

Input
The first line contains a single integer $n$ ($1 \le n \le 10^5$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^6 \le a_i \le 10^6$ and $a_i \neq 0$).

Output
If there is no valid partition, print $-1$. Otherwise, print any valid partition in the following format:
On the first line print the number $d$ of days ($1 \le d \le n$).
On the second line, print $d$ integers $c_1, c_2, \ldots, c_d$ ($1 \le c_i \le n$ and $c_1 + c_2 + \ldots + c_d = n$), where $c_i$ is the number of events in the $i$-th day.

If there are many valid solutions, you can print any of them. You don't have to minimize nor maximize the number of days.

Note
In the first example, the whole array is a valid day.
In the second example, one possible valid solution is to split the array into $[1, -1]$ and $[1, 2, -1, -2, 3, -3]$ ($d = 2$ and $c = [2, 6]$). The only other valid solution would be to split the array into $[1, -1]$, $[1, 2, -1, -2]$ and $[3, -3]$ ($d = 3$ and $c = [2, 4, 2]$). Both solutions are accepted.
In the third and fourth examples, we can prove that there exists no valid solution. Please note that the array given in input is not guaranteed to represent a coherent set of events.


---

## 1256B (rating 1400)
**Title:** Minimize the Permutation
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation of length $n$. Recall that the permutation is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2, 3, 1, 5, 4]$ is a permutation, but $[1, 2, 2]$ is not a permutation ($2$ appears twice in the array) and $[1, 3, 4]$ is also not a permutation ($n=3$ but there is $4$ in the array).
You can perform at most $n-1$ operations with the given permutation (it is possible that you don't perform any operations at all). The $i$-th operation allows you to swap elements of the given permutation on positions $i$ and $i+1$. Each operation can be performed at most once. The operations can be performed in arbitrary order.
Your task is to find the lexicographically minimum possible permutation obtained by performing some of the given operations in some order.
You can see the definition of the lexicographical order in the notes section.
You have to answer $q$ independent test cases.
For example, let's consider the permutation $[5, 4, 1, 3, 2]$. The minimum possible permutation we can obtain is $[1, 5, 2, 4, 3]$ and we can do it in the following way:
perform the second operation (swap the second and the third elements) and obtain the permutation $[5, 1, 4, 3, 2]$;
perform the fourth operation (swap the fourth and the fifth elements) and obtain the permutation $[5, 1, 4, 2, 3]$;
perform the third operation (swap the third and the fourth elements) and obtain the permutation $[5, 1, 2, 4, 3]$.
perform the first operation (swap the first and the second elements) and obtain the permutation $[1, 5, 2, 4, 3]$;

Another example is $[1, 2, 4, 3]$. The minimum possible permutation we can obtain is $[1, 2, 3, 4]$ by performing the third operation (swap the third and the fourth elements).

Input
The first line of the input contains one integer $q$ ($1 \le q \le 100$) — the number of test cases. Then $q$ test cases follow.
The first line of the test case contains one integer $n$ ($1 \le n \le 100$) — the number of elements in the permutation.
The second line of the test case contains $n$ distinct integers from $1$ to $n$ — the given permutation.

Output
For each test case, print the answer on it — the lexicograhically minimum possible permutation obtained by performing some of the given operations in some order.

Note
Recall that the permutation $p$ of length $n$ is lexicographically less than the permutation $q$ of length $n$ if there is such index $i \le n$ that for all $j$ from $1$ to $i - 1$ the condition $p_j = q_j$ is satisfied, and $p_i \lt q_i$. For example:
$p = [1, 3, 5, 2, 4]$ is less than $q = [1, 3, 5, 4, 2]$ (such $i=4$ exists, that $p_i \lt q_i$ and for each $j \lt i$ holds $p_j = q_j$),
$p = [1, 2]$ is less than $q = [2, 1]$ (such $i=1$ exists, that $p_i \lt q_i$ and for each $j \lt i$ holds $p_j = q_j$).


---

## 1263B (rating 1400)
**Title:** PIN Codes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A PIN code is a string that consists of exactly $4$ digits. Examples of possible PIN codes: 7013, 0000 and 0990. Please note that the PIN code can begin with any digit, even with 0.
Polycarp has $n$ ($2 \le n \le 10$) bank cards, the PIN code of the $i$-th card is $p_i$.
Polycarp has recently read a recommendation that it is better to set different PIN codes on different cards. Thus he wants to change the minimal number of digits in the PIN codes of his cards so that all $n$ codes would become different.
Formally, in one step, Polycarp picks $i$-th card ($1 \le i \le n$), then in its PIN code $p_i$ selects one position (from $1$ to $4$), and changes the digit in this position to any other. He needs to change the minimum number of digits so that all PIN codes become different.
Polycarp quickly solved this problem. Can you solve it?

Input
The first line contains integer $t$ ($1 \le t \le 100$) — the number of test cases in the input. Then test cases follow.
The first line of each of $t$ test sets contains a single integer $n$ ($2 \le n \le 10$) — the number of Polycarp's bank cards. The next $n$ lines contain the PIN codes $p_1, p_2, \dots, p_n$ — one per line. The length of each of them is $4$. All PIN codes consist of digits only.

Output
Print the answers to $t$ test sets. The answer to each set should consist of a $n + 1$ lines
In the first line print $k$ — the least number of changes to make all PIN codes different. In the next $n$ lines output the changed PIN codes in the order corresponding to their appearance in the input. If there are several optimal answers, print any of them.


---

## 1263C (rating 1400)
**Title:** Everyone is a Winner!
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

On the well-known testing system MathForces, a draw of $n$ rating units is arranged. The rating will be distributed according to the following algorithm: if $k$ participants take part in this event, then the $n$ rating is evenly distributed between them and rounded to the nearest lower integer, At the end of the drawing, an unused rating may remain — it is not given to any of the participants.
For example, if $n = 5$ and $k = 3$, then each participant will recieve an $1$ rating unit, and also $2$ rating units will remain unused. If $n = 5$, and $k = 6$, then none of the participants will increase their rating.
Vasya participates in this rating draw but does not have information on the total number of participants in this event. Therefore, he wants to know what different values of the rating increment are possible to get as a result of this draw and asks you for help.
For example, if $n=5$, then the answer is equal to the sequence $0, 1, 2, 5$. Each of the sequence values (and only them) can be obtained as $\lfloor n/k \rfloor$ for some positive integer $k$ (where $\lfloor x \rfloor$ is the value of $x$ rounded down): $0 = \lfloor 5/7 \rfloor$, $1 = \lfloor 5/5 \rfloor$, $2 = \lfloor 5/2 \rfloor$, $5 = \lfloor 5/1 \rfloor$.
Write a program that, for a given $n$, finds a sequence of all possible rating increments.

Input
The first line contains integer number $t$ ($1 \le t \le 10$) — the number of test cases in the input. Then $t$ test cases follow.
Each line contains an integer $n$ ($1 \le n \le 10^9$) — the total number of the rating units being drawn.

Output
Output the answers for each of $t$ test cases. Each answer should be contained in two lines.
In the first line print a single integer $m$ — the number of different rating increment values that Vasya can get.
In the following line print $m$ integers in ascending order — the values of possible rating increments.


---

## 1266C (rating 1400)
**Title:** Diverse Matrix
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Let $a$ be a matrix of size $r \times c$ containing positive integers, not necessarily distinct. Rows of the matrix are numbered from $1$ to $r$, columns are numbered from $1$ to $c$. We can construct an array $b$ consisting of $r + c$ integers as follows: for each $i \in [1, r]$, let $b_i$ be the greatest common divisor of integers in the $i$-th row, and for each $j \in [1, c]$ let $b_{r+j}$ be the greatest common divisor of integers in the $j$-th column.
We call the matrix diverse if all $r + c$ numbers $b_k$ ($k \in [1, r + c]$) are pairwise distinct.
The magnitude of a matrix equals to the maximum of $b_k$.
For example, suppose we have the following matrix:
$\begin{pmatrix} 2 & 9 & 7\\ 4 & 144 & 84 \end{pmatrix}$ We construct the array $b$:
$b_1$ is the greatest common divisor of $2$, $9$, and $7$, that is $1$;
$b_2$ is the greatest common divisor of $4$, $144$, and $84$, that is $4$;
$b_3$ is the greatest common divisor of $2$ and $4$, that is $2$;
$b_4$ is the greatest common divisor of $9$ and $144$, that is $9$;
$b_5$ is the greatest common divisor of $7$ and $84$, that is $7$.

So $b = [1, 4, 2, 9, 7]$. All values in this array are distinct, so the matrix is diverse. The magnitude is equal to $9$.
For a given $r$ and $c$, find a diverse matrix that minimises the magnitude. If there are multiple solutions, you may output any of them. If there are no solutions, output a single integer $0$.

Input
The only line in the input contains two space separated integers $r$ and $c$ ($1 \leq r,c \leq 500$) — the number of rows and the number of columns of the matrix to be found.

Output
If there is no solution, output a single integer $0$.
Otherwise, output $r$ rows. The $i$-th of them should contain $c$ space-separated integers, the $j$-th of which is $a_{i,j}$ — the positive integer in the $i$-th row and $j$-th column of a diverse matrix minimizing the magnitude.
Furthermore, it must hold that $1 \leq a_{i,j} \leq 10^9$. It can be shown that if a solution exists, there is also a solution with this additional constraint (still having minimum possible magnitude).

Note
In the first example, the GCDs of rows are $b_1 = 4$ and $b_2 = 1$, and the GCDs of columns are $b_3 = 2$ and $b_4 = 3$. All GCDs are pairwise distinct and the maximum of them is $4$. Since the GCDs have to be distinct and at least $1$, it is clear that there are no diverse matrices of size $2 \times 2$ with magnitude smaller than $4$.
In the second example, no matter what $a_{1,1}$ is, $b_1 = b_2$ will always hold, so there are no diverse matrices.


---

## 1270C (rating 1400)
**Title:** Make Good
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's call an array $a_1, a_2, \dots, a_m$ of nonnegative integer numbers good if $a_1 + a_2 + \dots + a_m = 2\cdot(a_1 \oplus a_2 \oplus \dots \oplus a_m)$, where $\oplus$ denotes the bitwise XOR operation.
For example, array $[1, 2, 3, 6]$ is good, as $1 + 2 + 3 + 6 = 12 = 2\cdot 6 = 2\cdot (1\oplus 2 \oplus 3 \oplus 6)$. At the same time, array $[1, 2, 1, 3]$ isn't good, as $1 + 2 + 1 + 3 = 7 \neq 2\cdot 1 = 2\cdot(1\oplus 2 \oplus 1 \oplus 3)$.
You are given an array of length $n$: $a_1, a_2, \dots, a_n$. Append at most $3$ elements to it to make it good. Appended elements don't have to be different. It can be shown that the solution always exists under the given constraints. If there are different solutions, you are allowed to output any of them. Note that you don't have to minimize the number of added elements!. So, if an array is good already you are allowed to not append elements.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ $(1\le n \le 10^5)$ — the size of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0\le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output two lines.
In the first line, output a single integer $s$ ($0\le s\le 3$) — the number of elements you want to append.
In the second line, output $s$ integers $b_1, \dots, b_s$ ($0\le b_i \le 10^{18}$) — the elements you want to append to the array.
If there are different solutions, you are allowed to output any of them.

Note
In the first test case of the example, the sum of all numbers is $12$, and their $\oplus$ is $6$, so the condition is already satisfied.
In the second test case of the example, after adding $4, 4$, the array becomes $[8, 4, 4]$. The sum of numbers in it is $16$, $\oplus$ of numbers in it is $8$.


---

## 1276A (rating 1400)
**Title:** As Simple as One and Two
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a non-empty string $s=s_1s_2\dots s_n$, which consists only of lowercase Latin letters. Polycarp does not like a string if it contains at least one string "one" or at least one string "two" (or both at the same time) as a substring. In other words, Polycarp does not like the string $s$ if there is an integer $j$ ($1 \le j \le n-2$), that $s_{j}s_{j+1}s_{j+2}=$"one" or $s_{j}s_{j+1}s_{j+2}=$"two".
For example:
Polycarp does not like strings "oneee", "ontwow", "twone" and "oneonetwo" (they all have at least one substring "one" or "two"),
Polycarp likes strings "oonnee", "twwwo" and "twnoe" (they have no substrings "one" and "two").

Polycarp wants to select a certain set of indices (positions) and remove all letters on these positions. All removals are made at the same time.
For example, if the string looks like $s=$"onetwone", then if Polycarp selects two indices $3$ and $6$, then "onetwone" will be selected and the result is "ontwne".
What is the minimum number of indices (positions) that Polycarp needs to select to make the string liked? What should these positions be?

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the input. Next, the test cases are given.
Each test case consists of one non-empty string $s$. Its length does not exceed $1.5\cdot10^5$. The string $s$ consists only of lowercase Latin letters.
It is guaranteed that the sum of lengths of all lines for all input data in the test does not exceed $1.5\cdot10^6$.

Output
Print an answer for each test case in the input in order of their appearance.
The first line of each answer should contain $r$ ($0 \le r \le |s|$) — the required minimum number of positions to be removed, where $|s|$ is the length of the given line. The second line of each answer should contain $r$ different integers — the indices themselves for removal in any order. Indices are numbered from left to right from $1$ to the length of the string. If $r=0$, then the second line can be skipped (or you can print empty). If there are several answers, print any of them.

Note
In the first example, answers are:
"onetwone",
"testme" — Polycarp likes it, there is nothing to remove,
"oneoneone",
"twotwo".

In the second example, answers are:
"onetwonetwooneooonetwooo",
"two",
"one",
"twooooo",
"ttttwo",
"ttwwoo" — Polycarp likes it, there is nothing to remove,
"ooone",
"onnne" — Polycarp likes it, there is nothing to remove,
"oneeeee",
"oneeeeeeetwooooo".


---

## 1279C (rating 1400)
**Title:** Stack of Presents
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Santa has to send presents to the kids. He has a large stack of $n$ presents, numbered from $1$ to $n$; the topmost present has number $a_1$, the next present is $a_2$, and so on; the bottom present has number $a_n$. All numbers are distinct.
Santa has a list of $m$ distinct presents he has to send: $b_1$, $b_2$, ..., $b_m$. He will send them in the order they appear in the list.
To send a present, Santa has to find it in the stack by removing all presents above it, taking this present and returning all removed presents on top of the stack. So, if there are $k$ presents above the present Santa wants to send, it takes him $2k + 1$ seconds to do it. Fortunately, Santa can speed the whole process up — when he returns the presents to the stack, he may reorder them as he wishes (only those which were above the present he wanted to take; the presents below cannot be affected in any way).
What is the minimum time required to send all of the presents, provided that Santa knows the whole list of presents he has to send and reorders the presents optimally? Santa cannot change the order of presents or interact with the stack of presents in any other way.
Your program has to answer $t$ different test cases.

Input
The first line contains one integer $t$ ($1 \le t \le 100$) — the number of test cases.
Then the test cases follow, each represented by three lines.
The first line contains two integers $n$ and $m$ ($1 \le m \le n \le 10^5$) — the number of presents in the stack and the number of presents Santa wants to send, respectively.
The second line contains $n$ integers $a_1$, $a_2$, ..., $a_n$ ($1 \le a_i \le n$, all $a_i$ are unique) — the order of presents in the stack.
The third line contains $m$ integers $b_1$, $b_2$, ..., $b_m$ ($1 \le b_i \le n$, all $b_i$ are unique) — the ordered list of presents Santa has to send.
The sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print one integer — the minimum number of seconds which Santa has to spend sending presents, if he reorders the presents optimally each time he returns them into the stack.


---

## 1282B1 (rating 1400)
**Title:** K for the Price of One (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of this problem. The only difference is the constraint on $k$ — the number of gifts in the offer. In this version: $k=2$.
Vasya came to the store to buy goods for his friends for the New Year. It turned out that he was very lucky — today the offer "$k$ of goods for the price of one" is held in store. Remember, that in this problem $k=2$.
Using this offer, Vasya can buy exactly $k$ of any goods, paying only for the most expensive of them. Vasya decided to take this opportunity and buy as many goods as possible for his friends with the money he has.
More formally, for each good, its price is determined by $a_i$ — the number of coins it costs. Initially, Vasya has $p$ coins. He wants to buy the maximum number of goods. Vasya can perform one of the following operations as many times as necessary:
Vasya can buy one good with the index $i$ if he currently has enough coins (i.e $p \ge a_i$). After buying this good, the number of Vasya's coins will decrease by $a_i$, (i.e it becomes $p := p - a_i$).
Vasya can buy a good with the index $i$, and also choose exactly $k-1$ goods, the price of which does not exceed $a_i$, if he currently has enough coins (i.e $p \ge a_i$). Thus, he buys all these $k$ goods, and his number of coins decreases by $a_i$ (i.e it becomes $p := p - a_i$).

Please note that each good can be bought no more than once.
For example, if the store now has $n=5$ goods worth $a_1=2, a_2=4, a_3=3, a_4=5, a_5=7$, respectively, $k=2$, and Vasya has $6$ coins, then he can buy $3$ goods. A good with the index $1$ will be bought by Vasya without using the offer and he will pay $2$ coins. Goods with the indices $2$ and $3$ Vasya will buy using the offer and he will pay $4$ coins. It can be proved that Vasya can not buy more goods with six coins.
Help Vasya to find out the maximum number of goods he can buy.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
The next lines contain a description of $t$ test cases.
The first line of each test case contains three integers $n, p, k$ ($2 \le n \le 2 \cdot 10^5$, $1 \le p \le 2\cdot10^9$, $k=2$) — the number of goods in the store, the number of coins Vasya has and the number of goods that can be bought by the price of the most expensive of them.
The second line of each test case contains $n$ integers $a_i$ ($1 \le a_i \le 10^4$) — the prices of goods.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$. It is guaranteed that in this version of the problem $k=2$ for all test cases.

Output
For each test case in a separate line print one integer $m$ — the maximum number of goods that Vasya can buy.


---

## 1284B (rating 1400)
**Title:** New Year and Ascent Sequence
*time limit: 2 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

A sequence $a = [a_1, a_2, \ldots, a_l]$ of length $l$ has an ascent if there exists a pair of indices $(i, j)$ such that $1 \le i \lt j \le l$ and $a_i \lt a_j$. For example, the sequence $[0, 2, 0, 2, 0]$ has an ascent because of the pair $(1, 4)$, but the sequence $[4, 3, 3, 3, 1]$ doesn't have an ascent.
Let's call a concatenation of sequences $p$ and $q$ the sequence that is obtained by writing down sequences $p$ and $q$ one right after another without changing the order. For example, the concatenation of the $[0, 2, 0, 2, 0]$ and $[4, 3, 3, 3, 1]$ is the sequence $[0, 2, 0, 2, 0, 4, 3, 3, 3, 1]$. The concatenation of sequences $p$ and $q$ is denoted as $p+q$.
Gyeonggeun thinks that sequences with ascents bring luck. Therefore, he wants to make many such sequences for the new year. Gyeonggeun has $n$ sequences $s_1, s_2, \ldots, s_n$ which may have different lengths.
Gyeonggeun will consider all $n^2$ pairs of sequences $s_x$ and $s_y$ ($1 \le x, y \le n$), and will check if its concatenation $s_x + s_y$ has an ascent. Note that he may select the same sequence twice, and the order of selection matters.
Please count the number of pairs ($x, y$) of sequences $s_1, s_2, \ldots, s_n$ whose concatenation $s_x + s_y$ contains an ascent.

Input
The first line contains the number $n$ ($1 \le n \le 100\,000$) denoting the number of sequences.
The next $n$ lines contain the number $l_i$ ($1 \le l_i$) denoting the length of $s_i$, followed by $l_i$ integers $s_{i, 1}, s_{i, 2}, \ldots, s_{i, l_i}$ ($0 \le s_{i, j} \le 10^6$) denoting the sequence $s_i$.
It is guaranteed that the sum of all $l_i$ does not exceed $100\,000$.

Output
Print a single integer, the number of pairs of sequences whose concatenation has an ascent.

Note
For the first example, the following $9$ arrays have an ascent: $[1, 2], [1, 2], [1, 3], [1, 3], [1, 4], [1, 4], [2, 3], [2, 4], [3, 4]$. Arrays with the same contents are counted as their occurences.


---

## 1285C (rating 1400)
**Title:** Fadi and LCM
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Today, Osama gave Fadi an integer $X$, and Fadi was wondering about the minimum possible value of $max(a, b)$ such that $LCM(a, b)$ equals $X$. Both $a$ and $b$ should be positive integers.
$LCM(a, b)$ is the smallest positive integer that is divisible by both $a$ and $b$. For example, $LCM(6, 8) = 24$, $LCM(4, 12) = 12$, $LCM(2, 3) = 6$.
Of course, Fadi immediately knew the answer. Can you be just like Fadi and find any such pair?

Input
The first and only line contains an integer $X$ ($1 \le X \le 10^{12}$).

Output
Print two positive integers, $a$ and $b$, such that the value of $max(a, b)$ is minimum possible and $LCM(a, b)$ equals $X$. If there are several possible such pairs, you can print any.


---

## 1292A (rating 1400)
**Title:** NEKO's Maze Game
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

3R2 as DJ Mashiro - Happiness Breeze

Ice - DJ Mashiro is dead or alive

NEKO#ΦωΦ has just got a new maze game on her PC!
The game's main puzzle is a maze, in the forms of a $2 \times n$ rectangle grid. NEKO's task is to lead a Nekomimi girl from cell $(1, 1)$ to the gate at $(2, n)$ and escape the maze. The girl can only move between cells sharing a common side.
However, at some moments during the game, some cells may change their state: either from normal ground to lava (which forbids movement into that cell), or vice versa (which makes that cell passable again). Initially all cells are of the ground type.
After hours of streaming, NEKO finally figured out there are only $q$ such moments: the $i$-th moment toggles the state of cell $(r_i, c_i)$ (either from ground to lava or vice versa).
Knowing this, NEKO wonders, after each of the $q$ moments, whether it is still possible to move from cell $(1, 1)$ to cell $(2, n)$ without going through any lava cells.
Although NEKO is a great streamer and gamer, she still can't get through quizzes and problems requiring large amount of Brain Power. Can you help her?

Input
The first line contains integers $n$, $q$ ($2 \le n \le 10^5$, $1 \le q \le 10^5$).
The $i$-th of $q$ following lines contains two integers $r_i$, $c_i$ ($1 \le r_i \le 2$, $1 \le c_i \le n$), denoting the coordinates of the cell to be flipped at the $i$-th moment.
It is guaranteed that cells $(1, 1)$ and $(2, n)$ never appear in the query list.

Output
For each moment, if it is possible to travel from cell $(1, 1)$ to cell $(2, n)$, print "Yes", otherwise print "No". There should be exactly $q$ answers, one after every update.
You can print the words in any case (either lowercase, uppercase or mixed).

Note
We'll crack down the example test here:
After the first query, the girl still able to reach the goal. One of the shortest path ways should be: $(1,1) \to (1,2) \to (1,3) \to (1,4) \to (1,5) \to (2,5)$.
After the second query, it's impossible to move to the goal, since the farthest cell she could reach is $(1, 3)$.
After the fourth query, the $(2, 3)$ is not blocked, but now all the $4$-th column is blocked, so she still can't reach the goal.
After the fifth query, the column barrier has been lifted, thus she can go to the final goal again.


---

## 1303B (rating 1400)
**Title:** National Project
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Your company was appointed to lay new asphalt on the highway of length $n$. You know that every day you can either repair one unit of the highway (lay new asphalt over one unit of the highway) or skip repairing.
Skipping the repair is necessary because of the climate. The climate in your region is periodical: there are $g$ days when the weather is good and if you lay new asphalt these days it becomes high-quality pavement; after that, the weather during the next $b$ days is bad, and if you lay new asphalt these days it becomes low-quality pavement; again $g$ good days, $b$ bad days and so on.
You can be sure that you start repairing at the start of a good season, in other words, days $1, 2, \dots, g$ are good.
You don't really care about the quality of the highway, you just want to make sure that at least half of the highway will have high-quality pavement. For example, if the $n = 5$ then at least $3$ units of the highway should have high quality; if $n = 4$ then at least $2$ units should have high quality.
What is the minimum number of days is needed to finish the repair of the whole highway?

Input
The first line contains a single integer $T$ ($1 \le T \le 10^4$) — the number of test cases.
Next $T$ lines contain test cases — one per line. Each line contains three integers $n$, $g$ and $b$ ($1 \le n, g, b \le 10^9$) — the length of the highway and the number of good and bad days respectively.

Output
Print $T$ integers — one per test case. For each test case, print the minimum number of days required to repair the whole highway if at least half of it should have high quality.

Note
In the first test case, you can just lay new asphalt each day, since days $1, 3, 5$ are good.
In the second test case, you can also lay new asphalt each day, since days $1$-$8$ are good.


---

## 1312C (rating 1400)
**Title:** Adding Powers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Suppose you are performing the following algorithm. There is an array $v_1, v_2, \dots, v_n$ filled with zeroes at start. The following operation is applied to the array several times — at $i$-th step ($0$-indexed) you can:
either choose position $pos$ ($1 \le pos \le n$) and increase $v_{pos}$ by $k^i$;
or not choose any position and skip this step.

You can choose how the algorithm would behave on each step and when to stop it. The question is: can you make array $v$ equal to the given array $a$ ($v_j = a_j$ for each $j$) after some step?

Input
The first line contains one integer $T$ ($1 \le T \le 1000$) — the number of test cases. Next $2T$ lines contain test cases — two lines per test case.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 30$, $2 \le k \le 100$) — the size of arrays $v$ and $a$ and value $k$ used in the algorithm.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^{16}$) — the array you'd like to achieve.

Output
For each test case print YES (case insensitive) if you can achieve the array $a$ after some step or NO (case insensitive) otherwise.

Note
In the first test case, you can stop the algorithm before the $0$-th step, or don't choose any position several times and stop the algorithm.
In the second test case, you can add $k^0$ to $v_1$ and stop the algorithm.
In the third test case, you can't make two $1$ in the array $v$.
In the fifth test case, you can skip $9^0$ and $9^1$, then add $9^2$ and $9^3$ to $v_3$, skip $9^4$ and finally, add $9^5$ to $v_2$.


---

## 1316B (rating 1400)
**Title:** String Modification
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vasya has a string $s$ of length $n$. He decides to make the following modification to the string:
Pick an integer $k$, ($1 \leq k \leq n$).
For $i$ from $1$ to $n-k+1$, reverse the substring $s[i:i+k-1]$ of $s$. For example, if string $s$ is qwer and $k = 2$, below is the series of transformations the string goes through: qwer (original string)
wqer (after reversing the first substring of length $2$)
weqr (after reversing the second substring of length $2$)
werq (after reversing the last substring of length $2$)

Hence, the resulting string after modifying $s$ with $k = 2$ is werq.

Vasya wants to choose a $k$ such that the string obtained after the above-mentioned modification is lexicographically smallest possible among all choices of $k$. Among all such $k$, he wants to choose the smallest one. Since he is busy attending Felicity 2020, he asks for your help.
A string $a$ is lexicographically smaller than a string $b$ if and only if one of the following holds:
$a$ is a prefix of $b$, but $a \ne b$;
in the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

Input
Each test contains multiple test cases.
The first line contains the number of test cases $t$ ($1 \le t \le 5000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 5000$) — the length of the string $s$.
The second line of each test case contains the string $s$ of $n$ lowercase latin letters.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5000$.

Output
For each testcase output two lines:
In the first line output the lexicographically smallest string $s'$ achievable after the above-mentioned modification.
In the second line output the appropriate value of $k$ ($1 \leq k \leq n$) that you chose for performing the modification. If there are multiple values of $k$ that give the lexicographically smallest string, output the smallest value of $k$ among them.

Note
In the first testcase of the first sample, the string modification results for the sample abab are as follows :
for $k = 1$ : abab
for $k = 2$ : baba
for $k = 3$ : abab
for $k = 4$ : babaThe lexicographically smallest string achievable through modification is abab for $k = 1$ and $3$. Smallest value of $k$ needed to achieve is hence $1$.


---

## 1320A (rating 1400)
**Title:** Journey Planning
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Tanya wants to go on a journey across the cities of Berland. There are $n$ cities situated along the main railroad line of Berland, and these cities are numbered from $1$ to $n$.
Tanya plans her journey as follows. First of all, she will choose some city $c_1$ to start her journey. She will visit it, and after that go to some other city $c_2 \gt c_1$, then to some other city $c_3 \gt c_2$, and so on, until she chooses to end her journey in some city $c_k \gt c_{k - 1}$. So, the sequence of visited cities $[c_1, c_2, \dots, c_k]$ should be strictly increasing.
There are some additional constraints on the sequence of cities Tanya visits. Each city $i$ has a beauty value $b_i$ associated with it. If there is only one city in Tanya's journey, these beauty values imply no additional constraints. But if there are multiple cities in the sequence, then for any pair of adjacent cities $c_i$ and $c_{i + 1}$, the condition $c_{i + 1} - c_i = b_{c_{i + 1}} - b_{c_i}$ must hold.
For example, if $n = 8$ and $b = [3, 4, 4, 6, 6, 7, 8, 9]$, there are several three possible ways to plan a journey:
$c = [1, 2, 4]$;
$c = [3, 5, 6, 8]$;
$c = [7]$ (a journey consisting of one city is also valid).

There are some additional ways to plan a journey that are not listed above.
Tanya wants her journey to be as beautiful as possible. The beauty value of the whole journey is the sum of beauty values over all visited cities. Can you help her to choose the optimal plan, that is, to maximize the beauty value of the journey?

Input
The first line contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of cities in Berland.
The second line contains $n$ integers $b_1$, $b_2$, ..., $b_n$ ($1 \le b_i \le 4 \cdot 10^5$), where $b_i$ is the beauty value of the $i$-th city.

Output
Print one integer — the maximum beauty of a journey Tanya can choose.

Note
The optimal journey plan in the first example is $c = [2, 4, 5]$.
The optimal journey plan in the second example is $c = [1]$.
The optimal journey plan in the third example is $c = [3, 6]$.


---

## 1324D (rating 1400)
**Title:** Pair of Topics
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The next lecture in a high school requires two topics to be discussed. The $i$-th topic is interesting by $a_i$ units for the teacher and by $b_i$ units for the students.
The pair of topics $i$ and $j$ ($i \lt j$) is called good if $a_i + a_j \gt b_i + b_j$ (i.e. it is more interesting for the teacher).
Your task is to find the number of good pairs of topics.

Input
The first line of the input contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of topics.
The second line of the input contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the interestingness of the $i$-th topic for the teacher.
The third line of the input contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^9$), where $b_i$ is the interestingness of the $i$-th topic for the students.

Output
Print one integer — the number of good pairs of topic.


---

## 1330B (rating 1400)
**Title:** Dreamoon Likes Permutations
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The sequence of $m$ integers is called the permutation if it contains all integers from $1$ to $m$ exactly once. The number $m$ is called the length of the permutation.
Dreamoon has two permutations $p_1$ and $p_2$ of non-zero lengths $l_1$ and $l_2$.
Now Dreamoon concatenates these two permutations into another sequence $a$ of length $l_1 + l_2$. First $l_1$ elements of $a$ is the permutation $p_1$ and next $l_2$ elements of $a$ is the permutation $p_2$.
You are given the sequence $a$, and you need to find two permutations $p_1$ and $p_2$. If there are several possible ways to restore them, you should find all of them. (Note that it is also possible that there will be no ways.)

Input
The first line contains an integer $t$ ($1 \le t \le 10\,000$) denoting the number of test cases in the input.
Each test case contains two lines. The first line contains one integer $n$ ($2 \leq n \leq 200\,000$): the length of $a$. The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq n-1$).
The total sum of $n$ is less than $200\,000$.

Output
For each test case, the first line of output should contain one integer $k$: the number of ways to divide $a$ into permutations $p_1$ and $p_2$.
Each of the next $k$ lines should contain two integers $l_1$ and $l_2$ ($1 \leq l_1, l_2 \leq n, l_1 + l_2 = n$), denoting, that it is possible to divide $a$ into two permutations of length $l_1$ and $l_2$ ($p_1$ is the first $l_1$ elements of $a$, and $p_2$ is the last $l_2$ elements of $a$). You can print solutions in any order.

Note
In the first example, two possible ways to divide $a$ into permutations are $\{1\} + \{4, 3, 2, 1\}$ and $\{1,4,3,2\} + \{1\}$.
In the second example, the only way to divide $a$ into permutations is $\{2,4,1,3\} + \{2,1\}$.
In the third example, there are no possible ways.


---

## 1332B (rating 1400)
**Title:** Composite Coloring
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

A positive integer is called composite if it can be represented as a product of two positive integers, both greater than $1$. For example, the following numbers are composite: $6$, $4$, $120$, $27$. The following numbers aren't: $1$, $2$, $3$, $17$, $97$.
Alice is given a sequence of $n$ composite numbers $a_1,a_2,\ldots,a_n$.
She wants to choose an integer $m \le 11$ and color each element one of $m$ colors from $1$ to $m$ so that:
for each color from $1$ to $m$ there is at least one element of this color;
each element is colored and colored exactly one color;
the greatest common divisor of any two elements that are colored the same color is greater than $1$, i.e. $\gcd(a_i, a_j) \gt 1$ for each pair $i, j$ if these elements are colored the same color.

Note that equal elements can be colored different colors — you just have to choose one of $m$ colors for each of the indices from $1$ to $n$.
Alice showed already that if all $a_i \le 1000$ then she can always solve the task by choosing some $m \le 11$.
Help Alice to find the required coloring. Note that you don't have to minimize or maximize the number of colors, you just have to find the solution with some $m$ from $1$ to $11$.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. Then the descriptions of the test cases follow.
The first line of the test case contains a single integer $n$ ($1 \le n \le 1000$) — the amount of numbers in a sequence $a$.
The second line of the test case contains $n$ composite integers $a_1,a_2,\ldots,a_n$ ($4 \le a_i \le 1000$).
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $10^4$.

Output
For each test case print $2$ lines. The first line should contain a single integer $m$ ($1 \le m \le 11$) — the number of used colors. Consider colors to be numbered from $1$ to $m$. The second line should contain any coloring that satisfies the above conditions. Print $n$ integers $c_1, c_2, \dots, c_n$ ($1 \le c_i \le m$), where $c_i$ is the color of the $i$-th element. If there are multiple solutions then you can print any of them. Note that you don't have to minimize or maximize the number of colors, you just have to find the solution with some $m$ from $1$ to $11$.
Remember that each color from $1$ to $m$ should be used at least once. Any two elements of the same color should not be coprime (i.e. their GCD should be greater than $1$).

Note
In the first test case, $\gcd(6,10)=2$, $\gcd(6,15)=3$ and $\gcd(10,15)=5$. Therefore, it's valid to color all elements the same color. Note that there are other colorings which satisfy Alice's requirement in this test case.
In the second test case there is only one element of each color, so the coloring definitely satisfies Alice's requirement.


---

## 1346B (rating 1400)
**Title:** Boot Camp
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Berland State University (BSU) is conducting a programming boot camp. The boot camp will last for $n$ days, and the BSU lecturers are planning to give some number of lectures during these days.
Some days of the boot camp are already planned as excursion days, and no lectures should be held during these days. To make sure the participants don't get too tired of learning to program, the number of lectures for each day should not exceed $k_1$, and the number of lectures for each pair of consecutive days should not exceed $k_2$.
Can you calculate the maximum number of lectures that can be conducted during the boot camp? Formally, find the maximum integer $m$ such that it is possible to choose $n$ non-negative integers $c_1$, $c_2$, ..., $c_n$ (where $c_i$ is the number of lectures held during day $i$) so that:
$c_1 + c_2 + \dots + c_n = m$;
for each excursion day $d$, $c_d = 0$;
for each day $i$, $c_i \le k_1$;
for each pair of consecutive days $(i, i + 1)$, $c_i + c_{i + 1} \le k_2$.

Note that there might be some non-excursion days without lectures (i. e., it is possible that $c_i = 0$ even if $i$ is not an excursion day).

Input
The first line contains one integer $t$ ($1 \le t \le 50$) — the number of testcases.
Then the testcases follow, each consists of two lines. The first line contains three integers $n$, $k_1$, $k_2$ ($1 \le n \le 5000$; $1 \le k_1 \le k_2 \le 200\,000$).
The second line contains one string $s$ consisting of exactly $n$ characters, each character is either 0 or 1. If $s_i = 0$, then day $i$ is an excursion day (so there should be no lectures during that day); if $s_i = 1$, then day $i$ is not an excursion day.

Output
For each test case, print one integer — the maximum possible value of $m$ (the number of lectures that can be conducted).


---

## 1348B (rating 1400)
**Title:** Phoenix and Beauty
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Phoenix loves beautiful arrays. An array is beautiful if all its subarrays of length $k$ have the same sum. A subarray of an array is any sequence of consecutive elements.
Phoenix currently has an array $a$ of length $n$. He wants to insert some number of integers, possibly zero, into his array such that it becomes beautiful. The inserted integers must be between $1$ and $n$ inclusive. Integers may be inserted anywhere (even before the first or after the last element), and he is not trying to minimize the number of inserted integers.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \le t \le 50$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 100$).
The second line of each test case contains $n$ space-separated integers ($1 \le a_i \le n$) — the array that Phoenix currently has. This array may or may not be already beautiful.

Output
For each test case, if it is impossible to create a beautiful array, print -1. Otherwise, print two lines.
The first line should contain the length of the beautiful array $m$ ($n \le m \le 10^4$). You don't need to minimize $m$.
The second line should contain $m$ space-separated integers ($1 \le b_i \le n$) — a beautiful array that Phoenix can obtain after inserting some, possibly zero, integers into his array $a$. You may print integers that weren't originally in array $a$.
If there are multiple solutions, print any. It's guaranteed that if we can make array $a$ beautiful, we can always make it with resulting length no more than $10^4$.

Note
In the first test case, we can make array $a$ beautiful by inserting the integer $1$ at index $3$ (in between the two existing $2$s). Now, all subarrays of length $k=2$ have the same sum $3$. There exists many other possible solutions, for example:
$2, 1, 2, 1, 2, 1$
$1, 2, 1, 2, 1, 2$

In the second test case, the array is already beautiful: all subarrays of length $k=3$ have the same sum $5$.
In the third test case, it can be shown that we cannot insert numbers to make array $a$ beautiful.
In the fourth test case, the array $b$ shown is beautiful and all subarrays of length $k=4$ have the same sum $10$. There exist other solutions also.


---

## 1350B (rating 1400)
**Title:** Orac and Models
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ models in the shop numbered from $1$ to $n$, with sizes $s_1, s_2, \ldots, s_n$.
Orac will buy some of the models and will arrange them in the order of increasing numbers (i.e. indices, but not sizes).
Orac thinks that the obtained arrangement is beatiful, if for any two adjacent models with indices $i_j$ and $i_{j+1}$ (note that $i_j \lt i_{j+1}$, because Orac arranged them properly), $i_{j+1}$ is divisible by $i_j$ and $s_{i_j} \lt s_{i_{j+1}}$.
For example, for $6$ models with sizes $\{3, 6, 7, 7, 7, 7\}$, he can buy models with indices $1$, $2$, and $6$, and the obtained arrangement will be beautiful. Also, note that the arrangement with exactly one model is also considered beautiful.
Orac wants to know the maximum number of models that he can buy, and he may ask you these queries many times.

Input
The first line contains one integer $t\ (1 \le t\le 100)$: the number of queries.
Each query contains two lines. The first line contains one integer $n\ (1\le n\le 100\,000)$: the number of models in the shop, and the second line contains $n$ integers $s_1,\dots,s_n\ (1\le s_i\le 10^9)$: the sizes of models.
It is guaranteed that the total sum of $n$ is at most $100\,000$.

Output
Print $t$ lines, the $i$-th of them should contain the maximum number of models that Orac can buy for the $i$-th query.

Note
In the first query, for example, Orac can buy models with indices $2$ and $4$, the arrangement will be beautiful because $4$ is divisible by $2$ and $6$ is more than $3$. By enumerating, we can easily find that there are no beautiful arrangements with more than two models.
In the second query, Orac can buy models with indices $1$, $3$, and $6$. By enumerating, we can easily find that there are no beautiful arrangements with more than three models.
In the third query, there are no beautiful arrangements with more than one model.


---

## 1351C (rating 1400)
**Title:** Skier
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Skier rides on a snowy field. Its movements can be described by a string of characters 'S', 'N', 'W', 'E' (which correspond to $1$ meter movement in the south, north, west or east direction respectively).
It is known that if he moves along a previously unvisited segment of a path (i.e. this segment of the path is visited the first time), then the time of such movement is $5$ seconds. If he rolls along previously visited segment of a path (i.e., this segment of the path has been covered by his path before), then it takes $1$ second.
Find the skier's time to roll all the path.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the input. Then $t$ test cases follow.
Each set is given by one nonempty string of the characters 'S', 'N', 'W', 'E'. The length of the string does not exceed $10^5$ characters.
The sum of the lengths of $t$ given lines over all test cases in the input does not exceed $10^5$.

Output
For each test case, print the desired path time in seconds.


---

## 1354C1 (rating 1400)
**Title:** Simple Polygon Embedding
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The statement of this problem is the same as the statement of problem C2. The only difference is that, in problem C1, $n$ is always even, and in C2, $n$ is always odd.
You are given a regular polygon with $2 \cdot n$ vertices (it's convex and has equal sides and equal angles) and all its sides have length $1$. Let's name it as $2n$-gon.
Your task is to find the square of the minimum size such that you can embed $2n$-gon in the square. Embedding $2n$-gon in the square means that you need to place $2n$-gon in the square in such way that each point which lies inside or on a border of $2n$-gon should also lie inside or on a border of the square.
You can rotate $2n$-gon and/or the square.

Input
The first line contains a single integer $T$ ($1 \le T \le 200$) — the number of test cases.
Next $T$ lines contain descriptions of test cases — one per line. Each line contains single even integer $n$ ($2 \le n \le 200$). Don't forget you need to embed $2n$-gon, not an $n$-gon.

Output
Print $T$ real numbers — one per test case. For each test case, print the minimum length of a side of the square $2n$-gon can be embedded in. Your answer will be considered correct if its absolute or relative error doesn't exceed $10^{-6}$.


---

## 1355D (rating 1400)
**Title:** Game With Array
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Petya and Vasya are competing with each other in a new interesting game as they always do.
At the beginning of the game Petya has to come up with an array of $N$ positive integers. Sum of all elements in his array should be equal to $S$. Then Petya has to select an integer $K$ such that $0 \leq K \leq S$.
In order to win, Vasya has to find a non-empty subarray in Petya's array such that the sum of all selected elements equals to either $K$ or $S - K$. Otherwise Vasya loses.
You are given integers $N$ and $S$. You should determine if Petya can win, considering Vasya plays optimally. If Petya can win, help him to do that.

Input
The first line contains two integers $N$ and $S$ ($1 \leq N \leq S \leq 10^{6}$) — the required length of the array and the required sum of its elements.

Output
If Petya can win, print "YES" (without quotes) in the first line. Then print Petya's array in the second line. The array should contain $N$ positive integers with sum equal to $S$. In the third line print $K$. If there are many correct answers, you can print any of them.
If Petya can't win, print "NO" (without quotes).
You can print each letter in any register (lowercase or uppercase).


---

## 1362C (rating 1400)
**Title:** Johnny and Another Rating Drop
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The last contest held on Johnny's favorite competitive programming platform has been received rather positively. However, Johnny's rating has dropped again! He thinks that the presented tasks are lovely, but don't show the truth about competitors' skills.
The boy is now looking at the ratings of consecutive participants written in a binary system. He thinks that the more such ratings differ, the more unfair is that such people are next to each other. He defines the difference between two numbers as the number of bit positions, where one number has zero, and another has one (we suppose that numbers are padded with leading zeros to the same length). For example, the difference of $5 = 101_2$ and $14 = 1110_2$ equals to $3$, since $0101$ and $1110$ differ in $3$ positions. Johnny defines the unfairness of the contest as the sum of such differences counted for neighboring participants.
Johnny has just sent you the rating sequence and wants you to find the unfairness of the competition. You have noticed that you've got a sequence of consecutive integers from $0$ to $n$. That's strange, but the boy stubbornly says that everything is right. So help him and find the desired unfairness for received numbers.

Input
The input consists of multiple test cases. The first line contains one integer $t$ ($1 \leq t \leq 10\,000$) — the number of test cases. The following $t$ lines contain a description of test cases.
The first and only line in each test case contains a single integer $n$ ($1 \leq n \leq 10^{18})$.

Output
Output $t$ lines. For each test case, you should output a single line with one integer — the unfairness of the contest if the rating sequence equals to $0$, $1$, ..., $n - 1$, $n$.

Note
For $n = 5$ we calculate unfairness of the following sequence (numbers from $0$ to $5$ written in binary with extra leading zeroes, so they all have the same length):
$000$
$001$
$010$
$011$
$100$
$101$

The differences are equal to $1$, $2$, $1$, $3$, $1$ respectively, so unfairness is equal to $1 + 2 + 1 + 3 + 1 = 8$.


---

## 1363B (rating 1400)
**Title:** Subsequence Hate
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Shubham has a binary string $s$. A binary string is a string containing only characters "0" and "1".
He can perform the following operation on the string any amount of times:
Select an index of the string, and flip the character at that index. This means, if the character was "0", it becomes "1", and vice versa.

A string is called good if it does not contain "010" or "101" as a subsequence — for instance, "1001" contains "101" as a subsequence, hence it is not a good string, while "1000" doesn't contain neither "010" nor "101" as subsequences, so it is a good string.
What is the minimum number of operations he will have to perform, so that the string becomes good? It can be shown that with these operations we can make any string good.
A string $a$ is a subsequence of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) characters.

Input
The first line of the input contains a single integer $t$ $(1\le t \le 100)$ — the number of test cases.
Each of the next $t$ lines contains a binary string $s$ $(1 \le |s| \le 1000)$.

Output
For every string, output the minimum number of operations required to make it good.

Note
In test cases $1$, $2$, $5$, $6$ no operations are required since they are already good strings.
For the $3$rd test case: "001" can be achieved by flipping the first character — and is one of the possible ways to get a good string.
For the $4$th test case: "000" can be achieved by flipping the second character — and is one of the possible ways to get a good string.
For the $7$th test case: "000000" can be achieved by flipping the third and fourth characters — and is one of the possible ways to get a good string.


---

## 1365C (rating 1400)
**Title:** Rotation Matching
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

After the mysterious disappearance of Ashish, his two favourite disciples Ishika and Hriday, were each left with one half of a secret message. These messages can each be represented by a permutation of size $n$. Let's call them $a$ and $b$.
Note that a permutation of $n$ elements is a sequence of numbers $a_1, a_2, \ldots, a_n$, in which every number from $1$ to $n$ appears exactly once.
The message can be decoded by an arrangement of sequence $a$ and $b$, such that the number of matching pairs of elements between them is maximum. A pair of elements $a_i$ and $b_j$ is said to match if:
$i = j$, that is, they are at the same index.
$a_i = b_j$

His two disciples are allowed to perform the following operation any number of times:
choose a number $k$ and cyclically shift one of the permutations to the left or right $k$ times.

A single cyclic shift to the left on any permutation $c$ is an operation that sets $c_1:=c_2, c_2:=c_3, \ldots, c_n:=c_1$ simultaneously. Likewise, a single cyclic shift to the right on any permutation $c$ is an operation that sets $c_1:=c_n, c_2:=c_1, \ldots, c_n:=c_{n-1}$ simultaneously.
Help Ishika and Hriday find the maximum number of pairs of elements that match after performing the operation any (possibly zero) number of times.

Input
The first line of the input contains a single integer $n$ $(1 \le n \le 2 \cdot 10^5)$ — the size of the arrays.
The second line contains $n$ integers $a_1$, $a_2$, ..., $a_n$ $(1 \le a_i \le n)$ — the elements of the first permutation.
The third line contains $n$ integers $b_1$, $b_2$, ..., $b_n$ $(1 \le b_i \le n)$ — the elements of the second permutation.

Output
Print the maximum number of matching pairs of elements after performing the above operations some (possibly zero) times.

Note
For the first case: $b$ can be shifted to the right by $k = 1$. The resulting permutations will be $\{1, 2, 3, 4, 5\}$ and $\{1, 2, 3, 4, 5\}$.
For the second case: The operation is not required. For all possible rotations of $a$ and $b$, the number of matching pairs won't exceed $1$.
For the third case: $b$ can be shifted to the left by $k = 1$. The resulting permutations will be $\{1, 3, 2, 4\}$ and $\{2, 3, 1, 4\}$. Positions $2$ and $4$ have matching pairs of elements. For all possible rotations of $a$ and $b$, the number of matching pairs won't exceed $2$.


---

## 1369C (rating 1400)
**Title:** RationalLee
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Lee just became Master in Codeforces, and so, he went out to buy some gifts for his friends. He bought $n$ integers, now it's time to distribute them between his friends rationally...
Lee has $n$ integers $a_1, a_2, \ldots, a_n$ in his backpack and he has $k$ friends. Lee would like to distribute all integers in his backpack between his friends, such that the $i$-th friend will get exactly $w_i$ integers and each integer will be handed over to exactly one friend.
Let's define the happiness of a friend as the sum of the maximum and the minimum integer he'll get.
Lee would like to make his friends as happy as possible, in other words, he'd like to maximize the sum of friends' happiness. Now he asks you to calculate the maximum sum of friends' happiness.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Next $3t$ lines contain test cases — one per three lines.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5$; $1 \le k \le n$) — the number of integers Lee has and the number of Lee's friends.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^9 \le a_i \le 10^9$) — the integers Lee has.
The third line contains $k$ integers $w_1, w_2, \ldots, w_k$ ($1 \le w_i \le n$; $w_1 + w_2 + \ldots + w_k = n$) — the number of integers Lee wants to give to each friend.
It's guaranteed that the sum of $n$ over test cases is less than or equal to $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum sum of happiness Lee can achieve.

Note
In the first test case, Lee should give the greatest integer to the first friend (his happiness will be $17 + 17$) and remaining integers to the second friend (his happiness will be $13 + 1$).
In the second test case, Lee should give $\{10, 10, 11\}$ to the first friend and to the second friend, so the total happiness will be equal to $(11 + 10) + (11 + 10)$
In the third test case, Lee has four friends and four integers, it doesn't matter how he distributes the integers between his friends.


---

## 1370C (rating 1400)
**Title:** Number Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ashishgup and FastestFinger play a game.
They start with a number $n$ and play in turns. In each turn, a player can make any one of the following moves:
Divide $n$ by any of its odd divisors greater than $1$.
Subtract $1$ from $n$ if $n$ is greater than $1$.

Divisors of a number include the number itself.
The player who is unable to make a move loses the game.
Ashishgup moves first. Determine the winner of the game if both of them play optimally.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 100$) — the number of test cases. The description of the test cases follows.
The only line of each test case contains a single integer — $n$ ($1 \leq n \leq 10^9$).

Output
For each test case, print "Ashishgup" if he wins, and "FastestFinger" otherwise (without quotes).

Note
In the first test case, $n = 1$, Ashishgup cannot make a move. He loses.
In the second test case, $n = 2$, Ashishgup subtracts $1$ on the first move. Now $n = 1$, FastestFinger cannot make a move, so he loses.
In the third test case, $n = 3$, Ashishgup divides by $3$ on the first move. Now $n = 1$, FastestFinger cannot make a move, so he loses.
In the last test case, $n = 12$, Ashishgup divides it by $3$. Now $n = 4$, FastestFinger is forced to subtract $1$, and Ashishgup gets $3$, so he wins by dividing it by $3$.


---

## 1374D (rating 1400)
**Title:** Zero Remainder Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ positive integers.
Initially, you have an integer $x = 0$. During one move, you can do one of the following two operations:
Choose exactly one $i$ from $1$ to $n$ and increase $a_i$ by $x$ ($a_i := a_i + x$), then increase $x$ by $1$ ($x := x + 1$).
Just increase $x$ by $1$ ($x := x + 1$).

The first operation can be applied no more than once to each $i$ from $1$ to $n$.
Your task is to find the minimum number of moves required to obtain such an array that each its element is divisible by $k$ (the value $k$ is given).
You have to answer $t$ independent test cases.

Input
The first line of the input contains one integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of the test case contains two integers $n$ and $k$ ($1 \le n \le 2 \cdot 10^5; 1 \le k \le 10^9$) — the length of $a$ and the required divisior. The second line of the test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the $i$-th element of $a$.
It is guaranteed that the sum of $n$ does not exceed $2 \cdot 10^5$ ($\sum n \le 2 \cdot 10^5$).

Output
For each test case, print the answer — the minimum number of moves required to obtain such an array that each its element is divisible by $k$.

Note
Consider the first test case of the example:
$x=0$, $a = [1, 2, 1, 3]$. Just increase $x$;
$x=1$, $a = [1, 2, 1, 3]$. Add $x$ to the second element and increase $x$;
$x=2$, $a = [1, 3, 1, 3]$. Add $x$ to the third element and increase $x$;
$x=3$, $a = [1, 3, 3, 3]$. Add $x$ to the fourth element and increase $x$;
$x=4$, $a = [1, 3, 3, 6]$. Just increase $x$;
$x=5$, $a = [1, 3, 3, 6]$. Add $x$ to the first element and increase $x$;
$x=6$, $a = [6, 3, 3, 6]$. We obtained the required array.

Note that you can't add $x$ to the same element more than once.


---

## 1375C (rating 1400)
**Title:** Element Extermination
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$, which initially is a permutation of numbers from $1$ to $n$. In one operation, you can choose an index $i$ ($1 \leq i \lt n$) such that $a_i \lt a_{i + 1}$, and remove either $a_i$ or $a_{i + 1}$ from the array (after the removal, the remaining parts are concatenated).
For example, if you have the array $[1, 3, 2]$, you can choose $i = 1$ (since $a_1 = 1 \lt a_2 = 3$), then either remove $a_1$ which gives the new array $[3, 2]$, or remove $a_2$ which gives the new array $[1, 2]$.
Is it possible to make the length of this array equal to $1$ with these operations?

Input
The first line contains a single integer $t$ ($1 \leq t \leq 2 \cdot 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 3 \cdot 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1$, $a_2$, ..., $a_n$ ($1 \leq a_i \leq n$, $a_i$ are pairwise distinct) — elements of the array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $3 \cdot 10^5$.

Output
For each test case, output on a single line the word "YES" if it is possible to reduce the array to a single element using the aforementioned operation, or "NO" if it is impossible to do so.

Note
For the first two test cases and the fourth test case, we can operate as follow (the bolded elements are the pair chosen for that operation):
$[\text{1}, \textbf{2}, \textbf{3}] \rightarrow [\textbf{1}, \textbf{2}] \rightarrow [\text{1}]$
$[\text{3}, \textbf{1}, \textbf{2}, \text{4}] \rightarrow [\text{3}, \textbf{1}, \textbf{4}] \rightarrow [\textbf{3}, \textbf{4}] \rightarrow [\text{4}]$
$[\textbf{2}, \textbf{4}, \text{6}, \text{1}, \text{3}, \text{5}] \rightarrow [\textbf{4}, \textbf{6}, \text{1}, \text{3}, \text{5}] \rightarrow [\text{4}, \text{1}, \textbf{3}, \textbf{5}] \rightarrow [\text{4}, \textbf{1}, \textbf{5}] \rightarrow [\textbf{4}, \textbf{5}] \rightarrow [\text{4}]$


---

## 1380B (rating 1400)
**Title:** Universal Solution
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Recently, you found a bot to play "Rock paper scissors" with. Unfortunately, the bot uses quite a simple algorithm to play: he has a string $s = s_1 s_2 \dots s_{n}$ of length $n$ where each letter is either R, S or P.
While initializing, the bot is choosing a starting index $pos$ ($1 \le pos \le n$), and then it can play any number of rounds. In the first round, he chooses "Rock", "Scissors" or "Paper" based on the value of $s_{pos}$:
if $s_{pos}$ is equal to R the bot chooses "Rock";
if $s_{pos}$ is equal to S the bot chooses "Scissors";
if $s_{pos}$ is equal to P the bot chooses "Paper";

In the second round, the bot's choice is based on the value of $s_{pos + 1}$. In the third round — on $s_{pos + 2}$ and so on. After $s_n$ the bot returns to $s_1$ and continues his game.
You plan to play $n$ rounds and you've already figured out the string $s$ but still don't know what is the starting index $pos$. But since the bot's tactic is so boring, you've decided to find $n$ choices to each round to maximize the average number of wins.
In other words, let's suggest your choices are $c_1 c_2 \dots c_n$ and if the bot starts from index $pos$ then you'll win in $win(pos)$ rounds. Find $c_1 c_2 \dots c_n$ such that $\frac{win(1) + win(2) + \dots + win(n)}{n}$ is maximum possible.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Next $t$ lines contain test cases — one per line. The first and only line of each test case contains string $s = s_1 s_2 \dots s_{n}$ ($1 \le n \le 2 \cdot 10^5$; $s_i \in \{\text{R}, \text{S}, \text{P}\}$) — the string of the bot.
It's guaranteed that the total length of all strings in one test doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print $n$ choices $c_1 c_2 \dots c_n$ to maximize the average number of wins. Print them in the same manner as the string $s$.
If there are multiple optimal answers, print any of them.

Note
In the first test case, the bot (wherever it starts) will always choose "Rock", so we can always choose "Paper". So, in any case, we will win all $n = 4$ rounds, so the average is also equal to $4$.
In the second test case:
if bot will start from $pos = 1$, then $(s_1, c_1)$ is draw, $(s_2, c_2)$ is draw and $(s_3, c_3)$ is draw, so $win(1) = 0$;
if bot will start from $pos = 2$, then $(s_2, c_1)$ is win, $(s_3, c_2)$ is win and $(s_1, c_3)$ is win, so $win(2) = 3$;
if bot will start from $pos = 3$, then $(s_3, c_1)$ is lose, $(s_1, c_2)$ is lose and $(s_2, c_3)$ is lose, so $win(3) = 0$;

The average is equal to $\frac{0 + 3 + 0}{3} = 1$ and it can be proven that it's the maximum possible average.A picture from Wikipedia explaining "Rock paper scissors" game:
[img]


---

## 1380C (rating 1400)
**Title:** Create The Teams
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ programmers that you want to split into several non-empty teams. The skill of the $i$-th programmer is $a_i$. You want to assemble the maximum number of teams from them. There is a restriction for each team: the number of programmers in the team multiplied by the minimum skill among all programmers in the team must be at least $x$.
Each programmer should belong to at most one team. Some programmers may be left without a team.
Calculate the maximum number of teams that you can assemble.

Input
The first line contains the integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains two integers $n$ and $x$ ($1 \le n \le 10^5; 1 \le x \le 10^9$) — the number of programmers and the restriction of team skill respectively.
The second line of each test case contains $n$ integers $a_1, a_2, \dots , a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the skill of the $i$-th programmer.
The sum of $n$ over all inputs does not exceed $10^5$.

Output
For each test case print one integer — the maximum number of teams that you can assemble.


---

## 1393B (rating 1400)
**Title:** Applejack and Storages
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This year in Equestria was a year of plenty, so Applejack has decided to build some new apple storages. According to the advice of the farm designers, she chose to build two storages with non-zero area: one in the shape of a square and another one in the shape of a rectangle (which possibly can be a square as well).
Applejack will build the storages using planks, she is going to spend exactly one plank on each side of the storage. She can get planks from her friend's company. Initially, the company storehouse has $n$ planks, Applejack knows their lengths. The company keeps working so it receives orders and orders the planks itself. Applejack's friend can provide her with information about each operation. For convenience, he will give her information according to the following format:
$+$ $x$: the storehouse received a plank with length $x$
$-$ $x$: one plank with length $x$ was removed from the storehouse (it is guaranteed that the storehouse had some planks with length $x$).

Applejack is still unsure about when she is going to order the planks so she wants to know if she can order the planks to build rectangular and square storages out of them after every event at the storehouse. Applejack is busy collecting apples and she has completely no time to do the calculations so she asked you for help!
We remind you that all four sides of a square are equal, and a rectangle has two pairs of equal sides.

Input
The first line contains a single integer $n$ ($1 \le n \le 10^5$): the initial amount of planks at the company's storehouse, the second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^5$): the lengths of the planks.
The third line contains a single integer $q$ ($1 \le q \le 10^5$): the number of events in the company. Each of the next $q$ lines contains a description of the events in a given format: the type of the event (a symbol $+$ or $-$) is given first, then goes the integer $x$ ($1 \le x \le 10^5$).

Output
After every event in the company, print "YES" if two storages of the required shape can be built from the planks of that company's set, and print "NO" otherwise. You can print each letter in any case (upper or lower).

Note
After the second event Applejack can build a rectangular storage using planks with lengths $1$, $2$, $1$, $2$ and a square storage using planks with lengths $1$, $1$, $1$, $1$.
After the sixth event Applejack can build a rectangular storage using planks with lengths $2$, $2$, $2$, $2$ and a square storage using planks with lengths $1$, $1$, $1$, $1$.


---

## 1408B (rating 1400)
**Title:** Arrays Sum
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a non-decreasing array of non-negative integers $a_1, a_2, \ldots, a_n$. Also you are given a positive integer $k$.
You want to find $m$ non-decreasing arrays of non-negative integers $b_1, b_2, \ldots, b_m$, such that:
The size of $b_i$ is equal to $n$ for all $1 \leq i \leq m$.
For all $1 \leq j \leq n$, $a_j = b_{1, j} + b_{2, j} + \ldots + b_{m, j}$. In the other word, array $a$ is the sum of arrays $b_i$.
The number of different elements in the array $b_i$ is at most $k$ for all $1 \leq i \leq m$.

Find the minimum possible value of $m$, or report that there is no possible $m$.

Input
The first line contains one integer $t$ ($1 \leq t \leq 100$): the number of test cases.
The first line of each test case contains two integers $n$, $k$ ($1 \leq n \leq 100$, $1 \leq k \leq n$).
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \leq a_1 \leq a_2 \leq \ldots \leq a_n \leq 100$, $a_n \gt 0$).

Output
For each test case print a single integer: the minimum possible value of $m$. If there is no such $m$, print $-1$.

Note
In the first test case, there is no possible $m$, because all elements of all arrays should be equal to $0$. But in this case, it is impossible to get $a_4 = 1$ as the sum of zeros.
In the second test case, we can take $b_1 = [3, 3, 3]$. $1$ is the smallest possible value of $m$.
In the third test case, we can take $b_1 = [0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2]$ and $b_2 = [0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2]$. It's easy to see, that $a_i = b_{1, i} + b_{2, i}$ for all $i$ and the number of different elements in $b_1$ and in $b_2$ is equal to $3$ (so it is at most $3$). It can be proven that $2$ is the smallest possible value of $m$.


---

## 1415C (rating 1400)
**Title:** Bouncing Ball
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You're creating a game level for some mobile game. The level should contain some number of cells aligned in a row from left to right and numbered with consecutive integers starting from $1$, and in each cell you can either put a platform or leave it empty.
In order to pass a level, a player must throw a ball from the left so that it first lands on a platform in the cell $p$, then bounces off it, then bounces off a platform in the cell $(p + k)$, then a platform in the cell $(p + 2k)$, and so on every $k$-th platform until it goes farther than the last cell. If any of these cells has no platform, you can't pass the level with these $p$ and $k$.
You already have some level pattern $a_1$, $a_2$, $a_3$, ..., $a_n$, where $a_i = 0$ means there is no platform in the cell $i$, and $a_i = 1$ means there is one. You want to modify it so that the level can be passed with given $p$ and $k$. In $x$ seconds you can add a platform in some empty cell. In $y$ seconds you can remove the first cell completely, reducing the number of cells by one, and renumerating the other cells keeping their order. You can't do any other operation. You can not reduce the number of cells to less than $p$.
[img] Illustration for the third example test case. Crosses mark deleted cells. Blue platform is the newly added. What is the minimum number of seconds you need to make this level passable with given $p$ and $k$?

Input
The first line contains the number of test cases $t$ ($1 \le t \le 100$). Description of test cases follows.
The first line of each test case contains three integers $n$, $p$, and $k$ ($1 \le p \le n \le 10^5$, $1 \le k \le n$) — the number of cells you have, the first cell that should contain a platform, and the period of ball bouncing required.
The second line of each test case contains a string $a_1 a_2 a_3 \ldots a_n$ ($a_i = 0$ or $a_i = 1$) — the initial pattern written without spaces.
The last line of each test case contains two integers $x$ and $y$ ($1 \le x, y \le 10^4$) — the time required to add a platform and to remove the first cell correspondingly.
The sum of $n$ over test cases does not exceed $10^5$.

Output
For each test case output a single integer — the minimum number of seconds you need to modify the level accordingly.
It can be shown that it is always possible to make the level passable.

Note
In the first test case it's best to just remove the first cell, after that all required platforms are in their places: 0101010101. The stroked out digit is removed, the bold ones are where platforms should be located. The time required is $y = 2$.
In the second test case it's best to add a platform to both cells $4$ and $5$: 00000 $\to$ 00011. The time required is $x \cdot 2 = 4$.
In the third test case it's best to to remove the first cell twice and then add a platform to the cell which was initially $10$-th: 10110011000 $\to$ 10110011010. The time required is $y \cdot 2 + x = 10$.


---

## 1421C (rating 1400)
**Title:** Palindromifier
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Ringo found a string $s$ of length $n$ in his yellow submarine. The string contains only lowercase letters from the English alphabet. As Ringo and his friends love palindromes, he would like to turn the string $s$ into a palindrome by applying two types of operations to the string.
The first operation allows him to choose $i$ ($2 \le i \le n-1$) and to append the substring $s_2s_3 \ldots s_i$ ($i - 1$ characters) reversed to the front of $s$.
The second operation allows him to choose $i$ ($2 \le i \le n-1$) and to append the substring $s_i s_{i + 1}\ldots s_{n - 1}$ ($n - i$ characters) reversed to the end of $s$.
Note that characters in the string in this problem are indexed from $1$.
For example suppose $s=$abcdef. If he performs the first operation with $i=3$ then he appends cb to the front of $s$ and the result will be cbabcdef. Performing the second operation on the resulted string with $i=5$ will yield cbabcdefedc.
Your task is to help Ringo make the entire string a palindrome by applying any of the two operations (in total) at most $30$ times. The length of the resulting palindrome must not exceed $10^6$
It is guaranteed that under these constraints there always is a solution. Also note you do not have to minimize neither the number of operations applied, nor the length of the resulting string, but they have to fit into the constraints.

Input
The only line contains the string $S$ ($3 \le |s| \le 10^5$) of lowercase letters from the English alphabet.

Output
The first line should contain $k$ ($0\le k \le 30$) — the number of operations performed.
Each of the following $k$ lines should describe an operation in form L i or R i. $L$ represents the first operation, $R$ represents the second operation, $i$ represents the index chosen.
The length of the resulting palindrome must not exceed $10^6$.

Note
For the first example the following operations are performed:
abac $\to$ abacab $\to$ abacaba
The second sample performs the following operations: acccc $\to$ cccacccc $\to$ ccccacccc
The third example is already a palindrome so no operations are required.


---

## 1425A (rating 1400)
**Title:** Arena of Greed
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Lately, Mr. Chanek frequently plays the game Arena of Greed. As the name implies, the game's goal is to find the greediest of them all, who will then be crowned king of Compfestnesia.
The game is played by two people taking turns, where Mr. Chanek takes the first turn. Initially, there is a treasure chest containing $N$ gold coins. The game ends if there are no more gold coins in the chest. In each turn, the players can make one of the following moves:
Take one gold coin from the chest.
Take half of the gold coins on the chest. This move is only available if the number of coins in the chest is even.

Both players will try to maximize the number of coins they have. Mr. Chanek asks your help to find the maximum number of coins he can get at the end of the game if both he and the opponent plays optimally.

Input
The first line contains a single integer $T$ $(1 \le T \le 10^5)$ denotes the number of test cases.
The next $T$ lines each contain a single integer $N$ $(1 \le N \le 10^{18})$.

Output
$T$ lines, each line is the answer requested by Mr. Chanek.

Note
For the first case, the game is as follows:
Mr. Chanek takes one coin.
The opponent takes two coins.
Mr. Chanek takes one coin.
The opponent takes one coin.

For the second case, the game is as follows:
Mr. Chanek takes three coins.
The opponent takes one coin.
Mr. Chanek takes one coin.
The opponent takes one coin.


---

## 1425F (rating 1400)
**Title:** Flamingoes of Mystery
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem. You have to use a flush operation right after printing each line. For example, in C++ you should use the function fflush(stdout), in Java — System.out.flush(), in Pascal — flush(output) and in Python — sys.stdout.flush().
Mr. Chanek wants to buy a flamingo to accompany his chickens on his farm. Before going to the pet shop, Mr. Chanek stops at an animal festival to have fun. It turns out there is a carnival game with a flamingo as the prize.
There are $N$ mysterious cages, which are numbered from $1$ to $N$. Cage $i$ has $A_i$ $(0 \le A_i \le 10^3)$ flamingoes inside $(1 \le i \le N)$. However, the game master keeps the number of flamingoes inside a secret. To win the flamingo, Mr. Chanek must guess the number of flamingoes in each cage.
Coincidentally, Mr. Chanek has $N$ coins. Each coin can be used to ask once, what is the total number of flamingoes inside cages numbered $L$ to $R$ inclusive? With $L \lt R$.

Input
Use standard input to read the responses of your questions.
Initially, the judge will give an integer $N$ $(3 \le N \le 10^3)$, the number of cages, and the number of coins Mr. Chanek has.
For each of your questions, the jury will give an integer that denotes the number of flamingoes from cage $L$ to $R$ inclusive.
If your program does not guess the flamingoes or ask other questions, you will get "Wrong Answer". Of course, if your program asks more questions than the allowed number, your program will get "Wrong Answer".

Output
To ask questions, your program must use standard output.
Then, you can ask at most $N$ questions. Questions are asked in the format "? L R", ($1 \le L \lt R \le N$).
To guess the flamingoes, print a line that starts with "!" followed by $N$ integers where the $i$-th integer denotes the number of flamingo in cage $i$. After answering, your program must terminate or will receive the "idle limit exceeded" verdict. You can only guess the flamingoes once.

Note
In the sample input, the correct flamingoes amount is $[1, 4, 4, 6, 7, 8]$.


---

## 1427B (rating 1400)
**Title:** Chess Cheater
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You like playing chess tournaments online.
In your last tournament you played $n$ games. For the sake of this problem, each chess game is either won or lost (no draws). When you lose a game you get $0$ points. When you win you get $1$ or $2$ points: if you have won also the previous game you get $2$ points, otherwise you get $1$ point. If you win the very first game of the tournament you get $1$ point (since there is not a "previous game").
The outcomes of the $n$ games are represented by a string $s$ of length $n$: the $i$-th character of $s$ is W if you have won the $i$-th game, while it is L if you have lost the $i$-th game.
After the tournament, you notice a bug on the website that allows you to change the outcome of at most $k$ of your games (meaning that at most $k$ times you can change some symbol L to W, or W to L). Since your only goal is to improve your chess rating, you decide to cheat and use the bug.
Compute the maximum score you can get by cheating in the optimal way.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1\le t \le 20,000$) — the number of test cases. The description of the test cases follows.
The first line of each testcase contains two integers $n, k$ ($1\le n\le 100,000$, $0\le k\le n$) – the number of games played and the number of outcomes that you can change.
The second line contains a string $s$ of length $n$ containing only the characters W and L. If you have won the $i$-th game then $s_i=\,$W, if you have lost the $i$-th game then $s_i=\,$L.
It is guaranteed that the sum of $n$ over all testcases does not exceed $200,000$.

Output
For each testcase, print a single integer – the maximum score you can get by cheating in the optimal way.

Note
Explanation of the first testcase. Before changing any outcome, the score is $2$. Indeed, you won the first game, so you got $1$ point, and you won also the third, so you got another $1$ point (and not $2$ because you lost the second game).
An optimal way to cheat is to change the outcomes of the second and fourth game. Doing so, you end up winning the first four games (the string of the outcomes becomes WWWWL). Hence, the new score is $7=1+2+2+2$: $1$ point for the first game and $2$ points for the second, third and fourth game.
Explanation of the second testcase. Before changing any outcome, the score is $3$. Indeed, you won the fourth game, so you got $1$ point, and you won also the fifth game, so you got $2$ more points (since you won also the previous game).
An optimal way to cheat is to change the outcomes of the first, second, third and sixth game. Doing so, you end up winning all games (the string of the outcomes becomes WWWWWW). Hence, the new score is $11 = 1+2+2+2+2+2$: $1$ point for the first game and $2$ points for all the other games.


---

## 1431B (rating 1400)
**Title:** Polycarp and the Language of Gods
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp has just finished writing down the lecture on elvish languages. The language this week was "VwV" (pronounced as "uwu"). The writing system of this language consists of only two lowercase Latin letters: 'v' and 'w'.
Unfortunately, Polycarp has written all the lecture in cursive and without any spaces, so the notes look like a neverending sequence of squiggles. To be exact, Polycarp can't tell 'w' apart from 'vv' in his notes as both of them consist of the same two squiggles.
Luckily, his brother Monocarp has better writing habits, so Polycarp managed to take his notes and now wants to make his own notes more readable. To do that he can follow the notes of Monocarp and underline some letters in his own notes in such a way that there is no more ambiguity. If he underlines a 'v', then it can't be mistaken for a part of some 'w', and if the underlines a 'w', then it can't be mistaken for two adjacent letters 'v'.
What is the minimum number of letters Polycarp should underline to make his notes unambiguous?

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of testcases.
Each of the next $t$ lines contains a non-empty string in VwV language, which consists only of lowercase Latin letters 'v' and 'w'. The length of the string does not exceed $100$.

Output
For each testcase print a single integer: the minimum number of letters Polycarp should underline so that there is no ambiguity in his notes.

Note
In the first testcase it's enough to underline any of the two letters 'v'.
In the second testcase the letter 'v' is not ambiguous by itself already, so you don't have to underline anything.
In the third testcase you have to underline 'w', so that you don't mix it up with two letters 'v'.
In the fourth testcase you can underline 'w' to avoid all the ambiguity.
In the fifth testcase you can underline both letters 'w' and any of the two letters 'v' between them.


---

## 1443C (rating 1400)
**Title:** The Delivery Dilemma
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Petya is preparing for his birthday. He decided that there would be $n$ different dishes on the dinner table, numbered from $1$ to $n$. Since Petya doesn't like to cook, he wants to order these dishes in restaurants.
Unfortunately, all dishes are prepared in different restaurants and therefore Petya needs to pick up his orders from $n$ different places. To speed up this process, he wants to order courier delivery at some restaurants. Thus, for each dish, there are two options for Petya how he can get it:
the dish will be delivered by a courier from the restaurant $i$, in this case the courier will arrive in $a_i$ minutes,
Petya goes to the restaurant $i$ on his own and picks up the dish, he will spend $b_i$ minutes on this.

Each restaurant has its own couriers and they start delivering the order at the moment Petya leaves the house. In other words, all couriers work in parallel. Petya must visit all restaurants in which he has not chosen delivery, he does this consistently.
For example, if Petya wants to order $n = 4$ dishes and $a = [3, 7, 4, 5]$, and $b = [2, 1, 2, 4]$, then he can order delivery from the first and the fourth restaurant, and go to the second and third on your own. Then the courier of the first restaurant will bring the order in $3$ minutes, the courier of the fourth restaurant will bring the order in $5$ minutes, and Petya will pick up the remaining dishes in $1 + 2 = 3$ minutes. Thus, in $5$ minutes all the dishes will be at Petya's house.
Find the minimum time after which all the dishes can be at Petya's home.

Input
The first line contains one positive integer $t$ ($1 \le t \le 2 \cdot 10^5$) — the number of test cases. Then $t$ test cases follow.
Each test case begins with a line containing one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of dishes that Petya wants to order.
The second line of each test case contains $n$ integers $a_1 \ldots a_n$ ($1 \le a_i \le 10^9$) — the time of courier delivery of the dish with the number $i$.
The third line of each test case contains $n$ integers $b_1 \ldots b_n$ ($1 \le b_i \le 10^9$) — the time during which Petya will pick up the dish with the number $i$.
The sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case output one integer — the minimum time after which all dishes can be at Petya's home.


---

## 1451C (rating 1400)
**Title:** String Equality
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ashish has two strings $a$ and $b$, each of length $n$, and an integer $k$. The strings only contain lowercase English letters.
He wants to convert string $a$ into string $b$ by performing some (possibly zero) operations on $a$.
In one move, he can either
choose an index $i$ ($1 \leq i\leq n-1$) and swap $a_i$ and $a_{i+1}$, or
choose an index $i$ ($1 \leq i \leq n-k+1$) and if $a_i, a_{i+1}, \ldots, a_{i+k-1}$ are all equal to some character $c$ ($c \neq$ 'z'), replace each one with the next character $(c+1)$, that is, 'a' is replaced by 'b', 'b' is replaced by 'c' and so on.

Note that he can perform any number of operations, and the operations can only be performed on string $a$.
Help Ashish determine if it is possible to convert string $a$ into $b$ after performing some (possibly zero) operations on it.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^5$) — the number of test cases. The description of each test case is as follows.
The first line of each test case contains two integers $n$ ($2 \leq n \leq 10^6$) and $k$ ($1 \leq k \leq n$).
The second line of each test case contains the string $a$ of length $n$ consisting of lowercase English letters.
The third line of each test case contains the string $b$ of length $n$ consisting of lowercase English letters.
It is guaranteed that the sum of values $n$ among all test cases does not exceed $10^6$.

Output
For each test case, print "Yes" if Ashish can convert $a$ into $b$ after some moves, else print "No".
You may print the letters of the answer in any case (upper or lower).

Note
In the first test case it can be shown that it is impossible to convert $a$ into $b$.
In the second test case,
"abba" $\xrightarrow{\text{inc}}$ "acca" $\xrightarrow{\text{inc}}$ $\ldots$ $\xrightarrow{\text{inc}}$ "azza".
Here "swap" denotes an operation of the first type, and "inc" denotes an operation of the second type.
In the fourth test case,
"aaabba" $\xrightarrow{\text{swap}}$ "aaabab" $\xrightarrow{\text{swap}}$ "aaaabb" $\xrightarrow{\text{inc}}$ $\ldots$ $\xrightarrow{\text{inc}}$ "ddaabb" $\xrightarrow{\text{inc}}$ $\ldots$ $\xrightarrow{\text{inc}}$ "ddddbb" $\xrightarrow{\text{inc}}$ $\ldots$ $\xrightarrow{\text{inc}}$ "ddddcc".


---

## 1452B (rating 1400)
**Title:** Toy Blocks
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are asked to watch your nephew who likes to play with toy blocks in a strange way.
He has $n$ boxes and the $i$-th box has $a_i$ blocks. His game consists of two steps:
he chooses an arbitrary box $i$;
he tries to move all blocks from the $i$-th box to other boxes.

If he can make the same number of blocks in each of $n - 1$ other boxes then he will be happy, otherwise, will be sad. Note that your nephew can only move the blocks from the chosen box to the other boxes; he cannot move blocks from the other boxes.You don't want to make your nephew sad, so you decided to put several extra blocks into some boxes in such a way that no matter which box $i$ he chooses he won't be sad. What is the minimum number of extra blocks you need to put?

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains the integer $n$ ($2 \le n \le 10^5$) — the number of boxes.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^9$) — the number of blocks in each box.
It's guaranteed that the sum of $n$ over test cases doesn't exceed $10^5$.

Output
For each test case, print a single integer — the minimum number of blocks you need to put. It can be proved that the answer always exists, i. e. the number of blocks is finite.

Note
In the first test case, you can, for example, put one extra block into the first box and make $a = [4, 2, 2]$. If your nephew chooses the box with $4$ blocks, then we will move two blocks to the second box and two blocks to the third box. If he chooses the box with $2$ blocks then he will move these two blocks to the other box with $2$ blocks.
In the second test case, you don't need to put any extra blocks, since no matter which box your nephew chooses, he can always make other boxes equal.
In the third test case, you should put $3$ extra blocks. For example, you can put $2$ blocks in the first box and $1$ block in the third box. You'll get array $a = [2, 3, 1]$.


---

## 1453B (rating 1400)
**Title:** Suffix Operations
*time limit: 1 second | memory limit: 512 megabytes | input: standard input | output: standard output*

Gildong has an interesting machine that has an array $a$ with $n$ integers. The machine supports two kinds of operations:
Increase all elements of a suffix of the array by $1$.
Decrease all elements of a suffix of the array by $1$.

A suffix is a subsegment (contiguous elements) of the array that contains $a_n$. In other words, for all $i$ where $a_i$ is included in the subsegment, all $a_j$'s where $i \lt j \le n$ must also be included in the subsegment.
Gildong wants to make all elements of $a$ equal — he will always do so using the minimum number of operations necessary. To make his life even easier, before Gildong starts using the machine, you have the option of changing one of the integers in the array to any other integer. You are allowed to leave the array unchanged. You want to minimize the number of operations Gildong performs. With your help, what is the minimum number of operations Gildong will perform?
Note that even if you change one of the integers in the array, you should not count that as one of the operations because Gildong did not perform it.

Input
Each test contains one or more test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$).
Each test case contains two lines. The first line of each test case consists of an integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of elements of the array $a$.
The second line of each test case contains $n$ integers. The $i$-th integer is $a_i$ ($-5 \cdot 10^8 \le a_i \le 5 \cdot 10^8$).
It is guaranteed that the sum of $n$ in all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print one integer — the minimum number of operations Gildong has to perform in order to make all elements of the array equal.

Note
In the first case, all elements of the array are already equal. Therefore, we do not change any integer and Gildong will perform zero operations.
In the second case, we can set $a_3$ to be $0$, so that the array becomes $[-1,0,0]$. Now Gildong can use the $2$-nd operation once on the suffix starting at $a_2$, which means $a_2$ and $a_3$ are decreased by $1$, making all elements of the array $-1$.
In the third case, we can set $a_1$ to $96$, so that the array becomes $[96,96,97,95]$. Now Gildong needs to:
Use the $2$-nd operation on the suffix starting at $a_3$ once, making the array $[96,96,96,94]$.
Use the $1$-st operation on the suffix starting at $a_4$ $2$ times, making the array $[96,96,96,96]$.

In the fourth case, we can change the array into $[-3,-3,-2,1]$. Now Gildong needs to:
Use the $2$-nd operation on the suffix starting at $a_4$ $3$ times, making the array $[-3,-3,-2,-2]$.
Use the $2$-nd operation on the suffix starting at $a_3$ once, making the array $[-3,-3,-3,-3]$.


---

## 1461B (rating 1400)
**Title:** Find the Spruce
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Holidays are coming up really soon. Rick realized that it's time to think about buying a traditional spruce tree. But Rick doesn't want real trees to get hurt so he decided to find some in an $n \times m$ matrix consisting of "*" and ".".
[img] To find every spruce first let's define what a spruce in the matrix is. A set of matrix cells is called a spruce of height $k$ with origin at point $(x, y)$ if:
All cells in the set contain an "*".
For each $1 \le i \le k$ all cells with the row number $x+i-1$ and columns in range $[y - i + 1, y + i - 1]$ must be a part of the set. All other cells cannot belong to the set.

Examples of correct and incorrect spruce trees:
[img] Now Rick wants to know how many spruces his $n \times m$ matrix contains. Help Rick solve this problem.

Input
Each test contains one or more test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10$).
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 500$) — matrix size.
Next $n$ lines of each test case contain $m$ characters $c_{i, j}$ — matrix contents. It is guaranteed that $c_{i, j}$ is either a "." or an "*".
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $500^2$ ($\sum n \cdot m \le 500^2$).

Output
For each test case, print single integer — the total number of spruces in the matrix.

Note
In the first test case the first spruce of height $2$ has its origin at point $(1, 2)$, the second spruce of height $1$ has its origin at point $(1, 2)$, the third spruce of height $1$ has its origin at point $(2, 1)$, the fourth spruce of height $1$ has its origin at point $(2, 2)$, the fifth spruce of height $1$ has its origin at point $(2, 3)$.
In the second test case the first spruce of height $1$ has its origin at point $(1, 2)$, the second spruce of height $1$ has its origin at point $(2, 1)$, the third spruce of height $1$ has its origin at point $(2, 2)$.


---

## 1462D (rating 1400)
**Title:** Add to Neighbour and Remove
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp was given an array of $a[1 \dots n]$ of $n$ integers. He can perform the following operation with the array $a$ no more than $n$ times:
Polycarp selects the index $i$ and adds the value $a_i$ to one of his choice of its neighbors. More formally, Polycarp adds the value of $a_i$ to $a_{i-1}$ or to $a_{i+1}$ (if such a neighbor does not exist, then it is impossible to add to it).
After adding it, Polycarp removes the $i$-th element from the $a$ array. During this step the length of $a$ is decreased by $1$.

The two items above together denote one single operation.
For example, if Polycarp has an array $a = [3, 1, 6, 6, 2]$, then it can perform the following sequence of operations with it:
Polycarp selects $i = 2$ and adds the value $a_i$ to $(i-1)$-th element: $a = [4, 6, 6, 2]$.
Polycarp selects $i = 1$ and adds the value $a_i$ to $(i+1)$-th element: $a = [10, 6, 2]$.
Polycarp selects $i = 3$ and adds the value $a_i$ to $(i-1)$-th element: $a = [10, 8]$.
Polycarp selects $i = 2$ and adds the value $a_i$ to $(i-1)$-th element: $a = [18]$.

Note that Polycarp could stop performing operations at any time.
Polycarp wondered how many minimum operations he would need to perform to make all the elements of $a$ equal (i.e., he wants all $a_i$ are equal to each other).

Input
The first line contains a single integer $t$ ($1 \leq t \leq 3000$) — the number of test cases in the test. Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 3000$) — the length of the array. The next line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^5$) — array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3000$.

Output
For each test case, output a single number — the minimum number of operations that Polycarp needs to perform so that all elements of the $a$ array are the same (equal).

Note
In the first test case of the example, the answer can be constructed like this (just one way among many other ways):
$[3, 1, 6, 6, 2]$ $\xrightarrow[]{i=4,~add~to~left}$ $[3, 1, 12, 2]$ $\xrightarrow[]{i=2,~add~to~right}$ $[3, 13, 2]$ $\xrightarrow[]{i=1,~add~to~right}$ $[16, 2]$ $\xrightarrow[]{i=2,~add~to~left}$ $[18]$. All elements of the array $[18]$ are the same.
In the second test case of the example, the answer can be constructed like this (just one way among other ways):
$[1, 2, 2, 1]$ $\xrightarrow[]{i=1,~add~to~right}$ $[3, 2, 1]$ $\xrightarrow[]{i=3,~add~to~left}$ $[3, 3]$. All elements of the array $[3, 3]$ are the same.
In the third test case of the example, Polycarp doesn't need to perform any operations since $[2, 2, 2]$ contains equal (same) elements only.
In the fourth test case of the example, the answer can be constructed like this (just one way among other ways):
$[6, 3, 2, 1]$ $\xrightarrow[]{i=3,~add~to~right}$ $[6, 3, 3]$ $\xrightarrow[]{i=3,~add~to~left}$ $[6, 6]$. All elements of the array $[6, 6]$ are the same.


---

## 1463B (rating 1400)
**Title:** Find The Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $[a_1, a_2, \dots, a_n]$ such that $1 \le a_i \le 10^9$. Let $S$ be the sum of all elements of the array $a$.
Let's call an array $b$ of $n$ integers beautiful if:
$1 \le b_i \le 10^9$ for each $i$ from $1$ to $n$;
for every pair of adjacent integers from the array $(b_i, b_{i + 1})$, either $b_i$ divides $b_{i + 1}$, or $b_{i + 1}$ divides $b_i$ (or both);
$2 \sum \limits_{i = 1}^{n} |a_i - b_i| \le S$.

Your task is to find any beautiful array. It can be shown that at least one beautiful array always exists.

Input
The first line contains one integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Each test case consists of two lines. The first line contains one integer $n$ ($2 \le n \le 50$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$).

Output
For each test case, print the beautiful array $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^9$) on a separate line. It can be shown that at least one beautiful array exists under these circumstances. If there are multiple answers, print any of them.


---

## 1468C (rating 1400)
**Title:** Berpizza
*time limit: 5 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Monocarp and Polycarp are working as waiters in Berpizza, a pizzeria located near the center of Bertown. Since they are waiters, their job is to serve the customers, but they choose whom they serve first differently.
At the start of the working day, there are no customers at the Berpizza. They come there one by one. When a customer comes into the pizzeria, she sits and waits for Monocarp or Polycarp to serve her. Monocarp has been working in Berpizza for just two weeks, so whenever he serves a customer, he simply chooses the one who came to Berpizza first, and serves that customer.
On the other hand, Polycarp is an experienced waiter at Berpizza, and he knows which customers are going to spend a lot of money at the pizzeria (and which aren't) as soon as he sees them. For each customer, Polycarp estimates the amount of money this customer can spend, and when he serves a customer, he chooses the one that is expected to leave the most money at Berpizza (in case there are several such customers, he chooses the one who came first among them).
Obviously, no customer can be served twice, so Monocarp and Polycarp choose which customer to serve only among those who haven't been served yet.
When the number of customers gets really high, it becomes difficult for both Monocarp and Polycarp to choose the customer they are going to serve. Your task is to write a program that makes these choices for them. Formally, your program should be able to process three types of queries:
$1$ $m$ — a customer comes to Berpizza, and Polycarp estimates the amount of money that they will spend as $m$;
$2$ — Monocarp serves a customer which came to the pizzeria first;
$3$ — Polycarp serves a customer which is expected to spend the largest amount of money at the pizzeria (if there are several such customers, the one that came to the pizzeria first is chosen).

For each query of types $2$ and $3$, report the number of the customer who was served (the customers are numbered in the order they come to the pizzeria, starting from $1$).

Input
The first line contains one integer $q$ ($2 \le q \le 5 \cdot 10^5$) — the number of queries.
Then $q$ lines follow, each describing a query in one of the following formats:
$1$ $m$ ($1 \le m \le 5 \cdot 10^5$) — a customer comes to Berpizza, and Polycarp estimates the amount of money that they will spend as $m$;
$2$ — Monocarp serves a customer which came to the pizzeria first;
$3$ — Polycarp serves a customer which is expected to spend the largest amount of money at the pizzeria (if there are multiple such customers, the one that came to the pizzeria first is chosen).

Queries of type $2$ and $3$ are asked only when there exists at least one customer that hasn't been served yet. There is at least one query of type $2$ or $3$ in the input.

Output
For each query of type $2$ or $3$, print one integer — the number of the customer that has been served in that event. The customers are numbered in the order in which they come to the pizzeria, starting from $1$.


---

## 1475C (rating 1400)
**Title:** Ball in Berland
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

At the school where Vasya is studying, preparations are underway for the graduation ceremony. One of the planned performances is a ball, which will be attended by pairs of boys and girls.
Each class must present two couples to the ball. In Vasya's class, $a$ boys and $b$ girls wish to participate. But not all boys and not all girls are ready to dance in pairs.
Formally, you know $k$ possible one-boy-one-girl pairs. You need to choose two of these pairs so that no person is in more than one pair.
For example, if $a=3$, $b=4$, $k=4$ and the couples $(1, 2)$, $(1, 3)$, $(2, 2)$, $(3, 4)$ are ready to dance together (in each pair, the boy's number comes first, then the girl's number), then the following combinations of two pairs are possible (not all possible options are listed below):
$(1, 3)$ and $(2, 2)$;
$(3, 4)$ and $(1, 3)$;

But the following combinations are not possible:
$(1, 3)$ and $(1, 2)$ — the first boy enters two pairs;
$(1, 2)$ and $(2, 2)$ — the second girl enters two pairs;

Find the number of ways to select two pairs that match the condition above. Two ways are considered different if they consist of different pairs.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case contains three integers $a$, $b$ and $k$ ($1 \le a, b, k \le 2 \cdot 10^5$) — the number of boys and girls in the class and the number of couples ready to dance together.
The second line of each test case contains $k$ integers $a_1, a_2, \ldots a_k$. ($1 \le a_i \le a$), where $a_i$ is the number of the boy in the pair with the number $i$.
The third line of each test case contains $k$ integers $b_1, b_2, \ldots b_k$. ($1 \le b_i \le b$), where $b_i$ is the number of the girl in the pair with the number $i$.
It is guaranteed that the sums of $a$, $b$, and $k$ over all test cases do not exceed $2 \cdot 10^5$.
It is guaranteed that each pair is specified at most once in one test case.

Output
For each test case, on a separate line print one integer — the number of ways to choose two pairs that match the condition above.

Note
In the first test case, the following combinations of pairs fit:
$(1, 2)$ and $(3, 4)$;
$(1, 3)$ and $(2, 2)$;
$(1, 3)$ and $(3, 4)$;
$(2, 2)$ and $(3, 4)$.

There is only one pair in the second test case.
In the third test case, the following combinations of pairs fit:
$(1, 1)$ and $(2, 2)$;
$(1, 2)$ and $(2, 1)$.


---

## 1490E (rating 1400)
**Title:** Accidental Victory
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A championship is held in Berland, in which $n$ players participate. The player with the number $i$ has $a_i$ ($a_i \ge 1$) tokens.
The championship consists of $n-1$ games, which are played according to the following rules:
in each game, two random players with non-zero tokens are selected;
the player with more tokens is considered the winner of the game (in case of a tie, the winner is chosen randomly);
the winning player takes all of the loser's tokens;

The last player with non-zero tokens is the winner of the championship.
All random decisions that are made during the championship are made equally probable and independently.
For example, if $n=4$, $a = [1, 2, 4, 3]$, then one of the options for the game (there could be other options) is:
during the first game, the first and fourth players were selected. The fourth player has more tokens, so he takes the first player's tokens. Now $a = [0, 2, 4, 4]$;
during the second game, the fourth and third players were selected. They have the same number of tokens, but in a random way, the third player is the winner. Now $a = [0, 2, 8, 0]$;
during the third game, the second and third players were selected. The third player has more tokens, so he takes the second player's tokens. Now $a = [0, 0, 10, 0]$;
the third player is declared the winner of the championship.

Championship winners will receive personalized prizes. Therefore, the judges want to know in advance which players have a chance of winning, i.e have a non-zero probability of winning the championship. You have been asked to find all such players.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Then $t$ test cases follow.
The first line of each test case consists of one positive integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of players in the championship.
The second line of each test case contains $n$ positive integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the number of tokens the players have.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print the number of players who have a nonzero probability of winning the championship. On the next line print the numbers of these players in increasing order. Players are numbered starting from one in the order in which they appear in the input.


---

## 1494B (rating 1400)
**Title:** Berland Crossword
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Berland crossword is a puzzle that is solved on a square grid with $n$ rows and $n$ columns. Initially all the cells are white.
To solve the puzzle one has to color some cells on the border of the grid black in such a way that:
exactly $U$ cells in the top row are black;
exactly $R$ cells in the rightmost column are black;
exactly $D$ cells in the bottom row are black;
exactly $L$ cells in the leftmost column are black.

Note that you can color zero cells black and leave every cell white.
Your task is to check if there exists a solution to the given puzzle.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of testcases.
Then the descriptions of $t$ testcases follow.
The only line of each testcase contains $5$ integers $n, U, R, D, L$ ($2 \le n \le 100$; $0 \le U, R, D, L \le n$).

Output
For each testcase print "YES" if the solution exists and "NO" otherwise.
You may print every letter in any case you want (so, for example, the strings yEs, yes, Yes and YES are all recognized as positive answer).

Note
Here are possible solutions to testcases $1$, $2$ and $4$:
[img]


---

## 1505C (rating 1400)
**Title:** Fibonacci Words
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Input
The input consists of a single string of uppercase letters A-Z. The length of the string is between 1 and 10 characters, inclusive.

Output
Output "YES" or "NO".


---

## 1506D (rating 1400)
**Title:** Epic Transformation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$ consisting of integers. You can apply the following operation, consisting of several steps, on the array $a$ zero or more times:
you select two different numbers in the array $a_i$ and $a_j$;
you remove $i$-th and $j$-th elements from the array.

For example, if $n=6$ and $a=[1, 6, 1, 1, 4, 4]$, then you can perform the following sequence of operations:
select $i=1, j=5$. The array $a$ becomes equal to $[6, 1, 1, 4]$;
select $i=1, j=2$. The array $a$ becomes equal to $[1, 4]$.

What can be the minimum size of the array after applying some sequence of operations to it?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$). Then $t$ test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) is length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the minimum possible size of the array after applying some sequence of operations to it.


---

## 1513B (rating 1400)
**Title:** AND Sequences
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A sequence of $n$ non-negative integers ($n \ge 2$) $a_1, a_2, \dots, a_n$ is called good if for all $i$ from $1$ to $n-1$ the following condition holds true: $$a_1 \: \& \: a_2 \: \& \: \dots \: \& \: a_i = a_{i+1} \: \& \: a_{i+2} \: \& \: \dots \: \& \: a_n,$$ where $\&$ denotes the bitwise AND operation.
You are given an array $a$ of size $n$ ($n \geq 2$). Find the number of permutations $p$ of numbers ranging from $1$ to $n$, for which the sequence $a_{p_1}$, $a_{p_2}$, ... ,$a_{p_n}$ is good. Since this number can be large, output it modulo $10^9+7$.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$), denoting the number of test cases.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the size of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
Output $t$ lines, where the $i$-th line contains the number of good permutations in the $i$-th test case modulo $10^9 + 7$.

Note
In the first test case, since all the numbers are equal, whatever permutation we take, the sequence is good. There are a total of $6$ permutations possible with numbers from $1$ to $3$: $[1,2,3]$, $[1,3,2]$, $[2,1,3]$, $[2,3,1]$, $[3,1,2]$, $[3,2,1]$.
In the second test case, it can be proved that no permutation exists for which the sequence is good.
In the third test case, there are a total of $36$ permutations for which the sequence is good. One of them is the permutation $[1,5,4,2,3]$ which results in the sequence $s=[0,0,3,2,0]$. This is a good sequence because
$ s_1 = s_2 \: \& \: s_3 \: \& \: s_4 \: \& \: s_5 = 0$,
$ s_1 \: \& \: s_2 = s_3 \: \& \: s_4 \: \& \: s_5 = 0$,
$ s_1 \: \& \: s_2 \: \& \: s_3 = s_4 \: \& \: s_5 = 0$,
$ s_1 \: \& \: s_2 \: \& \: s_3 \: \& \: s_4 = s_5 = 0$.


---

## 1515C (rating 1400)
**Title:** Phoenix and Towers
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Phoenix has $n$ blocks of height $h_1, h_2, \dots, h_n$, and all $h_i$ don't exceed some value $x$. He plans to stack all $n$ blocks into $m$ separate towers. The height of a tower is simply the sum of the heights of its blocks. For the towers to look beautiful, no two towers may have a height difference of strictly more than $x$.
Please help Phoenix build $m$ towers that look beautiful. Each tower must have at least one block and all blocks must be used.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case contains three integers $n$, $m$, and $x$ ($1 \le m \le n \le 10^5$; $1 \le x \le 10^4$) — the number of blocks, the number of towers to build, and the maximum acceptable height difference of any two towers, respectively.
The second line of each test case contains $n$ space-separated integers ($1 \le h_i \le x$) — the heights of the blocks.
It is guaranteed that the sum of $n$ over all the test cases will not exceed $10^5$.

Output
For each test case, if Phoenix cannot build $m$ towers that look beautiful, print NO. Otherwise, print YES, followed by $n$ integers $y_1, y_2, \dots, y_n$, where $y_i$ ($1 \le y_i \le m$) is the index of the tower that the $i$-th block is placed in.
If there are multiple solutions, print any of them.

Note
In the first test case, the first tower has height $1+2+3=6$ and the second tower has height $1+2=3$. Their difference is $6-3=3$ which doesn't exceed $x=3$, so the towers are beautiful.
In the second test case, the first tower has height $1$, the second tower has height $1+2=3$, and the third tower has height $3$. The maximum height difference of any two towers is $3-1=2$ which doesn't exceed $x=3$, so the towers are beautiful.


---

## 1517C (rating 1400)
**Title:** Fillomino 2
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Fillomino is a classic logic puzzle. (You do not need to know Fillomino in order to solve this problem.) In one classroom in Yunqi town, some volunteers are playing a board game variant of it:
Consider an $n$ by $n$ chessboard. Its rows are numbered from $1$ to $n$ from the top to the bottom. Its columns are numbered from $1$ to $n$ from the left to the right. A cell on an intersection of $x$-th row and $y$-th column is denoted $(x, y)$. The main diagonal of the chessboard is cells $(x, x)$ for all $1 \le x \le n$.
A permutation of $\{1, 2, 3, \dots, n\}$ is written on the main diagonal of the chessboard. There is exactly one number written on each of the cells. The problem is to partition the cells under and on the main diagonal (there are exactly $1+2+ \ldots +n$ such cells) into $n$ connected regions satisfying the following constraints:
Every region should be connected. That means that we can move from any cell of a region to any other cell of the same region visiting only cells of the same region and moving from a cell to an adjacent cell.
The $x$-th region should contain cell on the main diagonal with number $x$ for all $1\le x\le n$.
The number of cells that belong to the $x$-th region should be equal to $x$ for all $1\le x\le n$.
Each cell under and on the main diagonal should belong to exactly one region.

Input
The first line contains a single integer $n$ ($1\le n \le 500$) denoting the size of the chessboard.
The second line contains $n$ integers $p_1$, $p_2$, ..., $p_n$. $p_i$ is the number written on cell $(i, i)$. It is guaranteed that each integer from $\{1, \ldots, n\}$ appears exactly once in $p_1$, ..., $p_n$.

Output
If no solution exists, output $-1$.
Otherwise, output $n$ lines. The $i$-th line should contain $i$ numbers. The $j$-th number on the $i$-th line should be $x$ if cell $(i, j)$ belongs to the the region with $x$ cells.

Note
The solutions to the examples are illustrated in the following pictures: [img] [img]


---

## 1519C (rating 1400)
**Title:** Berland Regional
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is an organizer of a Berland ICPC regional event. There are $n$ universities in Berland numbered from $1$ to $n$. Polycarp knows all competitive programmers in the region. There are $n$ students: the $i$-th student is enrolled at a university $u_i$ and has a programming skill $s_i$.
Polycarp has to decide on the rules now. In particular, the number of members in the team.
Polycarp knows that if he chooses the size of the team to be some integer $k$, each university will send their $k$ strongest (with the highest programming skill $s$) students in the first team, the next $k$ strongest students in the second team and so on. If there are fewer than $k$ students left, then the team can't be formed. Note that there might be universities that send zero teams.
The strength of the region is the total skill of the members of all present teams. If there are no teams present, then the strength is $0$.
Help Polycarp to find the strength of the region for each choice of $k$ from $1$ to $n$.

Input
The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of testcases.
The first line of each testcase contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of universities and the number of students.
The second line of each testcase contains $n$ integers $u_1, u_2, \dots, u_n$ ($1 \le u_i \le n$) — the university the $i$-th student is enrolled at.
The third line of each testcase contains $n$ integers $s_1, s_2, \dots, s_n$ ($1 \le s_i \le 10^9$) — the programming skill of the $i$-th student.
The sum of $n$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase print $n$ integers: the strength of the region — the total skill of the members of the present teams — for each choice of team size $k$.

Note
In the first testcase the teams from each university for each $k$ are:
$k=1$: university $1$: $[6], [5], [5], [3]$;
university $2$: $[8], [1], [1]$;

$k=2$: university $1$: $[6, 5], [5, 3]$;
university $2$: $[8, 1]$;

$k=3$: university $1$: $[6, 5, 5]$;
university $2$: $[8, 1, 1]$;

$k=4$: university $1$: $[6, 5, 5, 3]$;


---

## 1520E (rating 1400)
**Title:** Arranging The Sheep
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are playing the game "Arranging The Sheep". The goal of this game is to make the sheep line up. The level in the game is described by a string of length $n$, consisting of the characters '.' (empty space) and '*' (sheep). In one move, you can move any sheep one square to the left or one square to the right, if the corresponding square exists and is empty. The game ends as soon as the sheep are lined up, that is, there should be no empty cells between any sheep.
For example, if $n=6$ and the level is described by the string "**.*..", then the following game scenario is possible:
the sheep at the $4$ position moves to the right, the state of the level: "**..*.";
the sheep at the $2$ position moves to the right, the state of the level: "*.*.*.";
the sheep at the $1$ position moves to the right, the state of the level: ".**.*.";
the sheep at the $3$ position moves to the right, the state of the level: ".*.**.";
the sheep at the $2$ position moves to the right, the state of the level: "..***.";
the sheep are lined up and the game ends.

For a given level, determine the minimum number of moves you need to make to complete the level.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$). Then $t$ test cases follow.
The first line of each test case contains one integer $n$ ($1 \le n \le 10^6$).
The second line of each test case contains a string of length $n$, consisting of the characters '.' (empty space) and '*' (sheep) — the description of the level.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^6$.

Output
For each test case output the minimum number of moves you need to make to complete the level.


---

## 1526B (rating 1400)
**Title:** I Hate 1111
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer $x$. Can you make $x$ by summing up some number of $11, 111, 1111, 11111, \ldots$? (You can use any number among them any number of times).
For instance,
$33=11+11+11$
$144=111+11+11+11$

Input
The first line of input contains a single integer $t$ $(1 \leq t \leq 10000)$ — the number of testcases.
The first and only line of each testcase contains a single integer $x$ $(1 \leq x \leq 10^9)$ — the number you have to make.

Output
For each testcase, you should output a single string. If you can make $x$, output "YES" (without quotes). Otherwise, output "NO".
You can print each letter of "YES" and "NO" in any case (upper or lower).

Note
Ways to make $33$ and $144$ were presented in the statement. It can be proved that we can't present $69$ this way.


---

## 1535C (rating 1400)
**Title:** Unstable String
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ consisting of the characters 0, 1, and ?.
Let's call a string unstable if it consists of the characters 0 and 1 and any two adjacent characters are different (i. e. it has the form 010101... or 101010...).
Let's call a string beautiful if it consists of the characters 0, 1, and ?, and you can replace the characters ? to 0 or 1 (for each character, the choice is independent), so that the string becomes unstable.
For example, the strings 0??10, 0, and ??? are beautiful, and the strings 00 and ?1??1 are not.
Calculate the number of beautiful contiguous substrings of the string $s$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — number of test cases.
The first and only line of each test case contains the string $s$ ($1 \le |s| \le 2 \cdot 10^5$) consisting of characters 0, 1, and ?.
It is guaranteed that the sum of the string lengths over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the number of beautiful substrings of the string $s$.


---

## 1540A (rating 1400)
**Title:** Great Graphs
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Farmer John has a farm that consists of $n$ pastures connected by one-directional roads. Each road has a weight, representing the time it takes to go from the start to the end of the road. The roads could have negative weight, where the cows go so fast that they go back in time! However, Farmer John guarantees that it is impossible for the cows to get stuck in a time loop, where they can infinitely go back in time by traveling across a sequence of roads. Also, each pair of pastures is connected by at most one road in each direction.
Unfortunately, Farmer John lost the map of the farm. All he remembers is an array $d$, where $d_i$ is the smallest amount of time it took the cows to reach the $i$-th pasture from pasture $1$ using a sequence of roads. The cost of his farm is the sum of the weights of each of the roads, and Farmer John needs to know the minimal cost of a farm that is consistent with his memory.

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Then $t$ cases follow.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$) — the number of pastures.
The second line of each test case contains $n$ space separated integers $d_1, d_2, \ldots, d_n$ ($0 \leq d_i \leq 10^9$) — the array $d$. It is guaranteed that $d_1 = 0$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output the minimum possible cost of a farm that is consistent with Farmer John's memory.

Note
In the first test case, you can add roads
from pasture $1$ to pasture $2$ with a time of $2$,
from pasture $2$ to pasture $3$ with a time of $1$,
from pasture $3$ to pasture $1$ with a time of $-3$,
from pasture $3$ to pasture $2$ with a time of $-1$,
from pasture $2$ to pasture $1$ with a time of $-2$.

The total cost is $2 + 1 + -3 + -1 + -2 = -3$.In the second test case, you can add a road from pasture $1$ to pasture $2$ with cost $1000000000$ and a road from pasture $2$ to pasture $1$ with cost $-1000000000$. The total cost is $1000000000 + -1000000000 = 0$.
In the third test case, you can't add any roads. The total cost is $0$.


---

## 1548A (rating 1400)
**Title:** Web of Lies
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

When you play the game of thrones, you win, or you die. There is no middle ground.
Cersei Lannister, A Game of Thrones by George R. R. Martin

There are $n$ nobles, numbered from $1$ to $n$. Noble $i$ has a power of $i$. There are also $m$ "friendships". A friendship between nobles $a$ and $b$ is always mutual.
A noble is defined to be vulnerable if both of the following conditions are satisfied:
the noble has at least one friend, and
all of that noble's friends have a higher power.

You will have to process the following three types of queries.
Add a friendship between nobles $u$ and $v$.
Remove a friendship between nobles $u$ and $v$.
Calculate the answer to the following process.

The process: all vulnerable nobles are simultaneously killed, and all their friendships end. Then, it is possible that new nobles become vulnerable. The process repeats itself until no nobles are vulnerable. It can be proven that the process will end in finite time. After the process is complete, you need to calculate the number of remaining nobles.
Note that the results of the process are not carried over between queries, that is, every process starts with all nobles being alive!

Input
The first line contains the integers $n$ and $m$ ($1 \le n \le 2\cdot 10^5$, $0 \le m \le 2\cdot 10^5$) — the number of nobles and number of original friendships respectively.
The next $m$ lines each contain the integers $u$ and $v$ ($1 \le u,v \le n$, $u \ne v$), describing a friendship. No friendship is listed twice.
The next line contains the integer $q$ ($1 \le q \le 2\cdot {10}^{5}$) — the number of queries.
The next $q$ lines contain the queries themselves, each query has one of the following three formats.
$1$ $u$ $v$ ($1 \le u,v \le n$, $u \ne v$) — add a friendship between $u$ and $v$. It is guaranteed that $u$ and $v$ are not friends at this moment.
$2$ $u$ $v$ ($1 \le u,v \le n$, $u \ne v$) — remove a friendship between $u$ and $v$. It is guaranteed that $u$ and $v$ are friends at this moment.
$3$ — print the answer to the process described in the statement.

Output
For each type $3$ query print one integer to a new line. It is guaranteed that there will be at least one type $3$ query.

Note
Consider the first example. In the first type 3 query, we have the diagram below.
In the first round of the process, noble $1$ is weaker than all of his friends ($2$ and $3$), and is thus killed. No other noble is vulnerable in round 1. In round 2, noble $3$ is weaker than his only friend, noble $4$, and is therefore killed. At this point, the process ends, and the answer is $2$.
[img] In the second type 3 query, the only surviving noble is $4$.

The second example consists of only one type $3$ query. In the first round, two nobles are killed, and in the second round, one noble is killed. The final answer is $1$, since only one noble survives.
[img]


---

## 1551B2 (rating 1400)
**Title:** Wonderful Coloring - 2
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This problem is an extension of the problem "Wonderful Coloring - 1". It has quite many differences, so you should read this statement completely.
Recently, Paul and Mary have found a new favorite sequence of integers $a_1, a_2, \dots, a_n$. They want to paint it using pieces of chalk of $k$ colors. The coloring of a sequence is called wonderful if the following conditions are met:
each element of the sequence is either painted in one of $k$ colors or isn't painted;
each two elements which are painted in the same color are different (i. e. there's no two equal values painted in the same color);
let's calculate for each of $k$ colors the number of elements painted in the color — all calculated numbers must be equal;
the total number of painted elements of the sequence is the maximum among all colorings of the sequence which meet the first three conditions.

E. g. consider a sequence $a=[3, 1, 1, 1, 1, 10, 3, 10, 10, 2]$ and $k=3$. One of the wonderful colorings of the sequence is shown in the figure.
[img] The example of a wonderful coloring of the sequence $a=[3, 1, 1, 1, 1, 10, 3, 10, 10, 2]$ and $k=3$. Note that one of the elements isn't painted. Help Paul and Mary to find a wonderful coloring of a given sequence $a$.

Input
The first line contains one integer $t$ ($1 \le t \le 10000$) — the number of test cases. Then $t$ test cases follow.
Each test case consists of two lines. The first one contains two integers $n$ and $k$ ($1 \le n \le 2\cdot10^5$, $1 \le k \le n$) — the length of a given sequence and the number of colors, respectively. The second one contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$).
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
Output $t$ lines, each of them must contain a description of a wonderful coloring for the corresponding test case.
Each wonderful coloring must be printed as a sequence of $n$ integers $c_1, c_2, \dots, c_n$ ($0 \le c_i \le k$) separated by spaces where
$c_i=0$, if $i$-th element isn't painted;
$c_i \gt 0$, if $i$-th element is painted in the $c_i$-th color.

Remember that you need to maximize the total count of painted elements for the wonderful coloring. If there are multiple solutions, print any one.

Note
In the first test case, the answer is shown in the figure in the statement. The red color has number $1$, the blue color — $2$, the green — $3$.


---

## 1559D1 (rating 1400)
**Title:** Mocha and Diana (Easy Version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The only difference between the two versions is the constraint on $n$. You can make hacks only if all versions of the problem are solved.
A forest is an undirected graph without cycles (not necessarily connected).
Mocha and Diana are friends in Zhijiang, both of them have a forest with nodes numbered from $1$ to $n$, and they would like to add edges to their forests such that:
After adding edges, both of their graphs are still forests.
They add the same edges. That is, if an edge $(u, v)$ is added to Mocha's forest, then an edge $(u, v)$ is added to Diana's forest, and vice versa.

Mocha and Diana want to know the maximum number of edges they can add, and which edges to add.

Input
The first line contains three integers $n$, $m_1$ and $m_2$ ($1 \le n \le 1000$, $0 \le m_1, m_2 \lt n$) — the number of nodes and the number of initial edges in Mocha's forest and Diana's forest.
Each of the next $m_1$ lines contains two integers $u$ and $v$ ($1 \le u, v \le n$, $u \neq v$) — the edges in Mocha's forest.
Each of the next $m_2$ lines contains two integers $u$ and $v$ ($1 \le u, v \le n$, $u \neq v$) — the edges in Diana's forest.

Output
The first line contains only one integer $h$, the maximum number of edges Mocha and Diana can add (in each forest).
Each of the next $h$ lines contains two integers $u$ and $v$ ($1 \le u, v \le n$, $u \neq v$) — the edge you add each time.
If there are multiple correct answers, you can print any one of them.

Note
In the first example, we cannot add any edge.
In the second example, the initial forests are as follows.
[img]
We can add an edge $(2, 4)$.
[img]


---

## 1573B (rating 1400)
**Title:** Swaps
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two arrays $a$ and $b$ of length $n$. Array $a$ contains each odd integer from $1$ to $2n$ in an arbitrary order, and array $b$ contains each even integer from $1$ to $2n$ in an arbitrary order.
You can perform the following operation on those arrays:
choose one of the two arrays
pick an index $i$ from $1$ to $n-1$
swap the $i$-th and the $(i+1)$-th elements of the chosen array

Compute the minimum number of operations needed to make array $a$ lexicographically smaller than array $b$.For two different arrays $x$ and $y$ of the same length $n$, we say that $x$ is lexicographically smaller than $y$ if in the first position where $x$ and $y$ differ, the array $x$ has a smaller element than the corresponding element in $y$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$).
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the arrays.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 2n$, all $a_i$ are odd and pairwise distinct) — array $a$.
The third line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le 2n$, all $b_i$ are even and pairwise distinct) — array $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print one integer: the minimum number of operations needed to make array $a$ lexicographically smaller than array $b$.
We can show that an answer always exists.

Note
In the first example, the array $a$ is already lexicographically smaller than array $b$, so no operations are required.
In the second example, we can swap $5$ and $3$ and then swap $2$ and $4$, which results in $[3, 5, 1]$ and $[4, 2, 6]$. Another correct way is to swap $3$ and $1$ and then swap $5$ and $1$, which results in $[1, 5, 3]$ and $[2, 4, 6]$. Yet another correct way is to swap $4$ and $6$ and then swap $2$ and $6$, which results in $[5, 3, 1]$ and $[6, 2, 4]$.


---

## 1579D (rating 1400)
**Title:** Productive Meeting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

An important meeting is to be held and there are exactly $n$ people invited. At any moment, any two people can step back and talk in private. The same two people can talk several (as many as they want) times per meeting.
Each person has limited sociability. The sociability of the $i$-th person is a non-negative integer $a_i$. This means that after exactly $a_i$ talks this person leaves the meeting (and does not talk to anyone else anymore). If $a_i = 0$, the $i$-th person leaves the meeting immediately after it starts.
A meeting is considered most productive if the maximum possible number of talks took place during it.
You are given an array of sociability $a$, determine which people should talk to each other so that the total number of talks is as large as possible.

Input
The first line contains an integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The next $2t$ lines contain descriptions of the test cases.
The first line of each test case description contains an integer $n$ ($2 \le n \le 2 \cdot 10^5$) —the number of people in the meeting. The second line consists of $n$ space-separated integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 2 \cdot 10^5$) — the sociability parameters of all people.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$. It is also guaranteed that the sum of all $a_i$ (over all test cases and all $i$) does not exceed $2 \cdot 10^5$.

Output
Print $t$ answers to all test cases.
On the first line of each answer print the number $k$ — the maximum number of talks possible in a meeting.
On each of the next $k$ lines print two integers $i$ and $j$ ($1 \le i, j \le n$ and $i \neq j$) — the numbers of people who will have another talk.
If there are several possible answers, you may print any of them.


---

## 1600J (rating 1400)
**Title:** Robot Factory
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have received data from a Bubble bot. You know your task is to make factory facilities, but before you even start, you need to know how big the factory is and how many rooms it has. When you look at the data you see that you have the dimensions of the construction, which is in rectangle shape: N x M.
Then in the next N lines you have M numbers. These numbers represent factory tiles and they can go from 0 to 15. Each of these numbers should be looked in its binary form. Because from each number you know on which side the tile has walls. For example number 10 in it's binary form is 1010, which means that it has a wall from the North side, it doesn't have a wall from the East, it has a wall on the South side and it doesn't have a wall on the West side. So it goes North, East, South, West.
It is guaranteed that the construction always has walls on it's edges. The input will be correct.
Your task is to print the size of the rooms from biggest to smallest.

Input
The first line has two numbers which are N and M, the size of the construction. Both are integers:
$n$ ($1 \leq n \leq 10^3$)
$m$ ($1 \leq m \leq 10^3$)
Next N x M numbers represent each tile of construction.

Output
Once you finish processing the data your output consists of one line sorted from biggest to smallest room sizes.


---

## 1605C (rating 1400)
**Title:** Dominant Character
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ashish has a string $s$ of length $n$ containing only characters 'a', 'b' and 'c'.
He wants to find the length of the smallest substring, which satisfies the following conditions:
Length of the substring is at least $2$
'a' occurs strictly more times in this substring than 'b'
'a' occurs strictly more times in this substring than 'c'

Ashish is busy planning his next Codeforces round. Help him solve the problem.
A string $a$ is a substring of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.

Input
The first line contains a single integer $t$ $(1 \le t \le 10^{5})$ — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ $(2 \le n \le 10^{6})$ — the length of the string $s$.
The second line of each test case contains a string $s$ consisting only of characters 'a', 'b' and 'c'.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^{6}$.

Output
For each test case, output the length of the smallest substring which satisfies the given conditions or print $-1$ if there is no such substring.

Note
Consider the first test case. In the substring "aa", 'a' occurs twice, while 'b' and 'c' occur zero times. Since 'a' occurs strictly more times than 'b' and 'c', the substring "aa" satisfies the condition and the answer is $2$. The substring "a" also satisfies this condition, however its length is not at least $2$.
In the second test case, it can be shown that in none of the substrings of "cbabb" does 'a' occur strictly more times than 'b' and 'c' each.
In the third test case, "cacabccc", the length of the smallest substring that satisfies the conditions is $3$.


---

## 1606C (rating 1400)
**Title:** Banknotes
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In Berland, $n$ different types of banknotes are used. Banknotes of the $i$-th type have denomination $10^{a_i}$ burles (burles are the currency used in Berland); the denomination of banknotes of the first type is exactly $1$.
Let's denote $f(s)$ as the minimum number of banknotes required to represent exactly $s$ burles. For example, if the denominations of banknotes used in Berland are $1$, $10$ and $100$, then $f(59) = 14$: $9$ banknotes with denomination of $1$ burle and $5$ banknotes with denomination of $10$ burles can be used to represent exactly $9 \cdot 1 + 5 \cdot 10 = 59$ burles, and there's no way to do it with fewer banknotes.
For a given integer $k$, find the minimum positive number of burles $s$ that cannot be represented with $k$ or fewer banknotes (that is, $f(s) \gt k$).

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 10; 1 \le k \le 10^9$).
The next line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 = a_1 \lt a_2 \lt \dots \lt a_n \le 9$).

Output
For each test case, print one integer — the minimum positive number of burles $s$ that cannot be represented with $k$ or fewer banknotes.


---

## 1609C (rating 1400)
**Title:** Complex Market Analysis
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

[img] While performing complex market analysis William encountered the following problem:
For a given array $a$ of size $n$ and a natural number $e$, calculate the number of pairs of natural numbers $(i, k)$ which satisfy the following conditions:
$1 \le i, k$
$i + e \cdot k \le n$.
Product $a_i \cdot a_{i + e} \cdot a_{i + 2 \cdot e} \cdot \ldots \cdot a_{i + k \cdot e} $ is a prime number.

A prime number (or a prime) is a natural number greater than 1 that is not a product of two smaller natural numbers.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). Description of the test cases follows.
The first line of each test case contains two integers $n$ and $e$ $(1 \le e \le n \le 2 \cdot 10^5)$, the number of items in the array and number $e$, respectively.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ $(1 \le a_i \le 10^6)$, the contents of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case output the answer in the following format:
Output one line containing the number of pairs of numbers $(i, k)$ which satisfy the conditions.

Note
In the first example test case two pairs satisfy the conditions:
$i = 2, k = 1$, for which the product is: $a_{2} \cdot a_{5} = 2$ which is a prime number.
$i = 3, k = 1$, for which the product is: $a_{3} \cdot a_{6} = 19$ which is a prime number.

In the second example test case there are no pairs that satisfy the conditions.
In the third example test case four pairs satisfy the conditions:
$i = 1, k = 1$, for which the product is: $a_{1} \cdot a_{4} = 2$ which is a prime number.
$i = 1, k = 2$, for which the product is: $a_{1} \cdot a_{4} \cdot a_{7} = 2$ which is a prime number.
$i = 3, k = 1$, for which the product is: $a_{3} \cdot a_{6} = 2$ which is a prime number.
$i = 6, k = 1$, for which the product is: $a_{6} \cdot a_{9} = 2$ which is a prime number.

In the fourth example test case there are no pairs that satisfy the conditions.
In the fifth example test case five pairs satisfy the conditions:
$i = 1, k = 1$, for which the product is: $a_{1} \cdot a_{2} = 2$ which is a prime number.
$i = 1, k = 2$, for which the product is: $a_{1} \cdot a_{2} \cdot a_{3} = 2$ which is a prime number.
$i = 1, k = 3$, for which the product is: $a_{1} \cdot a_{2} \cdot a_{3} \cdot a_{4} = 2$ which is a prime number.
$i = 2, k = 1$, for which the product is: $a_{2} \cdot a_{3} = 2$ which is a prime number.
$i = 2, k = 2$, for which the product is: $a_{2} \cdot a_{3} \cdot a_{4} = 2$ which is a prime number.

In the sixth example test case there are no pairs that satisfy the conditions.


---

## 1624D (rating 1400)
**Title:** Palindromes Coloring
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a string $s$ consisting of lowercase Latin alphabet letters.
You can color some letters in colors from $1$ to $k$. It is not necessary to paint all the letters. But for each color, there must be a letter painted in that color.
Then you can swap any two symbols painted in the same color as many times as you want.
After that, $k$ strings will be created, $i$-th of them will contain all the characters colored in the color $i$, written in the order of their sequence in the string $s$.
Your task is to color the characters of the string so that all the resulting $k$ strings are palindromes, and the length of the shortest of these $k$ strings is as large as possible.
Read the note for the first test case of the example if you need a clarification.
Recall that a string is a palindrome if it reads the same way both from left to right and from right to left. For example, the strings abacaba, cccc, z and dxd are palindromes, but the strings abab and aaabaa — are not.

Input
The first line of input data contains a single integer $t$ ($1 \le t \le 10^4$) — the number of input data sets in the test.
The descriptions of the input data sets follow.
The first line of the description of each input data set contains two integers $n$ and $k$ ($1 \le k \le n \le 2 \cdot 10^5$) — the length of the string and the number of colors in which its letters can be painted. The second line of the description of each input data set contains a string $s$ of length $n$ consisting of lowercase letters of the Latin alphabet.
It is guaranteed that the sum of n over all test cases does not exceed $2 \cdot 10^5$.

Output
For each set of input data, output a single integer — the maximum length of the shortest palindrome string that can be obtained.

Note
In the first test case, $s$="bxyaxzay", $k=2$. We use indices in the string from $1$ to $8$. The following coloring will work: $\mathtt{\mathbf{\color{red}{b}\color{blue}{xy}\color{red}{a}\color{blue}{x}z\color{red}{a}\color{blue}{y}}}$ (the letter z remained uncolored). After painting: swap two red characters (with the indices $1$ and $4$), we get $\mathtt{\mathbf{\color{red}{a}\color{blue}{xy}\color{red}{b}\color{blue}{x}z\color{red}{a}\color{blue}{y}}}$;
swap two blue characters (with the indices $5$ and $8$), we get $\mathtt{\mathbf{\color{red}{a}\color{blue}{xy}\color{red}{b}\color{blue}{y}z\color{red}{a}\color{blue}{x}}}$.

Now, for each of the two colors we write out the corresponding characters from left to right, we get two strings $\mathtt{\mathbf{\color{red}{aba}}}$ and $\mathtt{\mathbf{\color{blue}{xyyx}}}$. Both of them are palindromes, the length of the shortest is $3$. It can be shown that the greatest length of the shortest palindrome cannot be achieved.

In the second set of input data, the following coloring is suitable: $[1, 1, 2, 2, 3, 3]$. There is no need to swap characters. Both received strings are equal to aa, they are palindromes and their length is $2$.
In the third set of input data, you can color any character and take it into a string.
In the fourth set of input data, you can color the $i$th character in the color $i$.
In the fifth set of input data can be colored in each of the colors of one character.
In the sixth set of input data, the following coloring is suitable: $[1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 0]$. Rearrange the characters so as to get the palindromes abcba and acbca.


---

## 1627C (rating 1400)
**Title:** Not Assigning
*time limit: 1.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a tree of $n$ vertices numbered from $1$ to $n$, with edges numbered from $1$ to $n-1$. A tree is a connected undirected graph without cycles. You have to assign integer weights to each edge of the tree, such that the resultant graph is a prime tree.
A prime tree is a tree where the weight of every path consisting of one or two edges is prime. A path should not visit any vertex twice. The weight of a path is the sum of edge weights on that path.
Consider the graph below. It is a prime tree as the weight of every path of two or less edges is prime. For example, the following path of two edges: $2 \to 1 \to 3$ has a weight of $11 + 2 = 13$, which is prime. Similarly, the path of one edge: $4 \to 3$ has a weight of $5$, which is also prime.
[img] Print any valid assignment of weights such that the resultant tree is a prime tree. If there is no such assignment, then print $-1$. It can be proven that if a valid assignment exists, one exists with weights between $1$ and $10^5$ as well.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains one integer $n$ ($2 \leq n \leq 10^5$) — the number of vertices in the tree.
Then, $n-1$ lines follow. The $i$-th line contains two integers $u$ and $v$ ($1 \leq u, v \leq n$) denoting that edge number $i$ is between vertices $u$ and $v$. It is guaranteed that the edges form a tree.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, if a valid assignment exists, then print a single line containing $n-1$ integers $a_1, a_2, \dots, a_{n-1}$ ($1 \leq a_i \le 10^5$), where $a_i$ denotes the weight assigned to the edge numbered $i$. Otherwise, print $-1$.
If there are multiple solutions, you may print any.

Note
For the first test case, there are only two paths having one edge each: $1 \to 2$ and $2 \to 1$, both having a weight of $17$, which is prime.
[img] The second test case is described in the statement.
It can be proven that no such assignment exists for the third test case.


---

## 1628A (rating 1400)
**Title:** Meximum Array
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Mihai has just learned about the MEX concept and since he liked it so much, he decided to use it right away.
Given an array $a$ of $n$ non-negative integers, Mihai wants to create a new array $b$ that is formed in the following way:
While $a$ is not empty:
Choose an integer $k$ ($1 \leq k \leq |a|$).
Append the MEX of the first $k$ numbers of the array $a$ to the end of array $b$ and erase them from the array $a$, shifting the positions of the remaining numbers in $a$.

But, since Mihai loves big arrays as much as the MEX concept, he wants the new array $b$ to be the lexicographically maximum. So, Mihai asks you to tell him what the maximum array $b$ that can be created by constructing the array optimally is.
An array $x$ is lexicographically greater than an array $y$ if in the first position where $x$ and $y$ differ $x_i \gt y_i$ or if $|x| \gt |y|$ and $y$ is a prefix of $x$ (where $|x|$ denotes the size of the array $x$).
The MEX of a set of non-negative integers is the minimal non-negative integer such that it is not in the set. For example, MEX({${1, 2, 3}$}) $= 0$ and MEX({${0, 1, 2, 4, 5}$}) $= 3$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$) — the number of elements in the array $a$.
The second line of each test case contains $n$ non-negative integers $a_1, \ldots, a_n$ ($0 \leq a_i \leq n$), where $a_i$ is the $i$-th integer from the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print $m$ — the length of the maximum array $b$ Mihai can create, followed by $m$ integers denoting the elements of the array $b$.

Note
In the first test case, the lexicographically maximum array $b$ is obtained by selecting $k=5$, resulting in the $MEX$ of the whole array $a$. It is lexicographically maximum because an array starting with a smaller number than $4$ is lexicographically smaller, and choosing a $k \lt 5$ would result in an array starting with a number smaller than $4$.
In the second test case, there are two ways to obtain the maximum array: first selecting $k=6$, then $k=2$, or first selecting $k=7$ and then $k=1$.


---

## 1634B (rating 1400)
**Title:** Fortune Telling
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Haha, try to solve this, SelectorUnlimited!
— antontrygubO_o

Your friends Alice and Bob practice fortune telling.
Fortune telling is performed as follows. There is a well-known array $a$ of $n$ non-negative integers indexed from $1$ to $n$. The tellee starts with some non-negative number $d$ and performs one of the two operations for each $i = 1, 2, \ldots, n$, in the increasing order of $i$. The possible operations are:
replace their current number $d$ with $d + a_i$
replace their current number $d$ with $d \oplus a_i$ (hereinafter $\oplus$ denotes the bitwise XOR operation)

Notice that the chosen operation may be different for different $i$ and for different tellees.
One time, Alice decided to start with $d = x$ and Bob started with $d = x + 3$. Each of them performed fortune telling and got a particular number in the end. Notice that the friends chose operations independently of each other, that is, they could apply different operations for the same $i$.
You learnt that either Alice or Bob ended up with number $y$ in the end, but you don't know whose of the two it was. Given the numbers Alice and Bob started with and $y$, find out who (Alice or Bob) could get the number $y$ after performing the operations. It is guaranteed that on the jury tests, exactly one of your friends could have actually gotten that number.
Hacks
You cannot make hacks in this problem.

Input
On the first line of the input, you are given one number $t$ ($1 \le t \le 10^4$) — the number of test cases. The following $2 \cdot t$ lines contain test cases.
The first line of each test case contains three numbers $n$, $x$, $y$ ($1 \le n \le 10^5$, $0 \le x \le 10^9$, $0 \le y \le 10^{15}$) — the length of array $a$, Alice's initial number (Bob's initial number is therefore $x+3$), and the number that one of the two friends got in the end.
The second line of each test case contains $n$ numbers — the array $a$ ($0 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, print the name of the friend who could get the number $y$: "Alice" or "Bob".

Note
In the first test case, Alice could get $9$ using the following operations: $7 + 2 = 9$.
In the second test case, Alice could get $2$ using this operations: $(0 + 1) \oplus 3 = 2$.
In the third test case, Bob started with $x+3 = 0+3=3$ and could get $1$ this way: $(((3 + 1) + 2) \oplus 3) \oplus 4 = 1$.


---

## 1644C (rating 1400)
**Title:** Increase Subarray Sums
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$, consisting of $n$ integers. You are also given an integer value $x$.
Let $f(k)$ be the maximum sum of a contiguous subarray of $a$ after applying the following operation: add $x$ to the elements on exactly $k$ distinct positions. An empty subarray should also be considered, it has sum $0$.
Note that the subarray doesn't have to include all of the increased elements.
Calculate the maximum value of $f(k)$ for all $k$ from $0$ to $n$ independently.

Input
The first line contains a single integer $t$ ($1 \le t \le 5000$) — the number of testcases.
The first line of the testcase contains two integers $n$ and $x$ ($1 \le n \le 5000$; $0 \le x \le 10^5$) — the number of elements in the array and the value to add.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($-10^5 \le a_i \le 10^5$).
The sum of $n$ over all testcases doesn't exceed $5000$.

Output
For each testcase, print $n + 1$ integers — the maximum value of $f(k)$ for all $k$ from $0$ to $n$ independently.

Note
In the first testcase, it doesn't matter which elements you add $x$ to. The subarray with the maximum sum will always be the entire array. If you increase $k$ elements by $x$, $k \cdot x$ will be added to the sum.
In the second testcase:
For $k = 0$, the empty subarray is the best option.
For $k = 1$, it's optimal to increase the element at position $3$. The best sum becomes $-1 + 5 = 4$ for a subarray $[3, 3]$.
For $k = 2$, it's optimal to increase the element at position $3$ and any other element. The best sum is still $4$ for a subarray $[3, 3]$.
For $k = 3$, you have to increase all elements. The best sum becomes $(-2 + 5) + (-7 + 5) + (-1 + 5) = 5$ for a subarray $[1, 3]$.


---

## 1648A (rating 1400)
**Title:** Weird Sum
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Egor has a table of size $n \times m$, with lines numbered from $1$ to $n$ and columns numbered from $1$ to $m$. Each cell has a color that can be presented as an integer from $1$ to $10^5$.
Let us denote the cell that lies in the intersection of the $r$-th row and the $c$-th column as $(r, c)$. We define the manhattan distance between two cells $(r_1, c_1)$ and $(r_2, c_2)$ as the length of a shortest path between them where each consecutive cells in the path must have a common side. The path can go through cells of any color. For example, in the table $3 \times 4$ the manhattan distance between $(1, 2)$ and $(3, 3)$ is $3$, one of the shortest paths is the following: $(1, 2) \to (2, 2) \to (2, 3) \to (3, 3)$.
Egor decided to calculate the sum of manhattan distances between each pair of cells of the same color. Help him to calculate this sum.

Input
The first line contains two integers $n$ and $m$ ($1 \leq n \le m$, $n \cdot m \leq 100\,000$) — number of rows and columns in the table.
Each of next $n$ lines describes a row of the table. The $i$-th line contains $m$ integers $c_{i1}, c_{i2}, \ldots, c_{im}$ ($1 \le c_{ij} \le 100\,000$) — colors of cells in the $i$-th row.

Output
Print one integer — the the sum of manhattan distances between each pair of cells of the same color.

Note
In the first sample there are three pairs of cells of same color: in cells $(1, 1)$ and $(2, 3)$, in cells $(1, 2)$ and $(2, 2)$, in cells $(1, 3)$ and $(2, 1)$. The manhattan distances between them are $3$, $1$ and $3$, the sum is $7$.


---

## 1654C (rating 1400)
**Title:** Alice and the Cake
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice has a cake, and she is going to cut it. She will perform the following operation $n-1$ times: choose a piece of the cake (initially, the cake is all one piece) with weight $w\ge 2$ and cut it into two smaller pieces of weight $\lfloor\frac{w}{2}\rfloor$ and $\lceil\frac{w}{2}\rceil$ ($\lfloor x \rfloor$ and $\lceil x \rceil$ denote floor and ceiling functions, respectively).
After cutting the cake in $n$ pieces, she will line up these $n$ pieces on a table in an arbitrary order. Let $a_i$ be the weight of the $i$-th piece in the line.
You are given the array $a$. Determine whether there exists an initial weight and sequence of operations which results in $a$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$).
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single line: print YES if the array $a$ could have resulted from Alice's operations, otherwise print NO.
You may print each letter in any case (for example, YES, Yes, yes, yEs will all be recognized as positive answer).

Note
In the first test case, it's possible to get the array $a$ by performing $0$ operations on a cake with weight $327$.
In the second test case, it's not possible to get the array $a$.
In the third test case, it's possible to get the array $a$ by performing $1$ operation on a cake with weight $1\,970\,429\,473$:
Cut it in half, so that the weights are $[985\,214\,736, 985\,214\,737]$.

Note that the starting weight can be greater than $10^9$.In the fourth test case, it's possible to get the array $a$ by performing $2$ operations on a cake with weight $6$:
Cut it in half, so that the weights are $[3,3]$.
Cut one of the two pieces with weight $3$, so that the new weights are $[1, 2, 3]$ which is equivalent to $[2, 3, 1]$ up to reordering.


---

## 1670C (rating 1400)
**Title:** Where is the Pizza?
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

While searching for the pizza, baby Hosssam came across two permutations $a$ and $b$ of length $n$.
Recall that a permutation is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array) and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).
Baby Hosssam forgot about the pizza and started playing around with the two permutations. While he was playing with them, some elements of the first permutation got mixed up with some elements of the second permutation, and to his surprise those elements also formed a permutation of size $n$.
Specifically, he mixed up the permutations to form a new array $c$ in the following way.
For each $i$ ($1\le i\le n$), he either made $c_i=a_i$ or $c_i=b_i$.
The array $c$ is a permutation.

You know permutations $a$, $b$, and values at some positions in $c$. Please count the number different permutations $c$ that are consistent with the described process and the given values. Since the answer can be large, print it modulo $10^9+7$.
It is guaranteed that there exists at least one permutation $c$ that satisfies all the requirements.

Input
The first line contains an integer $t$ ($1 \le t \le 10^5$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1\le n\le 10^5$) — the length of the permutations.
The next line contains $n$ distinct integers $a_1,a_2,\ldots,a_n$ ($1\le a_i\le n$) — the first permutation.
The next line contains $n$ distinct integers $b_1,b_2,\ldots,b_n$ ($1\le b_i\le n$) — the second permutation.
The next line contains $n$ distinct integers $d_1,d_2,\ldots,d_n$ ($d_i$ is either $0$, $a_i$, or $b_i$) — the description of the known values of $c$. If $d_i=0$, then there are no requirements on the value of $c_i$. Otherwise, it is required that $c_i=d_i$.
It is guaranteed that there exists at least one permutation $c$ that satisfies all the requirements.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5 \cdot 10^5$.

Output
For each test case, print the number of possible permutations $c$, modulo $10^9+7$.

Note
In the first test case, there are $4$ distinct permutation that can be made using the process: $[2,3,1,4,5,6,7]$, $[2,3,1,7,6,5,4]$, $[2,3,1,4,6,5,7]$, $[2,3,1,7,5,6,4]$.
In the second test case, there is only one distinct permutation that can be made using the process: $[1]$.
In the third test case, there are $2$ distinct permutation that can be made using the process: $[6,5,2,1,4,3]$, $[6,5,3,1,4,2]$.
In the fourth test case, there are $2$ distinct permutation that can be made using the process: $[1,2,8,7,4,3,6,5]$, $[1,6,4,7,2,3,8,5]$.
In the fifth test case, there is only one distinct permutation that can be made using the process: $[1,9,2,3,4,10,8,6,7,5]$.


---

## 1676H1 (rating 1400)
**Title:** Maximum Crossings (Easy Version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

The only difference between the two versions is that in this version $n \leq 1000$ and the sum of $n$ over all test cases does not exceed $1000$.
A terminal is a row of $n$ equal segments numbered $1$ to $n$ in order. There are two terminals, one above the other.
You are given an array $a$ of length $n$. For all $i = 1, 2, \dots, n$, there should be a straight wire from some point on segment $i$ of the top terminal to some point on segment $a_i$ of the bottom terminal. You can't select the endpoints of a segment. For example, the following pictures show two possible wirings if $n=7$ and $a=[4,1,4,6,7,7,5]$.
[img] A crossing occurs when two wires share a point in common. In the picture above, crossings are circled in red.
What is the maximum number of crossings there can be if you place the wires optimally?

Input
The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 1000$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq n$) — the elements of the array.
The sum of $n$ across all test cases does not exceed $1000$.

Output
For each test case, output a single integer — the maximum number of crossings there can be if you place the wires optimally.

Note
The first test case is shown in the second picture in the statement.
In the second test case, the only wiring possible has the two wires cross, so the answer is $1$.
In the third test case, the only wiring possible has one wire, so the answer is $0$.


---

## 1679C (rating 1400)
**Title:** Rooks Defenders
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You have a square chessboard of size $n \times n$. Rows are numbered from top to bottom with numbers from $1$ to $n$, and columns — from left to right with numbers from $1$ to $n$. So, each cell is denoted with pair of integers $(x, y)$ ($1 \le x, y \le n$), where $x$ is a row number and $y$ is a column number.
You have to perform $q$ queries of three types:
Put a new rook in cell $(x, y)$.
Remove a rook from cell $(x, y)$. It's guaranteed that the rook was put in this cell before.
Check if each cell of subrectangle $(x_1, y_1) - (x_2, y_2)$ of the board is attacked by at least one rook.

Subrectangle is a set of cells $(x, y)$ such that for each cell two conditions are satisfied: $x_1 \le x \le x_2$ and $y_1 \le y \le y_2$.
Recall that cell $(a, b)$ is attacked by a rook placed in cell $(c, d)$ if either $a = c$ or $b = d$. In particular, the cell containing a rook is attacked by this rook.

Input
The first line contains two integers $n$ and $q$ ($1 \le n \le 10^5$, $1 \le q \le 2 \cdot 10^5$) — the size of the chessboard and the number of queries, respectively.
Each of the following $q$ lines contains description of a query. Description begins with integer $t$ ($t \in \{1, 2, 3\}$) which denotes type of a query:
If $t = 1$, two integers $x$ and $y$ follows ($1 \le x, y \le n$) — coordinated of the cell where the new rook should be put in. It's guaranteed that there is no rook in the cell $(x, y)$ at the moment of the given query.
If $t = 2$, two integers $x$ and $y$ follows ($1 \le x, y \le n$) — coordinates of the cell to remove a rook from. It's guaranteed that there is a rook in the cell $(x, y)$ at the moment of the given query.
If $t = 3$, four integers $x_1, y_1, x_2$ and $y_2$ follows ($1 \le x_1 \le x_2 \le n$, $1 \le y_1 \le y_2 \le n$) — subrectangle to check if each cell of it is attacked by at least one rook.

It's guaranteed that among $q$ queries there is at least one query of the third type.

Output
Print the answer for each query of the third type in a separate line. Print "Yes" (without quotes) if each cell of the subrectangle is attacked by at least one rook.
Otherwise print "No" (without quotes).

Note
Consider example. After the first two queries the board will look like the following picture (the letter $R$ denotes cells in which rooks are located, the subrectangle of the query of the third type is highlighted in green):
[img] Chessboard after performing the third and the fourth queries:
[img] Chessboard after performing the fifth and the sixth queries:
[img] Chessboard after performing the seventh and the eighth queries:
[img] Chessboard after performing the last two queries:
[img]


---

## 1682C (rating 1400)
**Title:** LIS or Reverse LIS?
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ positive integers.
Let $\text{LIS}(a)$ denote the length of longest strictly increasing subsequence of $a$. For example,
$\text{LIS}([2, \underline{1}, 1, \underline{3}])$ = $2$.
$\text{LIS}([\underline{3}, \underline{5}, \underline{10}, \underline{20}])$ = $4$.
$\text{LIS}([3, \underline{1}, \underline{2}, \underline{4}])$ = $3$.

We define array $a'$ as the array obtained after reversing the array $a$ i.e. $a' = [a_n, a_{n-1}, \ldots , a_1]$.
The beauty of array $a$ is defined as $min(\text{LIS}(a),\text{LIS}(a'))$.
Your task is to determine the maximum possible beauty of the array $a$ if you can rearrange the array $a$ arbitrarily.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ $(1 \leq t \leq 10^4)$ — the number of test cases. Description of the test cases follows.
The first line of each test case contains a single integer $n$ $(1 \leq n \leq 2\cdot 10^5)$ — the length of array $a$.
The second line of each test case contains $n$ integers $a_1,a_2, \ldots ,a_n$ $(1 \leq a_i \leq 10^9)$ — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output a single integer — the maximum possible beauty of $a$ after rearranging its elements arbitrarily.

Note
In the first test case, $a$ = $[6, 6, 6]$ and $a'$ = $[6, 6, 6]$. $\text{LIS}(a) = \text{LIS}(a')$ = $1$. Hence the beauty is $min(1, 1) = 1$.
In the second test case, $a$ can be rearranged to $[2, 5, 4, 5, 4, 2]$. Then $a'$ = $[2, 4, 5, 4, 5, 2]$. $\text{LIS}(a) = \text{LIS}(a') = 3$. Hence the beauty is $3$ and it can be shown that this is the maximum possible beauty.
In the third test case, $a$ can be rearranged to $[1, 2, 3, 2]$. Then $a'$ = $[2, 3, 2, 1]$. $\text{LIS}(a) = 3$, $\text{LIS}(a') = 2$. Hence the beauty is $min(3, 2) = 2$ and it can be shown that $2$ is the maximum possible beauty.


---

## 1684C (rating 1400)
**Title:** Column Swapping
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a grid with $n$ rows and $m$ columns, where each cell has a positive integer written on it. Let's call a grid good, if in each row the sequence of numbers is sorted in a non-decreasing order. It means, that for each $1 \le i \le n$ and $2 \le j \le m$ the following holds: $a_{i,j} \ge a_{i, j-1}$.
You have to to do the following operation exactly once: choose two columns with indexes $i$ and $j$ (not necessarily different), $1 \le i, j \le m$, and swap them.
You are asked to determine whether it is possible to make the grid good after the swap and, if it is, find the columns that need to be swapped.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). Description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 2 \cdot 10^5$) — the number of rows and columns respectively.
Each of the next $n$ rows contains $m$ integers, $j$-th element of $i$-th row is $a_{i,j}$ ($1 \le a_{i,j} \le 10^9$) — the number written in the $j$-th cell of the $i$-th row.
It's guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
If after the swap it is impossible to get a good grid, output $-1$.
In the other case output $2$ integers — the indices of the columns that should be swapped to get a good grid.
If there are multiple solutions, print any.

Note
In the first test case the grid is initially good, so we can, for example, swap the first column with itself.
In the second test case it is impossible to make the grid good.
In the third test case it is needed to swap the first and the second column, then the grid becomes good.


---

## 1691C (rating 1400)
**Title:** Sum of Substrings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary string $s$ of length $n$.
Let's define $d_i$ as the number whose decimal representation is $s_i s_{i+1}$ (possibly, with a leading zero). We define $f(s)$ to be the sum of all the valid $d_i$. In other words, $f(s) = \sum\limits_{i=1}^{n-1} d_i$.
For example, for the string $s = 1011$:
$d_1 = 10$ (ten);
$d_2 = 01$ (one)
$d_3 = 11$ (eleven);
$f(s) = 10 + 01 + 11 = 22$.

In one operation you can swap any two adjacent elements of the string. Find the minimum value of $f(s)$ that can be achieved if at most $k$ operations are allowed.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$). Description of the test cases follows.
First line of each test case contains two integers $n$ and $k$ ($2 \le n \le 10^5$, $0 \le k \le 10^9$) — the length of the string and the maximum number of operations allowed.
The second line of each test case contains the binary string $s$ of length $n$, consisting of only zeros and ones.
It is also given that sum of $n$ over all the test cases doesn't exceed $10^5$.

Output
For each test case, print the minimum value of $f(s)$ you can obtain with at most $k$ operations.

Note
For the first example, you can't do any operation so the optimal string is $s$ itself. $f(s) = f(1010) = 10 + 01 + 10 = 21$.
For the second example, one of the optimal strings you can obtain is "0011000". The string has an $f$ value of $22$.
For the third example, one of the optimal strings you can obtain is "00011". The string has an $f$ value of $12$.


---

## 1692G (rating 1400)
**Title:** 2^Sort
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given an array $a$ of length $n$ and an integer $k$, find the number of indices $1 \leq i \leq n - k$ such that the subarray $[a_i, \dots, a_{i+k}]$ with length $k+1$ (not with length $k$) has the following property:
If you multiply the first element by $2^0$, the second element by $2^1$, ..., and the ($k+1$)-st element by $2^k$, then this subarray is sorted in strictly increasing order.

More formally, count the number of indices $1 \leq i \leq n - k$ such that $$2^0 \cdot a_i \lt 2^1 \cdot a_{i+1} \lt 2^2 \cdot a_{i+2} \lt \dots \lt 2^k \cdot a_{i+k}.$$
Input
The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases.
The first line of each test case contains two integers $n$, $k$ ($3 \leq n \leq 2 \cdot 10^5$, $1 \leq k \lt n$) — the length of the array and the number of inequalities.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \leq a_i \leq 10^9$) — the elements of the array.
The sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the number of indices satisfying the condition in the statement.

Note
In the first test case, both subarrays satisfy the condition:
$i=1$: the subarray $[a_1,a_2,a_3] = [20,22,19]$, and $1 \cdot 20 \lt 2 \cdot 22 \lt 4 \cdot 19$.
$i=2$: the subarray $[a_2,a_3,a_4] = [22,19,84]$, and $1 \cdot 22 \lt 2 \cdot 19 \lt 4 \cdot 84$.

In the second test case, three subarrays satisfy the condition: $i=1$: the subarray $[a_1,a_2] = [9,5]$, and $1 \cdot 9 \lt 2 \cdot 5$.
$i=2$: the subarray $[a_2,a_3] = [5,3]$, and $1 \cdot 5 \lt 2 \cdot 3$.
$i=3$: the subarray $[a_3,a_4] = [3,2]$, and $1 \cdot 3 \lt 2 \cdot 2$.
$i=4$: the subarray $[a_4,a_5] = [2,1]$, but $1 \cdot 2 = 2 \cdot 1$, so this subarray doesn't satisfy the condition.


---

## 1696C (rating 1400)
**Title:** Fishingprince Plays With Array
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Fishingprince is playing with an array $[a_1,a_2,\dots,a_n]$. He also has a magic number $m$.
He can do the following two operations on it:
Select $1\le i\le n$ such that $a_i$ is divisible by $m$ (that is, there exists an integer $t$ such that $m \cdot t = a_i$). Replace $a_i$ with $m$ copies of $\frac{a_i}{m}$. The order of the other elements doesn't change. For example, when $m=2$ and $a=[2,3]$ and $i=1$, $a$ changes into $[1,1,3]$.
Select $1\le i\le n-m+1$ such that $a_i=a_{i+1}=\dots=a_{i+m-1}$. Replace these $m$ elements with a single $m \cdot a_i$. The order of the other elements doesn't change. For example, when $m=2$ and $a=[3,2,2,3]$ and $i=2$, $a$ changes into $[3,4,3]$.

Note that the array length might change during the process. The value of $n$ above is defined as the current length of the array (might differ from the $n$ in the input).
Fishingprince has another array $[b_1,b_2,\dots,b_k]$. Please determine if he can turn $a$ into $b$ using any number (possibly zero) of operations.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). Description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1\le n\le 5\cdot 10^4$, $2\le m\le 10^9$).
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1\le a_i\le 10^9$).
The third line of each test case contains one integer $k$ ($1\le k\le 5\cdot 10^4$).
The fourth line of each test case contains $k$ integers $b_1,b_2,\ldots,b_k$ ($1\le b_i\le 10^9$).
It is guaranteed that the sum of $n+k$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each testcase, print Yes if it is possible to turn $a$ into $b$, and No otherwise. You can print each letter in any case (upper or lower).

Note
In the first test case of the sample, we can do the second operation with $i=2$: $[1,\color{red}{2,2},4,2]\to [1,\color{red}{4},4,2]$.
In the second testcase of the sample, we can:
do the second operation with $i=2$: $[1,\color{red}{2,2},8,2,2]\to [1,\color{red}{4},8,2,2]$.
do the second operation with $i=4$: $[1,4,8,\color{red}{2,2}]\to [1,4,8,\color{red}{4}]$.
do the first operation with $i=3$: $[1,4,\color{red}{8},4]\to [1,4,\color{red}{4,4},4]$.
do the second operation with $i=2$: $[1,\color{red}{4,4},4,4]\to [1,\color{red}{8},4,4]$.
do the second operation with $i=3$: $[1,8,\color{red}{4,4}]\to [1,8,\color{red}{8}]$.
do the second operation with $i=2$: $[1,\color{red}{8,8}]\to [1,\color{red}{16}]$.


---

## 1697C (rating 1400)
**Title:** awoo's Favorite Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two strings $s$ and $t$, both of length $n$. Each character in both string is 'a', 'b' or 'c'.
In one move, you can perform one of the following actions:
choose an occurrence of "ab" in $s$ and replace it with "ba";
choose an occurrence of "bc" in $s$ and replace it with "cb".

You are allowed to perform an arbitrary amount of moves (possibly, zero). Can you change string $s$ to make it equal to string $t$?

Input
The first line contains a single integer $q$ ($1 \le q \le 10^4$) — the number of testcases.
The first line of each testcase contains a single integer $n$ ($1 \le n \le 10^5$) — the length of strings $s$ and $t$.
The second line contains string $s$ of length $n$. Each character is 'a', 'b' or 'c'.
The third line contains string $t$ of length $n$. Each character is 'a', 'b' or 'c'.
The sum of $n$ over all testcases doesn't exceed $10^5$.

Output
For each testcase, print "YES" if you can change string $s$ to make it equal to string $t$ by performing an arbitrary amount of moves (possibly, zero). Otherwise, print "NO".


---

## 1701C (rating 1400)
**Title:** Schedule Management
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ workers and $m$ tasks. The workers are numbered from $1$ to $n$. Each task $i$ has a value $a_i$ — the index of worker who is proficient in this task.
Every task should have a worker assigned to it. If a worker is proficient in the task, they complete it in $1$ hour. Otherwise, it takes them $2$ hours.
The workers work in parallel, independently of each other. Each worker can only work on one task at once.
Assign the workers to all tasks in such a way that the tasks are completed as early as possible. The work starts at time $0$. What's the minimum time all tasks can be completed by?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains two integers $n$ and $m$ ($1 \le n \le m \le 2 \cdot 10^5$) — the number of workers and the number of tasks.
The second line contains $m$ integers $a_1, a_2, \dots, a_m$ ($1 \le a_i \le n$) — the index of the worker proficient in the $i$-th task.
The sum of $m$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print a single integer — the minimum time all tasks can be completed by.

Note
In the first testcase, the first worker works on tasks $1$ and $3$, and the second worker works on tasks $2$ and $4$. Since they both are proficient in the corresponding tasks, they take $1$ hour on each. Both of them complete $2$ tasks in $2$ hours. Thus, all tasks are completed by $2$ hours.
In the second testcase, it's optimal to assign the first worker to tasks $1, 2$ and $3$ and the second worker to task $4$. The first worker spends $3$ hours, the second worker spends $2$ hours (since they are not proficient in the taken task).
In the third example, each worker can be assigned to the task they are proficient at. Thus, each of them complete their task in $1$ hour.


---

## 1705C (rating 1400)
**Title:** Mark and His Unfinished Essay
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

One night, Mark realized that there is an essay due tomorrow. He hasn't written anything yet, so Mark decided to randomly copy-paste substrings from the prompt to make the essay.
More formally, the prompt is a string $s$ of initial length $n$. Mark will perform the copy-pasting operation $c$ times. Each operation is described by two integers $l$ and $r$, which means that Mark will append letters $s_l s_{l+1} \ldots s_r$ to the end of string $s$. Note that the length of $s$ increases after this operation.
Of course, Mark needs to be able to see what has been written. After copying, Mark will ask $q$ queries: given an integer $k$, determine the $k$-th letter of the final string $s$.

Input
The first line contains a single integer $t$ ($1\leq t\leq 1000$) — the number of test cases.
The first line of each test case contains three integers $n$, $c$, and $q$ ($1\leq n\leq 2\cdot 10^5$, $1\leq c\leq 40$, and $1\leq q\leq 10^4$) — the length of the initial string $s$, the number of copy-pasting operations, and the number of queries, respectively.
The second line of each test case contains a single string $s$ of length $n$. It is guaranteed that $s$ only contains lowercase English letters.
The following $c$ lines describe the copy-pasting operation. Each line contains two integers $l$ and $r$ ($1\leq l\leq r\leq 10^{18}$). It is also guaranteed that $r$ does not exceed the current length of $s$.
The last $q$ lines of each test case describe the queries. Each line contains a single integer $k$ ($1\leq k\leq 10^{18}$). It is also guaranteed that $k$ does not exceed the final length of $s$.
It is guaranteed that the sum of $n$ and $q$ across all test cases does not exceed $2\cdot 10^5$ and $10^4$, respectively.

Output
For each query, print the $k$-th letter of the final string $s$.

Note
In the first test case, the copy-paste process is as follows.
The first step is pasting string $\texttt{mark}$ at the end, yielding the string $\texttt{mark}\color{red}{\texttt{mark}}$.
The second step is pasting string $\texttt{mar}$ at the end, yielding the string $\texttt{markmark}\color{red}{\texttt{mar}}$.
The third step is pasting string $\texttt{rkmark}$ at the end, yielding the string $\texttt{markmarkmar}\color{red}{\texttt{rkmark}}$.

In the second test case, the copy-paste process is as follows.
The first step is pasting string $\texttt{re}$ at the end, yielding the string $\texttt{creamii}\color{red}{\texttt{re}}$.
The second step is pasting string $\texttt{ea}$ at the end, yielding the string $\texttt{creamiire}\color{red}{\texttt{ea}}$.
The third step is pasting string $\texttt{reamiire}$ at the end, yielding the string $\texttt{creamiireea}\color{red}{\texttt{reamiire}}$.


---

## 1706C (rating 1400)
**Title:** Qpwoeirut And The City
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Qpwoeirut has taken up architecture and ambitiously decided to remodel his city.
Qpwoeirut's city can be described as a row of $n$ buildings, the $i$-th ($1 \le i \le n$) of which is $h_i$ floors high. You can assume that the height of every floor in this problem is equal. Therefore, building $i$ is taller than the building $j$ if and only if the number of floors $h_i$ in building $i$ is larger than the number of floors $h_j$ in building $j$.
Building $i$ is cool if it is taller than both building $i-1$ and building $i+1$ (and both of them exist). Note that neither the $1$-st nor the $n$-th building can be cool.
To remodel the city, Qpwoeirut needs to maximize the number of cool buildings. To do this, Qpwoeirut can build additional floors on top of any of the buildings to make them taller. Note that he cannot remove already existing floors.
Since building new floors is expensive, Qpwoeirut wants to minimize the number of floors he builds. Find the minimum number of floors Qpwoeirut needs to build in order to maximize the number of cool buildings.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains the single integer $n$ ($3 \le n \le 10^5$) — the number of buildings in Qpwoeirut's city.
The second line of each test case contains $n$ integers $h_1, h_2, \ldots, h_n$ ($1 \le h_i \le 10^9$) — the number of floors in each of the buildings of the city.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum number of additional floors Qpwoeirut needs to build in order to maximize the number of cool buildings.

Note
In the first test case, it is optimal for Qpwoeirut to make the second building cool by building $2$ additional floors on top of it, making it taller than both of its adjacent buildings. The final heights of buildings will be $[2, \underline{3}, 2]$.
[img][img][img] In the second test case, the number of cool buildings is already maximized, so Qpwoeirut does not need to do anything.
In the third test case, it is optimal for Qpwoeirut to make the third and fifth buildings cool by building $2$ additional floors onto the third building and $1$ additional floor onto the fifth building. The final heights of buildings will be $[3, 1, \underline{6}, 5, \underline{6}, 2]$.
[img][img][img] It can be shown that it is impossible to make more than $2$ of the buildings cool, or to make $2$ buildings cool using fewer than $3$ additional floors.
In the fourth test case, Qpwoeirut can either make the second building cool, or he can make the third building cool. Either way, he will be building $3$ additional floors and maximizing the number of cool buildings. The final heights of buildings will be $[4, 2, \underline{4}, 3, 5, 3, 6, 1]$ or $[4, \underline{5}, 1, 3, 5, 3, 6, 1]$.
[img][img][img][img]


---

## 1714E (rating 1400)
**Title:** Add Modulo 10
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of $n$ integers $a_1, a_2, \dots, a_n$
You can apply the following operation an arbitrary number of times:
select an index $i$ ($1 \le i \le n$) and replace the value of the element $a_i$ with the value $a_i + (a_i \bmod 10)$, where $a_i \bmod 10$ is the remainder of the integer dividing $a_i$ by $10$.

For a single index (value $i$), this operation can be applied multiple times. If the operation is applied repeatedly to the same index, then the current value of $a_i$ is taken into account each time. For example, if $a_i=47$ then after the first operation we get $a_i=47+7=54$, and after the second operation we get $a_i=54+4=58$.
Check if it is possible to make all array elements equal by applying multiple (possibly zero) operations.
For example, you have an array $[6, 11]$.
Let's apply this operation to the first element of the array. Let's replace $a_1 = 6$ with $a_1 + (a_1 \bmod 10) = 6 + (6 \bmod 10) = 6 + 6 = 12$. We get the array $[12, 11]$.
Then apply this operation to the second element of the array. Let's replace $a_2 = 11$ with $a_2 + (a_2 \bmod 10) = 11 + (11 \bmod 10) = 11 + 1 = 12$. We get the array $[12, 12]$.

Thus, by applying $2$ operations, you can make all elements of an array equal.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases. What follows is a description of each test case.
The first line of each test case contains one integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the size of the array.
The second line of each test case contains $n$ integers $a_i$ ($0 \le a_i \le 10^9$) — array elements.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case print:
YES if it is possible to make all array elements equal;
NO otherwise.

You can print YES and NO in any case (for example, the strings yEs, yes, Yes and YES will be recognized as a positive answer) .

Note
The first test case is clarified above.
In the second test case, it is impossible to make all array elements equal.
In the third test case, you need to apply this operation once to all elements equal to $5$.
In the fourth test case, you need to apply this operation to all elements until they become equal to $8$.
In the fifth test case, it is impossible to make all array elements equal.
In the sixth test case, you need to apply this operation to all elements until they become equal to $102$.


---

## 1719C (rating 1400)
**Title:** Fighting Tournament
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Burenka is about to watch the most interesting sporting event of the year — a fighting tournament organized by her friend Tonya.
$n$ athletes participate in the tournament, numbered from $1$ to $n$. Burenka determined the strength of the $i$-th athlete as an integer $a_i$, where $1 \leq a_i \leq n$. All the strength values are different, that is, the array $a$ is a permutation of length $n$. We know that in a fight, if $a_i \gt a_j$, then the $i$-th participant always wins the $j$-th.
The tournament goes like this: initially, all $n$ athletes line up in ascending order of their ids, and then there are infinitely many fighting rounds. In each round there is exactly one fight: the first two people in line come out and fight. The winner goes back to the front of the line, and the loser goes to the back.
Burenka decided to ask Tonya $q$ questions. In each question, Burenka asks how many victories the $i$-th participant gets in the first $k$ rounds of the competition for some given numbers $i$ and $k$. Tonya is not very good at analytics, so he asks you to help him answer all the questions.

Input
The first line contains one integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Description of the test cases follows.
The first line of each test case contains two integers $n$ and $q$ ($2 \leq n \leq 10^5$, $1 \leq q \leq 10^5$) — the number of tournament participants and the number of questions.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq n$) — the array $a$, which is a permutation.
The next $q$ lines of a test case contain questions. Each line contains two integers $i$ and $k$ ($1 \leq i \leq n$, $1 \leq k \leq 10^9$) — the number of the participant and the number of rounds.
It is guaranteed that the sum of $n$ and the sum of $q$ over all test cases do not exceed $10^5$.

Output
For each Burenka's question, print a single line containing one integer — the answer to the question.

Note
In the first test case, the first numbered athlete has the strength of $3$, in the first round he will defeat the athlete with the number $2$ and the strength of $1$, and in the second round, the athlete with the number $3$ and the strength of $2$.
In the second test case, we list the strengths of the athletes fighting in the first $5$ fights: $1$ and $3$, $3$ and $4$, $4$ and $2$, $4$ and $1$, $4$ and $3$. The participant with the number $4$ in the first $5$ rounds won $0$ times (his strength is $2$). The participant with the number $3$ has a strength of $4$ and won $1$ time in the first two fights by fighting $1$ time.


---

## 1721C (rating 1400)
**Title:** Min-Max Array Transformation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a_1, a_2, \dots, a_n$, which is sorted in non-descending order. You decided to perform the following steps to create array $b_1, b_2, \dots, b_n$:
Create an array $d$ consisting of $n$ arbitrary non-negative integers.
Set $b_i = a_i + d_i$ for each $b_i$.
Sort the array $b$ in non-descending order.

You are given the resulting array $b$. For each index $i$, calculate what is the minimum and maximum possible value of $d_i$ you can choose in order to get the given array $b$.
Note that the minimum (maximum) $d_i$-s are independent of each other, i. e. they can be obtained from different possible arrays $d$.

Input
The first line contains the single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of arrays $a$, $b$ and $d$.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$; $a_i \le a_{i+1}$) — the array $a$ in non-descending order.
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^9$; $b_i \le b_{i+1}$) — the array $b$ in non-descending order.
Additional constraints on the input:
there is at least one way to obtain the array $b$ from the $a$ by choosing an array $d$ consisting of non-negative integers;
the sum of $n$ doesn't exceed $2 \cdot 10^5$.

Output
For each test case, print two lines. In the first line, print $n$ integers $d_1^{min}, d_2^{min}, \dots, d_n^{min}$, where $d_i^{min}$ is the minimum possible value you can add to $a_i$.
Secondly, print $n$ integers $d_1^{max}, d_2^{max}, \dots, d_n^{max}$, where $d_i^{max}$ is the maximum possible value you can add to $a_i$.
All $d_i^{min}$ and $d_i^{max}$ values are independent of each other. In other words, for each $i$, $d_i^{min}$ is just the minimum value among all possible values of $d_i$.

Note
In the first test case, in order to get $d_1^{min} = 5$, we can choose, for example, $d = [5, 10, 6]$. Then $b$ $=$ $[2+5,3+10,5+6]$ $=$ $[7,13,11]$ $=$ $[7,11,13]$.
For $d_2^{min} = 4$, we can choose $d$ $=$ $[9, 4, 8]$. Then $b$ $=$ $[2+9,3+4,5+8]$ $=$ $[11,7,13]$ $=$ $[7,11,13]$.


---

## 1728C (rating 1400)
**Title:** Digital Logarithm
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's define $f(x)$ for a positive integer $x$ as the length of the base-10 representation of $x$ without leading zeros. I like to call it a digital logarithm. Similar to a digital root, if you are familiar with that.
You are given two arrays $a$ and $b$, each containing $n$ positive integers. In one operation, you do the following:
pick some integer $i$ from $1$ to $n$;
assign either $f(a_i)$ to $a_i$ or $f(b_i)$ to $b_i$.

Two arrays are considered similar to each other if you can rearrange the elements in both of them, so that they are equal (e. g. $a_i = b_i$ for all $i$ from $1$ to $n$).
What's the smallest number of operations required to make $a$ and $b$ similar to each other?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of the testcase contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of elements in each of the arrays.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \lt 10^9$).
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_j \lt 10^9$).
The sum of $n$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print the smallest number of operations required to make $a$ and $b$ similar to each other.

Note
In the first testcase, you can apply the digital logarithm to $b_1$ twice.
In the second testcase, the arrays are already similar to each other.
In the third testcase, you can first apply the digital logarithm to $a_1$, then to $b_2$.


---

## 1733D1 (rating 1400)
**Title:** Zero-One (Easy Version)
*time limit: 3 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. In this version, $n \le 3000$, $x \ge y$ holds. You can make hacks only if both versions of the problem are solved.
You are given two binary strings $a$ and $b$, both of length $n$. You can do the following operation any number of times (possibly zero).
Select two indices $l$ and $r$ ($l \lt r$).
Change $a_l$ to $(1 - a_l)$, and $a_r$ to $(1 - a_r)$.
If $l + 1 = r$, the cost of the operation is $x$. Otherwise, the cost is $y$.

You have to find the minimum cost needed to make $a$ equal to $b$ or say there is no way to do so.

Input
The first line contains one integer $t$ ($1 \le t \le 600$) — the number of test cases.
Each test case consists of three lines. The first line of each test case contains three integers $n$, $x$, and $y$ ($5 \le n \le 3000$, $1 \le y \le x \le 10^9$) — the length of the strings, and the costs per operation.
The second line of each test case contains the string $a$ of length $n$. The string only consists of digits $0$ and $1$.
The third line of each test case contains the string $b$ of length $n$. The string only consists of digits $0$ and $1$.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $3000$.

Output
For each test case, if there is no way to make $a$ equal to $b$, print $-1$. Otherwise, print the minimum cost needed to make $a$ equal to $b$.

Note
In the first test case, selecting indices $2$ and $3$ costs $8$, which is the minimum possible cost.
In the second test case, we cannot make $a$ equal to $b$ using any number of operations.
In the third test case, we can perform the following operations:
Select indices $3$ and $6$. It costs $3$, and $a$ is 0101011 now.
Select indices $4$ and $6$. It costs $3$, and $a$ is 0100001 now.

The total cost is $6$.
In the fourth test case, we don't have to perform any operations.


---

## 1735C (rating 1400)
**Title:** Phase Shift
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There was a string $s$ which was supposed to be encrypted. For this reason, all $26$ lowercase English letters were arranged in a circle in some order, afterwards, each letter in $s$ was replaced with the one that follows in clockwise order, in that way the string $t$ was obtained.
You are given a string $t$. Determine the lexicographically smallest string $s$ that could be a prototype of the given string $t$.
A string $a$ is lexicographically smaller than a string $b$ of the same length if and only if:
in the first position where $a$ and $b$ differ, the string $a$ has a letter, that appears earlier in the alphabet than the corresponding letter in $b$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 3 \cdot 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains one integer $n$ ($1 \le n \le 10^5$) — the length of the string $t$.
The next line contains the string $t$ of the length $n$, containing lowercase English letters.
It is guaranteed that the sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each test case, output a single line containing the lexicographically smallest string $s$ which could be a prototype of $t$.

Note
In the first test case, we couldn't have the string "a", since the letter a would transit to itself. Lexicographically the second string "b" is suitable as an answer.
In the second test case, the string "aa" is not suitable, since a would transit to itself. "ab" is not suitable, since the circle would be closed with $2$ letters, but it must contain all $26$. The next string "ac" is suitable.
Below you can see the schemes for the first three test cases. The non-involved letters are skipped, they can be arbitrary placed in the gaps.
[img]


---

## 1740C (rating 1400)
**Title:** Bricks and Bags
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ bricks numbered from $1$ to $n$. Brick $i$ has a weight of $a_i$.
Pak Chanek has $3$ bags numbered from $1$ to $3$ that are initially empty. For each brick, Pak Chanek must put it into one of the bags. After this, each bag must contain at least one brick.
After Pak Chanek distributes the bricks, Bu Dengklek will take exactly one brick from each bag. Let $w_j$ be the weight of the brick Bu Dengklek takes from bag $j$. The score is calculated as $|w_1 - w_2| + |w_2 - w_3|$, where $|x|$ denotes the absolute value of $x$.
It is known that Bu Dengklek will take the bricks in such a way that minimises the score. What is the maximum possible final score if Pak Chanek distributes the bricks optimally?

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 2 \cdot 10^4$) — the number of test cases. The following lines contain the description of each test case.
The first line of each test case contains an integer $n$ ($3 \leq n \leq 2 \cdot 10^5$) — the number of bricks.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$) — the weights of the bricks.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a line containing an integer representing the maximum possible final score if Pak Chanek distributes the bricks optimally.

Note
In the first test case, one way of achieving a final score of $6$ is to do the following:
Put bricks $1$, $4$, and $5$ into bag $1$.
Put brick $3$ into bag $2$.
Put brick $2$ into bag $3$.

If Pak Chanek distributes the bricks that way, a way Bu Dengklek can take the bricks is:
Take brick $5$ from bag $1$.
Take brick $3$ from bag $2$.
Take brick $2$ from bag $3$.

The score is $|a_5 - a_3| + |a_3 - a_2| = |3 - 5| + |5 - 1| = 6$. It can be shown that Bu Dengklek cannot get a smaller score from this distribution.
It can be shown that there is no other distribution that results in a final score bigger than $6$.


---

## 1748B (rating 1400)
**Title:** Diverse Substrings
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A non-empty digit string is diverse if the number of occurrences of each character in it doesn't exceed the number of distinct characters in it.
For example:
string "7" is diverse because 7 appears in it $1$ time and the number of distinct characters in it is $1$;
string "77" is not diverse because 7 appears in it $2$ times and the number of distinct characters in it is $1$;
string "1010" is diverse because both 0 and 1 appear in it $2$ times and the number of distinct characters in it is $2$;
string "6668" is not diverse because 6 appears in it $3$ times and the number of distinct characters in it is $2$.

You are given a string $s$ of length $n$, consisting of only digits $0$ to $9$. Find how many of its $\frac{n(n+1)}{2}$ substrings are diverse.
A string $a$ is a substring of a string $b$ if $a$ can be obtained from $b$ by deletion of several (possibly, zero or all) characters from the beginning and several (possibly, zero or all) characters from the end.
Note that if the same diverse string appears in $s$ multiple times, each occurrence should be counted independently. For example, there are two diverse substrings in "77" both equal to "7", so the answer for the string "77" is $2$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the string $s$.
The second line of each test case contains a string $s$ of length $n$. It is guaranteed that all characters of $s$ are digits from $0$ to $9$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case print one integer — the number of diverse substrings of the given string $s$.

Note
In the first test case, the diverse substring is "7".
In the second test case, the only diverse substring is "7", which appears twice, so the answer is $2$.
In the third test case, the diverse substrings are "0" ($2$ times), "01", "010", "1" ($2$ times), "10" ($2$ times), "101" and "1010".
In the fourth test case, the diverse substrings are "0" ($3$ times), "01", "011", "0110", "1" ($2$ times), "10", "100", "110" and "1100".
In the fifth test case, the diverse substrings are "3", "39", "399", "6", "9" ($4$ times), "96" and "996".
In the sixth test case, all $15$ non-empty substrings of "23456" are diverse.


---

## 1749C (rating 1400)
**Title:** Number Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. They have an array of positive integers $a$ of size $n$.
Before starting the game, Alice chooses an integer $k \ge 0$. The game lasts for $k$ stages, the stages are numbered from $1$ to $k$. During the $i$-th stage, Alice must remove an element from the array that is less than or equal to $k - i + 1$. After that, if the array is not empty, Bob must add $k - i + 1$ to an arbitrary element of the array. Note that both Alice's move and Bob's move are two parts of the same stage of the game. If Alice can't delete an element during some stage, she loses. If the $k$-th stage ends and Alice hasn't lost yet, she wins.
Your task is to determine the maximum value of $k$ such that Alice can win if both players play optimally. Bob plays against Alice, so he tries to make her lose the game, if it's possible.

Input
The first line contains a single integer $t$ ($1 \le t \le 100$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 100$) — the size of the array $a$.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$).

Output
For each test case, print one integer — the maximum value of $k$ such that Alice can win if both players play optimally.


---

## 1750C (rating 1400)
**Title:** Complementary XOR
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have two binary strings $a$ and $b$ of length $n$. You would like to make all the elements of both strings equal to $0$. Unfortunately, you can modify the contents of these strings using only the following operation:
You choose two indices $l$ and $r$ ($1 \le l \le r \le n$);
For every $i$ that respects $l \le i \le r$, change $a_i$ to the opposite. That is, $a_i := 1 - a_i$;
For every $i$ that respects either $1 \le i \lt l$ or $r \lt i \le n$, change $b_i$ to the opposite. That is, $b_i := 1 - b_i$.

Your task is to determine if this is possible, and if it is, to find such an appropriate chain of operations. The number of operations should not exceed $n + 5$. It can be proven that if such chain of operations exists, one exists with at most $n + 5$ operations.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^5$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the strings.
The second line of each test case contains a binary string $a$, consisting only of characters 0 and 1, of length $n$.
The third line of each test case contains a binary string $b$, consisting only of characters 0 and 1, of length $n$.
It is guaranteed that sum of $n$ over all test cases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print first "YES" if it's possible to make all the elements of both strings equal to $0$. Otherwise, print "NO". If the answer is "YES", on the next line print a single integer $k$ ($0 \le k \le n + 5$) — the number of operations. Then $k$ lines follows, each contains two integers $l$ and $r$ ($1 \le l \le r \le n$) — the description of the operation.
If there are several correct answers, print any of them.

Note
In the first test case, we can perform one operation with $l = 2$ and $r = 2$. So $a_2 := 1 - 1 = 0$ and string $a$ became equal to 000. $b_1 := 1 - 1 = 0$, $b_3 := 1 - 1 = 0$ and string $b$ became equal to 000.
In the second and in the third test cases, it can be proven that it's impossible to make all elements of both strings equal to $0$.
In the fourth test case, we can perform an operation with $l = 1$ and $r = 2$, then string $a$ became equal to 01, and string $b$ doesn't change. Then we perform an operation with $l = 2$ and $r = 2$, then $a_2 := 1 - 1 = 0$ and $b_1 = 1 - 1 = 0$. So both of string $a$ and $b$ became equal to 00.
In the fifth test case, we can perform an operation with $l = 1$ and $r = 1$. Then string $a$ became equal to 011 and string $b$ became equal to 100. Then we can perform an operation with $l = 2$ and $r = 3$, so both of string $a$ and $b$ became equal to 000.


---

## 1758C (rating 1400)
**Title:** Almost All Multiples
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given two integers $n$ and $x$, a permutation$^{\dagger}$ $p$ of length $n$ is called funny if $p_i$ is a multiple of $i$ for all $1 \leq i \leq n - 1$, $p_n = 1$, and $p_1 = x$.
Find the lexicographically minimal$^{\ddagger}$ funny permutation, or report that no such permutation exists.
$^{\dagger}$ A permutation of length $n$ is an array consisting of each of the integers from $1$ to $n$ exactly once.
$^{\ddagger}$ Let $a$ and $b$ be permutations of length $n$. Then $a$ is lexicographically smaller than $b$ if in the first position $i$ where $a$ and $b$ differ, $a_i \lt b_i$. A permutation is lexicographically minimal if it is lexicographically smaller than all other permutations.

Input
The input consists of multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The only line of each test case contains two integers $n$ and $x$ ($2 \leq n \leq 2 \cdot 10^5$; $1 \lt x \leq n$).
The sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, if the answer exists, output $n$ distinct integers $p_1, p_2, \dots, p_n$ ($1 \leq p_i \leq n$) — the lexicographically minimal funny permutation $p$. Otherwise, output $-1$.

Note
In the first test case, the permutation $[3,2,1]$ satisfies all the conditions: $p_1=3$, $p_3=1$, and:
$p_1=3$ is a multiple of $1$.
$p_2=2$ is a multiple of $2$.

In the second test case, the permutation $[2,4,3,1]$ satisfies all the conditions: $p_1=2$, $p_4=1$, and:
$p_1=2$ is a multiple of $1$.
$p_2=4$ is a multiple of $2$.
$p_3=3$ is a multiple of $3$.

We can show that these permutations are lexicographically minimal.
No such permutations exist in the third test case.


---

## 1759D (rating 1400)
**Title:** Make It Round
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Inflation has occurred in Berlandia, so the store needs to change the price of goods.
The current price of good $n$ is given. It is allowed to increase the price of the good by $k$ times, with $1 \le k \le m$, k is an integer. Output the roundest possible new price of the good. That is, the one that has the maximum number of zeros at the end.
For example, the number 481000 is more round than the number 1000010 (three zeros at the end of 481000 and only one at the end of 1000010).
If there are several possible variants, output the one in which the new price is maximal.
If it is impossible to get a rounder price, output $n \cdot m$ (that is, the maximum possible price).

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) —the number of test cases in the test.
Each test case consists of one line.
This line contains two integers: $n$ and $m$ ($1 \le n, m \le 10^9$). Where $n$ is the old price of the good, and the number $m$ means that you can increase the price $n$ no more than $m$ times.

Output
For each test case, output on a separate line the roundest integer of the form $n \cdot k$ ($1 \le k \le m$, $k$ — an integer).
If there are several possible variants, output the one in which the new price (value $n \cdot k$) is maximal.
If it is impossible to get a more rounded price, output $n \cdot m$ (that is, the maximum possible price).

Note
In the first case $n = 6$, $m = 11$. We cannot get a number with two zeros or more at the end, because we need to increase the price $50$ times, but $50 \gt m = 11$. The maximum price multiple of $10$ would be $6 \cdot 10 = 60$.
In the second case $n = 5$, $m = 43$. The maximum price multiple of $100$ would be $5 \cdot 40 = 200$.
In the third case, $n = 13$, $m = 5$. All possible new prices will not end in $0$, then you should output $n \cdot m = 65$.
In the fourth case, you should increase the price $15$ times.
In the fifth case, increase the price $12000$ times.


---

## 1761C (rating 1400)
**Title:** Set Construction
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a binary matrix $b$ (all elements of the matrix are $0$ or $1$) of $n$ rows and $n$ columns.
You need to construct a $n$ sets $A_1, A_2, \ldots, A_n$, for which the following conditions are satisfied:
Each set is nonempty and consists of distinct integers between $1$ and $n$ inclusive.
All sets are distinct.
For all pairs $(i,j)$ satisfying $1\leq i, j\leq n$, $b_{i,j}=1$ if and only if $A_i\subsetneq A_j$. In other words, $b_{i, j}$ is $1$ if $A_i$ is a proper subset of $A_j$ and $0$ otherwise.

Set $X$ is a proper subset of set $Y$, if $X$ is a nonempty subset of $Y$, and $X \neq Y$.
It's guaranteed that for all test cases in this problem, such $n$ sets exist. Note that it doesn't mean that such $n$ sets exist for all possible inputs.
If there are multiple solutions, you can output any of them.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1\le t\le 1000$) — the number of test cases. The description of test cases follows.
The first line contains a single integer $n$ ($1\le n\le 100$).
The following $n$ lines contain a binary matrix $b$, the $j$-th character of $i$-th line denotes $b_{i,j}$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $1000$.
It's guaranteed that for all test cases in this problem, such $n$ sets exist.

Output
For each test case, output $n$ lines.
For the $i$-th line, first output $s_i$ $(1 \le s_i \le n)$ — the size of the set $A_i$. Then, output $s_i$ distinct integers from $1$ to $n$ — the elements of the set $A_i$.
If there are multiple solutions, you can output any of them.
It's guaranteed that for all test cases in this problem, such $n$ sets exist.

Note
In the first test case, we have $A_1 = \{1, 2, 3\}, A_2 = \{1, 3\}, A_3 = \{2, 4\}, A_4 = \{1, 2, 3, 4\}$. Sets $A_1, A_2, A_3$ are proper subsets of $A_4$, and also set $A_2$ is a proper subset of $A_1$. No other set is a proper subset of any other set.
In the second test case, we have $A_1 = \{1\}, A_2 = \{1, 2\}, A_3 = \{1, 2, 3\}$. $A_1$ is a proper subset of $A_2$ and $A_3$, and $A_2$ is a proper subset of $A_3$.


---

## 1762C (rating 1400)
**Title:** Binary Strings are Fun
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

A binary string$^\dagger$ $b$ of odd length $m$ is good if $b_i$ is the median$^\ddagger$ of $b[1,i]^\S$ for all odd indices $i$ ($1 \leq i \leq m$).
For a binary string $a$ of length $k$, a binary string $b$ of length $2k-1$ is an extension of $a$ if $b_{2i-1}=a_i$ for all $i$ such that $1 \leq i \leq k$. For example, 1001011 and 1101001 are extensions of the string 1001. String $x=$1011011 is not an extension of string $y=$1001 because $x_3 \neq y_2$. Note that there are $2^{k-1}$ different extensions of $a$.
You are given a binary string $s$ of length $n$. Find the sum of the number of good extensions over all prefixes of $s$. In other words, find $\sum_{i=1}^{n} f(s[1,i])$, where $f(x)$ gives number of good extensions of string $x$. Since the answer can be quite large, you only need to find it modulo $998\,244\,353$.
$^\dagger$ A binary string is a string whose elements are either $\mathtt{0}$ or $\mathtt{1}$.
$^\ddagger$ For a binary string $a$ of length $2m-1$, the median of $a$ is the (unique) element that occurs at least $m$ times in $a$.
$^\S$ $a[l,r]$ denotes the string of length $r-l+1$ which is formed by the concatenation of $a_l,a_{l+1},\ldots,a_r$ in that order.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$), where $n$ is the length of the binary string $s$.
The second line of each test case contains the binary string $s$ of length $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print the answer modulo $998\,244\,353$.

Note
In the first and second test cases, $f(s[1,1])=1$.
In the third test case, the answer is $f(s[1,1])+f(s[1,2])=1+2=3$.
In the fourth test case, the answer is $f(s[1,1])+f(s[1,2])+f(s[1,3])=1+1+1=3$.
$f(\mathtt{11})=2$ because two good extensions are possible: 101 and 111.
$f(\mathtt{01})=1$ because only one good extension is possible: 011.


---

## 1764C (rating 1400)
**Title:** Doremy's City Construction
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Doremy's new city is under construction! The city can be regarded as a simple undirected graph with $n$ vertices. The $i$-th vertex has altitude $a_i$. Now Doremy is deciding which pairs of vertices should be connected with edges.
Due to economic reasons, there should be no self-loops or multiple edges in the graph.
Due to safety reasons, there should not be pairwise distinct vertices $u$, $v$, and $w$ such that $a_u \leq a_v \leq a_w$ and the edges $(u,v)$ and $(v,w)$ exist.
Under these constraints, Doremy would like to know the maximum possible number of edges in the graph. Can you help her?
Note that the constructed graph is allowed to be disconnected.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2\cdot 10^5$) — the number of vertices.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1\le a_i\le 10^6$) — the altitudes of each vertex.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the maximum possible number of edges in the graph.

Note
In the first test case, there can only be at most $3$ edges in the graph. A possible construction is to connect $(1,3)$, $(2,3)$, $(3,4)$. In the picture below the red number above node $i$ is $a_i$.
[img]
The following list shows all such $u$, $v$, $w$ that the edges $(u,v)$ and $(v,w)$ exist.
$u=1$, $v=3$, $w=2$;
$u=1$, $v=3$, $w=4$;
$u=2$, $v=3$, $w=1$;
$u=2$, $v=3$, $w=4$;
$u=4$, $v=3$, $w=1$;
$u=4$, $v=3$, $w=2$.

Another possible construction is to connect $(1,4)$, $(2,4)$, $(3,4)$.
[img]
An unacceptable construction is to connect $(1,3)$, $(2,3)$, $(2,4)$, $(3,4)$. Because when $u=4$, $v=2$, $w=3$, $a_u\le a_v \le a_w$ holds, and the respective edges exist.
[img]


---

## 1769B2 (rating 1400)
**Title:** Копирование файлов II
*time limit: 2 секунды | memory limit: 512 мегабайт | input: стандартный ввод | output: стандартный вывод*

В этой версии задачи размеры копируемых файлов не превышают $10^{10}$ байт.
Вы копируете с одного сервера на другой $n$ файлов размером $a_1, a_2, \ldots, a_n$ байт. Файлы копируются последовательно в заданном порядке.
При копировании вы видите два прогресс-бара: первый показывает процент скопированных данных в текущем файле, а второй — общий процент скопированных данных по всем $n$ файлам. Оба процента отображаются округлёнными вниз до целого числа. Значения на прогресс-барах обновляются после копирования каждого байта.
Формально, после копирования байта номер $x$ из файла номер $i$ первый прогресс-бар показывает $\lfloor \frac{100 \cdot x}{a_i} \rfloor$ процентов, а второй — $\lfloor \frac{100 \cdot (a_1 + a_2 + \ldots + a_{i - 1} + x)}{a_1 + a_2 + \ldots + a_n} \rfloor$ процентов. В самом начале копирования оба прогресс-бара показывают $0$ процентов.
Найдите все такие целые числа от $0$ до $100$ включительно, что существует момент времени, в который оба прогресс-бара одновременно показывают это число. Выведите эти числа в порядке возрастания.

Входные данные
В первой строке задано одно целое число $n$ ($1 \le n \le 100$) — число копируемых файлов.
Во второй строке заданы $n$ целых чисел $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^{10}$) — размеры файлов в байтах в том порядке, в котором они будут копироваться.

Выходные данные
Выведите в возрастающем порядке все числа от $0$ до $100$ включительно такие, что существует момент времени, в который на обоих прогресс-барах одновременно показывается это число.

Примечание
В первом тесте копируется всего один файл, поэтому оба прогресс-бара всегда показывают одинаковые значения.
Во втором тесте первый прогресс-бар сразу же уйдёт вперёд, потом сбросится в ноль и начнёт догонять второй прогресс-бар заново. В конце копирования прогресс-бары некоторое время будут показывать одно и то же число.
Обратите внимание, что третий тест в этой версии задачи отличается от третьего теста в предыдущей версии задачи.


---

## 1771B (rating 1400)
**Title:** Hossam and Friends
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Hossam makes a big party, and he will invite his friends to the party.
He has $n$ friends numbered from $1$ to $n$. They will be arranged in a queue as follows: $1, 2, 3, \ldots, n$.
Hossam has a list of $m$ pairs of his friends that don't know each other. Any pair not present in this list are friends.
A subsegment of the queue starting from the friend $a$ and ending at the friend $b$ is $[a, a + 1, a + 2, \ldots, b]$. A subsegment of the queue is called good when all pairs of that segment are friends.
Hossam wants to know how many pairs $(a, b)$ there are ($1 \le a \le b \le n$), such that the subsegment starting from the friend $a$ and ending at the friend $b$ is good.

Input
The input consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 2 \cdot 10^4$), the number of test cases. Description of the test cases follows.
The first line of each test case contains two integer numbers $n$ and $m$ ($2 \le n \le 10^5$, $0 \le m \le 10^5$) representing the number of friends and the number of pairs, respectively.
The $i$-th of the next $m$ lines contains two integers $x_i$ and $y_i$ ($1 \le x_i, y_i\le n$, $x_i \neq y_i$) representing a pair of Hossam's friends that don't know each other.
Note that pairs can be repeated.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$, and the sum of $m$ over all test cases does not exceed $10^5$.

Output
For each test case print an integer — the number of good subsegments.

Note
In the first example, the answer is $4$.
The good subsegments are:
[1]
[2]
[3]
[1, 2]
In the second example, the answer is $5$.
The good subsegments are:
[1]
[2]
[3]
[4]
[3, 4]


---

## 1772D (rating 1400)
**Title:** Absolute Sorting
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an array $a$ consisting of $n$ integers. The array is sorted if $a_1 \le a_2 \le \dots \le a_n$.
You want to make the array $a$ sorted by applying the following operation exactly once:
choose an integer $x$, then for every $i \in [1, n]$, replace $a_i$ by $|a_i - x|$.

Find any value of $x$ that will make the array sorted, or report that there is no such value.

Input
The first line contains one integer $t$ ($1 \le t \le 2 \cdot 10^4$) — the number of test cases.
Each test case consists of two lines. The first line contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$). The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^8$).
Additional constraint on the input: the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print any integer $x$ ($0 \le x \le 10^9$) that makes the array sorted. It can be shown that if such an integer $x$ exists, there is at least one such integer between $0$ and $10^9$.
If there is no such integer, then print $-1$. If there are multiple suitable values of $x$, print any of them.

Note
In the first test case, after using $x = 4$, the array becomes $[1, 1, 1, 1, 1]$.
In the third test case, after using $x = 0$, the array becomes $[1, 2, 3, 4, 5, 6, 7, 8]$.
In the fourth test case, after using $x = 42$, the array becomes $[32, 37, 38, 39, 40, 41]$.


---

## 1773E (rating 1400)
**Title:** Easy Assembly
*time limit: 3 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

Emma loves playing with blocks. She has several cubic blocks of the same size that are numbered with distinct integers written on them. She assembles towers from those blocks by stacking them vertically.
A configuration of her game is a set of towers that she has assembled from the blocks. Emma can perform two kinds of operations on a configuration of towers:
Split any tower with more than one block in it by taking any number of blocks from the top of the tower and moving them to a new tower keeping their order, so that the top block of the old tower becomes the top block of the new tower. As a result of this operation, the number of towers increases by one.
Combine any two towers by moving blocks from one tower on top of the other tower in the same order. As a result of this operation, the number of towers decreases by one.

Emma wants to stack all the blocks into a single tower so that all blocks come in order sorted by the numbers — from the block with the minimal number at the top to the block with the maximal number at the bottom. Emma wants to do as little of splitting and combining operations as possible. Your task is to find the minimal number of operations she has to make and output how many splits and combines are needed.

Input
The first line of the input file contains an integer $n$ ($1 \le n \le 10\,000$) — the number of towers in the initial configuration. Next $n$ lines describe towers. Each tower $i$ is described by a line that starts with the number $k_i$ ($k_i \ge 1$; $\sum_1^n{k_i} \le 10\,000$) — the number of blocks in the tower, followed by $k_i$ numbers $b_{i,j}$ ($1 \le b_{i,j} \le 10^9$) — numbers written on the blocks in the $i$-th tower, listed from top to bottom. All block numbers listed in the input are different.

Output
Output a line with two integers $s$ and $c$ — the number of split and combine operations Emma should make to get a single tower with blocks sorted by their numbers, so that the total number of operations is minimized.

Note
The example needs the following operations (1 split and 2 combines).

[img][img][img][img]InitialSplit lastCombined 2nd onto 1stCombined 1st onto 2nd


---

## 1790E (rating 1400)
**Title:** Vlad and a Pair of Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Vlad found two positive numbers $a$ and $b$ ($a,b \gt 0$). He discovered that $a \oplus b = \frac{a + b}{2}$, where $\oplus$ means the bitwise exclusive OR , and division is performed without rounding..
Since it is easier to remember one number than two, Vlad remembered only $a\oplus b$, let's denote this number as $x$. Help him find any suitable $a$ and $b$ or tell him that they do not exist.

Input
The first line of the input data contains the single integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the test.
Each test case is described by a single integer $x$ ($1 \le x \le 2^{29}$) — the number that Vlad remembered.

Output
Output $t$ lines, each of which is the answer to the corresponding test case. As the answer, output $a$ and $b$ ($0 \lt a,b \le 2^{32}$), such that $x = a \oplus b = \frac{a + b}{2}$. If there are several answers, output any of them. If there are no matching pairs, output -1.


---

## 1800E1 (rating 1400)
**Title:** Unforgivable Curse (easy version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an easy version of the problem. In this version, $k$ is always $3$.
The chief wizard of the Wizengamot once caught the evil wizard Drahyrt, but the evil wizard has returned and wants revenge on the chief wizard. So he stole spell $s$ from his student Harry.
The spell — is a $n$-length string of lowercase Latin letters.
Drahyrt wants to replace spell with an unforgivable curse — string $t$.
Drahyrt, using ancient magic, can swap letters at a distance $k$ or $k+1$ in spell as many times as he wants. In this version of the problem, you can swap letters at a distance of $3$ or $4$. In other words, Drahyrt can change letters in positions $i$ and $j$ in spell $s$ if $|i-j|=3$ or $|i-j|=4$.
For example, if $s = $ "talant" and $t = $ "atltna", Drahyrt can act as follows:
swap the letters at positions $1$ and $4$ to get spell "aaltnt".
swap the letters at positions $2$ and $6$ to get spell "atltna".

You are given spells $s$ and $t$. Can Drahyrt change spell $s$ to $t$?

Input
The first line of input gives a single integer $T$ ($1 \le T \le 10^4$) — the number of test cases in the test.
Descriptions of the test cases are follow.
The first line contains two integers $n, k$ ($1 \le n \le 2 \cdot 10^5$, $k = 3$) — the length spells and the number $k$ such that Drahyrt can change letters in a spell at a distance $k$ or $k+1$.
The second line gives spell $s$ — a string of length $n$ consisting of lowercase Latin letters.
The third line gives spell $t$ — a string of length $n$ consisting of lowercase Latin letters.
It is guaranteed that the sum of $n$ values over all test cases does not exceed $2 \cdot 10^5$. Note that there is no limit on the sum of $k$ values over all test cases.

Output
For each test case, output on a separate line "YES" if Drahyrt can change spell $s$ to $t$ and "NO" otherwise.
You can output the answer in any case (for example, lines "yEs", "yes", "Yes" and "YES" will be recognized as positive answer).

Note
The first example is explained in the condition.
In the second example we can proceed as follows:
Swap the letters at positions $2$ and $5$ (distance $3$), then we get the spell "aaacbba".
Swap the letters at positions $4$ and $7$ (distance $3$), then you get the spell "aaaabbc".

In the third example, we can show that it is impossible to get the string $t$ from the string $s$ by swapping the letters at a distance of $3$ or $4$.
In the fourth example, for example, the following sequence of transformations is appropriate:
"accio" $\rightarrow$ "aocic" $\rightarrow$ "cocia" $\rightarrow$ "iocca" $\rightarrow$ "aocci" $\rightarrow$ "aicco" $\rightarrow$ "cicao"

In the fifth example, you can show that it is impossible to get the string $s$ from the string $t$.
In the sixth example, it is enough to swap the two outermost letters.


---

## 1805C (rating 1400)
**Title:** Place for a Selfie
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The universe is a coordinate plane. There are $n$ space highways, each of which is a straight line $y=kx$ passing through the origin $(0, 0)$. Also, there are $m$ asteroid belts on the plane, which we represent as open upwards parabolas, i. e. graphs of functions $y=ax^2+bx+c$, where $a \gt 0$.
You want to photograph each parabola. To do this, for each parabola you need to choose a line that does not intersect this parabola and does not touch it. You can select the same line for different parabolas. Please find such a line for each parabola, or determine that there is no such line.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains $2$ integers $n$ and $m$ ($1 \le n, m \le 10^5$) —the number of lines and parabolas, respectively.
Each of the next $n$ lines contains one integer $k$ ($|k| \le 10^8$), denoting a line that is described with the equation $y=kx$. The lines are not necessarily distinct, $k$ can be equal to $0$.
Each of the next $m$ lines contains $3$ integers $a$, $b$, and $c$ ($a, |b|, |c| \le 10^8$, $a \gt 0$) — coefficients of equations of the parabolas $ax^2+bx+c$. The parabolas are not necessarily distinct.
It is guaranteed that the sum $n$ over all test cases does not exceed $10^5$, and the sum $m$ over all test cases also does not exceed $10^5$.

Output
For each test case, output the answers for each parabola in the given order. If there is a line that does not intersect the given parabola and doesn't touch it, print on a separate line the word "YES", and then on a separate line the number $k$ — the coefficient of this line. If there are several answers, print any of them. If the line does not exist, print one word "NO".
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.
The empty lines in the output in the example are given only for illustration, you do not need to output them (but you can).

Note
In the first test case, both parabolas do not intersect the only given line $y=1\cdot x$, so the answer is two numbers $1$.
[img] In the second test case, the line $y=x$ and the parabola $2x^2+5x+1$ intersect, and also the line $y=4x$ and the parabola $x^2+2x+1$ touch, so these pairs do not satisfy the condition. So for the first parabola, the answer is $1$ ($y=1x$), and for the second parabola — $4$.
[img] In the third test set, the line and the parabola intersect, so the answer is "NO".


---

## 1824A (rating 1400)
**Title:** LuoTianyi and the Show
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are $n$ people taking part in a show about VOCALOID. They will sit in the row of seats, numbered $1$ to $m$ from left to right.
The $n$ people come and sit in order. Each person occupies a seat in one of three ways:
Sit in the seat next to the left of the leftmost person who is already sitting, or if seat $1$ is taken, then leave the show. If there is no one currently sitting, sit in seat $m$.
Sit in the seat next to the right of the rightmost person who is already sitting, or if seat $m$ is taken, then leave the show. If there is no one currently sitting, sit in seat $1$.
Sit in the seat numbered $x_i$. If this seat is taken, then leave the show.

Now you want to know what is the maximum number of people that can take a seat, if you can let people into the show in any order?

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n, m \le 10^5$) — the number of people and the number of seats.
The second line of each test case contains $n$ integers $x_1, x_2, \ldots, x_n$ ($-2 \le x_i \le m$, $x_i \ne 0$), the $i$-th of which describes the way in which the $i$-th person occupies a seat:
If $x_i=-1$, then $i$-th person takes the seat in the first way.
If $x_i=-2$, then $i$-th person takes the seat in the second way.
If $x_i \gt 0$, then the $i$-th person takes a seat in the third way, i.e. he wants to sit in the seat with the number $x_i$ or leave the show if it is occupied..

It is guaranteed that sum of $n$ and the sum of $m$ over all test cases don't exceed $10^5$.

Output
For each test case output a single integer — the maximum number of people who can occupy a seat.

Note
In the first test case, all the people want to occupy the $5$ seat, so only $1$ people can occupy the seat.
In the second test case, we can let people in order $1, 2, 3, 4$, then all but the last person can take a seat.
In the third test case, we can let people into the show in that order:
Let the third person in:

–––3––– Let the fourth person in:

–––34–– Let the fifth person in:

–––345– Let the first person in:

––1345– Let the second person in:

–21345–Thus, all $5$ people took seats.
In the fifth test case, we can let people into the show in this order:
Let the fourth person in:

––––4– Let the third person in:

–––34– Let the sixth person in, he'll leave the show because he takes the third seat the third way and has to sit in the $4$ seat, but it's already taken:

–––34–Let the fifth person in:

––534–Let the first person in:

–1534–Let the second person in:

21534–Thus, $5$ of people took seats.
In the seventh test case, we can let people into the show in this order:
Let the third person in:

3––––––Let the fourth person in:

34––––– Let the fifth person in:

345–––– Let the sixth person in:

3456––– Let the first person in:

34561––Let the second person in, he will leave the show because he occupies the first way, but the $1$ seat is taken:

34561––Thus, $5$ people took seats.


---

## 1830A (rating 1400)
**Title:** Copil Copac Draws Trees
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Copil Copac is given a list of $n-1$ edges describing a tree of $n$ vertices. He decides to draw it using the following algorithm:
Step $0$: Draws the first vertex (vertex $1$). Go to step $1$.
Step $1$: For every edge in the input, in order: if the edge connects an already drawn vertex $u$ to an undrawn vertex $v$, he will draw the undrawn vertex $v$ and the edge. After checking every edge, go to step $2$.
Step $2$: If all the vertices are drawn, terminate the algorithm. Else, go to step $1$.

The number of readings is defined as the number of times Copil Copac performs step $1$.
Find the number of readings needed by Copil Copac to draw the tree.

Input
Each test contains multiple test cases. The first line of input contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of vertices of the tree.
The following $n - 1$ lines of each test case contain two integers $u_i$ and $v_i$ ($1 \le u_i, v_i \le n$, $u_i \neq v_i$) — indicating that $(u_i,v_i)$ is the $i$-th edge in the list. It is guaranteed that the given edges form a tree.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the number of readings Copil Copac needs to draw the tree.

Note
In the first test case:
After the first reading, the tree will look like this:
[img] After the second reading:
[img] Therefore, Copil Copac needs $2$ readings to draw the tree.


---

## 1833D (rating 1400)
**Title:** Flipper
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation $p$ of length $n$.
A permutation is an array consisting of $n$ distinct integers from $1$ to $n$ in any order. For example, $\{2,3,1,5,4\}$ is a permutation, while $\{1,2,2\}$ is not (since $2$ appears twice), and $\{1,3,4\}$ is also not a permutation (as $n=3$, but the array contains $4$).
To the permutation $p$, you need to apply the following operation exactly once:
First you choose a segment $[l, r]$ ($1 \le l \le r \le n$, a segment is a continuous sequence of numbers $\{p_l, p_{l+1}, \ldots, p_{r-1}, p_r\}$) and reverse it. Reversing a segment means swapping pairs of numbers $(p_l, p_r)$, $(p_{l+1}, p_{r-1})$, ..., $(p_{l + i}, p_{r - i})$ (where $l + i \le r - i$).
Then you swap the prefix and suffix: $[r+1, n]$ and $[1, l - 1]$ (note that these segments may be empty).

For example, given $n = 5, p = \{2, \color{blue}{3}, \color{blue}{1}, 5, 4\}$, if you choose the segment $[l = 2, r = 3]$, after reversing the segment $p = \{\color{green}{2}, \color{blue}{1}, \color{blue}{3}, \color{green}{5}, \color{green}{4}\}$, then you swap the segments $[4, 5]$ and $[1, 1]$. Thus, $p = \{\color{green}{5}, \color{green}{4}, 1, 3, \color{green}{2}\}$. It can be shown that this is the maximum possible result for the given permutation.
You need to output the lexicographically maximum permutation that can be obtained by applying the operation described exactly once.
A permutation $a$ is lexicographically greater than permutation $b$ if there exists an $i$ ($1 \le i \le n$) such that $a_j = b_j$ for $1 \le j \lt i$ and $a_i \gt b_i$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases.
Then the descriptions of the test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2000$) — the size of the permutation.
The second line of each test case contains $n$ integers: $p_1, p_2, \ldots, p_n$ ($1 \le p_i \le n$) — the permutation $p$ itself.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2000$.

Output
For each test case, output in a separate line the lexicographically maximum permutation of length $n$ that can be obtained from $p$ by applying the operation described in the problem exactly once.

Note
The first example is explained in the problem statement.
In the second example, the segment $[l = 9, r = 9]$ should be chosen.
In the third example, the segment $[l = 1, r = 1]$ should be chosen.
In the fourth example, the segment $[l = 1, r = 2]$ should be chosen.
In the fifth example, the segment $[l = 5, r = 6]$ should be chosen.
In the sixth example, the segment $[l = 4, r = 4]$ should be chosen.
In the seventh example, the segment $[l = 5, r = 5]$ should be chosen.


---

## 1837D (rating 1400)
**Title:** Bracket Coloring
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

A regular bracket sequence is a bracket sequence that can be transformed into a correct arithmetic expression by inserting characters "1" and "+" between the original characters of the sequence. For example:
the bracket sequences "()()" and "(())" are regular (the resulting expressions are: "(1)+(1)" and "((1+1)+1)");
the bracket sequences ")(", "(" and ")" are not.

A bracket sequence is called beautiful if one of the following conditions is satisfied:
it is a regular bracket sequence;
if the order of the characters in this sequence is reversed, it becomes a regular bracket sequence.

For example, the bracket sequences "()()", "(())", ")))(((", "))()((" are beautiful.
You are given a bracket sequence $s$. You have to color it in such a way that:
every bracket is colored into one color;
for every color, there is at least one bracket colored into that color;
for every color, if you write down the sequence of brackets having that color in the order they appear, you will get a beautiful bracket sequence.

Color the given bracket sequence $s$ into the minimum number of colors according to these constraints, or report that it is impossible.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines. The first line contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of characters in $s$. The second line contains $s$ — a string of $n$ characters, where each character is either "(" or ")".
Additional constraint on the input: the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print the answer as follows:
if it is impossible to color the brackets according to the problem statement, print $-1$;
otherwise, print two lines. In the first line, print one integer $k$ ($1 \le k \le n$) — the minimum number of colors. In the second line, print $n$ integers $c_1, c_2, \dots, c_n$ ($1 \le c_i \le k$), where $c_i$ is the color of the $i$-th bracket. If there are multiple answers, print any of them.


---

## 1838C (rating 1400)
**Title:** No Prime Differences
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given integers $n$ and $m$. Fill an $n$ by $m$ grid with the integers $1$ through $n\cdot m$, in such a way that for any two adjacent cells in the grid, the absolute difference of the values in those cells is not a prime number. Two cells in the grid are considered adjacent if they share a side.
[img] It can be shown that under the given constraints, there is always a solution.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. The description of the test cases follows.
The first and only line of each test case contains two integers $n$ and $m$ ($4 \le n, m \le 1000$) — the dimensions of the grid.
It is guaranteed that the sum of $n\cdot m$ over all test cases does not exceed $10^6$.

Output
For each test case, output $n$ lines of $m$ integers each, representing the final grid. Every number from $1$ to $n\cdot m$ should appear exactly once in the grid.
The extra spaces and blank lines in the sample output below are only present to make the output easier to read, and are not required.
If there are multiple solutions, print any of them.

Note
The first sample case corresponds to the picture above. The only absolute differences between adjacent elements in this grid are $1$, $4$, $6$, $8$, and $9$, none of which are prime.


---

## 1840D (rating 1400)
**Title:** Wooden Toy Festival
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In a small town, there is a workshop specializing in woodwork. Since the town is small, only three carvers work there.
Soon, a wooden toy festival is planned in the town. The workshop employees want to prepare for it.
They know that $n$ people will come to the workshop with a request to make a wooden toy. People are different and may want different toys. For simplicity, let's denote the pattern of the toy that the $i$-th person wants as $a_i$ ($1 \le a_i \le 10^9$).
Each of the carvers can choose an integer pattern $x$ ($1 \le x \le 10^9$) in advance, different carvers can choose different patterns. $x$ is the integer. During the preparation for the festival, the carvers will perfectly work out the technique of making the toy of the chosen pattern, which will allow them to cut it out of wood instantly. To make a toy of pattern $y$ for a carver who has chosen pattern $x$, it will take $|x - y|$ time, because the more the toy resembles the one he can make instantly, the faster the carver will cope with the work.
On the day of the festival, when the next person comes to the workshop with a request to make a wooden toy, the carvers can choose who will take on the job. At the same time, the carvers are very skilled people and can work on orders for different people simultaneously.
Since people don't like to wait, the carvers want to choose patterns for preparation in such a way that the maximum waiting time over all people is as small as possible.
Output the best maximum waiting time that the carvers can achieve.

Input
The first line of the input contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Then follow the descriptions of the test cases.
The first line of a test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of people who will come to the workshop.
The second line of a test case contains $n$ integers $a_1, a_2, a_3, \dots, a_n$ ($1 \le a_i \le 10^9$) — the patterns of toys.
The sum of all $n$ values over all test cases does not exceed $2 \cdot 10^5$.

Output
Output $t$ numbers, each of which is the answer to the corresponding test case — the best maximum waiting time that the carvers can achieve.

Note
In the first example, the carvers can choose patterns $1$, $7$, $9$ for preparation.
In the second example, the carvers can choose patterns $3$, $30$, $60$ for preparation.
In the third example, the carvers can choose patterns $14$, $50$, $85$ for preparation.


---

## 1844D (rating 1400)
**Title:** Row Major
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The row-major order of an $r \times c$ grid of characters $A$ is the string obtained by concatenating all the rows, i.e. $$ A_{11}A_{12} \dots A_{1c}A_{21}A_{22} \dots A_{2c} \dots A_{r1}A_{r2} \dots A_{rc}. $$
A grid of characters $A$ is bad if there are some two adjacent cells (cells sharing an edge) with the same character.
You are given a positive integer $n$. Consider all strings $s$ consisting of only lowercase Latin letters such that they are not the row-major order of any bad grid. Find any string with the minimum number of distinct characters among all such strings of length $n$.
It can be proven that at least one such string exists under the constraints of the problem.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The only line of each test case contains a single integer $n$ ($1 \le n \le 10^6$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^6$.

Output
For each test case, output a string with the minimum number of distinct characters among all suitable strings of length $n$.
If there are multiple solutions, print any of them.

Note
In the first test case, there are $3$ ways $s$ can be the row-major order of a grid, and they are all not bad:
tththathatat It can be proven that $3$ distinct characters is the minimum possible.In the second test case, there are $2$ ways $s$ can be the row-major order of a grid, and they are both not bad:
iiss It can be proven that $2$ distinct characters is the minimum possible.In the third test case, there is only $1$ way $s$ can be the row-major order of a grid, and it is not bad.
In the fourth test case, there are $4$ ways $s$ can be the row-major order of a grid, and they are all not bad:
ttotomtomatoomaatomtoato It can be proven that $4$ distinct characters is the minimum possible. Note that, for example, the string "orange" is not an acceptable output because it has $6 \gt 4$ distinct characters, and the string "banana" is not an acceptable output because it is the row-major order of the following bad grid: banana


---

## 1845C (rating 1400)
**Title:** Strong Password
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Monocarp finally got the courage to register on ForceCoders. He came up with a handle but is still thinking about the password.
He wants his password to be as strong as possible, so he came up with the following criteria:
the length of the password should be exactly $m$;
the password should only consist of digits from $0$ to $9$;
the password should not appear in the password database (given as a string $s$) as a subsequence (not necessarily contiguous).

Monocarp also came up with two strings of length $m$: $l$ and $r$, both consisting only of digits from $0$ to $9$. He wants the $i$-th digit of his password to be between $l_i$ and $r_i$, inclusive.
Does there exist a password that fits all criteria?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains a string $s$ ($1 \le |s| \le 3 \cdot 10^5$), consisting only of digits from $0$ to $9$ — the password database.
The second line contains a single integer $m$ ($1 \le m \le 10$) — the required length of the password.
The third line contains a string $l$ ($|l| = m$), consisting only of digits from $0$ to $9$ — the lower restriction on each digit.
The fourth line contains a string $r$ ($|r| = m$), consisting only of digits from $0$ to $9$ — the upper restriction on each digit. $l_i \le r_i$ for all $i$ from $1$ to $m$.
The sum of lengths of $s$ over all testcases doesn't exceed $3 \cdot 10^5$.

Output
For each testcase, print "YES" if there exists a password that fits all criteria. Print "NO" otherwise.

Note
In the first testcase, Monocarp can choose password "50". It doesn't appear in $s$ as a subsequence.
In the second testcase, all combinations of three digits, each of them being from $1$ to $4$, fit the criteria on $l$ and $r$. However, all of them appear in $s$ as subsequences. For example, "314" appears at positions $[3, 5, 12]$ and "222" appears at positions $[2, 6, 10]$.
In the third testcase, Monocarp can choose password "4321". Actually, that is the only password that fits the criteria on $l$ and $r$. Luckily, it doesn't appear in $s$ as a subsequence.
In the fourth testcase, only "49" and "59" fit the criteria on $l$ and $r$. Both of them appear in $s$ as subsequences.
In the fifth testcase, Monocarp can choose password "11".


---

## 1847C (rating 1400)
**Title:** Vampiric Powers, anyone?
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

DIO knows that the Stardust Crusaders have determined his location and will be coming to fight him. To foil their plans he decides to send out some Stand users to fight them. Initially, he summoned $n$ Stand users with him, the $i$-th one having a strength of $a_i$. Using his vampiric powers, he can do the following as many times as he wishes:
Let the current number of Stand users be $m$.
DIO chooses an index $i$ ($1 \le i \le m$).
Then he summons a new Stand user, with index $m+1$ and strength given by: $$a_{m+1} = a_i \oplus a_{i+1} \oplus \ldots \oplus a_m,$$where the operator $\oplus$ denotes the bitwise XOR operation.

Now, the number of Stand users becomes $m+1$.

Unfortunately for DIO, by using Hermit Purple's divination powers, the Crusaders know that he is plotting this, and they also know the strengths of the original Stand users. Help the Crusaders find the maximum possible strength of a Stand user among all possible ways that DIO can summon.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) – the number of Stand users initially summoned.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($0 \le a_i \lt 2^8$) – the strength of each Stand user.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer, maximum strength of a Stand user among all possible ways that DIO can summon.

Note
In the first test case, one of the ways to add new Stand users is as follows:
Choose $i=n$. Now, $a$ becomes $[0,2,5,1,1]$.
Choose $i=1$. Now, $a$ becomes $[0,2,5,1,1,7]$. $7$ is the maximum strength of a Stand user DIO can summon.

In the second test case, DIO does not need to add more Stand users because $3$ is the maximum strength of a Stand user DIO can summon.


---

## 1854A1 (rating 1400)
**Title:** Dual (Easy Version)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Popskyy & tiasu - Dual
⠀

The only difference between the two versions of this problem is the constraint on the maximum number of operations. You can make hacks only if all versions of the problem are solved.
You are given an array $a_1, a_2,\dots, a_n$ of integers (positive, negative or $0$). You can perform multiple operations on the array (possibly $0$ operations).
In one operation, you choose $i, j$ ($1 \leq i, j \leq n$, they can be equal) and set $a_i := a_i + a_j$ (i.e., add $a_j$ to $a_i$).
Make the array non-decreasing (i.e., $a_i \leq a_{i+1}$ for $1 \leq i \leq n-1$) in at most $50$ operations. You do not need to minimize the number of operations.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 500$). The description of the test cases follows.
The first line contains a single integer $n$ ($1 \le n \le 20$) — the length of the array.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-20 \le a_i \le 20$) — the array before performing the operations.

Output
For each test case, output your operations in the following format.
The first line should contain an integer $k$ ($0 \le k \le 50$) — the number of operations.
The next $k$ lines represent the $k$ operations in order. Each of these $k$ lines should contain two integers $i$ and $j$ ($1 \leq i, j \leq n$) — the corresponding operation consists in adding $a_j$ to $a_i$.
After all the operations, the array $a_1, a_2,\dots, a_n$ must be non-decreasing.

Note
In the first test case, by adding $a_1 = 2$ to $a_2$, we get the array $[2, 3]$ which is non-decreasing.
In the second test case, the array changes as:
$[1, 2, -10, 3]$
$[1, 2, -10, 6]$
$[1, 2, -10, 12]$
$[1, 2, 2, 12]$

In the third test case, the final array is $[2, 3, 3, 3, 3]$.


---

## 1860C (rating 1400)
**Title:** Game on Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game. They have a permutation $p$ of size $n$ (a permutation of size $n$ is an array of size $n$ where each element from $1$ to $n$ occurs exactly once). They also have a chip, which can be placed on any element of the permutation.
Alice and Bob make alternating moves: Alice makes the first move, then Bob makes the second move, then Alice makes the third move, and so on. During the first move, Alice chooses any element of the permutation and places the chip on that element. During each of the next moves, the current player has to move the chip to any element that is simultaneously to the left and strictly less than the current element (i. e. if the chip is on the $i$-th element, it can be moved to the $j$-th element if $j \lt i$ and $p_j \lt p_i$). If a player cannot make a move (it is impossible to move the chip according to the rules of the game), that player wins the game.
Let's say that the $i$-th element of the permutation is lucky if the following condition holds:
if Alice places the chip on the $i$-th element during her first move, she can win the game no matter how Bob plays (i. e. she has a winning strategy).

You have to calculate the number of lucky elements in the permutation.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 3 \cdot 10^5$) – the number of elements in the permutation.
The second line contains $n$ integers $p_1, p_2, \dots, p_n$ ($1 \le p_i \le n$). All $p_i$ are distinct.
The sum of $n$ over all test cases doesn't exceed $3 \cdot 10^5$.

Output
For each test case, print a single integer — the number of lucky elements in the permutation.

Note
In the first test case of the example, the $3$-rd element of the permutation is lucky.
In the second test case of the example, there are no lucky elements.
In the third test case of the example, the $2$-nd element of the permutation is lucky.
In the fourth test case of the example, the $3$-rd and the $4$-th element of the permutation are lucky.


---

## 1863D (rating 1400)
**Title:** Two-Colored Dominoes
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

There is an $n\times m$ board divided into cells. There are also some dominoes on this board. Each domino covers two adjacent cells (that is, two cells that share a side), and no two dominoes overlap.
Piet thinks that this board is too boring and it needs to be painted. He will paint the cells of the dominoes black and white. He calls the painting beautiful if all of the following conditions hold:
for each domino, one of its cells is painted white and the other is painted black;
for each row, the number of black cells in this row equals the number of white cells in this row;
for each column, the number of black cells in this column equals the number of white cells in this column.

Note that the cells that are not covered by dominoes are not painted at all, they are counted as neither black nor white.
Help Piet produce a beautiful painting or tell that it is impossible.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10\,000$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($2\le n, m\le 500$).
The next $n$ lines describe the tiling of the board, row by row from top to bottom. Each of these lines contains $m$ characters, describing the cells in the corresponding row from left to right. Each character is one of U, D, L, R, or ., meaning that the cell is covered with a top, bottom, left, right half of a domino or nothing, respectively. The tiling is guaranteed to be valid.
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $250\,000$.

Output
For each test case, output a single integer $-1$ if a beautiful painting does not exist. Otherwise, print $n$ lines, each containing $m$ characters, describing the colors in the corresponding row of a beautiful painting. Every character corresponding to a cell not covered by a domino must be . (a dot), and all other characters must be B if the corresponding cell is black or W if it is white.
If there are multiple solutions, print any of them.

Note
In the first test case, the answer is illustrated below:
[img] In the second test case, it is impossible to paint all cells the right way.


---

## 1866B (rating 1400)
**Title:** Battling with Numbers
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

On the trip to campus during the mid semester exam period, Chaneka thinks of two positive integers $X$ and $Y$. Since the two integers can be very big, both are represented using their prime factorisations, such that:
$X=A_1^{B_1}\times A_2^{B_2}\times\ldots\times A_N^{B_N}$ (each $A_i$ is prime, each $B_i$ is positive, and $A_1 \lt A_2 \lt \ldots \lt A_N$)
$Y=C_1^{D_1}\times C_2^{D_2}\times\ldots\times C_M^{D_M}$ (each $C_j$ is prime, each $D_j$ is positive, and $C_1 \lt C_2 \lt \ldots \lt C_M$)

Chaneka ponders about these two integers for too long throughout the trip, so Chaneka's friend commands her "Gece, deh!" (move fast) in order to not be late for the exam.
Because of that command, Chaneka comes up with a problem, how many pairs of positive integers $p$ and $q$ such that $\text{LCM}(p, q) = X$ and $\text{GCD}(p, q) = Y$. Since the answer can be very big, output the answer modulo $998\,244\,353$.
Notes:
$\text{LCM}(p, q)$ is the smallest positive integer that is simultaneously divisible by $p$ and $q$.
$\text{GCD}(p, q)$ is the biggest positive integer that simultaneously divides $p$ and $q$.

Input
The first line contains a single integer $N$ ($1 \leq N \leq 10^5$) — the number of distinct primes in the prime factorisation of $X$.
The second line contains $N$ integers $A_1, A_2, A_3, \ldots, A_N$ ($2 \leq A_1 \lt A_2 \lt \ldots \lt A_N \leq 2 \cdot 10^6$; each $A_i$ is prime) — the primes in the prime factorisation of $X$.
The third line contains $N$ integers $B_1, B_2, B_3, \ldots, B_N$ ($1 \leq B_i \leq 10^5$) — the exponents in the prime factorisation of $X$.
The fourth line contains a single integer $M$ ($1 \leq M \leq 10^5$) — the number of distinct primes in the prime factorisation of $Y$.
The fifth line contains $M$ integers $C_1, C_2, C_3, \ldots, C_M$ ($2 \leq C_1 \lt C_2 \lt \ldots \lt C_M \leq 2 \cdot 10^6$; each $C_j$ is prime) — the primes in the prime factorisation of $Y$.
The sixth line contains $M$ integers $D_1, D_2, D_3, \ldots, D_M$ ($1 \leq D_j \leq 10^5$) — the exponents in the prime factorisation of $Y$.

Output
An integer representing the number of pairs of positive integers $p$ and $q$ such that $\text{LCM}(p, q) = X$ and $\text{GCD}(p, q) = Y$, modulo $998\,244\,353$.

Note
In the first example, the integers are as follows:
$X=2^2\times3^1\times5^1\times7^2=2940$
$Y=3^1\times7^1=21$

The following are all possible pairs of $p$ and $q$:
$p=21$, $q=2940$
$p=84$, $q=735$
$p=105$, $q=588$
$p=147$, $q=420$
$p=420$, $q=147$
$p=588$, $q=105$
$p=735$, $q=84$
$p=2940$, $q=21$

In the third example, the integers are as follows:
$X=2^1\times5^1=10$
$Y=2^1\times3^1=6$

There is no pair $p$ and $q$ that simultaneously satisfies $\text{LCM}(p,q)=10$ and $\text{GCD}(p,q)=6$.


---

## 1875C (rating 1400)
**Title:** Jellyfish and Green Apple
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Jellyfish has $n$ green apple pieces. Each green apple piece weighs $1~\text{kg}$. Jellyfish wants to divide these green apple pieces equally among $m$ people.
Jellyfish has a magic knife. Each time Jellyfish can choose one piece of green apple and divide it into two smaller pieces, with each piece having half the weight of the original piece.
Jellyfish wants to know the minimum number of operations needed such that she can divide the green apple pieces such that the total weight of apple pieces received by each person is the same.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \leq t \leq 2 \cdot 10^4$). The description of the test cases follows.
The first and only line of each test case contains two integers, $n$ and $m$ ($1 \leq n, m \leq 10^9$) — the number of the green apple pieces initially and the number of the people.

Output
For each test case, output a single integer — the minimum number of operations required to divide all the green apples equally among the $m$ people. If this cannot be achieved using a finite number of operations, output $-1$ instead.

Note
In the first test case, we do not need to divide the apple pieces. Each person will receive $2$ pieces of $1~\text{kg}$ and the total weight of apple pieces received by each person is $2~\text{kg}$.
In the second test case, it is impossible to divide the apple equally using a finite number of operations.
In the third test case, we can divide two of the apple pieces of weight $1~\text{kg}$, getting $4$ apple pieces of weight $0.5~\text{kg}$. Each person will receive $1$ apple piece of weight $0.5~\text{kg}$ and $2$ apple pieces of weight $1~\text{kg}$. The total weight of apple pieces received by each person is $2.5~\text{kg}$.
In the fourth test case, we first divide all $3$ of the apple pieces of weight $1~\text{kg}$, getting $6$ pieces of weight $0.5~\text{kg}$. Then, we further divide two of the apple pieces of weight $0.5~\text{kg}$, getting $4$ pieces of weight $0.25~\text{kg}$. Each person will receive $1$ apple piece of weight $0.5~\text{kg}$ and $1$ apple piece of weight $0.25~\text{kg}$. The total weight of apples received by each person is $0.75~\text{kg}$.


---

## 1878E (rating 1400)
**Title:** Iva & Pav
*time limit: 5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Iva and Pav are a famous Serbian competitive programming couple. In Serbia, they call Pav "papuca" and that's why he will make all of Iva's wishes come true.
Iva gave Pav an array $a$ of $n$ elements.
Let's define $f(l, r) = a_l \ \& \ a_{l+1} \ \& \dots \& \ a_r$ (here $\&$ denotes the bitwise AND operation).
Note that $f(l, r)$ is not defined when $l \gt r$.
Iva also gave Pav $q$ queries.
Each query consists of 2 numbers, $k$ and $l$, and she wants Pav to find the largest index $r$ ($l \le r \le n$), such that $f(l, r) \ge k$.
Pav wants to solve this problem fast because he doesn't want to upset Iva. He needs your help.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$) — the elements of array $a$.
The third line of each test case contains a single integer $q$ ($1 \le q \le 10^5$) — the number of queries Iva gave Pav.
The next $q$ lines of each test case contains two numbers, $l$ and $k$ ($1 \le l \le n$, $1 \le k \le 10^9$) — the left bound for the subsegment, and the integer $k$ described in statement.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$. Also, it is guaranteed that the sum of $q$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each query output maximal index $r$ ($l \le r \le n$) such that $a_l \ \& \ a_{l+1} \ \& \dots \& \ a_r \ \ge \ k$.
If such $r$ doesn't exist, output $-1$.

Note
In the first test case $n=5$, and the array $a = [15, 14, 17, 42, 34]$
The first query asks for the biggest index $r$ such that the $f(1, r) \ge 7$.
$f(1,1) = 15, \ f(1, 2) = 14, \ f(1,3)=0 \ f(1, 4)=0 \ f(1, 5)=0$, so $r=2$ is the answer.
The second query asks for $f(2, r) \ge 15$. Since such $r$ doesn't exist, the answer is $-1$.
The third query asks for $f(4, r) \ge 5$. $f(4, 4) = 42, \ f(4, 5) = 34$, so $r=5$ is the answer.
In the second test case $n=5$, and the array $a= [7, 5, 3, 1, 7]$.
For the first query, $f(1, r) \ge 7$.
$f(1, 1)=7, \ f(1, 2)=5, \ f(1, 3) = 1, \ f(1,4) = 1, \ f(1, 5)=1$, so the answer to this query is $1$.
For the second query, $f(5, r) \ge 7$.
$f(5, 5) = 7$, so the answer is $5$.
For the third query, $f(2, r) \ge 3$.
$f(2, 2) = 5, \ f(2, 3) = 1, \ f(2, 4) = 1, \ f(2, 5) = 1$, so the answer is $2$.


---

## 1883F (rating 1400)
**Title:** You Are So Beautiful
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array of integers $a_1, a_2, \ldots, a_n$. Calculate the number of subarrays of this array $1 \leq l \leq r \leq n$, such that:
The array $b = [a_l, a_{l+1}, \ldots, a_r]$ occurs in the array $a$ as a subsequence exactly once. In other words, there is exactly one way to select a set of indices $1 \leq i_1 \lt i_2 \lt \ldots \lt i_{r - l + 1} \leq n$, such that $b_j = a_{i_j}$ for all $1 \leq j \leq r - l + 1$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. This is followed by their description.
The first line of each test case contains an integer $n$ ($1 \leq n \leq 10^5$) — the size of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the number of suitable subarrays.

Note
In the first test case, there is exactly one subarray $(1, 1)$ that suits us.
In the second test case, there is exactly one subarray $(1, 2)$ that suits us. Subarrays $(1, 1)$ and $(2, 2)$ do not suit us, as the subsequence $[1]$ occurs twice in the array.
In the third test case, all subarrays except $(1, 1)$ and $(3, 3)$ are suitable.


---

## 1883G1 (rating 1400)
**Title:** Dances (Easy version)
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The only difference is that in this version $m = 1$.
You are given two arrays of integers $a_1, a_2, \ldots, a_n$ and $b_1, b_2, \ldots, b_n$. Before applying any operations, you can reorder the elements of each array as you wish. Then, in one operation, you will perform both of the following actions, if the arrays are not empty:
Choose any element from array $a$ and remove it (all remaining elements are shifted to a new array $a$),
Choose any element from array $b$ and remove it (all remaining elements are shifted to a new array $b$).

Let $k$ be the final size of both arrays. You need to find the minimum number of operations required to satisfy $a_i \lt b_i$ for all $1 \leq i \leq k$.
This problem was too easy, so the problem author decided to make it more challenging. You are also given a positive integer $m$. Now, you need to find the sum of answers to the problem for $m$ pairs of arrays $(c[i], b)$, where $1 \leq i \leq m$. Array $c[i]$ is obtained from $a$ as follows:
$c[i]_1 = i$,
$c[i]_j = a_j$, for $2 \leq j \leq n$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) - the number of sets of input data. This is followed by their description.
The first line of each test case contains two integers $n$ and $m$ ($2 \leq n \leq 10^5$, $m = 1$) - the size of arrays $a$ and $b$ and the constraints on the value of element $a_1$.
The second line of each test case contains $n - 1$ integers $a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$).
The third line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \leq b_i \leq 10^9$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output the total number of minimum operations for all pairs of arrays $(c_i, b)$.

Note
In the first test case for the pair of arrays $([1, 1], [3, 2])$, the answer is $0$. No operations or reordering of elements are needed.


---

## 1893A (rating 1400)
**Title:** Anonymous Informant
*time limit: 3 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an array $b_1, b_2, \ldots, b_n$.
An anonymous informant has told you that the array $b$ was obtained as follows: initially, there existed an array $a_1, a_2, \ldots, a_n$, after which the following two-component operation was performed $k$ times:
A fixed point$^{\dagger}$ $x$ of the array $a$ was chosen.
Then, the array $a$ was cyclically shifted to the left$^{\ddagger}$ exactly $x$ times.

As a result of $k$ such operations, the array $b_1, b_2, \ldots, b_n$ was obtained. You want to check if the words of the anonymous informant can be true or if they are guaranteed to be false.
$^{\dagger}$A number $x$ is called a fixed point of the array $a_1, a_2, \ldots, a_n$ if $1 \leq x \leq n$ and $a_x = x$.
$^{\ddagger}$A cyclic left shift of the array $a_1, a_2, \ldots, a_n$ is the array $a_2, \ldots, a_n, a_1$.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n, k$ ($1 \le n \le 2 \cdot 10^5$, $1 \le k \le 10^9$) — the length of the array $b$ and the number of operations performed.
The second line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le 10^9$) — the elements of the array $b$.
It is guaranteed that the sum of the values of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "Yes" if the words of the anonymous informant can be true, and "No" if they are guaranteed to be false.

Note
In the first test case, the array $a$ could be equal to $[3, 2, 3, 4, 3]$. In the first operation, a fixed point $x = 2$ was chosen, and after $2$ left shifts, the array became $[3, 4, 3, 3, 2]$. In the second operation, a fixed point $x = 3$ was chosen, and after $3$ left shifts, the array became $[3, 2, 3, 4, 3]$. In the third operation, a fixed point $x = 3$ was chosen again, and after $3$ left shifts, the array became $[4, 3, 3, 2, 3]$, which is equal to the array $b$.
In the second test case, the array $a$ could be equal to $[7, 2, 1]$. After the operation with a fixed point $x = 2$, the array became $[1, 7, 2]$. Then, after the operation with a fixed point $x = 1$, the array returned to its initial state $[7, 2, 1]$. These same $2$ operations (with $x = 2$, and $x = 1$) were repeated $49$ times. So, after $100$ operations, the array returned to $[7, 2, 1]$.
In the third test case, it can be shown that there is no solution.


---

## 1895C (rating 1400)
**Title:** Torn Lucky Ticket
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

A ticket is a non-empty string of digits from $1$ to $9$.
A lucky ticket is such a ticket that:
it has an even length;
the sum of digits in the first half is equal to the sum of digits in the second half.

You are given $n$ ticket pieces $s_1, s_2, \dots, s_n$. How many pairs $(i, j)$ (for $1 \le i, j \le n$) are there such that $s_i + s_j$ is a lucky ticket? Note that it's possible that $i=j$.
Here, the + operator denotes the concatenation of the two strings. For example, if $s_i$ is 13, and $s_j$ is 37, then $s_i + s_j$ is 1337.

Input
The first line contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of ticket pieces.
The second line contains $n$ non-empty strings $s_1, s_2, \dots, s_n$, each of length at most $5$ and consisting only of digits from $1$ to $9$.

Output
Print a single integer — the number of pairs $(i, j)$ (for $1 \le i, j \le n$) such that $s_i + s_j$ is a lucky ticket.


---

## 1896C (rating 1400)
**Title:** Matching Arrays
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two arrays $a$ and $b$ of size $n$. The beauty of the arrays $a$ and $b$ is the number of indices $i$ such that $a_i \gt b_i$.
You are also given an integer $x$. Determine whether it is possible to rearrange the elements of $b$ such that the beauty of the arrays becomes $x$. If it is possible, output one valid rearrangement of $b$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $x$ ($1 \le n \le 2\cdot 10^5$, $0 \le x \le n$) — the size of arrays $a$ and $b$ and the desired beauty of the arrays.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 2n$) — the elements of array $a$.
The third line of each test case contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le 2n$) — the elements of array $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output "NO" if it is not possible to rearrange $b$ to make the beauty of the arrays equal to $x$.
Otherwise, output "YES". Then, on the next line, output $n$ integers which represent the rearrangement of $b$.
If there are multiple solutions, you may output any of them.
You can output "YES" and "NO" in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In test cases 1 and 2, the beauty of the arrays has to be $0$ since $a_1 = 1 \le 2 = b_1$.
In test cases 3, 4, 5 and 6, the only possible beauty of the arrays is $x = 1$ and $x = 2$. In particular, if $b$ is rearranged to $[2, 4, 1]$, then $a_3 = 3 \gt 1 = b_3$, so the beauty of the arrays is $1$. If $b$ is kept in the same order as given the input, then $a_2 = 4 \gt b_2 = 1$ and $a_3 = 3 \gt 2 = b_3$, so the beauty of the arrays is $2$.


---

## 1901C (rating 1400)
**Title:** Add, Divide and Floor
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer array $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^9$). In one operation, you can choose an integer $x$ ($0 \le x \le 10^{18}$) and replace $a_i$ with $\lfloor \frac{a_i + x}{2} \rfloor$ ($\lfloor y \rfloor$ denotes rounding $y$ down to the nearest integer) for all $i$ from $1$ to $n$. Pay attention to the fact that all elements of the array are affected on each operation.
Print the smallest number of operations required to make all elements of the array equal.
If the number of operations is less than or equal to $n$, then print the chosen $x$ for each operation. If there are multiple answers, print any of them.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of testcases.
The first line of each testcase contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \le 10^9$).
The sum of $n$ over all testcases doesn't exceed $2 \cdot 10^5$.

Output
For each testcase, print the smallest number of operations required to make all elements of the array equal.
If the number of operations is less than or equal to $n$, then print the chosen $x$ for each operation in the next line. If there are multiple answers, print any of them.

Note
In the first testcase, all elements are already equal, so $0$ operations are required. It doesn't matter if you print an empty line afterwards or not.
In the second testcase, you can't make less than $2$ operations. There are multiple answers, let's consider the answer sequence $[2, 5]$. After applying an operation with $x = 2$, the array becomes $[\lfloor \frac{4 + 2}{2} \rfloor, \lfloor \frac{6 + 2}{2} \rfloor] = [3, 4]$. After applying an operation with $x = 5$ after that, the array becomes $[\lfloor \frac{3 + 5}{2} \rfloor, \lfloor \frac{4 + 5}{2} \rfloor] = [4, 4]$. Both elements are the same, so we are done.
In the last testcase, you can't make less than $6$ operations. Since $6$ is greater than $n$, you don't have to print them. One possible answer sequence is $[0, 0, 0, 0, 0, 0]$. We are just dividing the second element by $2$ every time and not changing the first element.


---

## 1903C (rating 1400)
**Title:** Theofanis' Nightmare
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Theofanis easily gets obsessed with problems before going to sleep and often has nightmares about them. To deal with his obsession he visited his doctor, Dr. Emix.
In his latest nightmare, he has an array $a$ of size $n$ and wants to divide it into non-empty subarrays$^{\dagger}$ such that every element is in exactly one of the subarrays.
For example, the array $[1,-3,7,-6,2,5]$ can be divided to $[1] [-3,7] [-6,2] [5]$.
The Cypriot value of such division is equal to $\Sigma_{i=1}^{k} i \cdot \mathrm{sum}_i$ where $k$ is the number of subarrays that we divided the array into and $\mathrm{sum}_i$ is the sum of the $i$-th subarray.
The Cypriot value of this division of the array $[1] [-3,7] [-6,2] [5] = 1 \cdot 1 + 2 \cdot (-3 + 7) + 3 \cdot (-6 + 2) + 4 \cdot 5 = 17$.
Theofanis is wondering what is the maximum Cypriot value of any division of the array.
$^{\dagger}$ An array $b$ is a subarray of an array $a$ if $b$ can be obtained from $a$ by deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end. In particular, an array is a subarray of itself.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of two lines.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^{5}$) — the size of the array.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($-10^8 \le a_i \le 10^{8}$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^{5}$.

Output
For each test case, print one integer — the maximum Cypriot value of the array $a$.

Note
In the first test case, to get the maximum Cypriot value we divide the array into $[1][-3][7][-6][2][5]$ which gives us: $\Sigma_{i=1}^{k} i \cdot \mathrm{sum}_i = 1 \cdot 1 + 2 \cdot (-3) + 3 \cdot 7 + 4 \cdot (-6) + 5 \cdot 2 + 6 \cdot 5 = 32$
Similarly, in the second test case we divide the array into $[2][9,-5,-3]$ which gives us $\Sigma_{i=1}^{k} i \cdot \mathrm{sum}_i = 1 \cdot 2 + 2 \cdot (9 + (-5) + (-3)) = 4$.


---

## 1904C (rating 1400)
**Title:** Array Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ positive integers. In one operation, you must pick some $(i, j)$ such that $1\leq i \lt j\leq |a|$ and append $|a_i - a_j|$ to the end of the $a$ (i.e. increase $n$ by $1$ and set $a_n$ to $|a_i - a_j|$). Your task is to minimize and print the minimum value of $a$ after performing $k$ operations.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \leq t \leq 1000$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($2\le n\le 2\cdot 10^3$, $1\le k\le 10^9$) — the length of the array and the number of operations you should perform.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1\le a_i\le 10^{18}$) — the elements of the array $a$.
It is guaranteed that the sum of $n^2$ over all test cases does not exceed $4\cdot 10^6$.

Output
For each test case, print a single integer — the smallest possible value of the minimum of array $a$ after performing $k$ operations.

Note
In the first test case, after any $k=2$ operations, the minimum value of $a$ will be $1$.
In the second test case, an optimal strategy is to first pick $i=1, j=2$ and append $|a_1 - a_2| = 3$ to the end of $a$, creating $a=[7, 4, 15, 12, 3]$. Then, pick $i=3, j=4$ and append $|a_3 - a_4| = 3$ to the end of $a$, creating $a=[7, 4, 15, 12, 3, 3]$. In the final operation, pick $i=5, j=6$ and append $|a_5 - a_6| = 0$ to the end of $a$. Then the minimum value of $a$ will be $0$.
In the third test case, an optimal strategy is to first pick $i=2, j=3$ to append $|a_2 - a_3| = 3$ to the end of $a$. Any second operation will still not make the minimum value of $a$ be less than $3$.


---

## 1905C (rating 1400)
**Title:** Largest Subsequence
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Given is a string $s$ of length $n$. In one operation you can select the lexicographically largest$^\dagger$ subsequence of string $s$ and cyclic shift it to the right$^\ddagger$.
Your task is to calculate the minimum number of operations it would take for $s$ to become sorted, or report that it never reaches a sorted state.
$^\dagger$A string $a$ is lexicographically smaller than a string $b$ if and only if one of the following holds:
$a$ is a prefix of $b$, but $a \ne b$;
In the first position where $a$ and $b$ differ, the string $a$ has a letter that appears earlier in the alphabet than the corresponding letter in $b$.

$^\ddagger$By cyclic shifting the string $t_1t_2\ldots t_m$ to the right, we get the string $t_mt_1\ldots t_{m-1}$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the string $s$.
The second line of each test case contains a single string $s$ of length $n$, consisting of lowercase English letters.
It is guaranteed that sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of operations required to make $s$ sorted, or $-1$ if it's impossible.

Note
In the first test case, the string $s$ is already sorted, so we need no operations.
In the second test case, doing one operation, we will select cb and cyclic shift it. The string $s$ is now abc which is sorted.
In the third test case, $s$ cannot be sorted.
In the fourth test case we will perform the following operations:
The lexicographically largest subsequence is zca. Then $s$ becomes abzc.
The lexicographically largest subsequence is zc. Then $s$ becomes abcz. The string becomes sorted.

Thus, we need $2$ operations.


---

## 1907D (rating 1400)
**Title:** Jumping Through Segments
*time limit: 5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp is designing a level for a game. The level consists of $n$ segments on the number line, where the $i$-th segment starts at the point with coordinate $l_i$ and ends at the point with coordinate $r_i$.
The player starts the level at the point with coordinate $0$. In one move, they can move to any point that is within a distance of no more than $k$. After their $i$-th move, the player must land within the $i$-th segment, that is, at a coordinate $x$ such that $l_i \le x \le r_i$. This means:
After the first move, they must be inside the first segment (from $l_1$ to $r_1$);
After the second move, they must be inside the second segment (from $l_2$ to $r_2$);
...
After the $n$-th move, they must be inside the $n$-th segment (from $l_n$ to $r_n$).

The level is considered completed if the player reaches the $n$-th segment, following the rules described above. After some thought, Polycarp realized that it is impossible to complete the level with some values of $k$.
Polycarp does not want the level to be too easy, so he asks you to determine the minimum integer $k$ with which it is possible to complete the level.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$)—the number of test cases. Descriptions of the test cases follow.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$)—the number of segments in the level.
The following $n$ lines.
The $i$-th line contain two integers $l_i$ and $r_i$ ($0 \le l_i \le r_i \le 10^9$)—the boundaries of the $i$-th segment. Segments may intersect.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer—the minimum value of $k$ with which it is possible to complete the level.

Note
In the third example, the player can make the following moves:
Move from point $0$ to point $5$ ($3 \le 5 \le 8$);
Move from point $5$ to point $10$ ($10 \le 10 \le 18$);
Move from point $10$ to point $7$ ($6 \le 7 \le 11$).

Note that for the last move, the player could have chosen not to move and still complete the level.


---

## 1909C (rating 1400)
**Title:** Heavy Intervals
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Shiki - Pure Ruby
⠀

You have $n$ intervals $[l_1, r_1], [l_2, r_2], \dots, [l_n, r_n]$, such that $l_i \lt r_i$ for each $i$, and all the endpoints of the intervals are distinct.
The $i$-th interval has weight $c_i$ per unit length. Therefore, the weight of the $i$-th interval is $c_i \cdot (r_i - l_i)$.
You don't like large weights, so you want to make the sum of weights of the intervals as small as possible. It turns out you can perform all the following three operations:
rearrange the elements in the array $l$ in any order;
rearrange the elements in the array $r$ in any order;
rearrange the elements in the array $c$ in any order.

However, after performing all of the operations, the intervals must still be valid (i.e., for each $i$, $l_i \lt r_i$ must hold).
What's the minimum possible sum of weights of the intervals after performing the operations?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of intervals.
The second line of each test case contains $n$ integers $l_1, l_2, \ldots, l_n$ ($1 \le l_i \le 2 \cdot 10^5$) — the left endpoints of the initial intervals.
The third line of each test case contains $n$ integers $r_1, r_2, \ldots, r_n$ ($l_i \lt r_i \le 2 \cdot 10^5$) — the right endpoints of the initial intervals.
It is guaranteed that $\{l_1, l_2, \dots, l_n, r_1, r_2, \dots, r_n\}$ are all distinct.
The fourth line of each test case contains $n$ integers $c_1, c_2, \ldots, c_n$ ($1 \le c_i \le 10^7$) — the initial weights of the intervals per unit length.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer: the minimum possible sum of weights of the intervals after your operations.

Note
In the first test case, you can make
$l = [8, 3]$;
$r = [23, 12]$;
$c = [100, 100]$.

In that case, there are two intervals:
interval $[8, 23]$ with weight $100$ per unit length, and $100 \cdot (23-8) = 1500$ in total;
interval $[3, 12]$ with weight $100$ per unit length, and $100 \cdot (12-3) = 900$ in total.

The sum of the weights is $2400$. It can be shown that there is no configuration of final intervals whose sum of weights is less than $2400$.
In the second test case, you can make
$l = [1, 2, 5, 20]$;
$r = [3, 4, 10, 30]$;
$c = [3, 3, 2, 2]$.

In that case, there are four intervals:
interval $[1, 3]$ with weight $3$ per unit length, and $3 \cdot (3-1) = 6$ in total;
interval $[2, 4]$ with weight $3$ per unit length, and $3 \cdot (4-2) = 6$ in total;
interval $[5, 10]$ with weight $2$ per unit length, and $2 \cdot (10-5) = 10$ in total;
interval $[20, 30]$ with weight $2$ per unit length, and $2 \cdot (30-20) = 20$ in total.

The sum of the weights is $42$. It can be shown that there is no configuration of final intervals whose sum of weights is less than $42$.


---

## 1914E1 (rating 1400)
**Title:** Game with Marbles (Easy Version)
*time limit: 3.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The easy and hard versions of this problem differ only in the constraints on the number of test cases and $n$. In the easy version, the number of test cases does not exceed $10^3$, and $n$ does not exceed $6$.
Recently, Alice and Bob were given marbles of $n$ different colors by their parents. Alice has received $a_1$ marbles of color $1$, $a_2$ marbles of color $2$,..., $a_n$ marbles of color $n$. Bob has received $b_1$ marbles of color $1$, $b_2$ marbles of color $2$, ..., $b_n$ marbles of color $n$. All $a_i$ and $b_i$ are between $1$ and $10^9$.
After some discussion, Alice and Bob came up with the following game: players take turns, starting with Alice. On their turn, a player chooses a color $i$ such that both players have at least one marble of that color. The player then discards one marble of color $i$, and their opponent discards all marbles of color $i$. The game ends when there is no color $i$ such that both players have at least one marble of that color.
The score in the game is the difference between the number of remaining marbles that Alice has and the number of remaining marbles that Bob has at the end of the game. In other words, the score in the game is equal to $(A-B)$, where $A$ is the number of marbles Alice has and $B$ is the number of marbles Bob has at the end of the game. Alice wants to maximize the score, while Bob wants to minimize it.
Calculate the score at the end of the game if both players play optimally.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
Each test case consists of three lines:
the first line contains a single integer $n$ ($2 \le n \le 6$) — the number of colors;
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the number of marbles of the $i$-th color that Alice has;
the third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^9$), where $b_i$ is the number of marbles of the $i$-th color that Bob has.

Output
For each test case, output a single integer — the score at the end of the game if both Alice and Bob act optimally.

Note
In the first example, one way to achieve a score of $1$ is as follows:
Alice chooses color $1$, discards $1$ marble. Bob also discards $1$ marble;
Bob chooses color $3$, discards $1$ marble. Alice also discards $1$ marble;
Alice chooses color $2$, discards $1$ marble, and Bob discards $2$ marble.

As a result, Alice has $a = [3, 1, 0]$ remaining, and Bob has $b = [0, 0, 3]$ remaining. The score is $3 + 1 - 3 = 1$.
It can be shown that neither Alice nor Bob can achieve a better score if both play optimally.
In the second example, Alice can first choose color $1$, then Bob will choose color $4$, after which Alice will choose color $2$, and Bob will choose color $3$. It can be shown that this is the optimal game.


---

## 1914E2 (rating 1400)
**Title:** Game with Marbles (Hard Version)
*time limit: 3.5 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The easy and hard versions of this problem differ only in the constraints on the number of test cases and $n$. In the hard version, the number of test cases does not exceed $10^4$, and the sum of values of $n$ over all test cases does not exceed $2 \cdot 10^5$. Furthermore, there are no additional constraints on $n$ in a single test case.
Recently, Alice and Bob were given marbles of $n$ different colors by their parents. Alice has received $a_1$ marbles of color $1$, $a_2$ marbles of color $2$,..., $a_n$ marbles of color $n$. Bob has received $b_1$ marbles of color $1$, $b_2$ marbles of color $2$, ..., $b_n$ marbles of color $n$. All $a_i$ and $b_i$ are between $1$ and $10^9$.
After some discussion, Alice and Bob came up with the following game: players take turns, starting with Alice. On their turn, a player chooses a color $i$ such that both players have at least one marble of that color. The player then discards one marble of color $i$, and their opponent discards all marbles of color $i$. The game ends when there is no color $i$ such that both players have at least one marble of that color.
The score in the game is the difference between the number of remaining marbles that Alice has and the number of remaining marbles that Bob has at the end of the game. In other words, the score in the game is equal to $(A-B)$, where $A$ is the number of marbles Alice has and $B$ is the number of marbles Bob has at the end of the game. Alice wants to maximize the score, while Bob wants to minimize it.
Calculate the score at the end of the game if both players play optimally.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of three lines:
the first line contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of colors;
the second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the number of marbles of the $i$-th color that Alice has;
the third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 10^9$), where $b_i$ is the number of marbles of the $i$-th color that Bob has.

Additional constraint on the input: the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the score at the end of the game if both Alice and Bob act optimally.

Note
In the first example, one way to achieve a score of $1$ is as follows:
Alice chooses color $1$, discards $1$ marble. Bob also discards $1$ marble;
Bob chooses color $3$, discards $1$ marble. Alice also discards $1$ marble;
Alice chooses color $2$, discards $1$ marble, and Bob discards $2$ marble.

As a result, Alice has $a = [3, 1, 0]$ remaining, and Bob has $b = [0, 0, 3]$ remaining. The score is $3 + 1 - 3 = 1$.
It can be shown that neither Alice nor Bob can achieve a better score if both play optimally.
In the second example, Alice can first choose color $1$, then Bob will choose color $4$, after which Alice will choose color $2$, and Bob will choose color $3$. It can be shown that this is the optimal game.


---

## 1918C (rating 1400)
**Title:** XOR-distance
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given integers $a$, $b$, $r$. Find the smallest value of $|({a \oplus x}) - ({b \oplus x})|$ among all $0 \leq x \leq r$.
$\oplus$ is the operation of bitwise XOR, and $|y|$ is absolute value of $y$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case contains integers $a$, $b$, $r$ ($0 \le a, b, r \le 10^{18}$).

Output
For each test case, output a single number — the smallest possible value.

Note
In the first test, when $r = 0$, then $x$ is definitely equal to $0$, so the answer is $|{4 \oplus 0} - {6 \oplus 0}| = |4 - 6| = 2$.
In the second test:
When $x = 0$, $|{0 \oplus 0} - {3 \oplus 0}| = |0 - 3| = 3$.
When $x = 1$, $|{0 \oplus 1} - {3 \oplus 1}| = |1 - 2| = 1$.
When $x = 2$, $|{0 \oplus 2} - {3 \oplus 2}| = |2 - 1| = 1$.

Therefore, the answer is $1$.
In the third test, the minimum is achieved when $x = 1$.


---

## 1919C (rating 1400)
**Title:** Grouping Increases
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of size $n$. You will do the following process to calculate your penalty:
Split array $a$ into two (possibly empty) subsequences$^\dagger$ $s$ and $t$ such that every element of $a$ is either in $s$ or $t^\ddagger$.
For an array $b$ of size $m$, define the penalty $p(b)$ of an array $b$ as the number of indices $i$ between $1$ and $m - 1$ where $b_i \lt b_{i + 1}$.
The total penalty you will receive is $p(s) + p(t)$.

If you perform the above process optimally, find the minimum possible penalty you will receive.
$^\dagger$ A sequence $x$ is a subsequence of a sequence $y$ if $x$ can be obtained from $y$ by the deletion of several (possibly, zero or all) elements.
$^\ddagger$ Some valid ways to split array $a=[3,1,4,1,5]$ into $(s,t)$ are $([3,4,1,5],[1])$, $([1,1],[3,4,5])$ and $([\,],[3,1,4,1,5])$ while some invalid ways to split $a$ are $([3,4,5],[1])$, $([3,1,4,1],[1,5])$ and $([1,3,4],[5,1])$.

Input
Each test contains multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1\le n\le 2\cdot 10^5$) — the size of the array $a$.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output a single integer representing the minimum possible penalty you will receive.

Note
In the first test case, a possible way to split $a$ is $s=[2,4,5]$ and $t=[1,3]$. The penalty is $p(s)+p(t)=2 + 1 =3$.
In the second test case, a possible way to split $a$ is $s=[8,3,1]$ and $t=[2,1,7,4,3]$. The penalty is $p(s)+p(t)=0 + 1 =1$.
In the third test case, a possible way to split $a$ is $s=[\,]$ and $t=[3,3,3,3,3]$. The penalty is $p(s)+p(t)=0 + 0 =0$.


---

## 1923C (rating 1400)
**Title:** Find B
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

An array $a$ of length $m$ is considered good if there exists an integer array $b$ of length $m$ such that the following conditions hold:
$\sum\limits_{i=1}^{m} a_i = \sum\limits_{i=1}^{m} b_i$;
$a_i \neq b_i$ for every index $i$ from $1$ to $m$;
$b_i \gt 0$ for every index $i$ from $1$ to $m$.

You are given an array $c$ of length $n$. Each element of this array is greater than $0$.
You have to answer $q$ queries. During the $i$-th query, you have to determine whether the subarray $c_{l_{i}}, c_{l_{i}+1}, \dots, c_{r_{i}}$ is good.

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $q$ ($1 \le n, q \le 3 \cdot 10^5$) — the length of the array $c$ and the number of queries.
The second line of each test case contains $n$ integers $c_1, c_2, \dots, c_n$ ($1 \le c_i \le 10^9$).
Then $q$ lines follow. The $i$-th of them contains two integers $l_i$ and $r_i$ ($1 \le l_i \le r_i \le n$) — the borders of the $i$-th subarray.
Additional constraints on the input: the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$; the sum of $q$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each query, print YES if the subarray is good. Otherwise, print NO.
You can output each letter of the answer in any case (upper or lower). For example, the strings yEs, yes, Yes, and YES will all be recognized as positive responses.


---

## 1927E (rating 1400)
**Title:** Klever Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integers $n$ and $k$ ($k \le n$), where $k$ is even.
A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in any order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation (as $2$ appears twice in the array) and $[0,1,2]$ is also not a permutation (as $n=3$, but $3$ is not present in the array).
Your task is to construct a $k$-level permutation of length $n$.
A permutation is called $k$-level if, among all the sums of continuous segments of length $k$ (of which there are exactly $n - k + 1$), any two sums differ by no more than $1$.
More formally, to determine if the permutation $p$ is $k$-level, first construct an array $s$ of length $n - k + 1$, where $s_i=\sum_{j=i}^{i+k-1} p_j$, i.e., the $i$-th element is equal to the sum of $p_i, p_{i+1}, \dots, p_{i+k-1}$.
A permutation is called $k$-level if $\max(s) - \min(s) \le 1$.
Find any $k$-level permutation of length $n$.

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. This is followed by the description of the test cases.
The first and only line of each test case contains two integers $n$ and $k$ ($2 \le k \le n \le 2 \cdot 10^5$, $k$ is even), where $n$ is the length of the desired permutation.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output any $k$-level permutation of length $n$.
It is guaranteed that such a permutation always exists given the constraints.

Note
In the second test case of the example:
$p_1 + p_2 = 3 + 1 = 4$;
$p_2 + p_3 = 1 + 2 = 3$.

The maximum among the sums is $4$, and the minimum is $3$.


---

## 1929C (rating 1400)
**Title:** Sasha and the Casino
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Sasha decided to give his girlfriend the best handbag, but unfortunately for Sasha, it is very expensive. Therefore, Sasha wants to earn it. After looking at earning tips on the internet, he decided to go to the casino.
Sasha knows that the casino operates under the following rules. If Sasha places a bet of $y$ coins (where $y$ is a positive integer), then in case of winning, he will receive $y \cdot k$ coins (i.e., his number of coins will increase by $y \cdot (k - 1)$). And in case of losing, he will lose the entire bet amount (i.e., his number of coins will decrease by $y$).
Note that the bet amount must always be a positive ($ \gt 0$) integer and cannot exceed Sasha's current number of coins.
Sasha also knows that there is a promotion at the casino: he cannot lose more than $x$ times in a row.
Initially, Sasha has $a$ coins. He wonders whether he can place bets such that he is guaranteed to win any number of coins. In other words, is it true that for any integer $n$, Sasha can make bets so that for any outcome that does not contradict the rules described above, at some moment of time he will have at least $n$ coins.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 1000$) — the number of test cases. The description of the test cases follows.
The single line of each test case contains three integers $k, x$ and $a$ ($2 \leq k \leq 30$, $1 \leq x \leq 100$, $1 \leq a \leq 10^9$) — the number of times the bet is increased in case of a win, the maximum number of consecutive losses, and the initial number of coins Sasha has.

Output
For each test case, output "YES" (without quotes) if Sasha can achieve it and "NO" (without quotes) otherwise.
You can output "YES" and "NO" in any case (for example, the strings "yEs", "yes" and "Yes" will be recognized as a positive answer).

Note
In the first test case, Sasha can proceed as follows:
If Sasha places a bet for the first time or if he won the previous bet, then he places $1$ coin.
If Sasha lost the previous bet, then he places $2$ coins.

Note that Sasha cannot lose more than once in a row.
It can be proven that with this strategy, Sasha can obtain as many coins as he wants.
In the second test case, Sasha can only place $1$ coin for the first time. But in case of a loss, he will not be able to place any more bets, so he will not be able to guarantee having as many coins as he wants.


---

## 1931E (rating 1400)
**Title:** Anna and the Valentine's Day Gift
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Sasha gave Anna a list $a$ of $n$ integers for Valentine's Day. Anna doesn't need this list, so she suggests destroying it by playing a game.
Players take turns. Sasha is a gentleman, so he gives Anna the right to make the first move.
On her turn, Anna must choose an element $a_i$ from the list and reverse the sequence of its digits. For example, if Anna chose the element with a value of $42$, it would become $24$; if Anna chose the element with a value of $1580$, it would become $851$. Note that leading zeros are removed. After such a turn, the number of elements in the list does not change.
On his turn, Sasha must extract two elements $a_i$ and $a_j$ ($i \ne j$) from the list, concatenate them in any order and insert the result back into the list. For example, if Sasha chose the elements equal to $2007$ and $19$, he would remove these two elements from the list and add the integer $200719$ or $192007$. After such a turn, the number of elements in the list decreases by $1$.

Players can't skip turns. The game ends when Sasha can't make a move, i.e. after Anna's move there is exactly one number left in the list. If this integer is not less than $10^m$ (i.e., $\ge 10^m$), Sasha wins. Otherwise, Anna wins.
It can be shown that the game will always end. Determine who will win if both players play optimally.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Then follows the description of the test cases.
The first line of each test case contains integers $n$, $m$ ($1 \le n \le 2 \cdot 10^5$, $0 \le m \le 2 \cdot 10^6$) — the number of integers in the list and the parameter determining when Sasha wins.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the list that Sasha gave to Anna.
It is guaranteed that the sum of $n$ for all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output:
"Sasha", if Sasha wins with optimal play;
"Anna", if Anna wins with optimal play.

Note
Consider the first test case.
Anna can reverse the integer $2$, then Sasha can concatenate the integers $2$ and $14$, obtaining the integer $214$, which is greater than $10^2 = 100$. If Anna had reversed the integer $14$, Sasha would have concatenated the integers $41$ and $2$, obtaining the integer $412$, which is greater than $10^2 = 100$. Anna has no other possible moves, so she loses.


---

## 1932C (rating 1400)
**Title:** LR-remainders
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of length $n$, a positive integer $m$, and a string of commands of length $n$. Each command is either the character 'L' or the character 'R'.
Process all $n$ commands in the order they are written in the string $s$. Processing a command is done as follows:
First, output the remainder of the product of all elements of the array $a$ when divided by $m$.
Then, if the command is 'L', remove the leftmost element from the array $a$, if the command is 'R', remove the rightmost element from the array $a$.

Note that after each move, the length of the array $a$ decreases by $1$, and after processing all commands, it will be empty.
Write a program that will process all commands in the order they are written in the string $s$ (from left to right).

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases in the input. Then descriptions of $t$ test cases follow.
Each test case of the input is given by three lines.
The first line contains two integers $n$ and $m$ ($1 \le n \le 2\cdot10^5, 1 \le m \le 10^4$) — the initial length of the array $a$ and the value to take the remainder by.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^4$) — the elements of the array $a$.
The third line contains a string $s$ consisting of $n$ characters 'L' and 'R'.
It is guaranteed that the sum of the values of $n$ for all test cases in a test does not exceed $2\cdot10^5$.

Output
For each test case, output $n$ integers $b_1, b_2, \dots, b_n$, where $b_i$ is the remainder when dividing the product of all elements of the current state of the array $a$ by $m$ at the beginning of the execution of the $i$-th command.

Note
In the first test case of the example:
$3 \cdot 1 \cdot 4 \cdot 2 \bmod 6 = 24 \bmod 6 = 0$;
$s_1 = \text{L}$, so we remove the first element and get the array $[1, 4, 2]$;
$1 \cdot 4 \cdot 2 \bmod 6 = 8 \bmod 6 = 2$;
$s_2 = \text{R}$, so we remove the last element and get the array $[1, 4]$;
$1 \cdot 4 \bmod 6 = 4 \bmod 6 = 4$;
$s_3 = \text{R}$, so we remove the last element and get the array $[1]$;
$1 \bmod 6 = 1$;
$s_4 = \text{L}$, so we remove the first element and get an empty array.


---

## 1932D (rating 1400)
**Title:** Card Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Two players are playing an online card game. The game is played using a 32-card deck. Each card has a suit and a rank. There are four suits: clubs, diamonds, hearts, and spades. We will encode them with characters 'C', 'D', 'H', and 'S', respectively. And there are 8 ranks, in increasing order: '2', '3', '4', '5', '6', '7', '8', '9'.
Each card is denoted by two letters: its rank and its suit. For example, the 8 of Hearts is denoted as 8H.
At the beginning of the game, one suit is chosen as the trump suit.
In each round, players make moves like this: the first player places one of his cards on the table, and the second player must beat this card with one of their cards. After that, both cards are moved to the discard pile.
A card can beat another card if both cards have the same suit and the first card has a higher rank than the second. For example, 8S can beat 4S. Additionally, a trump card can beat any non-trump card, regardless of the rank of the cards, for example, if the trump suit is clubs ('C'), then 3C can beat 9D. Note that trump cards can be beaten only by the trump cards of higher rank.
There were $n$ rounds played in the game, so the discard pile now contains $2n$ cards. You want to reconstruct the rounds played in the game, but the cards in the discard pile are shuffled. Find any possible sequence of $n$ rounds that might have been played in the game.

Input
The first line contains integer $t$ ($1 \le t \le 100$) — the number of test cases. Then $t$ test cases follow.
The first line of a test case contains the integer number $n$ ($1\le n\le 16$).
The second line of a test case contains one character, the trump suit. It is one of "CDHS".
The third line of a test case contains the description of $2n$ cards. Each card is described by a two-character string, the first character is the rank of the card, which is one of "23456789", and the second one is the suit of the card, which is one of "CDHS". All cards are different.

Output
For each test case print the answer to it:
Print $n$ lines. In each line, print the description of two cards, in the same format as in the input: the first card that was played by the first player, and then the card that was used by the second player to beat it.
If there is no solution, print a single line "IMPOSSIBLE".

If there are multiple solutions, print any of them.


---

## 1951C (rating 1400)
**Title:** Ticket Hoarding
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Maître Gims - Est-ce que tu m'aimes ?
ඞ

As the CEO of a startup company, you want to reward each of your $k$ employees with a ticket to the upcoming concert. The tickets will be on sale for $n$ days, and by some time travelling, you have predicted that the price per ticket at day $i$ will be $a_i$. However, to prevent ticket hoarding, the concert organizers have implemented the following measures:
A person may purchase no more than $m$ tickets per day.
If a person purchases $x$ tickets on day $i$, all subsequent days (i.e. from day $i+1$ onwards) will have their prices per ticket increased by $x$.

For example, if $a = [1, 3, 8, 4, 5]$ and you purchase $2$ tickets on day $1$, they will cost $2$ in total, and the prices from day $2$ onwards will become $[5, 10, 6, 7]$. If you then purchase $3$ more tickets on day $2$, they will cost in total an additional $15$, and the prices from day $3$ onwards will become $[13, 9, 10]$.
Find the minimum spending to purchase $k$ tickets.

Input
Each test contains multiple test cases. The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains three integers $n$, $m$, and $k$ ($1 \le n \le 3 \cdot 10^5, 1 \le m \le 10^9, 1 \le k \le \min(nm, 10^9)$) — the number of sale days, the maximum amount of ticket purchasable each day, and the number of tickets to be bought at the end.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the price per ticket for each of the upcoming $n$ days.
It is guaranteed that the sum of $n$ over all test cases does not exceed $3 \cdot 10^5$.

Output
For each test case, print one integer: the minimum amount of money needed to purchase exactly $k$ tickets.

Note
In the first test case, one optimal way to buy $3$ tickets is as follows:
Buy $0$ tickets on the first day. The prices per ticket for the remaining days are $[6, 4, 2]$.
Buy $0$ tickets on the second day. The prices per ticket for the remaining days are $[4, 2]$.
Buy $1$ ticket on the third day with cost $4$. The price per ticket for the remaining day is $[3]$.
Buy $2$ tickets on the fourth day with cost $6$.

In the second test case, there is only one way to buy $8$ tickets:
Buy $2$ tickets on the first day with cost $16$. The prices per ticket for the remaining days are $[8, 6, 4]$.
Buy $2$ tickets on the second day with cost $16$. The prices per ticket for the remaining days are $[8, 6]$.
Buy $2$ tickets on the third day with cost $16$. The price per ticket for the remaining day is $[8]$.
Buy $2$ tickets on the fourth day with cost $16$.


---

## 1955D (rating 1400)
**Title:** Inaccurate Subsequence Search
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Maxim has an array $a$ of $n$ integers and an array $b$ of $m$ integers ($m \le n$).
Maxim considers an array $c$ of length $m$ to be good if the elements of array $c$ can be rearranged in such a way that at least $k$ of them match the elements of array $b$.
For example, if $b = [1, 2, 3, 4]$ and $k = 3$, then the arrays $[4, 1, 2, 3]$ and $[2, 3, 4, 5]$ are good (they can be reordered as follows: $[1, 2, 3, 4]$ and $[5, 2, 3, 4]$), while the arrays $[3, 4, 5, 6]$ and $[3, 4, 3, 4]$ are not good.
Maxim wants to choose every subsegment of array $a$ of length $m$ as the elements of array $c$. Help Maxim count how many selected arrays will be good.
In other words, find the number of positions $1 \le l \le n - m + 1$ such that the elements $a_l, a_{l+1}, \dots, a_{l + m - 1}$ form a good array.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains three integers $n$, $m$, and $k$ ($1 \le k \le m \le n \le 2 \cdot 10^5$) — the number of elements in arrays $a$ and $b$, the required number of matching elements.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — the elements of array $a$. Elements of the array $a$ are not necessarily unique.
The third line of each test case contains $m$ integers $b_1, b_2, \dots, b_m$ ($1 \le b_i \le 10^6$) — the elements of array $b$. Elements of the array $b$ are not necessarily unique.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$. Similarly, it is guaranteed that the sum of $m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the number of good subsegments of array $a$ on a separate line.

Note
In the first example, all subsegments are good.
In the second example, good subsegments start at positions $1$, $2$, and $3$.
In the third example, good subsegments start at positions $1$ and $2$.


---

## 1958B (rating 1400)
**Title:** Clock in the Pool
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are swimming in the pool, and you need to control the time of swimming.
The pool has a clock that cycles between three different modes: showing water temperature, showing air temperature, and showing time. At the start of the $0$-th second it starts showing water temperature, at the start of the $k$-th second it switches to air temperature. At the start of the $2k$-th second, it switches to showing time.
At the start of the $3k$-th second the clock starts showing water temperature again, at the start of the $4k$-th second — air temperature, and so on.
You looked at the clock during the $m$-th second to check the time, but it may be that the clock is not showing time right now. How much time do you have to wait to see the time on the clock?
Answer $t$ independent test cases.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. Next $t$ cases follow.
The first and only line of each test case contains two integers $k$ and $m$ ($1 \le k \le 10^8; 1 \le m \le 10^9$) — the length of the period of the clock and the moment of time you check the clock.

Output
For each test case, print a single integer — the time you have to wait from the moment $m$ until the moment the clock starts showing the time.
You can assume that you are able to read the time instantly the moment it displays on the clock.

Note
In the first test case, the clock will start showing time during the $2$-nd second, so you have to wait $2 - 1 = 1$ second.
In the second test case, the clock shows time from the $10$-th until the $15$-th second, so during the $14$-th second it shows time, and you don't have to wait.
In the third test case, during the $15$-th second, the clock is already showing water temperature. So you have to wait till the $25$-th second, when the clock starts showing time again. You'll wait $25 - 15 = 10$ seconds.
In the fourth test case, the clock will start showing time at the start of the $110$-th second, so you'll wait $110 - 110 = 0$ seconds.


---

## 1965A (rating 1400)
**Title:** Everything Nim
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice and Bob are playing a game on $n$ piles of stones. On each player's turn, they select a positive integer $k$ that is at most the size of the smallest nonempty pile and remove $k$ stones from each nonempty pile at once. The first player who is unable to make a move (because all piles are empty) loses.
Given that Alice goes first, who will win the game if both players play optimally?

Input
The first line of the input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2\cdot 10^5$) — the number of piles in the game.
The next line of each test case contains $n$ integers $a_1, a_2, \ldots a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the initial number of stones in the $i$-th pile.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print a single line with the name of the winner, assuming both players play optimally. If Alice wins, print "Alice", otherwise print "Bob" (without quotes).

Note
In the first test case, Alice can win by choosing $k=3$ on her first turn, which will empty all of the piles at once.
In the second test case, Alice must choose $k=1$ on her first turn since there is a pile of size $1$, so Bob can win on the next turn by choosing $k=6$.


---

## 1967A (rating 1400)
**Title:** Permutation Counting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You have some cards. An integer between $1$ and $n$ is written on each card: specifically, for each $i$ from $1$ to $n$, you have $a_i$ cards which have the number $i$ written on them.
There is also a shop which contains unlimited cards of each type. You have $k$ coins, so you can buy $k$ new cards in total, and the cards you buy can contain any integer between $1$ and $n$.
After buying the new cards, you rearrange all your cards in a line. The score of a rearrangement is the number of (contiguous) subarrays of length $n$ which are a permutation of $[1, 2, \ldots, n]$. What's the maximum score you can get?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t\ (1\le t\le 100)$. The description of the test cases follows.
The first line of each test case contains two integers $n$, $k$ ($1\le n \le 2 \cdot 10^5$, $0\le k \le 10^{12}$) — the number of distinct types of cards and the number of coins.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^{12}$) — the number of cards of type $i$ you have at the beginning.
It is guaranteed that the sum of $n$ over all test cases does not exceed $5 \cdot 10^5$.

Output
For each test case, output a single line containing an integer: the maximum score you can get.

Note
In the first test case, the final (and only) array we can get is $[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]$ (including $11$ single $1$s), which contains $11$ subarrays consisting of a permutation of $[1]$.
In the second test case, we can buy $0$ cards of type $1$ and $4$ cards of type $2$, and then we rearrange the cards as following: $[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2]$. There are $8$ subarrays equal to $[1, 2]$ and $7$ subarrays equal to $[2, 1]$, which make a total of $15$ subarrays which are a permutation of $[1, 2]$. It can also be proved that this is the maximum score we can get.
In the third test case, one of the possible optimal rearrangements is $[3, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 3]$.


---

## 1967B1 (rating 1400)
**Title:** Reverse Card (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The two versions are different problems. You may want to read both versions. You can make hacks only if both versions are solved.
You are given two positive integers $n$, $m$.
Calculate the number of ordered pairs $(a, b)$ satisfying the following conditions:
$1\le a\le n$, $1\le b\le m$;
$a+b$ is a multiple of $b \cdot \gcd(a,b)$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1\le t\le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$, $m$ ($1\le n,m\le 2 \cdot 10^6$).
It is guaranteed that neither the sum of $n$ nor the sum of $m$ over all test cases exceeds $2 \cdot 10^6$.

Output
For each test case, print a single integer: the number of valid pairs.

Note
In the first test case, only $(1,1)$ satisfies the conditions.
In the fourth test case, $(1,1),(2,1),(2,2),(3,1),(4,1),(5,1),(6,1),(6,2),(6,3),(7,1),(8,1),(9,1),(10,1),(10,2)$ satisfy the conditions.


---

## 1970C1 (rating 1400)
**Title:** Game on Tree (Easy)
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The difference in this version is that $t=1$ and we work on an array-like tree.
Ron and Hermione are playing a game on a tree of $n$ nodes that are initially inactive. This tree is special because it has exactly two leaves. It can thus be seen as an array. The game consists of $t$ rounds, each of which starts with a stone on exactly one node, which is considered as activated. A move consists of picking an inactive neighbor of the node with a stone on it and moving the stone there (thus activating this neighbor). Ron makes the first move, after which he alternates with Hermione until no valid move is available. The player that cannot make a move loses the round. If both players play optimally, who wins each round of this game?
Note that all the rounds are played with the same tree; only the starting node changes. Moreover, after each round, all active nodes are considered inactive again.

Input
The first line contains integers $n$ ($2 \leq n \leq 2\times 10^5$), $t$ ($t=1$), the number of nodes in the tree and the number of rounds, respectively.
The next $n-1$ lines contain two integers $1 \leq u, v \leq n$ each, corresponding to an edge of the tree. It is guaranteed that the tree has exactly two leaves.
The next line contains $t$ integers $1 \leq u_1 , \dots, u_t \leq n$, corresponding to the node where the stone is initially put.

Output
The output consists of $t=1$ line which is either "Ron" or "Hermione".


---

## 1974C (rating 1400)
**Title:** Beautiful Triple Pairs
*time limit: 4 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Polycarp was given an array $a$ of $n$ integers. He really likes triples of numbers, so for each $j$ ($1 \le j \le n - 2$) he wrote down a triple of elements $[a_j, a_{j + 1}, a_{j + 2}]$.
Polycarp considers a pair of triples $b$ and $c$ beautiful if they differ in exactly one position, that is, one of the following conditions is satisfied:
$b_1 \ne c_1$ and $b_2 = c_2$ and $b_3 = c_3$;
$b_1 = c_1$ and $b_2 \ne c_2$ and $b_3 = c_3$;
$b_1 = c_1$ and $b_2 = c_2$ and $b_3 \ne c_3$.

Find the number of beautiful pairs of triples among the written triples $[a_j, a_{j + 1}, a_{j + 2}]$.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($3 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^6$) — the elements of the array.
It is guaranteed that the sum of the values of $n$ for all test cases in the test does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the number of beautiful pairs of triples among the pairs of the form $[a_j, a_{j + 1}, a_{j + 2}]$.
Note that the answer may not fit into 32-bit data types.

Note
In the first example, $a = [3, 2, 2, 2, 3]$, Polycarp will write the following triples:
$[3, 2, 2]$;
$[2, 2, 2]$;
$[2, 2, 3]$.

The beautiful pairs are triple $1$ with triple $2$ and triple $2$ with triple $3$.In the third example, $a = [1, 2, 3, 2, 2, 3, 4, 2]$, Polycarp will write the following triples:
$[1, 2, 3]$;
$[2, 3, 2]$;
$[3, 2, 2]$;
$[2, 2, 3]$;
$[2, 3, 4]$;
$[3, 4, 2]$;

The beautiful pairs are triple $1$ with triple $4$, triple $2$ with triple $5$, and triple $3$ with triple $6$.


---

## 1974D (rating 1400)
**Title:** Ingenuity-2
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Let's imagine the surface of Mars as an infinite coordinate plane. Initially, the rover Perseverance-2 and the helicopter Ingenuity-2 are located at the point with coordinates $(0, 0)$. A set of instructions $s$ consisting of $n$ instructions of the following types was specially developed for them:
N: move one meter north (from point $(x, y)$ to $(x, y + 1)$);
S: move one meter south (from point $(x, y)$ to $(x, y - 1)$);
E: move one meter east (from point $(x, y)$ to $(x + 1, y)$);
W: move one meter west (from point $(x, y)$ to $(x - 1, y)$).

Each instruction must be executed either by the rover or by the helicopter. Moreover, each device must execute at least one instruction. Your task is to distribute the instructions in such a way that after executing all $n$ instructions, the helicopter and the rover end up at the same point, or determine that this is impossible.

Input
The first line of input contains $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of instructions.
The second line of each test case contains a string $s$ of length $n$ consisting of the characters 'N', 'S', 'E', 'W' — the sequence of instructions.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10 ^ 5$.

Output
For each test case, if the required distribution of instructions exists, output a string $p$ of length $n$ consisting of the characters 'R', 'H'. If the $i$-th operation should be executed by the rover, then $p_i=\text{R}$, if the $i$-th operation should be executed by the helicopter, then $p_i=\text{H}$. If there are multiple solutions, output any of them.
Otherwise, output NO.

Note
Let's consider the first example: the string $S = \texttt{NENSNE}$. One of the possible solutions, shown in the figure below, is $p = \texttt{RRHRRH}$, using which both the rover and the helicopter will end up one meter north and one meter east.
[img] For WWW, the solution is impossible.


---

## 1980D (rating 1400)
**Title:** GCD-sequence
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

GCD (Greatest Common Divisor) of two integers $x$ and $y$ is the maximum integer $z$ by which both $x$ and $y$ are divisible. For example, $GCD(36, 48) = 12$, $GCD(5, 10) = 5$, and $GCD(7,11) = 1$.
Kristina has an array $a$ consisting of exactly $n$ positive integers. She wants to count the GCD of each neighbouring pair of numbers to get a new array $b$, called GCD-sequence.
So, the elements of the GCD-sequence $b$ will be calculated using the formula $b_i = GCD(a_i, a_{i + 1})$ for $1 \le i \le n - 1$.
Determine whether it is possible to remove exactly one number from the array $a$ so that the GCD sequence $b$ is non-decreasing (i.e., $b_i \le b_{i+1}$ is always true).
For example, let Khristina had an array $a$ = [$20, 6, 12, 3, 48, 36$]. If she removes $a_4 = 3$ from it and counts the GCD-sequence of $b$, she gets:
$b_1 = GCD(20, 6) = 2$
$b_2 = GCD(6, 12) = 6$
$b_3 = GCD(12, 48) = 12$
$b_4 = GCD(48, 36) = 12$

The resulting GCD sequence $b$ = [$2,6,12,12$] is non-decreasing because $b_1 \le b_2 \le b_3 \le b_4$.
Input
The first line of input data contains a single number $t$ ($1 \le t \le 10^4$) — he number of test cases in the test.
This is followed by the descriptions of the test cases.
The first line of each test case contains a single integer $n$ ($3 \le n \le 2 \cdot 10^5$) — the number of elements in the array $a$.
The second line of each test case contains exactly $n$ integers $a_i$ ($1 \le a_i \le 10^9$) — the elements of array $a$.
It is guaranteed that the sum of $n$ over all test case does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single line:
"YES" if you can remove exactly one number from the array $a$ so that the GCD-sequence of $b$ is non-decreasing;
"NO" otherwise.

You can output the answer in any case (for example, the strings "yEs", "yes", "Yes", and "YES" will all be recognized as a positive answer).

Note
The first test case is explained in the problem statement.


---

## 1983C (rating 1400)
**Title:** Have Your Cake and Eat It Too
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice, Bob and Charlie want to share a rectangular cake cut into $n$ pieces. Each person considers every piece to be worth a different value. The $i$-th piece is considered to be of value $a_i$ by Alice, $b_i$ by Bob and $c_i$ by Charlie.
The sum over all $a_i$, all $b_i$ and all $c_i$ individually is the same, equal to $tot$.
Given the values of each piece of the cake for each person, you need to give each person a contiguous slice of cake. In other words, the indices at the left and right ends of these subarrays (the slices given to each person) can be represented as $(l_a, r_a)$, $(l_b, r_b)$ and $(l_c, r_c)$ respectively for Alice, Bob and Charlie. The division needs to satisfy the following constraints:
No piece is assigned to more than one person, i.e., no two subarrays among $[l_a,\ldots,r_a]$, $[l_b, \ldots, r_b]$ and $[l_c, \ldots, r_c]$ intersect.
$ \sum_{i = l_a}^{r_a} a_i, \sum_{i = l_b}^{r_b} b_i, \sum_{i = l_c}^{r_c} c_i \geq \lceil \frac{tot}{3} \rceil$.

Here, the notation $\lceil \frac{a}{b} \rceil$ represents ceiling division. It is defined as the smallest integer greater than or equal to the exact division of $a$ by $b$. In other words, it rounds up the division result to the nearest integer. For instance $\lceil \frac{10}{3} \rceil = 4$ and $\lceil \frac{15}{3} \rceil = 5$.

Input
The first line contains an integer $t$, the number of testcases, ($1 \le t \le 10^4$)
For each testcase:
The first line contains the integer $n$ ($3 \le n \le 2 \cdot 10^5$).
The following three lines contain $n$ integers each:
One line with $n$ integers $a_1, a_2, \ldots, a_n$ represents the values for Alice ($1 \le a_i \le 10^6$).
The next line with $n$ integers $b_1, b_2, \ldots, b_n$ represents the values for Bob ($1 \le b_i \le 10^6$).
The next line with $n$ integers $c_1, c_2, \ldots, c_n$ represents the values for Charlie ($1 \le c_i \le 10^6$).
It is guaranteed that $ \sum_{i = 1}^{n} a_i = \sum_{i = 1}^{n} b_i = \sum_{i = 1}^{n} c_i$.
The sum of $n$ over all testcases does not exceed $2 \cdot 10^5$.

Output
For each testcase, output $-1$ if the required condition is impossible.
Otherwise, output six numbers – $l_a, r_a, l_b, r_b, l_c, r_c$, the respective starting and ending indices ($1$-indexed) of the subarrays for Alice, Bob and Charlie, respectively.

Note
In the first testcase, the sum of either of the three arrays is $9$. Each person needs a cake slice corresponding to a subarray with a total value of at least $\lceil \frac{9}{3} \rceil = 3$.
If we assign the subarray ($1$,$1$) to Alice, its total value to her is $5$, which is $\ge 3$; the subarray ($2$,$3$) to Bob, its total value to him is $1 + 5 = 6$, which is $\ge 3$; and the subarray ($4$,$5$) to Charlie, its total value to him $1 + 5 = 6$, which is also $\ge 3$. Each person gets their own separate pieces of the cake, and no piece is common to two or more people.
It can be shown that for the third test case, it is not possible to give slices of the cake in a way that satisfies the given constraints.


---

## 1986D (rating 1400)
**Title:** Mathematical Problem
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a string $s$ of length $n \gt 1$, consisting of digits from $0$ to $9$. You must insert exactly $n - 2$ symbols $+$ (addition) or $\times$ (multiplication) into this string to form a valid arithmetic expression.
In this problem, the symbols cannot be placed before the first or after the last character of the string $s$, and two symbols cannot be written consecutively. Also, note that the order of the digits in the string cannot be changed. Let's consider $s = 987009$:
From this string, the following arithmetic expressions can be obtained: $9 \times 8 + 70 \times 0 + 9 = 81$, $98 \times 7 \times 0 + 0 \times 9 = 0$, $9 + 8 + 7 + 0 + 09 = 9 + 8 + 7 + 0 + 9 = 33$. Note that the number $09$ is considered valid and is simply transformed into $9$.
From this string, the following arithmetic expressions cannot be obtained: $+9 \times 8 \times 70 + 09$ (symbols should only be placed between digits), $98 \times 70 + 0 + 9$ (since there are $6$ digits, there must be exactly $4$ symbols).

The result of the arithmetic expression is calculated according to the rules of mathematics — first all multiplication operations are performed, then addition. You need to find the minimum result that can be obtained by inserting exactly $n - 2$ addition or multiplication symbols into the given string $s$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases. Then follows their description.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 20$) — the length of the string $s$.
The second line of each test case contains a string $s$ of length $n$, consisting of digits from $0$ to $9$.

Output
For each test case, output the minimum result of the arithmetic expression that can be obtained by inserting exactly $n - 2$ addition or multiplication symbols into the given string.

Note
In the first four test cases, we cannot add symbols, so the answer will be the original number.
In the fifth test case, the optimal answer looks as follows: $9 \times 01 = 9 \times 1 = 9$.
In the sixth test case, the optimal answer looks as follows: $1 \times 01 = 1 \times 1 = 1$.
In the seventh test case, the optimal answer looks as follows: $2 + 3 + 3 + 11 = 19$.
In the eighth test case, one of the optimal answers looks as follows: $98 \times 7 \times 0 + 0 \times 9 = 0$.


---

## 1989C (rating 1400)
**Title:** Two Movies
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

A movie company has released $2$ movies. These $2$ movies were watched by $n$ people. For each person, we know their attitude towards the first movie (liked it, neutral, or disliked it) and towards the second movie.
If a person is asked to leave a review for the movie, then:
if that person liked the movie, they will leave a positive review, and the movie's rating will increase by $1$;
if that person disliked the movie, they will leave a negative review, and the movie's rating will decrease by $1$;
otherwise, they will leave a neutral review, and the movie's rating will not change.

Every person will review exactly one movie — and for every person, you can choose which movie they will review.
The company's rating is the minimum of the ratings of the two movies. Your task is to calculate the maximum possible rating of the company.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($-1 \le a_i \le 1$), where $a_i$ is equal to $-1$ if the first movie was disliked by the $i$-th viewer; equal to $1$ if the first movie was liked; and $0$ if the attitude is neutral.
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($-1 \le b_i \le 1$), where $b_i$ is equal to $-1$ if the second movie was disliked by the $i$-th viewer; equal to $1$ if the second movie was liked; and $0$ if the attitude is neutral.
Additional constraint on the input: the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum possible rating of the company, if for each person, choose which movie to leave a review on.


---

## 1993C (rating 1400)
**Title:** Light Switches
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There is an apartment consisting of $n$ rooms, each with its light initially turned off.
To control the lights in these rooms, the owner of the apartment decided to install chips in the rooms so that each room has exactly one chip, and the chips are installed at different times. Specifically, these times are represented by the array $a_1, a_2, \ldots, a_n$, where $a_i$ is the time (in minutes) at which a chip is installed in the $i$-th room.
As soon as a chip is installed, it changes the room's light status every $k$ minutes — it turns on the light for $k$ minutes, then turns it off for the next $k$ minutes, then turns it back on for the next $k$ minutes, and so on. In other words, the light status is changed by the chip at minute $a_i$, $a_i + k$, $a_i + 2k$, $a_i + 3k$, $\ldots$ for the $i$-th room.
What is the earliest moment when all rooms in the apartment have their lights turned on?

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains two integers $n$ and $k$ ($1 \le k \le n \le 2 \cdot 10^5$) — the number of rooms in the apartment and the period of the chips.
The second line contains $n$ distinct integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the moments when the chips are installed.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the answer to the question (in minutes). If there is no such moment that the lights are turned on in all the rooms, print $-1$ instead.

Note
In the first test case, all lights will be on by the minute $5$ without any of them being turned off by the chips. The answer is $5$.
In the second test case, due to $k=3$, the $1$-st light will be on at minutes $2, 3, 4, 8, 9, 10, 14, \ldots$; meanwhile, the $4$-th light will be on at minutes $5, 6, 7, 11, 12, 13, 17, \ldots$. These two sequences don't have any number in common, so they will never be on at the same time.
In the third test case, it can be seen that the $1$-st and $2$-nd lights will be turned off at minutes $6$ and $7$, but the chips will turn them back on at minutes $9$ and $10$. The $3$-rd and $4$-th lights will also be on at minute $10$, so the answer is $10$.


---

## 2000E (rating 1400)
**Title:** Photoshoot for Gorillas
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You really love gorillas, so you decided to organize a photoshoot for them. Gorillas live in the jungle. The jungle is represented as a grid of $n$ rows and $m$ columns. $w$ gorillas agreed to participate in the photoshoot, and the gorilla with index $i$ ($1 \le i \le w$) has a height of $a_i$. You want to place all the gorillas in the cells of the grid such that there is no more than one gorilla in each cell.
The spectacle of the arrangement is equal to the sum of the spectacles of all sub-squares of the grid with a side length of $k$.
The spectacle of a sub-square is equal to the sum of the heights of the gorillas in it.
From all suitable arrangements, choose the arrangement with the maximum spectacle.

Input
The first line contains an integer $t$ ($1 \le t \le 10^3$) — the number of test cases.
The descriptions of the test cases follow.
The first line contains integers $n$, $m$, $k$ ($1 \le n, m \le 2 \cdot 10^5$, $1 \le n \cdot m \le 2 \cdot 10^5$, $1 \le k \le \min(n, m)$) — the dimensions of the grid and the side length of the square.
The second line contains an integer $w$ ($1 \le w \le n \cdot m$) — the number of gorillas.
The third line contains $w$ integers $a_1, a_2, \ldots, a_w$ ($1 \le a_i \le 10^9$) — the heights of the gorillas.
It is guaranteed that the sum of $n \cdot m$ across all test cases does not exceed $2 \cdot 10^5$. The same guarantee applies to $w$.

Output
For each test case, output a single integer — the maximum spectacle of a suitable arrangement.

Note
In the first test case of the first input set, the spectacle of the following sub-squares is summed:
[img] Yellow color corresponds to the sub-squares, green — to the rest of the grid squares. The picture shows the optimal arrangement of the gorillas. The spectacle of the arrangement is $4 + 4 + 3 + 3 + 4 + 3 = 21$.


---

## 2008F (rating 1400)
**Title:** Sakurako's Box
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Sakurako has a box with $n$ balls. Each ball has it's value. She wants to bet with her friend that if the friend randomly picks two balls from the box (it could be two distinct balls, but they may have the same value), the product of their values will be the same as the number that Sakurako guessed.
Since Sakurako has a PhD in probability, she knows that the best number to pick is the expected value, but she forgot how to calculate it. Help Sakurako and find the expected value of the product of two elements from the array.
It can be shown that the expected value has the form $\frac{P}{Q}$, where $P$ and $Q$ are non-negative integers, and $Q \ne 0$. Report the value of $P \cdot Q^{-1}(\bmod 10^9+7)$.

Input
The first line contains a single integer $t$ ($1\le t\le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2\le n\le 2\cdot 10^5$) — the number of elements in the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0\le a_i\le 10^9$) — the elements of the array.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output the value of $P \cdot Q^{-1}(\bmod 10^9+7)$.

Note
For the first test, Sakurako's friend can pick these pairs of balls: $(a_1,a_2)$, $(a_1,a_3)$, $(a_2,a_3)$. Their products equal to $3\cdot 2=6$ , $3\cdot 3=9$ , $3\cdot 2=6$ respectively, so the expected value is $\frac{6+9+6}{3}=7$.
For the second test, Sakurako's friend can pick these pairs of balls: $(a_1,a_2)$, $(a_1,a_3)$, $(a_1,a_4)$, $(a_2,a_3)$, $(a_2,a_4)$, $(a_3,a_4)$. Their products equal to $2\cdot 2=4$ , $2\cdot 2=4$ , $2\cdot 4=8$, $2\cdot 2=4$, $2\cdot 4=8$, $2\cdot 4=8$ respectively, so the expected value is $\frac{4+4+8+4+8+8}{6}=\frac{36}{6}=6$.


---

## 2009D (rating 1400)
**Title:** Satyam and Counting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Satyam is given $n$ distinct points on the 2D coordinate plane. It is guaranteed that $0 \leq y_i \leq 1$ for all given points $(x_i, y_i)$. How many different nondegenerate right triangles$^{\text{∗}}$ can be formed from choosing three different points as its vertices?
Two triangles $a$ and $b$ are different if there is a point $v$ such that $v$ is a vertex of $a$ but not a vertex of $b$.
$^{\text{∗}}$A nondegenerate right triangle has positive area and an interior $90^{\circ}$ angle.

Input
The first line contains an integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains an integer $n$ ($3 \leq n \leq 2 \cdot 10^5$) — the number of points.
The following $n$ lines contain two integers $x_i$ and $y_i$ ($0 \leq x_i \leq n$, $0 \leq y_i \leq 1$) — the $i$'th point that Satyam can choose from. It is guaranteed that all $(x_i, y_i)$ are pairwise distinct.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
Output an integer for each test case, the number of distinct nondegenerate right triangles that can be formed from choosing three points.

Note
The four triangles in question for the first test case:
[img]


---

## 2009E (rating 1400)
**Title:** Klee's SUPER DUPER LARGE Array!!!
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Klee has an array $a$ of length $n$ containing integers $[k, k+1, ..., k+n-1]$ in that order. Klee wants to choose an index $i$ ($1 \leq i \leq n$) such that $x = |a_1 + a_2 + \dots + a_i - a_{i+1} - \dots - a_n|$ is minimized. Note that for an arbitrary integer $z$, $|z|$ represents the absolute value of $z$.
Output the minimum possible value of $x$.

Input
The first line contains $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
Each test case contains two integers $n$ and $k$ ($2 \leq n, k \leq 10^9$) — the length of the array and the starting element of the array.

Output
For each test case, output the minimum value of $x$ on a new line.

Note
In the first sample, $a = [2, 3]$. When $i = 1$ is chosen, $x = |2-3| = 1$. It can be shown this is the minimum possible value of $x$.
In the third sample, $a = [3, 4, 5, 6, 7]$. When $i = 3$ is chosen, $x = |3 + 4 + 5 - 6 - 7| = 1$. It can be shown this is the minimum possible value of $x$.


---

## 2010C1 (rating 1400)
**Title:** Message Transmission Error (easy version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is a simplified version of the problem. It differs from the difficult one only in its constraints.
At the Berland State University, the local network between servers does not always operate without errors. When transmitting two identical messages consecutively, an error may occur, resulting in the two messages merging into one. In this merging, the end of the first message coincides with the beginning of the second. Of course, the merging can only occur at identical characters. The length of the merging must be a positive number less than the length of the message text.
For example, when transmitting two messages "abrakadabra" consecutively, it is possible that it will be transmitted with the described type of error, resulting in a message like "abrakadabrabrakadabra" or "abrakadabrakadabra' (in the first case, the merging occurred at one character, and in the second case, at four).
Given the received message t, determine if it is possible that this is the result of an error of the described type in the operation of the local network, and if so, determine a possible value of s.
A situation where two messages completely overlap each other should not be considered an error. For example, if the received message is "abcd", it should be considered that there is no error in it. Similarly, simply appending one message after another is not a sign of an error. For instance, if the received message is "abcabc", it should also be considered that there is no error in it.

Input
The input consists of a single non-empty string t, consisting of lowercase letters of the Latin alphabet. The length of the string t does not exceed 100 characters.

Output
If the message t cannot contain an error, output "NO" (without quotes) in a single line of output.
Otherwise, in the first line, output "YES" (without quotes), and in the next line, output the string s — a possible message that could have led to the error. If there are multiple possible answers, any of them is acceptable.

Note
In the second example, a suitable answer could also be the string "acacaca".


---

## 2013C (rating 1400)
**Title:** Password Cracking
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Dimash learned that Mansur wrote something very unpleasant about him to a friend, so he decided to find out his password at all costs and discover what exactly he wrote.
Believing in the strength of his password, Mansur stated that his password — is a binary string of length $n$. He is also ready to answer Dimash's questions of the following type:
Dimash says a binary string $t$, and Mansur replies whether it is true that $t$ is a substring of his password.
Help Dimash find out the password in no more than $2n$ operations; otherwise, Mansur will understand the trick and stop communicating with him.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.

Interaction
At the beginning of each test case, first read $n$ ($1 \le n \le 100$) — the size of the binary string. Then proceed to guessing it.
To guess each string $s$, you can make no more than $2n$ queries of the following type:
"? t", where $t$ is a binary string such that ($1 \le |t| \le n$).

In response to this query, you will receive $1$ if $t$ is a substring of $s$, and $0$ otherwise.
Once you receive the answer, output a single string in the following format:
"! s", where $s$ is a binary string of size $n$.

After that, proceed to solve the next test case.
If you make an incorrect attempt or exceed the limit of $2n$ attempts, you will receive $-1$ instead of an answer and get the verdict Wrong answer. In this case, your program should terminate immediately to avoid undefined verdicts.
After outputting the queries, do not forget to output a newline character and flush the output buffer. Otherwise, you will receive the verdict Solution "hung". To flush the buffer, use:
fflush(stdout) or cout.flush() in C++;
System.out.flush() in Java;
flush(output) in Pascal;
stdout.flush() in Python;
refer to the documentation for other languages.

Hacks:
To use hacks, use the following format of tests:
The first line should contain a single integer $t$ ($1\le t\le 100$) — the number of test cases.
The first line of each test case should contain a single number $n$ ($1 \le n \le 100$) — the length of the string. The second line should contain a binary string of size $n$.

Note
In the first example, the string $010$ is given. Therefore, the answers to the queries are as follows:
"? 00" $00$ is not a substring of $010$, so the answer is $0$.
"? 000" $000$ is not a substring, so the answer is $0$.
"? 010" $010$ is a substring, so the answer is $1$.
In the second example, the string is $1100$, in the third $0110$, and in the fourth $10$.


---

## 2014D (rating 1400)
**Title:** Robert Hood and Mrs Hood
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Impress thy brother, yet fret not thy mother.

Robin's brother and mother are visiting, and Robin gets to choose the start day for each visitor.
All days are numbered from $1$ to $n$. Visitors stay for $d$ continuous days, all of those $d$ days must be between day $1$ and $n$ inclusive.
Robin has a total of $k$ risky 'jobs' planned. The $i$-th job takes place between days $l_i$ and $r_i$ inclusive, for $1 \le i \le k$. If a job takes place on any of the $d$ days, the visit overlaps with this job (the length of overlap is unimportant).
Robin wants his brother's visit to overlap with the maximum number of distinct jobs, and his mother's the minimum.
Find suitable start days for the visits of Robin's brother and mother. If there are multiple suitable days, choose the earliest one.

Input
The first line of the input contains a single integer $t$ ($1\leq t \leq 10^4$) — the number of test cases.
The first line of each test case consists of three integers $n$, $d$, $k$ ($1 \le n \le 10^5, 1 \le d, k \le n$) — the number of total days, duration of the visits, and the number of jobs.
Then follow $k$ lines of each test case, each with two integers $l_i$ and $r_i$ ($1 \le l_i \le r_i \le n$) — the start and end day of each job.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output two integers, the best starting days of Robin's brother and mother respectively. Both visits must fit between day $1$ and $n$ inclusive.

Note
In the first test case, the only job fills all $2$ days, both should visit on day $1$.
In the second test case, day $2$ overlaps with $2$ jobs and day $1$ overlaps with only $1$.
In the third test case, Robert visits for days $[1,2]$, Mrs. Hood visits for days $[4,5]$.


---

## 2020C (rating 1400)
**Title:** Bitwise Balancing
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given three non-negative integers $b$, $c$, and $d$.
Please find a non-negative integer $a \in [0, 2^{61}]$ such that $(a\, |\, b)-(a\, \&\, c)=d$, where $|$ and $\&$ denote the bitwise OR operation and the bitwise AND operation, respectively.
If such an $a$ exists, print its value. If there is no solution, print a single integer $-1$. If there are multiple solutions, print any of them.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$). The description of the test cases follows.
The only line of each test case contains three positive integers $b$, $c$, and $d$ ($0 \le b, c, d \le 10^{18}$).

Output
For each test case, output the value of $a$, or $-1$ if there is no solution. Please note that $a$ must be non-negative and cannot exceed $2^{61}$.

Note
In the first test case, $(0\,|\,2)-(0\,\&\,2)=2-0=2$. So, $a = 0$ is a correct answer.
In the second test case, no value of $a$ satisfies the equation.
In the third test case, $(12\,|\,10)-(12\,\&\,2)=14-0=14$. So, $a = 12$ is a correct answer.


---

## 2028B (rating 1400)
**Title:** Alice's Adventures in Permuting
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Alice mixed up the words transmutation and permutation! She has an array $a$ specified via three integers $n$, $b$, $c$: the array $a$ has length $n$ and is given via $a_i = b\cdot (i - 1) + c$ for $1\le i\le n$. For example, if $n=3$, $b=2$, and $c=1$, then $a=[2 \cdot 0 + 1, 2 \cdot 1 + 1, 2 \cdot 2 + 1] = [1, 3, 5]$.
Now, Alice really enjoys permutations of $[0, \ldots, n-1]$$^{\text{∗}}$ and would like to transform $a$ into a permutation. In one operation, Alice replaces the maximum element of $a$ with the $\operatorname{MEX}$$^{\text{†}}$ of $a$. If there are multiple maximum elements in $a$, Alice chooses the leftmost one to replace.
Can you help Alice figure out how many operations she has to do for $a$ to become a permutation for the first time? If it is impossible, you should report it.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $0$ to $n-1$ in arbitrary order. Please note, this is slightly different from the usual definition of a permutation. For example, $[1,2,0,4,3]$ is a permutation, but $[0,1,1]$ is not a permutation ($1$ appears twice in the array), and $[0,2,3]$ is also not a permutation ($n=3$ but there is $3$ in the array).
$^{\text{†}}$The $\operatorname{MEX}$ of an array is the smallest non-negative integer that does not belong to the array. For example, the $\operatorname{MEX}$ of $[0, 3, 1, 3]$ is $2$ and the $\operatorname{MEX}$ of $[5]$ is $0$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$). The description of the test cases follows.
The only line of each test case contains three integers $n$, $b$, $c$ ($1\le n\le 10^{18}$; $0\le b$, $c\le 10^{18}$) — the parameters of the array.

Output
For each test case, if the array can never become a permutation, output $-1$. Otherwise, output the minimum number of operations for the array to become a permutation.

Note
In the first test case, the array is already $[0, 1, \ldots, 9]$, so no operations are required.
In the third test case, the starting array is $[1, 3, 5, \ldots, 199]$. After the first operation, the $199$ gets transformed into a $0$. In the second operation, the $197$ gets transformed into a $2$. If we continue this, it will take exactly $50$ operations to get the array $[0, 1, 2, 3, \ldots, 99]$.
In the fourth test case, two operations are needed: $[1,1,1] \to [0,1,1] \to [0,2,1]$.
In the fifth test case, the process is $[0,0,0] \to [1,0,0] \to [2,0,0] \to [1,0,0] \to [2,0,0]$. This process repeats forever, so the array is never a permutation and the answer is $-1$.


---

## 2032C (rating 1400)
**Title:** Trinity
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an array $a$ of $n$ elements $a_1, a_2, \ldots, a_n$.
You can perform the following operation any number (possibly $0$) of times:
Choose two integers $i$ and $j$, where $1 \le i, j \le n$, and assign $a_i := a_j$.

Find the minimum number of operations required to make the array $a$ satisfy the condition:
For every pairwise distinct triplet of indices $(x, y, z)$ ($1 \le x, y, z \le n$, $x \ne y$, $y \ne z$, $x \ne z$), there exists a non-degenerate triangle with side lengths $a_x$, $a_y$ and $a_z$, i.e. $a_x + a_y \gt a_z$, $a_y + a_z \gt a_x$ and $a_z + a_x \gt a_y$.

Input
Each test consists of multiple test cases. The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($3 \le n \le 2 \cdot 10^5$) — the number of elements in the array $a$.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the array $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum number of operations required.

Note
In the first test case, one of the possible series of operations would be:
Assign $a_1 := a_4 = 4$. The array will become $[4, 2, 3, 4, 5, 6, 7]$.
Assign $a_2 := a_5 = 5$. The array will become $[4, 5, 3, 4, 5, 6, 7]$.
Assign $a_7 := a_1 = 4$. The array will become $[4, 5, 3, 4, 5, 6, 4]$.

It can be proven that any triplet of elements with pairwise distinct indices in the final array forms a non-degenerate triangle, and there is no possible answer using less than $3$ operations.
In the second test case, we can assign $a_1 := a_2 = 3$ to make the array $a = [3, 3, 2]$.
In the third test case, since $3$, $4$ and $5$ are valid side lengths of a triangle, we don't need to perform any operation to the array.


---

## 2033C (rating 1400)
**Title:** Sakurako's Field Trip
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Even in university, students need to relax. That is why Sakurakos teacher decided to go on a field trip. It is known that all of the students will be walking in one line. The student with index $i$ has some topic of interest which is described as $a_i$. As a teacher, you want to minimise the disturbance of the line of students.
The disturbance of the line is defined as the number of neighbouring people with the same topic of interest. In other words, disturbance is the number of indices $j$ ($1 \le j \lt n$) such that $a_j = a_{j + 1}$.
In order to do this, you can choose index $i$ ($1\le i\le n$) and swap students at positions $i$ and $n-i+1$. You can perform any number of swaps.
Your task is to determine the minimal amount of disturbance that you can achieve by doing the operation described above any number of times.

Input
The first line contains one integer $t$ ($1\le t\le 10^4$) — the number of test cases.
Each test case is described by two lines.
The first line contains one integer $n$ ($2 \le n \le 10^5$) — the length of the line of students.
The second line contains $n$ integers $a_i$ ($1\le a_i\le n$) — the topics of interest of students in line.

It is guaranteed that the sum of $n$ across all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output the minimal possible disturbance of the line that you can achieve.

Note
In the first example, it is necessary to apply the operation to $i=2$, thus the array will become $[1, \textbf{2}, 1, \textbf{1}, 3]$, with the bold elements indicating those that have swapped places. The disturbance of this array is equal to $1$.
In the fourth example, it is sufficient to apply the operation to $i=3$, thus the array will become $[2, 1, \textbf{2}, \textbf{1}, 2, 4]$. The disturbance of this array is equal to $0$.
In the eighth example, it is sufficient to apply the operation to $i=3$, thus the array will become $[1, 4, \textbf{1}, 5, \textbf{3}, 1, 3]$. The disturbance of this array is equal to $0$.


---

## 2033E (rating 1400)
**Title:** Sakurako, Kosuke, and the Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Sakurako's exams are over, and she did excellently. As a reward, she received a permutation $p$. Kosuke was not entirely satisfied because he failed one exam and did not receive a gift. He decided to sneak into her room (thanks to the code for her lock) and spoil the permutation so that it becomes simple.
A permutation $p$ is considered simple if for every $i$ $(1\le i \le n)$ one of the following conditions holds:
$p_i=i$
$p_{p_i}=i$

For example, the permutations $[1, 2, 3, 4]$, $[5, 2, 4, 3, 1]$, and $[2, 1]$ are simple, while $[2, 3, 1]$ and $[5, 2, 1, 4, 3]$ are not.
In one operation, Kosuke can choose indices $i,j$ $(1\le i,j\le n)$ and swap the elements $p_i$ and $p_j$.
Sakurako is about to return home. Your task is to calculate the minimum number of operations that Kosuke needs to perform to make the permutation simple.

Input
The first line contains one integer $t$ ($1\le t\le 10^4$) — the number of test cases.
Each test case is described by two lines.
The first line contains one integer $n$ ($1\le n \le 10^6$) — the length of the permutation $p$.
The second line contains $n$ integers $p_i$ ($1\le p_i\le n$) — the elements of the permutation $p$.

It is guaranteed that the sum of $n$ across all test cases does not exceed $10^6$.
It is guaranteed that $p$ is a permutation.

Output
For each test case, output the minimum number of operations that Kosuke needs to perform to make the permutation simple.

Note
In the first and second examples, the permutations are already simple.
In the fourth example, it is sufficient to swap $p_2$ and $p_4$. Thus, the permutation will become $[2, 1, 4, 3]$ in $1$ operation.


---

## 2034C (rating 1400)
**Title:** Trapped in the Witch's Labyrinth
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In the fourth labor of Rostam, the legendary hero from the Shahnameh, an old witch has created a magical maze to trap him. The maze is a rectangular grid consisting of $n$ rows and $m$ columns. Each cell in the maze points in a specific direction: up, down, left, or right. The witch has enchanted Rostam so that whenever he is in a cell, he will move to the next cell in the direction indicated by that cell.
[img] If Rostam eventually exits the maze, he will be freed from the witch's enchantment and will defeat her. However, if he remains trapped within the maze forever, he will never escape.
The witch has not yet determined the directions for all the cells. She wants to assign directions to the unspecified cells in such a way that the number of starting cells from which Rostam will be trapped forever is maximized. Your task is to find the maximum number of starting cells which make Rostam trapped.

Input
The first line of the input contains an integer $t$ ($1 \leq t \leq 10^4$), the number of test cases.
For each test case:
The first line contains two integers $n$ and $m$ ($1 \leq n, m \leq 1000$), representing the number of rows and columns in the maze.
Each of the next $n$ lines contains a string of $m$ characters representing the directions in the maze. Each character is one of the following: U (up)
D (down)
L (left)
R (right)
? (unspecified direction)

It's guaranteed that the sum of $n \cdot m$ over all test cases is at most $10^6$.

Output
For each test case, print a single integer, the maximum number of starting cells from which Rostam will be trapped forever after assigning directions to the unspecified cells optimally.

Note
In the first test case, all of the cells will be good no matter what you do.
In the second test case, if you assign the ?s like the picture below, all of the cells will be bad:
[img] In the third test case, if you assign the ?s like the picture below, you will have $5$ bad cells (red-shaded cells):
[img]


---

## 2035C (rating 1400)
**Title:** Alya and Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Alya has been given a hard problem. Unfortunately, she is too busy running for student council. Please solve this problem for her.
Given an integer $n$, construct a permutation $p$ of integers $1, 2, \ldots, n$ that maximizes the value of $k$ (which is initially $0$) after the following process.
Perform $n$ operations, on the $i$-th operation ($i=1, 2, \dots, n$),
If $i$ is odd, $k=k\,\&\,p_i$, where $\&$ denotes the bitwise AND operation.
If $i$ is even, $k=k\,|\,p_i$, where $|$ denotes the bitwise OR operation.

Input
The first line contains a single integer $t$ ($1\le t\le 500$) — the number of test cases.
The only line of each test case contains a single integer $n$ ($5\le n\le 2 \cdot 10^5$) — the length of the permutation.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output the maximum value of $k$ in the first line and output the permutation $p_1, p_2,\ldots, p_n$ in the second line.
If there are multiple such permutations, output any.

Note
For the first test case, the value of $k$ is determined as follows:
$k = 0$ initially.
On the $1$st operation, $1$ is odd, so Alya sets $k$ to be $k\&p_1 = 0\&2 = 0$.
On the $2$nd operation, $2$ is even, so Alya sets $k$ to be $k|p_2 = 0|1 = 1$.
On the $3$rd operation, $3$ is odd, so Alya sets $k$ to be $k\&p_3 = 1\&3 = 1$.
On the $4$th operation, $4$ is even, so Alya sets $k$ to be $k|p_4 = 1|4 = 5$.
On the $5$th operation, $5$ is odd, so Alya sets $k$ to be $k\&p_5 = 5\&5 = 5$.

The final value of $k$ is $5$. It can be shown that the final value of $k$ is at most $5$ for all permutations of length $5$. Another valid output is $[2, 3, 1, 4, 5]$.
For the second test case, the final value of $k$ is $7$. It can be shown that the final value of $k$ is at most $7$ for all permutations of length $6$. Other valid outputs include $[2, 4, 1, 6, 3, 5]$ and $[5, 2, 6, 1, 3, 4]$.


---

## 2038A (rating 1400)
**Title:** Bonus Project
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

There is a team of $n$ software engineers numbered from $1$ to $n$. Their boss promises to give them a bonus if they complete an additional project. The project requires $k$ units of work in total. The bonus promised to the $i$-th engineer is $a_i$ burles. The boss doesn't assign specific tasks to engineers; it is expected that every engineer will voluntarily complete some integer amount of work units. The bonus will be paid to the entire team only if the project is completed; in other words, if the total amount of voluntary work units on the project is greater than or equal to $k$.
The amount of work that can be performed by each engineer is not limited. However, all engineers value their labour. The $i$-th engineer estimates one unit of their work as $b_i$ burles. If the bonus is paid, the benefit $s_i$ of the $i$-th engineer for completing $c$ units of work is defined as $s_i = a_i - c \cdot b_i$. If the bonus is not paid, the engineer will not volunteer to do any work.
Engineers work together for many years, so they know how the bonus is going to be distributed and how much their colleagues value the labour. That is, all $a_i$ and all $b_i$ are known to every engineer in the team.
Engineers are eager to get the bonus, so they agreed on the following process of work distribution between them:
the first engineer says: "I will complete $c_1$ units of work", where $c_1$ is a non-negative integer;
then, the second engineer says: "I will complete $c_2$ units of work", where $c_2$ is a non-negative integer;
... and so on;
finally, the $n$-th engineer says: "I will complete $c_n$ units of work", where $c_n$ is a non-negative integer.

Every engineer voices $c_i$ in a way to maximize their own benefit $s_i$. If the expected benefit is going to be zero, an engineer will still agree to work to get the experience and to help their colleagues obtain the bonus. However, if the benefit is expected to be negative for some reason (an engineer needs to perform an excessive amount of work or the project is not going to be completed), that engineer will not work at all (completes zero amount of work units).
Given that every engineer acts perfectly, your task is to find out the numbers $c_i$ voiced by every engineer.

Input
The first line contains two integers $n$ and $k$ ($1 \le n \le 1000$; $1 \le k \le 10^6$) — the number of engineers in the company and the number of work units the project requires, respectively.
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le 10^9$), where $a_i$ is the bonus which will be paid to the $i$-th engineer if the project is completed.
The third line contains $n$ integers $b_1, b_2, \dots, b_n$ ($1 \le b_i \le 1000$), where $b_i$ is the work unit cost for the $i$-th engineer.

Output
Print $n$ integers $c_1, c_2, \dots, c_n$ ($0 \le c_i \le k$) — the amount of work completed by each engineer given that every engineer behaves optimally. Note that the answer is unique.

Note
In the first example, engineers distributed the work across them and got the bonus, even though the benefit for the third engineer is zero.
In the second example, the bonus project requires too many work units to complete, so it's more beneficial for engineers not to work at all.


---

## 2038C (rating 1400)
**Title:** DIY
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given a list of $n$ integers $a_1, a_2, \dots, a_n$. You need to pick $8$ elements from the list and use them as coordinates of four points. These four points should be corners of a rectangle which has its sides parallel to the coordinate axes. Your task is to pick coordinates in such a way that the resulting rectangle has the maximum possible area. The rectangle can be degenerate, i. e. its area can be $0$. Each integer can be used as many times as it occurs in the list (or less).

Input
The first line contains one integer $t$ ($1 \le t \le 25\,000$) — the number of test cases.
The first line of each test case contains one integer $n$ ($8 \le n \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($-10^9 \le a_i \le 10^9$).
Additional constraint on the input: the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print the answer as follows:
if it is impossible to construct a rectangle which meets the constraints from the statement, print a single line containing the word NO (case-insensitive);
otherwise, in the first line, print YES (case-insensitive). In the second line, print $8$ integers $x_1, y_1, x_2, y_2, x_3, y_3, x_4, y_4$ — the coordinates of the corners of the rectangle. You can print the corners in any order.


---

## 2038L (rating 1400)
**Title:** Bridge Renovation
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Recently, Monocarp started working as a director of a park located near his house. The park is quite large, so it even has a small river splitting it into several zones. Several bridges are built across this river. Three of these bridges are especially old and need to be repaired.
All three bridges have the same length but differ in width. Their widths are $18$, $21$ and $25$ units, respectively.
During the park renovation process, Monocarp has to replace the old planks that served as the surface of the bridges with the new ones.
[img] Planks are sold with a standard length of $60$ units. Monocarp already knows that he needs $n$ planks for each bridge. But since the bridges have different widths, he needs $n$ planks of length $18$ for the first bridge, $n$ planks of length $21$ for the second one, and $n$ planks of length $25$ for the last one.
Workers in charge of renovation have no problem with cutting planks into parts but refuse to join planks, since it creates weak spots and looks ugly.
Monocarp wants to buy as few planks as possible but struggles to calculate the required number of planks. Can you help him?

Input
The first and only line contains a single integer $n$ ($1 \le n \le 1000$) — the number of planks required for each of the three bridges.

Output
Print a single integer — the minimum number of planks of standard length ($60$ units) Monocarp needs to cover all three bridges if the planks can be cut into parts.

Note
In the first example, it is possible to cut one plank of length $60$ into three planks with lengths $25$, $18$ and $17$, and cut another plank of length $60$ into two planks with lengths $39$ and $21$. That way, Monocarp will have all the required planks.


---

## 2045C (rating 1400)
**Title:** Saraga
*time limit: 1 second | memory limit: 1024 megabytes | input: standard input | output: standard output*

The word saraga is an abbreviation of sarana olahraga, an Indonesian term for a sports facility. It is created by taking the prefix sara of the word sarana and the suffix ga of the word olahraga. Interestingly, it can also be created by the prefix sa of the word sarana and the suffix raga of the word olahraga.
An abbreviation of two strings $S$ and $T$ is interesting if there are at least two different ways to split the abbreviation into two non-empty substrings such that the first substring is a prefix of $S$ and the second substring is a suffix of $T$.
You are given two strings $S$ and $T$. You want to create an interesting abbreviation of strings $S$ and $T$ with minimum length, or determine if it is impossible to create an interesting abbreviation.

Input
The first line consists of a string $S$ ($1 \leq |S| \leq 200\,000$).
The second line consists of a string $T$ ($1 \leq |T| \leq 200\,000$).
Both strings $S$ and $T$ only consist of lowercase English letters.

Output
If it is impossible to create an interesting abbreviation, output -1.
Otherwise, output a string in a single line representing an interesting abbreviation of strings $S$ and $T$ with minimum length. If there are multiple solutions, output any of them.

Note
Explanation for the sample input/output #1
You can split saga into s and aga, or sa and ga. The abbreviation saraga is interesting, but saga has a smaller length.
Explanation for the sample input/output #2
The abbreviation belhijau is also interesting with minimum length, so it is another valid solution.


---

## 2055C (rating 1400)
**Title:** The Trail
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

There are no mountains in Florida, and Florida Man cannot comprehend their existence. As such, he really needs your help with this one.In the wilderness lies a region of mountainous terrain represented as a rectangular grid with $n$ rows and $m$ columns. Each cell in the grid is identified by its position $(i, j)$, where $i$ is the row index and $j$ is the column index. The altitude of cell $(i, j)$ is denoted by $a_{i,j}$.
However, this region has been tampered with. A path consisting of $n + m - 1$ cells, starting from the top-left corner $(1, 1)$ and ending at the bottom-right corner $(n, m)$, has been cleared. For every cell $(i, j)$ along this path, the altitude $a_{i,j}$ has been set to $0$. The path moves strictly via downward ($\mathtt{D}$) or rightward ($\mathtt{R}$) steps.
To restore the terrain to its original state, it is known that the region possessed a magical property before it was tampered with: all rows and all columns shared the same sum of altitudes. More formally, there exists an integer $x$ such that $\sum_{j=1}^m a_{i, j} = x$ for all $1\le i\le n$, and $\sum_{i=1}^n a_{i, j} = x$ for all $1\le j\le m$.
Your task is to assign new altitudes to the cells on the path such that the above magical property is restored. It can be proven that a solution always exists. If there are multiple solutions that satisfy the property, any one of them may be provided.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($2 \leq n, m \leq 1000$) — the number of rows and columns in the grid.
The second line of each test case contains a string $s$ of length $n+m-2$ ($s_i = \mathtt{D}$ or $s_i = \mathtt{R}$) — the steps the path makes from $(1, 1)$ to $(n, m)$. The character $\mathtt{D}$ represents a downward step, and $\mathtt{R}$ represents a rightward step.
The $i$-th of the next $n$ lines each contain $m$ integers $a_{i,1}, a_{i, 2}, \ldots, a_{i,m}$ ($-10^6 \leq a_{i,j} \leq 10^6$) — the altitude of each cell in the grid. It is guaranteed that if a cell $(i, j)$ lies on the path, then $a_{i,j} = 0$.
It is guaranteed that the sum of $n \cdot m$ over all test cases does not exceed $10^6$.

Output
For each test case, output $n$ lines of $m$ integers representing the restored grid of altitudes $b_{i, j}$. The altitudes must satisfy $-10^{15} \leq b_{i,j} \leq 10^{15}$, and additionally $a_{i,j} = b_{i,j}$ if $(i, j)$ is not on the path. If multiple solutions exist, output any of them.

Note
In the first test case, the grid has been filled such that every row and column contains the numbers $1, 2, 3$ in some order, resulting in a common sum of $6$.
In the second test case, the grid has been filled such that all rows and columns sum to $0$.


---

## 2066A (rating 1400)
**Title:** Object Identification
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem.
You are given an array $x_1, \ldots, x_n$ of integers from $1$ to $n$. The jury also has a fixed but hidden array $y_1, \ldots, y_n$ of integers from $1$ to $n$. The elements of array $y$ are unknown to you. Additionally, it is known that for all $i$, $x_i \neq y_i$, and all pairs $(x_i, y_i)$ are distinct.
The jury has secretly thought of one of two objects, and you need to determine which one it is:
Object A: A directed graph with $n$ vertices numbered from $1$ to $n$, and with $n$ edges of the form $x_i \to y_i$.
Object B: $n$ points on a coordinate plane. The $i$-th point has coordinates $(x_i, y_i)$.

To guess which object the jury has thought of, you can make queries. In one query, you must specify two numbers $i, j$ $(1 \leq i, j \leq n, i \neq j)$. In response, you receive one number:
If the jury has thought of Object A, you receive the length of the shortest path (in edges) from vertex $i$ to vertex $j$ in the graph, or $0$ if there is no path.
If the jury has thought of Object B, you receive the Manhattan distance between points $i$ and $j$, that is $|x_i -x_j| + |y_i - y_j|$.

You have $2$ queries to determine which of the objects the jury has thought of.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.

Interaction
The interaction begins with reading $n$ ($3 \leq n \leq 2 \cdot 10^5$) — the length of the arrays $x$ and $y$ at the start of each test case.
Next, read $n$ integers: $x_1, x_2, \ldots, x_n$ ($1 \leq x_i \leq n$) — the elements of array $x$.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.
The array $y_1, y_2, \ldots, y_n$ is fixed for each test case. In other words, the interactor is not adaptive.
It is guaranteed that $x_i \neq y_i$ for all $1 \leq i \leq n$, and all pairs $(x_i, y_i)$ are distinct.
To make a query, output "? $i$ $j$" (without quotes, $1 \le i, j \le n, i \neq j$). Then you must read the response to the query, which is a non-negative integer.
To give an answer, output "! A" if Object A is hidden or "! B" if Object B is hidden (without quotes). Note that printing the answer does not count as one of the $2$ queries.
After printing each query do not forget to output the end of line and flush$^{\text{∗}}$ the output. Otherwise, you will get Idleness limit exceeded verdict. If, at any interaction step, you read $-1$ instead of valid data, your solution must exit immediately. This means that your solution will reveive Wrong answer because of an invalid query or any other mistake. Failing to exit can result in an arbitrary verdict because your solution will continue to read from a closed stream. Note that if the query is correct, the response will never be $-1$.
Hacks
The first line must contain an integer $t$ ($1 \le t \le 1000$) — the number of test cases.
The first line of each test case must contain an integer $n$ ($3 \le n \le 2 \cdot 10^5$) — the length of the hidden array.
The second line of each test case must contain $n$ integers — $x_1, x_2, \ldots, x_n$ ($1 \le x_i \le n$).
The third line of each test case must contain $n$ integers — $y_1, y_2, \ldots, y_n$ ($1 \le y_i \le n$).
It must be ensured that $x_i \neq y_i$ for all $1 \le i \le n$, and all pairs $(x_i, y_i)$ must be distinct.
The fourth line must contain one character: A or B, indicating which of the objects you want to hide.
The sum of $n$ across all test cases must not exceed $2 \cdot 10^5$.
$^{\text{∗}}$To flush, use:
fflush(stdout) or cout.flush() in C++;
sys.stdout.flush() in Python;
see the documentation for other languages.

Note
In the first test case, $x = [2,2,3]$, $y = [1,3,1]$ and Object A is guessed.
In the second test case, $x = [5,1,4,2,3]$, $y = [3,3,2,4,1]$ and Object B is guessed.


---

## 2074D (rating 1400)
**Title:** Counting Points
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The pink soldiers drew $n$ circles with their center on the $x$-axis of the plane. Also, they have told that the sum of radii is exactly $m$$^{\text{∗}}$.
Please find the number of integer points inside or on the border of at least one circle. Formally, the problem is defined as follows.
You are given an integer sequence $x_1,x_2,\ldots,x_n$ and a positive integer sequence $r_1,r_2,\ldots,r_n$, where it is known that $\sum_{i=1}^n r_i = m$.
You must count the number of integer pairs $(x,y)$ that satisfy the following condition.
There exists an index $i$ such that $(x-x_i)^2 + y^2 \le r_i^2$ ($1 \le i \le n$).

$^{\text{∗}}$Is this information really useful? Don't ask me; I don't really know.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n \le m \le 2\cdot 10^5$).
The second line of each test case contains $x_1,x_2,\ldots,x_n$ — the centers of the circles ($-10^9 \le x_i \le 10^9$).
The third line of each test case contains $r_1,r_2,\ldots,r_n$ — the radii of the circles ($1 \le r_i$, $\sum_{i=1}^n r_i = m$).
It is guaranteed that the sum of $m$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output the number of integer points satisfying the condition on a separate line.

Note
On the first test case, the circle with $r_1=1$ is completely inside the circle with $r_2=2$. Therefore, you only have to count the number of integer points inside the latter. There are $13$ integer points such that $x^2+y^2 \le 2^2$, so the answer is $13$.
On the second test case, the circle with $r_1=1$ is not completely inside the circle with $r_2=2$. There are $3$ additional points that are inside the first circle but not inside the second circle, so the answer is $3+13=16$.


---

## 2084C (rating 1400)
**Title:** You Soared Afar With Grace
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given a permutation $a$ and $b$ of length $n$$^{\text{∗}}$. You can perform the following operation at most $n$ times:
Choose two indices $i$ and $j$ ($1 \le i, j \le n$, $i \ne j$), swap $a_i$ with $a_j$, swap $b_i$ with $b_j$.

Determine whether $a$ and $b$ can be reverses of each other after operations. In other words, for each $i = 1, 2, \ldots, n$, $a_i = b_{n + 1 - i}$.
If it is possible, output any valid sequence of operations. Otherwise, output $-1$.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in arbitrary order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation ($2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$ but there is $4$ in the array).

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the permutations.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le n$).
The third line contains $n$ integers $b_1, b_2, \ldots, b_n$ ($1 \le b_i \le n$).
It is guaranteed that $a$ and $b$ are permutations of length $n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, if it is impossible, output $-1$ in the only line. Otherwise, output a single integer $m$ ($0 \le m \le n$) — the number of operations in the first line. In the following $m$ lines, output two integers — the indices $i$ and $j$ ($1 \le i, j \le n$, $i \ne j$) in each operation in order. If there are multiple solutions, print any of them.

Note
In the second test case, $b$ is already the reverse of $a$.
In the third test case, after performing the following operation, $b$ will become the reverse of $a$:
Swap $a_1, a_2$ and swap $b_1, b_2$. Now $a = [3, 1, 2, 4]$ and $b = [4, 2, 1, 3]$.

In the fourth test case, after performing the following operations in order, $b$ will become the reverse of $a$:
Swap $a_1, a_2$ and swap $b_1, b_2$. Now $a = [5, 2, 1, 3, 4]$ and $b = [5, 3, 4, 2, 1]$.
Swap $a_1, a_3$ and swap $b_1, b_3$. Now $a = [1, 2, 5, 3, 4]$ and $b = [4, 3, 5, 2, 1]$.


---

## 2093D (rating 1400)
**Title:** Skibidi Table
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Vadim loves filling square tables with integers. But today he came up with a way to do it for fun! Let's take, for example, a table of size $2 \times 2$, with rows numbered from top to bottom and columns numbered from left to right. We place $1$ in the top left cell, $2$ in the bottom right, $3$ in the bottom left, and $4$ in the top right. That's all he needs for fun!
Fortunately for Vadim, he has a table of size $2^n \times 2^n$. He plans to fill it with integers from $1$ to $2^{2n}$ in ascending order. To fill such a large table, Vadim will divide it into $4$ equal square tables, filling the top left one first, then the bottom right one, followed by the bottom left one, and finally the top right one. Each smaller table will be divided into even smaller ones as he fills them until he reaches tables of size $2 \times 2$, which he will fill in the order described above.
Now Vadim is eager to start filling the table, but he has $q$ questions of two types:
what number will be in the cell at the $x$-th row and $y$-th column;
in which cell coordinates will the number $d$ be located.

Help answer Vadim's questions.
Input
Each test consists of several sets of input data. The first line contains a single integer $t$ $(1 \leq t \leq 10)$ — the number of sets of input data. The following lines describe the input data sets.
In the first line of each data set, there is an integer $n$, describing the size of the table $(1 \le n \le 30)$.
In the second line of each data set, there is an integer $q$ — the number of questions $(1 \le q \le 20\,000)$.
In the following $q$ lines of each data set, the questions are described in the following formats:
-> x y — What number will be in the cell $(1 \le x, y \le 2^n)$;
<- d — In which cell coordinates will the number $(1 \le d \le 2^{2n})$ be located.

It is guaranteed that the sum of $q$ over all test cases does not exceed $20\,000$.

Output
Output the answers to each question on a separate line.

Note
This is how the filled table from the first example looks:
[img]


---

## 2097A (rating 1400)
**Title:** Sports Betting
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The boarding process for various flights can occur in different ways: either by bus or through a telescopic jet bridge. Every day, exactly one flight is made from St. Petersburg to Minsk, and Vadim decided to demonstrate to the students that he always knows in advance how the boarding will take place.
Vadim made a bet with $n$ students, and with the $i$-th student, he made a bet on day $a_i$. Vadim wins the bet if he correctly predicts the boarding process on both day $a_i+1$ and day $a_i+2$.
Although Vadim does not know in advance how the boarding will occur, he really wants to win the bet at least with one student and convince him of his predictive abilities. Check if there exists a strategy for Vadim that allows him to guarantee success.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the number of students Vadim made bets with.
The second line of each test case contains $n$ integers $a_1, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the days on which Vadim made bets with the students.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output "Yes" (without quotes) if Vadim can guarantee convincing at least one student, and "No" otherwise.
You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, Vadim needs to make at least one correct prediction about the boarding process on the second and third days. There are a total of $4$ possible boarding scenarios for these days, so Vadim can give all $4$ students different predictions and guarantee that at least one of them will be correct.
In the second test case, Vadim only made bets with three students and cannot guarantee that he will provide at least one of them with a correct prediction.


---

## 2098B (rating 1400)
**Title:** Sasha and the Apartment Purchase
*time limit: 1 second | memory limit: 256 megabytes | input: standard input | output: standard output*

Sasha wants to buy an apartment on a street where the houses are numbered from $1$ to $10^9$ from left to right.
There are $n$ bars on this street, located in houses with numbers $a_1, a_2, \ldots, a_n$. Note that there might be multiple bars in the same house, and in this case, these bars are considered distinct.
Sasha is afraid that by the time he buys the apartment, some bars may close, but no more than $k$ bars can close.
For any house with number $x$, define $f(x)$ as the sum of $|x - y|$ over all open bars $y$ (that is, after closing some bars).
Sasha can potentially buy an apartment in a house with number $x$ (where $1 \le x \le 10^9$) if and only if it is possible to close at most $k$ bars so that after that $f(x)$ becomes minimal among all houses.
Determine how many different houses Sasha can potentially buy an apartment in.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \leq n \leq 10^5, 0 \leq k \lt n$) — the number of bars and the maximum number of bars that can close.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \leq a_i \leq 10^9$) — the house numbers where the bars are located.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the number of houses where Sasha can buy an apartment.

Note
In the first test case, none of the bars can close, so only houses numbered $2$ and $3$ are suitable. For the house numbered $2$, the sum of distances is $|2 - 1| + |2 - 2| + |2 - 3| + |2 - 4| = 4$, and for the house numbered $3$, the sum of distances is $|3 - 1| + |3 - 2| + |3 - 3| + |3 - 4| = 4$. However, for the house numbered $1$, the sum of distances will be $|1 - 1| + |1 - 2| + |1 - 3| + |1 - 4| = 6$, so the house numbered $1$ is not suitable. It can also be proven that Sasha cannot buy apartments in other houses.
In the second test case, the suitable houses are numbered $6$ and $7$. For Sasha to choose the house numbered $6$, it is sufficient that none of the bars close. For Sasha to choose the house numbered $7$, the bars in houses $1$ and $6$ can close. Then the bars will be located in houses numbered $6$, $7$, and $7$.


---

## 2104D (rating 1400)
**Title:** Array and GCD
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an integer array $a$ of size $n$.
You can perform the following operations any number of times (possibly, zero):
pay one coin and increase any element of the array by $1$ (you must have at least $1$ coin to perform this operation);
gain one coin and decrease any element of the array by $1$.

Let's say that an array is ideal if both of the following conditions hold:
each element of the array is at least $2$;
for each pair of indices $i$ and $j$ ($1 \le i, j \le n$; $i \ne j$) the greatest common divisor (GCD) of $a_i$ and $a_j$ is equal to $1$. If the array has less than $2$ elements, this condition is automatically satisfied.

Let's say that an array is beautiful if it can be transformed into an ideal array using the aforementioned operations, provided that you initially have no coins. If the array is already ideal, then it is also beautiful.
The given array is not necessarily beautiful or ideal. You can remove any elements from it (including removing the entire array or not removing anything at all). Your task is to calculate the minimum number of elements you have to remove (possibly, zero) from the array $a$ to make it beautiful.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 4 \cdot 10^5$).
The second line contains $n$ integers $a_1, a_2, \dots, a_n$ ($2 \le a_i \le 10^9$).
Additional constraint on the input: the sum of $n$ over all test cases doesn't exceed $4 \cdot 10^5$.

Output
For each test case, print a single integer — the minimum number of elements you have to remove (possibly, zero) from the array $a$ to make it beautiful.

Note
In the first example, you don't need to delete any elements, because the array is already beautiful. It can be transformed into an ideal array as follows: $[5, 5, 5] \rightarrow [4, 5, 5] \rightarrow [4, 4, 5] \rightarrow [4, 3, 5]$ (you end up with $3$ coins).
In the second example, you need to remove $2$ elements so that the array becomes beautiful. If you leave the elements $[2, 3]$ and delete the other elements, then the given array is already ideal (and therefore, beautiful).
In the third example, you don't need to delete any elements because the array is already ideal (and thus, beautiful).
In the fourth example, the array is beautiful. It can be transformed into an ideal array as follows: $[2, 100, 2] \rightarrow [2, 99, 2] \rightarrow [2, 99, 3] \rightarrow [2, 98, 3] \rightarrow [2, 97, 3]$ (you end up with $2$ coins).


---

## 2110C (rating 1400)
**Title:** Racing
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

In 2077, a sport called hobby-droning is gaining popularity among robots.
You already have a drone, and you want to win. For this, your drone needs to fly through a course with $n$ obstacles.
The $i$-th obstacle is defined by two numbers $l_i, r_i$. Let the height of your drone at the $i$-th obstacle be $h_i$. Then the drone passes through this obstacle if $l_i \le h_i \le r_i$. Initially, the drone is on the ground, meaning $h_0 = 0$.
The flight program for the drone is represented by an array $d_1, d_2, \ldots, d_n$, where $h_{i} - h_{i-1} = d_i$, and $0 \leq d_i \leq 1$. This means that your drone either does not change height between obstacles or rises by $1$. You already have a flight program, but some $d_i$ in it are unknown and marked as $-1$. Replace the unknown $d_i$ with numbers $0$ and $1$ to create a flight program that passes through the entire obstacle course, or report that it is impossible.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
In the first line of each test case, an integer $n$ ($1 \le n \le 2 \cdot 10^5)$ is given — the size of the array $d$.
In the second line of each test case, there are $n$ integers $d_1, d_2, \ldots, d_n$ ($-1 \leq d_i \leq 1$) — the elements of the array $d$. $d_i = -1$ means that this $d_i$ is unknown to you.
Next, there are $n$ lines containing $2$ integers $l_i,r_i$ ($0\leq l_i\leq r_i\leq n$) — descriptions of the obstacles.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output $n$ integers $d_1,d_2,\ldots,d_n$, if it is possible to correctly restore the array $d$, or $-1$ if it is not possible.

Note
In the first test case, one possible answer is $d=[0,1,1,1]$. The array $h$ will be $[0,0+1,0+1+1,0+1+1+1]=[0,1,2,3]$. This array meets the conditions of the problem.
In the second test case, it can be proven that there is no suitable array $d$, so the answer is $-1$.


---

## 2111D (rating 1400)
**Title:** Creating a Schedule
*time limit: 2.5 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

A new semester is about to begin, and it is necessary to create a schedule for the first day. There are a total of $n$ groups and $m$ classrooms in the faculty. It is also known that each group has exactly $6$ classes on the first day, and the $k$-th class of each group takes place at the same time. Each class must be held in a classroom, and at the same time, there cannot be classes for more than one group in the same classroom.
Each classroom has its own index (at least three digits), and all digits of this index, except for the last two, indicate the floor on which the classroom is located. For example, classroom $479$ is located on the $4$-th floor, while classroom $31415$ is on the $314$-th floor. Between floors, one can move by stairs; for any floor $x \gt 1$, one can either go down to floor $x - 1$ or go up to floor $x + 1$; from the first floor, one can only go up to the second; from the floor $10^7$ (which is the last one), it is possible to go only to the floor $9999999$.
The faculty's dean's office has decided to create the schedule in such a way that students move as much as possible between floors, meaning that the total number of movements between floors across all groups should be maximized. When the students move from one floor to another floor, they take the shortest path.
For example, if there are $n = 2$ groups and $m = 4$ classrooms $[479, 290, 478, 293]$, the schedule can be arranged as follows:
Class No.Group 1Group 2$1$$290$$293$$2$$478$$479$$3$$293$$290$$4$$479$$478$$5$$293$$290$$6$$479$$478$ In such a schedule, the groups will move between the $2$nd and $4$th floors each time, resulting in a total of $20$ movements between floors.
Help the dean's office create any suitable schedule!

Input
Each test consists of several test cases. The first line contains a single integer $t$ ($1 \le t \le 10^{3}$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n \le m \le 10^{5}$) — the number of groups and the number of available classrooms.
The second line of each test case contains $m$ integers $a_{i}$ ($100 \le a_{i} \lt 10^{9}$) — the indices of the available classrooms.
Additional constraints on the input:
the numbers of all classrooms are pairwise distinct;
the sum of $m$ across all test cases does not exceed $10^{5}$.

Output
For each test case, output $n$ lines, where the $i$-th line should contain $6$ integers — the indices of the classrooms where the classes for the $i$-th group will be held.
Each classroom must be occupied by at most one group during the $k$-th class.

Note
In the third test case, the maximum number of moves between classrooms is $50$.


---

## 2114D (rating 1400)
**Title:** Come a Little Closer
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

The game field is a matrix of size $10^9 \times 10^9$, with a cell at the intersection of the $a$-th row and the $b$-th column denoted as ($a, b$).
There are $n$ monsters on the game field, with the $i$-th monster located in the cell ($x_i, y_i$), while the other cells are empty. No more than one monster can occupy a single cell.
You can move one monster to any cell on the field that is not occupied by another monster at most once .
After that, you must select one rectangle on the field; all monsters within the selected rectangle will be destroyed. You must pay $1$ coin for each cell in the selected rectangle.
Your task is to find the minimum number of coins required to destroy all the monsters.

Input
The first line contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the number of monsters on the field.
The following $n$ lines contain two integers $x_i$ and $y_i$ ($1 \le x_i, y_i \le 10^9$) — the coordinates of the cell with the $i$-th monster. All pairs ($x_i, y_i$) are distinct.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the minimum cost to destroy all $n$ monsters.

Note
Below are examples of optimal moves, with the cells of the rectangle to be selected highlighted in green.
[img] Required move for the first example. [img] Required move for the fifth example.


---

## 2114E (rating 1400)
**Title:** Kirei Attacks the Estate
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Once, Kirei stealthily infiltrated the trap-filled estate of the Ainzbern family but was discovered by Kiritugu's familiar. Assessing his strength, Kirei decided to retreat. The estate is represented as a tree with $n$ vertices, with the root at vertex $1$. Each vertex of the tree has a number $a_i$ recorded, which represents the danger of vertex $i$. Recall that a tree is a connected undirected graph without cycles.
For a successful retreat, Kirei must compute the threat value for each vertex. The threat of a vertex is equal to the maximum alternating sum along the vertical path starting from that vertex. The alternating sum along the vertical path starting from vertex $i$ is defined as $a_i - a_{p_i} + a_{p_{p_i}} - \ldots$, where $p_i$ is the parent of vertex $i$ on the path to the root (to vertex $1$).
For example, in the tree below, vertex $4$ has the following vertical paths:
$[4]$ with an alternating sum of $a_4 = 6$;
$[4, 3]$ with an alternating sum of $a_4 - a_3 = 6 - 2 = 4$;
$[4, 3, 2]$ with an alternating sum of $a_4 - a_3 + a_2 = 6 - 2 + 5 = 9$;
$[4, 3, 2, 1]$ with an alternating sum of $a_4 - a_3 + a_2 - a_1 = 6 - 2 + 5 - 4 = 5$.

[img] The dangers of the vertices are indicated in red. Help Kirei compute the threat values for all vertices and escape the estate.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
The following describes the test cases.
The first line contains an integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of vertices in the tree.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the dangers of the vertices.
The next $n - 1$ lines contain the numbers $v, u$ ($1 \le v, u \le n$, $v \neq u$) — the description of the edges of the tree.
It is guaranteed that the sum of $n$ across all test cases does not exceed $2 \cdot 10^5$. It is also guaranteed that the given set of edges forms a tree.

Output
For each test case, output $n$ integers — the threat of each vertex.

Note
The tree from the first test case is depicted in the statement, and the maximum variable-sign sums are achieved as follows:
$a_1 = 4$;
$a_2 = 5$;
$a_3 = 2$;
$a_4 - a_3 + a_2 = 6 - 2 + 5 = 9$;
$a_5 = 7$.


---

## 2120C (rating 1400)
**Title:** Divine Tree
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Harshith attained enlightenment in Competitive Programming by training under a Divine Tree. A divine tree is a rooted tree$^{\text{∗}}$ with $n$ nodes, labelled from $1$ to $n$. The divineness of a node $v$, denoted $d(v)$, is defined as the smallest node label on the unique simple path from the root to node $v$.
Aryan, being a hungry Competitive Programmer, asked Harshith to pass on the knowledge. Harshith agreed on the condition that Aryan would be given two positive integers $n$ and $m$, and he had to construct a divine tree with $n$ nodes such that the total divineness of the tree is $m$, i.e., $\displaystyle\sum\limits_{i=1}^n d(i)=m$. If no such tree exists, Aryan must report that it is impossible.
Desperate for knowledge, Aryan turned to you for help in completing this task. As a good friend of his, help him solve the task.
$^{\text{∗}}$A tree is a connected graph without cycles. A rooted tree is a tree where one vertex is special and called the root.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n \le 10^6$, $1 \le m \le 10^{12}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^6$.

Output
For each test case, output a single integer $k$ in one line — the root of the tree.
Then $n-1$ lines follow, each containing a description of an edge of the tree — a pair of positive integers $u_i,v_i$ ($1\le u_i,v_i\le n$, $u_i\ne v_i$), denoting the $i$-th edge connects vertices $u_i$ and $v_i$.
The edges and vertices of the edges can be printed in any order. If there are multiple solutions, print any of them.
If there is no solution, print "-1" instead.

Note
In the first test case, there is a single node with a value of $1$, so getting a sum of $2$ is impossible.
In the second test case, getting a sum of $6$ is possible with the given tree rooted at $3$.


---

## 2123E (rating 1400)
**Title:** MEX Count
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Define the $\mathrm{MEX}$ (minimum excluded value) of an array to be the smallest nonnegative integer not present in the array. For example,
$\mathrm{MEX}([2, 2, 1]) = 0$ because $0$ is not in the array.
$\mathrm{MEX}([3, 1, 0, 1]) = 2$ because $0$ and $1$ are in the array but $2$ is not.
$\mathrm{MEX}([0, 3, 1, 2]) = 4$ because $0$, $1$, $2$, and $3$ are in the array but $4$ is not.

You are given an array $a$ of size $n$ of nonnegative integers.
For all $k$ ($0\leq k \leq n$), count the number of possible values of $\mathrm{MEX}(a)$ after removing exactly $k$ values from $a$.

Input
The first line contains an integer $t$ ($1\leq t\leq 10^4$) — the number of test cases.
The first line of each test case contains one integer $n$ ($1\leq n\leq 2\cdot 10^5$) — the size of the array $a$.
The second line of each test case contains $n$ integers, $a_1,a_2,\dots,a_n$ ($0\leq a_i\leq n$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output a single line containing $n+1$ integers — the number of possible values of $\mathrm{MEX}(a)$ after removing exactly $k$ values, for $k=0,1,\dots,n$.

Note
In the first sample, consider $k=1$. If you remove a $0$, then you get the following array:
1012 So we get $\mathrm{MEX}(a) = 3$. Alternatively, if you remove the $2$, then you get the following array: 1001 So we get $\mathrm{MEX}(a) = 2$. It can be shown that these are the only possible values of $\mathrm{MEX}(a)$ after removing exactly one value. So the output for $k=1$ is $2$.


---

## 2126E (rating 1400)
**Title:** G-C-D, Unlucky!
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Two arrays $p$ and $s$ of length $n$ are given, where $p$ is the prefix GCD$^{\text{∗}}$ of some array $a$, and $s$ is the suffix GCD of the same array $a$. In other words, if the array $a$ existed, then for each $1 \le i \le n$, the following equalities would hold both:
$p_i = \gcd(a_1, a_2, \dots, a_i)$
$s_i = \gcd(a_i, a_{i+1}, \dots, a_n)$.

Determine whether there exists such an array $a$ for which the given arrays $p$ and $s$ can be obtained.$^{\text{∗}}$$\gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of three lines:
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $p_1, p_2, \dots, p_n$ ($1 \leq p_i \le 10^9$) — the elements of the array.
The third line of each test case contains $n$ integers $s_1, s_2, \dots, s_n$ ($1 \leq s_i \le 10^9$) — the elements of the array.
It is guaranteed that the sum of all $n$ across all test cases does not exceed $10^5$.

Output
For each test case, output "Yes" (without quotes) if there exists an array $a$ for which the given arrays $p$ and $s$ can be obtained, and "No" (without quotes) otherwise.
You may output each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes", and "YES" will be accepted as a positive answer.

Note
For the first test case, a possible array is: [$72,\ 24,\ 3,\ 6,\ 12,\ 144$].
For the second test case, it can be shown that such arrays do not exist.
For the third test case, there exists an array: [$125,\ 125,\ 125,\ 25,\ 75$].


---

## 2127C (rating 1400)
**Title:** Trip Shopping
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ali and Bahamin decided to spend their summer vacation on the beautiful southern coasts of Iran. They also agreed to do some shopping during the trip — but instead of setting a fixed budget, they decided to determine how much they would spend by playing a game.
The game is played on two arrays $a$ and $b$, each containing $n$ integers.
The game will last for $k$ rounds. In one round:
First, Ali selects two indices $i$ and $j$ ($1 \leq i \lt j \leq n$);
Then, Bahamin rearranges the four integers $a_i$, $a_j$, $b_i$, and $b_j$ arbitrarily. Note that Bahamin can swap numbers between two arrays. He can also keep the two arrays unchanged.

After all the $k$ rounds, the value of the game is defined as $v=\sum\limits_{i=1}^{n} |a_i-b_i|$. Ali and Bahamin will spend exactly $v$ coins during their trip.
However, their goals are quite different:
Ali wants to spend as little as possible, that is, to minimize $v$;
Bahamin wants to spend as much as possible, that is, to maximize $v$.

You have to find the final amount of coins they will spend if both Ali and Bahamin play optimally.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($2 \leq n \leq 2 \cdot 10^5$, $1 \leq k \leq n$) — the length of $a$ and $b$, and the number of rounds.
The second line contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \leq a_i \leq 10^9$) — the elements of $a$.
The third line contains $n$ integers $b_1,b_2,\ldots,b_n$ ($1 \leq b_i \leq 10^9$) — the elements of $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the final amount of coins they will spend if both Ali and Bahamin play optimally.

Note
In the first test case, Ali can only choose $(i, j) = (1, 2)$, and Bahamin can rearrange all four numbers. Thus, he can assign $a = [5, 1]$ and $b = [3, 7]$. And the value of the game will be $v=|5 - 3| + |1 - 7| = 8$. It can be shown that this is the maximum possible value reachable for Bahamin — Other arrangements like $a = [5, 7],\space b = [1, 3]$ are also possible, but they don't have larger values.
In the second test case, the best strategy for Bahamin is to keep the two arrays unchanged, regardless of what indices Ali selects. And the value of the game will be $v=|1 - 6| + |5 - 2| + |3 - 4| = 9$.


---

## 2131D (rating 1400)
**Title:** Arboris Contractio
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Kagari is preparing to archive a tree, and she knows the cost of doing so will depend on its diameter$^{\text{∗}}$. To keep the expense down, her goal is to shrink the diameter as much as possible first. She can perform the following operation on the tree:
Choose two vertices $s$ and $t$. Let the sequence of vertices on the simple path$^{\text{†}}$ from $s$ to $t$ be $v_0, v_1, \dots, v_k$, where $v_0 = s$ and $v_k = t$.
Remove all edges along the path. In other words, remove edges $(v_0, v_1), (v_1, v_2), \dots, (v_{k-1}, v_k)$.
Connect vertices $v_1, v_2, \dots, v_k$ directly to $v_0$. In other words, add edges $(v_0, v_1), (v_0, v_2), \dots, (v_0, v_k)$.

It can be shown that the graph is still a tree after the operation.
Help her determine the minimum number of operations required to achieve the minimal diameter.
$^{\text{∗}}$The diameter of a tree is the longest possible distance between any pair of vertices. The distance itself is measured by the number of edges on the unique simple path connecting them.
$^{\text{†}}$A simple path is a path between two vertices in a tree that does not visit any vertex more than once. It can be shown that the simple path between any two vertices is always unique.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the number of the vertices in the tree.
The following $n-1$ lines of each test case describe the tree. Each of the lines contains two integers $u$ and $v$ ($1 \le u, v \le n$, $u \neq v$) that indicate an edge between vertex $u$ and $v$. It is guaranteed that these edges form a tree.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output one integer — the minimum number of operations to minimize the diameter.

Note
In the first test case, the diameter of the original tree is $3$. Kagari can perform an operation on $s = 3$ and $t = 4$. As the figure depicts, the operations includes the following steps:
Remove edges $(3, 1)$, $(1, 2)$ and $(2, 4)$.
Add edges $(3, 1)$, $(3, 2)$ and $(3, 4)$.

[img] After the operation, the diameter reduces to $2$. It can be shown that $2$ is the minimum diameter.
In the second test case, the diameter of the tree is $1$. It can be shown that $1$ is already the minimum, so Kagari can perform no operation.


---

## 2131E (rating 1400)
**Title:** Adjacent XOR
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You're given an array $a$ of length $n$. For each index $i$ such that $1 \le i \lt n$, you can perform the following operation at most once:
Assign $a_i := a_i \oplus a_{i+1}$, where $\oplus$ denotes the bitwise XOR operation. .

You can choose indices and perform the operations in any sequential order.
Given another array $b$ of length $n$, determine if it is possible to transform $a$ to $b$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains one integer $n$ ($2 \le n \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($0 \le a_i \lt 2^{30}$).
The third line of each test case contains $n$ integers $b_1, b_2, \dots, b_n$ ($0 \le b_i \lt 2^{30}$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output "YES" (quotes excluded) if $a$ can be transformed to $b$; otherwise, output "NO". You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

Note
In the first test case, you can perform the operations in the following order:
Choose index $i=3$ and assign $a_3 := a_3 \oplus a_4 = 7$, and $a$ becomes $[1, 2, 7, 4, 5]$.
Choose index $i=4$ and assign $a_4 := a_4 \oplus a_5 = 1$, and $a$ becomes $[1, 2, 7, 1, 5]$.
Choose index $i=1$ and assign $a_1 := a_1 \oplus a_2 = 3$, and $a$ becomes $[3, 2, 7, 1, 5]$.


---

## 2132C2 (rating 1400)
**Title:** The Cunning Seller (hard version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the hard version of the problem. The easy version differs from the hard one in that it requires determining the minimum cost with the least number of deals, while the hard version requires determining the minimum cost with a limited number of deals.
After the cunning seller sold three watermelons instead of one, he decided to increase his profit — namely, he bought even more watermelons. Now he can sell $3^x$ watermelons for $3^{x+1} + x \cdot 3^{x-1}$ coins, where $x$ is a non-negative integer. Such a sale is called a deal.
A calculating buyer came to him, but he has little time, so the buyer can make no more than $k$ deals and plans to buy exactly $n$ watermelons.
The buyer is in a hurry and has therefore turned to you to determine the minimum number of coins he must pay the seller for $n$ watermelons if he makes no more than $k$ deals. If it is impossible to buy exactly $n$ watermelons while making no more than $k$ deals, output $-1$.

Input
The first line contains an integer $t$ $(1 \le t \le 10^4)$ — the number of test cases. The description of each test case follows.
In a single line of each test case, there are two integers $n$ and $k$ $(1 \le n, k \le 10^9)$ — how many watermelons need to be bought and how many deals can be made.

Output
For each test case, output a single integer — the minimum cost of the watermelons or $-1$ if it is impossible to buy the watermelons while meeting all the conditions.

Note
Note that there is no point in buying more watermelons than needed, so we will not consider deals where there are more watermelons than necessary.
Let's consider the costs of the first two deal options:
Deal A: $1$ watermelon — $3$ coins.
Deal B: $3$ watermelons — $10$ coins.
In the first sample, the only way to buy $1$ watermelon is to use Deal A, so the answer is $3$.
In the second sample, you can buy $3$ watermelons either with Deal B for $10$ coins or with three Deal A for $9$ coins, so the answer is $9$.
In the third sample, there are the following options for $3$ deals:
$3$ Deals A — $3$ watermelons.
$2$ Deals A and $1$ Deal B — $5$ watermelons.
$1$ Deal A and $2$ Deals B — $7$ watermelons.
$3$ Deals B — $9$ watermelons.
It can be seen that it is impossible to buy exactly 8 watermelons.


---

## 2133C (rating 1400)
**Title:** The Nether
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem.
Having recently discovered The Nether, Steve has built a network of $n$ nether portals, each at a different location in his world.
Each portal is connected in one direction to some number (possibly zero) of other portals. To avoid getting lost, Steve has carefully built the network of portals so that there is no sequence of jumps through portals that will bring you from a location back to itself; formally, the network forms a directed acyclic graph.
Steve refuses to tell you which portals are connected to which, but he will allow you to ask queries. In each query, you give Steve a set of locations $S = \{s_1, s_2, \ldots, s_k\}$ and a starting location $x \in S$. Steve will figure out the longest path starting at $x$ that only passes through locations in $S$ and tell you the number of locations in it. (If it is impossible to reach any other location in $S$ from $x$, Steve will reply with $1$.)
As you are looking to obtain the achievement "Hot Tourist Destinations", you want to find any path that visits as many locations as possible. Steve is feeling particularly generous and will give you $2 \cdot n$ queries to find it.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The only line of each test case contains a single integer $n$ ($2 \le n \le 500$) — the number of locations.
It is guaranteed that the sum of $n^3$ over all test cases does not exceed $500^3$.

Interaction
The interaction for each test case begins with reading the integer $n$. Then you can make up to $2 \cdot n$ queries.
To make a query, output a line in the following format:
$\texttt{?}\,\,x\,\,k\,\,s_1\,s_2\,\ldots\,s_k$

The jury will return the answer to the query.
When you find a path with maximum length, output a single line in the following format:
$\texttt{!}\,\,k\,\,v_1\,v_2\,\ldots\,v_k$

This denotes starting at portal $v_1$, then jumping to $v_2$, then to $v_3$ and so on, ending at $v_k$.
Note that outputting the answer does not count towards the limit of $2 \cdot n$ queries.
After printing each query do not forget to output the end of line and flush$^{\text{∗}}$ the output. Otherwise, you will get Idleness limit exceeded verdict.
If, at any interaction step, you read $-1$ instead of valid data, your solution must exit immediately. This means that your solution will receive Wrong answer because of an invalid query or any other mistake. Failing to exit can result in an arbitrary verdict because your solution will continue to read from a closed stream.
The interactor is not adaptive. The connections between portals do not change during the interaction.
Hacks
To perform a hack, use the following format:
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 1000$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \leq n \leq 500$) — the number of locations.
Then, output $n$ lines. The $i$-th line should be of the form $k_i\,v_1\,v_2\,\ldots\,v_{k_i}$ ($0 \le k_i \le n - 1$, $1 \le v_j \le n$, $v_j \ne i$), denoting that the portal at location $i$ is connected in one direction (leads to) locations $v_1, v_2, \ldots, v_{k_i}$. The given network must form a directed acyclic graph.
The sum of $n^3$ over all test cases must not exceed $500^3$.
$^{\text{∗}}$To flush, use:
fflush(stdout) or cout.flush() in C++;
sys.stdout.flush() in Python;
see the documentation for other languages.

Note
In the first test case, the network of portals is as follows:
[img] The longest path starting at location $1$ passing only through $\{1, 2, 3, 4\}$ is the path $1 \rightarrow 4 \rightarrow 2$, which has $3$ distinct locations.
The longest path starting at location $3$ passing only through $\{2, 3, 4\}$ is the path $3 \rightarrow 4 \rightarrow 2$, which has $3$ distinct locations.
The longest path starting at location $5$ passing only through $\{1, 5\}$ is the path $5 \rightarrow 1$, which has $2$ distinct locations.
It is impossible to get to any other location in $\{2, 4\}$ starting from $2$, so Steve answers $1$ for that query.

Using the information from these queries, it is possible to determine that a longest path is $5 \rightarrow 1 \rightarrow 4 \rightarrow 2$.In the second test case, the network of portals is as follows:
[img] Neither of the portals is connected to the other, so the longest path is a single location. Note that ! 1 2 would also be a valid answer.


---

## 2151C (rating 1400)
**Title:** Incremental Stay
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Danimal Cannon, Zef - The Lunar Whale
⠀

You are the security guard of a museum.
The main door of the museum is both an entrance and an exit. At most one person can pass through the door every second. There is a sensor that detects when a visitor passes through the door. The sensor cannot determine neither who the visitor is, nor whether he entered or exited the museum. The sensor detected some activity in $2n$ distinct moments of time $a_1, a_2, \ldots, a_{2n}$ (measured in seconds).
For each visitor, his stay time is equal to the exit time minus the entrance time.
Right now the museum is closed (so it has no visitors), and you wonder about the maximum possible total stay time today, i.e., the maximum possible sum of the stay times of all the visitors that entered the museum today. At second $0$, the museum was closed as well.
For security reasons, there is also a limit on the number of people who can stay in the museum simultaneously, but you forgot this limit. For each $k$ from $1$ to $n$, you want to determine the maximum possible total stay time today, assuming that at most $k$ people can stay in the museum simultaneously.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \leq n \leq 2 \cdot 10^5$), indicating that the sensor detected some activity in $2n$ distinct moments of time.
The second line of each test case contains $2n$ integers $a_1, a_2, \ldots, a_{2n}$ ($1 \leq a_1 \lt a_2 \lt \ldots \lt a_{2n} \leq 10^9$) — the seconds when the sensor detected some activity.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print $n$ integers: for each $k$ from $1$ to $n$, print the maximum possible total stay time today, assuming that at most $k$ people can stay in the museum simultaneously.

Note
In the first test case, the sensor detected activity at seconds $32$ and $78$. Recall that $k$ is the maximum number of people who can stay in the museum simultaneously.
If $k$ is $1$, the maximum possible total stay time is $46$, reached if visitor $1$ enters at time $32$ and exits at time $78$.

In the second test case, the sensor detected activity at seconds $4$, $5$, $6$, and $9$.
If $k$ is $1$, the maximum possible total stay time is $4$, reached if visitor $1$ enters at time $4$ and exits at time $5$, and visitor $2$ enters at time $6$ and exits at time $9$.
If $k$ is $2$, the maximum possible total stay time is $6$, reached if visitor $1$ enters at time $4$ and exits at time $9$, and visitor $2$ enters at time $5$ and exits at time $6$.


---

## 2152C (rating 1400)
**Title:** Triple Removal
*time limit: 2 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

Tired of supporting ranged carries, Keria is now creating a data structure problem about supporting range queries.
For an array $b = [b_1, b_2, \ldots, b_m]$ of length $m$ where $b_i=0$ or $b_i=1$, consider the following triple removal operation:
Choose three indices $1 \le i \lt j \lt k \le m$ such that the elements at these positions are identical ($b_i = b_j = b_k$).
Remove these three elements from the array. The cost of this operation is defined as $\min(k-j, j-i)$. After the removal, the remaining parts of the array are concatenated, and their indices are relabeled.

We want to make the array $b$ empty using the triple removal operation. Hence, we define the total cost of an array as the minimum possible sum of the costs of triple removal operations required to make the array empty. If it is impossible to make the array empty, the cost is defined to be $-1$.
Keria wants to test his data structure. For this, you must answer $q$ independent queries. Initially, you are given an array $a = [a_1, a_2, \ldots, a_n]$ of length $n$ where $a_i=0$ or $a_i=1$. For each query, you are given a range $1 \le l \le r \le n$ and must find the cost for the array $[a_l, a_{l+1}, \ldots, a_r]$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $q$ ($1 \le n, q \le 250\,000$) — the length of the array and the number of queries.
The next line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($a_i = 0$ or $a_i=1$) — the elements of the array.
Then $q$ lines follow. The $i$-th of them contains two integers $l_i$ and $r_i$ ($1 \le l_i \le r_i \le n$) — the range of the subarray for the $i$-th query.
It is guaranteed that the sum of $n$ over all test cases does not exceed $250\,000$.
It is guaranteed that the sum of $q$ over all test cases does not exceed $250\,000$.

Output
For each test case, output $q$ lines. The $i$-th line should contain a single integer representing the answer to the $i$-th query.

Note
Explanation of the first test case, first query (1 12):
The subarray is $[0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0]$. There are six $0$s and six $1$s. A possible optimal sequence of operations is:
Remove the three $1$s at indices $3$, $4$, $6$. The cost is $\min(6-4, 4-3) = \min(2, 1) = 1$. The array becomes $[0, 0, 0, 0, 1, 0, 1, 1, 0]$.
Remove the three $0$s at indices $1$, $2$, $3$. The cost is $\min(3-2, 2-1) = \min(1, 1) = 1$. The array becomes $[0, 1, 0, 1, 1, 0]$.
Remove the three $1$s at indices $2$, $4$, $5$. The cost is $\min(5-4, 4-2) = \min(1, 2) = 1$. The array becomes $[0, 0, 0]$.
Remove the three $0$s at indices $1$, $2$, $3$. The cost is $\min(3-2, 2-1) = \min(1, 1) = 1$. The array is now empty.

The total cost is $1+1+1+1=4$.


---

## 2154C1 (rating 1400)
**Title:** No Cost Too Great (Easy Version)
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The difference between the versions is that in this version, $b_i = 1$ for all $i$ ($1 \le i \le n$). You can hack only if you solved all versions of this problem.
You find yourself with two arrays of positive integers $a$ and $b$, both of length $n$. You will perform the following operation any number of times (possibly none):
select an integer $i$ ($1 \le i \le n$) and increase $a_i$ by $1$. This has a cost of $b_i$.

Determine the minimum total cost to make it so that there exists two integers $i, j$ where $1 \le i \lt j \le n$ and $\gcd(a_i, a_j)$$^{\text{∗}}$$ \gt 1$.
$^{\text{∗}}$$\gcd(x, y)$ denotes the greatest common divisor (GCD) of integers $x$ and $y$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each test case contains $n$ integers $a_1,a_2,\ldots,a_n$ ($1 \le a_i \le 2 \cdot 10^5$).
The third line of each test case contains $n$ integers $b_1,b_2,\ldots,b_n$ ($\color{red}{b_i = 1}$).
The sum of $n$ across all test cases does not exceed $2 \cdot 10^5$.

Output
For each testcase, output the minimum cost.

Note
In the first test case, we can do the following: $[\color{red}1, 1] \xrightarrow{x = 1} [2, \color{red}1] \xrightarrow{x = 2} [2, 2]$. Now $\gcd(a_1, a_2) = \gcd(2, 2) = 2$ and so $\gcd(a_1, a_2) \gt 1$. It can be proven that this is the minimum cost required.
In the second test case, it is already true that $\gcd(a_1, a_2) = 4$ and so $\gcd(a_1, a_2) \gt 1$. So no operations are required.


---

## 2156C (rating 1400)
**Title:** Maximum GCD on Whiteboard
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given an integer $k$ and $n$ positive integers $a_1, a_2, \ldots, a_n$ written on a whiteboard, where $1\le a_i\le \boldsymbol{n}$. You may perform the following operations:
Erase: Choose an integer from the whiteboard and erase it. This operation can be performed at most $k$ times.
Split: Choose an integer $x\ge 3$ from the whiteboard. Split it into three positive integers $x_1$, $x_2$, and $x_3$ such that $x_1 + x_2 + x_3 = x$, and $1\le x_1\le x_2\le x_3$. Then, erase $x$ from the whiteboard and write two new integers $x_1$ and $x_3$ on the whiteboard. Note that $x_2$ is discarded and not written on the whiteboard. This operation may be performed any number of times.

The beauty of a collection of integers $b$ is defined as the greatest common divisor of all the elements in $b$. Formally, it is the largest integer $d$ such that $d$ divides $x$ for every $x$ that is an element of $b$.
Your task is to determine the maximum possible beauty of the integers on the whiteboard after performing at most $k$ Erase operations and any number of Split operations.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1\le n \le 2 \cdot 10^5$, $0 \le k \le n - 1$) — the number of integers on the whiteboard, and the maximum number of Erase operations allowed.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le \boldsymbol{n}$) — the integers initially written on the whiteboard.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer representing the maximum beauty of the elements written on the whiteboard after performing the operations.

Note
In the first test case, you may perform the following sequence of operations:
Erase $7$. The whiteboard now contains the integers $[4,9,6,8,2,6,8,2]$.
Split $9$ into three integers $2$, $3$, and $4$. $9$ is erased from the whiteboard, and two new integers $2$ and $4$ are written. The whiteboard now contains the integers $[4,\underline{2,4},6,8,2,6,8,2]$.
Split $8$ into three integers $2$, $2$, and $4$. $8$ is erased from the whiteboard, and two new integers $2$ and $4$ are written. The whiteboard now contains the integers $[4,2,4,6,\underline{2,4},2,6,8,2]$ (It does not matter which $8$ Split is performed on as the ordering in the array does not matter).

The beauty of the integers on the whiteboard after the operations is $2$ as it is the largest number that divides all the integers on the whiteboard ($2$, $4$, $6$, and $8$). Note that the last operation is unnecessary — the beauty of the integers on the whiteboard after the second operation is already $2$.
In the second test case, note that the Erase operation can only remove one occurrence of an integer, even if duplicates exist. Here, we are only able to erase one copy of $7$, so there will still be one remaining $7$ on the whiteboard. Hence, we are unable to perform the same sequence of operations as in the first test case.
In the third test case, we can erase integers $1$, $1$, $2$, $3$, and $4$, leaving only $[5, 5]$ on the whiteboard. Since both numbers are $5$, their greatest common divisor is $5$, and the maximum beauty is $5$.


---

## 2157C (rating 1400)
**Title:** Meximum Array 2
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Ferus Melek - Brute Force
⠀

You are given three positive integers $n$, $k$, and $q$. You are also given $q$ tuples $(c, l, r)$, with $1 \leq c \leq 2$ and $1 \leq l \leq r \leq n$.
An array $a_1, a_2, \ldots, a_n$ is meximum if $0 \leq a_i \leq 10^9$ for each $i$ in $[1, n]$, and for each given tuple $(c, l, r)$,
if $c = 1$, then $\min(a_l, a_{l+1}, \ldots, a_r) = k$;
if $c = 2$, then $\operatorname{MEX}$$^{\text{∗}}$$(a_l, a_{l+1}, \ldots, a_r) = k$.

Note that the parameter $k$ is the same for all the conditions.
Find a meximum array $a_1, a_2, \ldots, a_n$ of length $n$. The input is generated in such a way that a valid array always exists. If there are multiple possible arrays, you can print any one of them.
$^{\text{∗}}$The minimum excluded (MEX) of a collection of integers $a_1, a_2, \ldots, a_k$ is defined as the smallest non-negative integer $x$ which does not occur in the collection $a$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 500$). The description of the test cases follows.
The first line of each test case contains three integers $n$, $k$, $q$ ($1 \leq k \leq n \leq 100$, $1 \leq q \leq 100$) — the length of the array $a_1, a_2, \ldots, a_n$, the result of the $\min$ and $\operatorname{MEX}$ calculations described by the tuples, and the number of tuples.
Then, $q$ lines follow. The $i$-th line contains a tuple $(c, l, r)$, which gives a constraint to $a_l, a_{l+1}, \ldots, a_r$ according to the statement.
It is guaranteed that there exists a valid array corresponding to the given input.
Note that there are no constraints on the sum of $n$, $k$, or $q$ over all test cases.

Output
For each test case, print a single line containing a meximum array $a_1, a_2, \ldots, a_n$.

Note
In the first test case, you have to build a meximum array with $n = 6$, $k = 2$ and with $q = 2$ constraints given by tuples.
tuple $(1, 1, 3)$: $\min(a_1, a_2, a_3)$ must be $2$;
tuple $(2, 2, 6)$: $\operatorname{MEX}(a_2, a_3, a_4, a_5, a_6)$ must be $2$.

A possible array that satisfies all these constraints, and has elements $0 \leq a_i \leq 10^9$, is $[2, 5, 4, 3, 0, 1]$.
In the second test case, you have to build a meximum array with $n = 3$, $k = 3$ and with $q = 1$ constraint given by a tuple.
tuple $(2, 1, 3)$: $\operatorname{MEX}(a_1, a_2, a_3)$ must be $3$.

A possible array that satisfies this constraint, and has elements $0 \leq a_i \leq 10^9$, is $[2, 0, 1]$.


---

## 2158C (rating 1400)
**Title:** Annoying Game
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are given two integer arrays $a$ and $b$, both of length $n$, and a total number of turns $k$.
Alice and Bob play a game by taking turns modifying array $a$. Alice goes first. The game lasts for exactly $k$ turns.
On their turn, a player must choose an index $i$ ($1 \leq i \leq n$) and perform one of the following operations:
Add: Increase $a_i$ by $b_i$, i.e., set $a_i := a_i + b_i$.
Subtract: Decrease $a_i$ by $b_i$, i.e., set $a_i := a_i - b_i$.

After the $k$-th turn is complete, the final score is calculated as the maximum non-empty subarray sum of the modified array $a$. Alice's goal is to maximize the final score, while Bob's goal is to minimize the final score.
Assuming both players play optimally to achieve their respective goals, determine the final score.
The maximum non-empty subarray sum of $a$ is defined as $\max_{1 \leq i \leq j \leq n} S(i, j)$, where $S(i, j) = a_i + a_{i+1} + \cdots + a_j$. Note that empty subarrays are not considered.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 2\cdot 10^5$, $1 \le k \le 2\cdot 10^5$) — the length of the arrays and the total number of turns.
The second line contains $n$ integers $a_1,a_2,\ldots,a_{n}$ ($-10^9 \le a_i \le 10^9$) — the elements of array $a$.
The third line contains $n$ integers $b_1,b_2,\ldots,b_{n}$ ($0 \le b_i \le 10^9$) — the elements of array $b$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, print a single integer — the final score after $k$ turns, assuming both players play optimally.

Note
For the first test case:
Any move can't change the array $a$ because all elements in $b$ are zero.
The maximum non-empty subarray sum of this final array is $3 + (-1) + 9 = 11$.

For the second test case, one of the possible optimal sequences of moves is:
Alice adds $b_3=1$ to $a_3$. Array $a$ becomes $[10, 10, 11, 10]$.
Bob subtracts $b_1=1$ from $a_1$. Array $a$ becomes $[9, 10, 11, 10]$.
Alice adds $b_3=1$ to $a_3$. Array $a$ becomes $[9, 10, 12, 10]$.
Bob subtracts $b_1=1$ from $a_1$. Array $a$ becomes $[8, 10, 12, 10]$.
Alice adds $b_4=1$ to $a_4$. Array $a$ becomes $[8, 10, 12, 11]$.
The maximum non-empty subarray sum of this final array is $8+10+12+11 = 41$.

For the third test case, one of the possible optimal sequences of moves is:
Alice adds $b_2=11$ to $a_2$. Array $a$ becomes $[2, 4, 3]$.
The maximum non-empty subarray sum of this final array is $2 + 4 + 3 = 9$.

For the fourth test case, one of the possible optimal sequences of moves is:
Alice adds $b_2=11$ to $a_2$. Array $a$ becomes $[2, 4, 3]$.
Bob subtracts $b_2=11$ from $a_2$. Array $a$ becomes $[2, -7, 3]$.
The maximum non-empty subarray sum of this final array is $3$.


---

## 2162D (rating 1400)
**Title:** Beautiful Permutation
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem.
There is a permutation$^{\text{∗}}$ $p$ of length $n$.
Someone secretly chose two integers $l, r$ ($1 \le l \le r \le n$) and modified the permutation in the following way:
For every index $i$ such that $l \le i \le r$, set $p_i := p_i + 1$.

Let $a$ denote the resulting array obtained by modifying the permutation.
You are given an integer $n$ denoting the length of the permutation $p$.
In one query, you are allowed to choose two integers $l, r$ ($1 \le l \le r \le n$) and ask for the sum of the subarray either of the original permutation $p[l \dots r]$ or of the modified array $a[l \dots r]$. The answer to such a query will be the corresponding integer sum.
Your task is to find the pair $(l, r)$ that was chosen to obtain $a$ in no more than $\bf{40}$ queries.
$^{\text{∗}}$A permutation of length $n$ is an array consisting of $n$ distinct integers from $1$ to $n$ in any order. For example, $[2,3,1,5,4]$ is a permutation, but $[1,2,2]$ is not a permutation (the number $2$ appears twice in the array), and $[1,3,4]$ is also not a permutation ($n=3$, but the array contains $4$).

Input
The first line of input contains a single integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case contains a single integer $n$ ($1 \le n \le 2\cdot10^4$) — the length of the permutation.
It is guaranteed that the sum of $n$ over all the test cases does not exceed $2\cdot10^4$.

Interaction
The interaction for each test case begins by reading the integer $n$.
You can ask two types of queries.
Print "$ \texttt{1 l r} $" ($1 \le l \le r \le n$).In response, you should read a line containing a single integer $x$ — the sum of the subarray of the original permutation. (Formally, $x = p_l + p_{l + 1} + \dots + p_r$).

Print "$ \texttt{2 l r} $" ($1 \le l \le r \le n$).In response, you should read a line containing a single integer $y$ — the sum of the subarray of the modified array. (Formally, $y = a_l + a_{l + 1} + \dots + a_r$).

The permutation $p$ and the chosen integers $l$, $r$ are fixed beforehand and can't be changed during the time of interaction.
You can output the final answer by printing "$ \texttt{! l r} $", where $l$, $r$ denote the integers that were chosen to obtain $a$. After printing the answer, your program should proceed to the next test case or terminate if there are no more.
You can ask no more than $40$ queries per testcase. Printing the answer doesn't count as a query. If your program performs more than $40$ queries for one test case or makes an invalid query, you may receive a Wrong Answer verdict.
After printing a query, do not forget to output the end of line and flush$^{\text{∗}}$ the output. Otherwise, you will get Idleness limit exceeded.
Hacks
To make a hack, use the following test format.
The first line should contain a single integer $t$ $(1 \le t \le 10^4)$ — the number of testcases.
The first line of each test case should contain a single integer $n$ ($1 \le n \le 2\cdot10^4$) — the length of the permutation $p$.
The second line of each test case should contain $n$ integers $p_i$ ($1 \le p_i \le n$) — denoting the permutation $p$.
The third line of each test case should contain two space-separated integers $l$, $r$ ($1 \le l \le r \le n$) — the chosen integers.
For example, the following is the hack format of the example test:
2
3
3 1 2
2 2
4
2 1 3 4
2 4
$^{\text{∗}}$To flush, use:
fflush(stdout) or cout.flush() in C++;
System.out.flush() in Java;
flush(output) in Pascal;
stdout.flush() in Python;
see documentation for other languages

Note
For the first testcase, $p = [3, 1, 2]$ and $l = 2$, $r = 2$. Hence, the modified array $a$ will be equal to $[3, 2, 2]$.
So, querying "$\texttt{1 1 2}$" gives $p_1 + p_2 = 3 + 1 = 4$. And querying "$\texttt{2 1 2}$" gives $a_1 + a_2 = 3 + 2 = 5$.
For the second testcase, $p = [2, 1, 3, 4]$ and $l = 2$, $r = 4$.
Note that the queries shown in the sample test are only for demonstration purposes, and they may not correspond to any optimal solution.


---

## 2164C (rating 1400)
**Title:** Dungeon
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

You are now in a dungeon with $n$ swords, facing $m$ monsters.
The damage of the $i$-th sword is $a_i$, and the life value of the $i$-th monster is $b_i$. A sword with damage $x$ can kill a monster with life value $y$ if and only if $x \ge y$.
After killing the $i$-th monster with a sword of damage $x$, this sword disappears. Then, if $c_i \gt 0$, you will obtain a new sword with damage $\max(x, c_i)$; otherwise, you gain nothing.
Now you want to know the maximum number of monsters you can kill. Note that you can kill each monster at most once.

Input
Each test contains multiple test cases. The first line contains the number of test cases $T$ ($1 \le T \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $m$ ($1 \le n,m \le 2 \cdot 10^5$).
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9)$.
The third line of each test case contains $m$ integers $b_1, b_2, \ldots, b_m$ ($1 \le b_i \le 10^9)$.
The fourth line of each test case contains $m$ integers $c_1, c_2, \ldots, c_m$ ($0 \le c_i \le 10^9)$.
It is guaranteed that the sum of $n$ and $m$ over all test cases does not exceed $2 \cdot 10^5$, respectively.

Output
For each test case output one integer — the maximum number of monsters you can kill.

Note
Visualizer link
In the first test case, you can first kill monster #1 using sword #1, and obtain a new sword with damage $\max(2,3)=3$. You can then use this sword to kill monster #2.
In the second test case, you can't obtain any new swords because all $c_i=0$, so you can only kill monster #1 and #2 with your two existing swords.


---

## 2171C2 (rating 1400)
**Title:** Renako Amaori and XOR Game (hard version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yup. I couldn't do this any longer. No. Freaking. Way.
— Renako Amaori

This is the hard version of the problem. The only difference between the easy and hard versions is that in the hard version, $a_i, b_i \leq 10^6$.
Renako is stuck between a rock and a hard place... and by that, of course, I mean Ajisai and Mai! Both of them want to hang out with her, and she just can't decide! So Ajisai and Mai have decided to play the XOR game.
Ajisai and Mai are given arrays $a$ and $b$ of length $n$ ($0\leq a_i, b_i\leq {\color{red}{10^6}}$). They will play a game that lasts for $n$ turns, where Ajisai moves on odd-numbered turns and Mai moves on even-numbered turns. On the $i$-th turn, the player to move may choose to swap $a_i$ and $b_i$, or pass.
Note that if a swap occurs, the index that is being swapped must match the turn number. For example, on the first turn, Ajisai may choose to swap $a_1$ and $b_1$, or pass. On the second turn, Mai may choose to swap $a_2$ and $b_2$, or pass. This continues for $n$ turns. Thus, only Ajisai can swap odd indices, and only Mai can swap even indices.
At the end of the game, Ajisai achieves a score of $a_1 \oplus a_2 \oplus \dots \oplus a_n$, and Mai achieves a score of $b_1 \oplus b_2 \oplus \dots \oplus b_n$$^{\text{∗}}$. The player with the higher score wins. If the players have the same score, the game ends in a tie.
Determine the outcome of the game with optimal play. More formally, one player is considered to win with optimal play if there exists a strategy for them such that they always win, regardless of their opponent's choices. The game is considered a tie with optimal play if neither player has such a strategy.
$^{\text{∗}}$$\oplus$ denotes the bitwise XOR operation

Input
The first line contains a single integer $t$ ($1\leq t\leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($1\leq n\leq 2\cdot 10^5$).
The second line of each test case contains $n$ integers, $a_1, a_2, \dots, a_n$ ($0\leq a_i\leq 10^6$).
The third line of each test case contains $n$ integers, $b_1, b_2, \dots, b_n$ ($0\leq b_i\leq 10^6$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output on a single line "Ajisai" if Ajisai wins with optimal play, "Mai" if Mai wins with optimal play, or "Tie" if the game ends in a tie with optimal play.
You may output the answer in any case (upper or lower). For example, the strings "mAi", "mai", "MAI", and "maI" will be recognized as "Mai".

Note
In the first example, one way the game might play out is as follows:
On turn 1, Ajisai chooses to swap $a_1$ and $b_1$. Now the arrays are $a = [3, 4, 6, 1]$ and $b = [1, 2, 3, 7]$.
On turn 2, Mai chooses to swap $a_2$ and $b_2$. Now the arrays are $a = [3, 2, 6, 1]$ and $b = [1, 4, 3, 7]$.
On turn 3, Ajisai chooses to pass.
On turn 4, Mai chooses to swap $a_4$ and $b_4$. Now the arrays are $a = [3, 2, 6, 7]$ and $b = [1, 4, 3, 1]$.
Now, Ajisai's final score is $3\oplus 2\oplus 6\oplus 7 = 0$ and Mai's final score is $1\oplus 4\oplus 3\oplus 1 = 7$. Therefore, Mai wins the game.
It is not guaranteed that the above description is representative of optimal play.
For additional examples, see the examples of the easy version.


---

## 2171D (rating 1400)
**Title:** Rae Taylor and Trees (easy version)
*time limit: 3 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

"To think a commoner would even fathom sitting next to me. Know your place!"
— Claire François

This is the easy version of the problem. The only difference between the easy and hard versions is that the hard version asks you to construct an example of a satisfactory tree.
As an Earth mage, Rae has mastered the spell of growing trees! But Manaria brags that she can grow a more impressive species of trees. Rae remembers that the most rare type of tree can be grown using a formula represented by a certain permutation — please help her construct it!
You are given a permutation$^{\text{∗}}$ $p$ of length $n$.
Determine if there exists an undirected tree with $n$ vertices labeled $1, 2, \dots, n$, satisfying the following condition:
Let $u$ and $v$ ($1\leq {\color{red}{u \lt v}} \leq n$) be any two vertices connected by an edge. Then $u$ appears before $v$ in $p$.

$^{\text{∗}}$A permutation of length $n$ is an array that contains every integer from $1$ to $n$ exactly once, in any order.

Input
The first line contains a single integer $t$ ($1 \leq t \leq 10^4$) — the number of test cases.
The first line of each test case contains a single integer $n$ ($2\leq n\leq 2\cdot 10^5$).
The second line of each test case contains $n$ integers, $p_1, p_2, \dots, p_n$ ($1\leq p_i\leq n$). It is guaranteed that all $p_i$ are distinct.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case, output on a single line "Yes" if there exists a tree satisfying the given condition, and "No" otherwise.
You may output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "YES", and "yeS" will be recognized as "Yes".

Note
In the first example, we can construct the tree with the following edges:
$\{3, 1\}$,
$\{4, 1\}$,
$\{6, 5\}$,
$\{6, 2\}$,
$\{6, 1\}$.

Then we have that
$1 \lt 3$, and $1$ appears before $3$ in $p$,
$1 \lt 4$, and $1$ appears before $4$ in $p$,
$5 \lt 6$, and $5$ appears before $6$ in $p$,
$2 \lt 6$, and $2$ appears before $6$ in $p$,
$1 \lt 6$, and $1$ appears before $6$ in $p$.

In the second example, it can be shown that there does not exist a tree satisfying the given constraints.


---

## 2173C (rating 1400)
**Title:** Kanade's Perfect Multiples
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

We've carved those memories into ourselves... No matter how hard they were, they're the lives we carried out!
— Angel Beats!

In the afterlife school, Kanade studies a peculiar number game.
She gives you two integers $n$ and $k$, as well as an array $a$ consisting of $n$ integers, where $1 \le a_i \le k$ holds.
For an integer set $B = \{b_1, b_2, \ldots, b_m\}$ where $1\le b_i\le k$, we call it complete if and only if both of the following hold:
For each $1\le i\le n$, at least one divisor of $a_i$ is contained in $B$;
For each $1\le j\le m$, all positive multiples of $b_j$ which are less than or equal to $k$ appear in the array $a$ at least once.

You have to find a complete set $B$ with minimum possible size, or determine that no such set exists.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1\le n\le 2\cdot 10^5$, $1\le k\le 10^9$) — the length of $a$ and the upper bound of elements of $a$.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1\le a_i\le k$) — the elements of $a$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2\cdot 10^5$.

Output
For each test case:
If no complete set $B$ exists, print a single integer $-1$ in the only line of output.
Otherwise: First print a single integer $m$ ($1\le m\le n$) in the first line of output — the size of $B$. Note that you have to minimize the size of $B$.
Then output $m$ integers $b_1, b_2, \ldots, b_m$ ($1 \le b_i \le k$) in the second line — the set you constructed.

If there are multiple answers, you may print any of them.

Note
In the first test case, $B=\{2,3\}$ works. For $b=2$, all multiples $\{2,4,6\}$ (up to $k=6$) appear in $a$; for $b=3$, multiples $\{3,6\}$ appear. Every $a_i$ is divisible by $2$ or $3$. No single $b$ can satisfy both conditions, so $m=2$ is minimal.
In the second test case, $B=\{1\}$ satisfies both rules since every number is divisible by $1$ and all multiples of $1$ up to $k$ appear.


---

## 2181B (rating 1400)
**Title:** Battle of Arrays
*time limit: 3 seconds | memory limit: 1024 megabytes | input: standard input | output: standard output*

Alice and Bob play a turn-based game. Initially, Alice has an array $a$ of $n$ positive integers, and Bob has an array $b$ of $m$ positive integers. The players take turns, with Alice moving first.
On a player's turn, they must choose one element $x$ from their own array and the maximal element $y$ from their opponent's array. Then they perform the following operation:
If $y \leq x$: the element $y$ is destroyed (removed from the opponent's array).
If $y \gt x$: the element $y$ is decreased by $x$ (the value of $y$ becomes $y - x$).

A player wins if, after their move, the opponent's array becomes empty.
Assuming both players play optimally, determine the winner.

Input
Each input contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^5$).
The first line of each test case contains two integers $n$ and $m$ ($1 \le n,m \le 10^5$) — the sizes of Alice's and Bob's arrays respectively.
The second line contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — Alice's array.
The third line contains $m$ integers $b_1, b_2, \ldots, b_m$ ($1 \le b_i \le 10^9$) — Bob's array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$ and the sum of $m$ over all test cases does not exceed $10^5$.

Output
For each test case, print the name of the winner of the game if both players follow the optimal strategy: "Alice" or "Bob".

Note
In the first test Alice moves and decreases Bob's element by $70$, so it becomes $20$. Then Bob moves and decreases Alice's element by $20$, so it becomes $50$. Finally, Alice moves, destroys Bob's element, and wins.


---

## 2190B1 (rating 1400)
**Title:** Sub-RBS (Easy Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. The difference between the versions is that in this version, you only need to evaluate for whole string $s$, $s$ is regular, and the constraints on $n$ are higher.
We say that a bracket sequence $a$ is better than a bracket sequence $b$ if one of the following holds:
$b$ is a prefix of $a$, but $a \ne b$; or
let $i$ be the first position (if it exists) where $a_i \neq b_i$, then $\color{red}{a_i = \texttt{(}}$ and $\color{red}{b_i = \texttt{)}}$.

You are given a regular bracket sequence$^{\text{∗}}$ $s$ of even length $n$.
Among all non-empty subsequences $^{\text{†}}$ $t$ of $s$ that are regular bracket sequences, find the maximum possible length of $t$ such that $t$ is better than $s$. If no such $t$ exists, report it.
$^{\text{∗}}$A regular bracket sequence is a bracket sequence that can be transformed into a correct arithmetic expression by inserting the characters $\texttt{1}$ and $\texttt{+}$ between the original characters of the sequence. For example:
bracket sequences $\texttt{()()}$ and $\texttt{(())}$ are regular (the resulting expressions are $\texttt{(1)+(1)}$ and $\texttt{((1+1)+1)}$);
bracket sequences $\texttt{)(}$, $\texttt{(}$, and $\texttt{)}$ are not.

$^{\text{†}}$A sequence $a$ is a subsequence of a sequence $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) element from arbitrary positions.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($2 \le n \le 2 \cdot 10^5$, $n$ is even) — the length of the string $s$.
The second line of each test case contains a sequence $s$ of length $n$ consisting only of characters $\texttt{(}$ and $\texttt{)}$.
It is guaranteed that the given sequence $s$ is a regular bracket sequence.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum possible length of a non-empty subsequence $t$ of $s$ that is a regular bracket sequence and is better than $s$. If no such $t$ exists, print $-1$.

Note
In the first example, the only non-empty regular bracket subsequence of $s$ is $t = s = \texttt{()}$. Since $t$ is not better than $s$, we output $-1$.
In the second example, we can choose $t = \texttt{((()))}$. The first index where $t$ and $s$ differ is $i = 3$. Since $t_3 = \texttt{(}$ and $s_3 = \texttt{)}$, $t$ is better than $s$. We cannot choose a longer subsequence because the only longer regular bracket subsequence is $s$ itself, which is not better than $s$. Thus, we output $6$.


---

## 2199B (rating 1400)
**Title:** Two Towers
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You have two towers made of blocks, standing next to each other. Initially, the height of the first tower is $a$, and the height of the second tower is $b$.
In one action, you can:
take one block and place it on one of the towers, increasing its height by $1$;
or take two blocks and place one on each tower, increasing both heights by $1$. However, this can only be done if their heights are equal.

Your goal is to make the height of the first tower equal to $c$, and the height of the second tower equal to $d$. What is the minimum number of actions you need to perform?

Input
The first line contains one integer $t$ ($1 \le t \le 10^4$) — the number of test cases.
Each test case consists of one line containing $4$ integers $a, b, c, d$ ($1 \le a \le c \le 10^8$; $1 \le b \le d \le 10^8$).

Output
For each test case, output one integer — the minimum number of actions that you have to perform.

Note
In the first example, you can first place a block on the first tower, making the heights of both towers equal to $2$. Then, you can place one block on each tower, raising their heights to $3$. After that, you can place two blocks on the second tower, increasing its height to $5$. Thus, in $4$ moves, you can make the height of the first tower equal to $3$ and the second tower equal to $5$.


---

## 2204D (rating 1400)
**Title:** Alternating Path
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

You are given an undirected graph with $n$ vertices and $m$ edges. The vertices are numbered from $1$ to $n$. The graph contains no self-loops or multiple edges.
Your task is to make a graph directed by choosing a direction for each edge. After directing the edges, call a sequence of vertices $v_1, v_2, \dots, v_k$, where $k$ can be arbitrarily large and any vertex can be repeated any number of times, an alternating path if:
the edge $(v_1, v_2)$ is directed from $v_1$ to $v_2$;
the edge $(v_2, v_3)$ is directed from $v_3$ to $v_2$;
the edge $(v_3, v_4)$ is directed from $v_3$ to $v_4$;
the edge $(v_4, v_5)$ is directed from $v_5$ to $v_4$;
and so on.

Call a vertex $v$ beautiful if all paths (not necessarily simple) in the original graph that start at vertex $v$ are alternating in the resulting directed graph.
What is the maximum number of vertices that can be made beautiful after directing the edges?

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line contains two integers $n$ and $m$ ($1 \le n \le 2 \cdot 10^5$; $0 \le m \le 2 \cdot 10^5$) — the number of vertices and edges in the graph, respectively.
Each of the following $m$ lines contains two integers $v$ and $u$ ($1 \le v, u \le n$) — the description of the edges of the graph.
Additional constraints on the input:
The given graph contains no self-loops or multiple edges;
The sum of $n$ over all test cases does not exceed $2 \cdot 10^5$;
The sum of $m$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, print a single integer — the maximum number of vertices that can be made beautiful after directing the edges.


---

## 2209C (rating 1400)
**Title:** Find the Zero
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is an interactive problem.
You are given an integer $n$. There is a hidden array $a$ of length $2n$. Each integer from $1$ to $n$ appears exactly once in $a$. The rest of the elements are all $0$.
You can make the following type of query:
Choose two integers $i$ and $j$ ($1 \le i,j \le 2n$, $i \ne j$). The judge will respond with $1$ if $a_i=a_j$, and will respond with $0$ otherwise.

Find any integer $k$ ($1 \le k \le 2n$) such that $a_k=0$ in no more than $n+1$ queries. Note that the interactor is adaptive, which means that the hidden array $a$ may change depending on your queries but will not contradict previous queries.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$). The description of the test cases follows.
The first line of each test case contains an integer $n$ ($2 \le n \le 10^4$). The length of the hidden array $a$ will be $2n$.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^4$.

Interaction
To make a query, output a line in the following format:
$\texttt{?}\;i\;j$ ($1 \le i,j \le 2n$, $i \ne j$)

As a response to the query, you will get:
$1$ if $a_i=a_j$;
$0$ if $a_i \ne a_j$;
$-1$ if you made an invalid query or if you exceed the limit of $n+1$ queries.

To report the answer, output a line in the following format:
$\texttt{!}\;k$ ($1 \le k \le 2n$)

After this, proceed to the next test case or terminate if this is the last test case.
Note that reporting the answer does not count towards the $n+1$ queries.
The interactor is adaptive. This means that the hidden array $a$ may change depending on your queries but will not contradict previous queries.
After printing each query do not forget to output the end of line and flush$^{\text{∗}}$ the output. Otherwise, you will get Idleness limit exceeded verdict. If, at any interaction step, you read $-1$ instead of valid data, your solution must exit immediately. This means that your solution will receive Wrong answer because of an invalid query or any other mistake. Failing to exit can result in an arbitrary verdict because your solution will continue to read from a closed stream.
For this problem, hacks are disabled.
$^{\text{∗}}$To flush, use:
fflush(stdout) or cout.flush() in C++;
sys.stdout.flush() in Python;
see the documentation for other languages.

Note
In the first example test case, the hidden array $a$ is $[0,1,0,2]$:
In the first query, $(i,j)=(1,2)$. Since $a_1=0$, $a_2=1$, $a_1 \ne a_2$, the judge responds with $0$.
In the second query, $(i,j)=(3,1)$. Since $a_3=0$, $a_1=0$, $a_3 = a_1$, the judge responds with $1$.
The program reports $k=3$ as an answer. Since $a_3=0$, the answer is correct.

In the second example test case, the hidden array $a$ is $[3,2,0,1,0,0]$:
In the first query, $(i,j)=(5,6)$. Since $a_5=0$, $a_6=0$, $a_5 = a_6$, the judge responds with $1$.
In the second query, $(i,j)=(2,4)$. Since $a_2=2$, $a_4=1$, $a_2 \ne a_4$, the judge responds with $0$.
In the third query, $(i,j)=(1,3)$. Since $a_1=3$, $a_3=0$, $a_1 \ne a_3$, the judge responds with $0$.
The program reports $k=6$ as an answer. Since $a_6=0$, the answer is correct.


---

## 2219A (rating 1400)
**Title:** Grid L
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Roger has $p$ unit-length segments and $q$ L-shaped pieces, each formed by joining two unit-length segments at a right angle.
[img] He wants to use all of these pieces, with no piece left unused, to form a grid of dimensions $n \times m$.
Given $p$ and $q$, determine whether there exist positive integers $n$ and $m$ such that an $n \times m$ grid can be formed using exactly $p$ unit-length segments and $q$ L-shaped pieces, possibly rotating them, and provide any valid $n$ and $m$.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 100$). The description of the test cases follows.
The first line of each test case contains two integers $p$ and $q$ ($1 \le p, q \le 10^8$).

Output
For each test case, print any valid $n$ and $m$ such that it's possible to construct $n \times m$ using all pieces. If there are no such $n$ and $m$, print $-1$.

Note
Here are the constructions for examples 2, 3, and 4. We use a different color for different L-shaped pieces, black for all unit-length segments.
[img]


---

## 2227E (rating 1400)
**Title:** It All Went Sideways
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

Yousef has $n$ columns of cubes standing side by side. The $i$-th column contains $a_i$ identical unit cubes stacked vertically. Initially gravity pulls cubes downwards, so every column $i$ contains exactly $a_i$ cubes at heights $1, 2, \dots, a_i$.
Suddenly, gravity shifts to the right. Each cube slides horizontally as far to the right as possible. A cube cannot pass through or overlap other cubes, and it must remain at its original height. The final configuration is uniquely determined by the initial heights.
[img] Before and after applying rightward gravity. Before the gravity shift, Yousef may perform at most one operation: choose an index $i$ and decrease $a_i$ by $1$ (i.e. remove one cube from that column). He may also choose to do nothing.
A cube is said to move if its column index after the gravity shift is different from its original column index.
Find the maximum possible number of cubes that will move after the gravity shift, assuming Yousef applies the single decrease optimally (or chooses not to apply it).

Input
The first line contains an integer $t$ ($1 \le t \le 10^4$) — the number of test cases. The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 2 \cdot 10^5$) — the length of the array.
The second line of each test case contains $n$ integers $a_1, a_2, \dots, a_n$ ($1 \le a_i \le n$) — the elements of the array.
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each test case, output a single integer — the maximum possible number of cubes that will move after the gravity shift, assuming Yousef applies the single decrease optimally (or chooses not to apply it).

Note
In the first test case, it is optimal to perform the operation on index $5$, making the array $a = [1, 2, 3, 2, 0]$. After the gravity shift, every remaining cube will move. The answer is $1+2+3+2 = 8$. It can be proven that a greater answer does not exist.
In the second test case, we can perform the operation on index $6$, making the array $a = [5, 4, 1, 1, 1, 0, 3]$. After the gravity shift, $5+4+1+1+1 = 12$ cubes will move. Note that the cubes at index $7$ do not move, since they are already at the rightmost end of the array.
In the third test case, there is no way to make any cube move.


---

## 2229C2 (rating 1400)
**Title:** We Be Flipping (Hard Version)
*time limit: 2 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the hard version of the problem. The difference between the versions is that in this version, you must maximise the sum. You can hack only if you solved all versions of this problem.
You have an array $a$ of length $n$ which consists of non-zero (but possibly negative) integers. You will perform the following operation at most $n$ times (possibly none):
select an index $i$ ($1 \le i \le n$) such that $a_i \gt 0$
then for each $j$ where $1 \le j \le i$ do $a_j := -a_j$.

Output a valid sequence of operations of length at most $n$ which $\color{red}{\text{maximises}}$ the sum of $a$ at the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each testcase contains an integer $n$ ($2 \le n \le 2 \cdot 10^5$) — the length of the array $a$.
The second line of each testcase contains $n$ integers $a_1,a_2,\ldots,a_n$ ($-10^9 \le a_i \le 10^9, a_i \ne 0$).
It is guaranteed that the sum of $n$ over all test cases does not exceed $2 \cdot 10^5$.

Output
For each testcase, output a single integer $k$ ($0 \le k \le n$) — the number of operations you will perform.
Now output $k$ integers $b_1,\ldots,b_k$ where $b_i$ is the index you perform the $i$th operation on.
After performing the operations the sum of $a$ should be maximal.

Note
In the first testcase, no operations are possible.
In the second testcase, the sum is already maximal.
In the third testcase, operations are made as follows:
$[1, -3, 2, -1, 10] \xrightarrow{i = 1} [\color{red}{-1}, -3, 2, -1, 10]$
$[-1, -3, 2, -1, 10] \xrightarrow{i = 3} [\color{red}{1, 3, -2}, -1, 10]$

This has sum $11$, which can be proven to be maximal.


---

## 2231C (rating 1400)
**Title:** Chipmunk Theo and Equality
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

While exploring the depths of the Internet, Theodore the chipmunk found a very interesting sequence of positive integers and decided to play with it.
In one operation, he chooses an element of the sequence and performs the following action:
If the chosen element is even, he divides it by 2.
If the chosen element is odd, he increases it by 1.

Theo really loves equality, so he wants to make all numbers in the sequence equal (otherwise, some numbers might feel offended). Since he needs to plan his lunch time, help him determine the minimum number of operations required to make all numbers equal.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^4$). The description of the test cases follows.
The first line of each test case contains a single integer $n$ ($1 \le n \le 10^5$) — the length of the sequence.
The second line of each test case contains $n$ integers $a_1, a_2, \ldots, a_n$ ($1 \le a_i \le 10^9$) — the elements of the sequence.
It is guaranteed that the sum of $n$ over all test cases does not exceed $10^5$.

Output
For each test case, output a single integer — the minimum number of operations Theo needs to make all numbers in the sequence equal.

Note
In the first test case, we have a sequence: $[3, 2, 4]$
One possible sequence of operations: $$ [\textbf{3}, 2, 4] \rightarrow [\textbf{4}, 2, 4] \rightarrow [2, 2, \textbf{4}] \rightarrow [2, 2, 2] $$ (Operations are performed on numbers shown in bold.)
In the second test case, the sequence is: $[3, 6, 7, 16, 8, 8, 7]$
Possible operations:
Perform the operation once on the 1st element: $3 \rightarrow 4$
Perform the operation twice on the 2nd element: $6 \rightarrow 3 \rightarrow 4$
Perform the operation twice on the 4th element: $7 \rightarrow 8 \rightarrow 4$
Perform the operation twice on the 5th element: $16 \rightarrow 8 \rightarrow 4$
Perform the operation once on the 6th element: $8 \rightarrow 4$
Perform the operation once on the 7th element: $8 \rightarrow 4$
Perform the operation twice on the 8th element: $7 \rightarrow 8 \rightarrow 4$

After these $11$ operations, all elements become $4$.


---

## 2233C (rating 1400)
**Title:** Cost of a Bracket Sequence
*time limit: 2 seconds | memory limit: 512 megabytes | input: standard input | output: standard output*

Let the cost of an arbitrary bracket string be the length of it's longest subsequence$^{\text{∗}}$ that is a regular bracket sequence$^{\text{†}}$.
You are given a bracket string $s$ and an integer $k$. Your task is to remove at most $k$ characters from the string $s$ so that the cost of the resulting string is minimized.
$^{\text{∗}}$A sequence $a$ is a subsequence of a sequence $b$ if $a$ can be obtained from $b$ by the deletion of several (possibly, zero or all) element from arbitrary positions.
$^{\text{†}}$A bracket sequence is called regular if it is possible to obtain a correct arithmetic expression by inserting the characters $+$ and $1$ into this sequence. For example, the sequences "$\texttt{(())()}$", "$\texttt{()}$", and "$\texttt{(()(()))}$" are regular, while "$\texttt{)(}$", "$\texttt{(()}$", and "$\texttt{(()))(}$" — are not.

Input
Each test contains multiple test cases. The first line contains the number of test cases $t$ ($1 \le t \le 10^3$). The description of the test cases follows.
The first line of each test case contains two integers $n$ and $k$ ($1 \le n \le 5\,000$; $0 \le k \le n$) — the length of the string $s$ and the maximum number of deletions.
The second line of each test case contains a string $s$ of length $n$ consisting of the characters "$\texttt{(}$" and/or "$\texttt{)}$".
Additional input constraints:
the sum of $n$ over all test cases does not exceed $5\,000$.

Output
For each test case, output a binary string of length $n$. The $i$-th character should be equal to "1" if the corresponding character of the string $s$ is removed, and "0" otherwise.
The number of ones in the string must not exceed $k$. The cost of the string obtained after removing the marked characters must be as small as possible.
If there are several answers, output any of them.

Note
In the first test case, the cost of the string is already $0$, so it is possible not to delete anything.
In the third test case, it is impossible to obtain a string of cost $0$ after one deletion, but it is possible to obtain a string of cost $2$ by deleting any character.

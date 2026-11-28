# Jane Street Questions Without a Note

Source: https://quantquestions.app/questions/jane-street (pulled 2026-11-28).

These are the 65 questions on that page that have no note in `JS/` yet. The text is copied from each question page, with the math converted back to LaTeX.

Notes on the extraction:

- `ending-with-four` could not be pulled: the site showed its "Daily Question Limit Reached" paywall on that page.
- A few questions mention dollar amounts. The site renders those amounts with KaTeX, so they come through as `$1$` and some neighbouring punctuation was lost (lucky-door-rollers, orb-forecast-challenge, scissor-showdown).
- `aging-circle-spin` is also absent from `JS/`, but it is the same problem as `age_circle_riddle.md`, so it is not listed here.
- Several entries are near-duplicates of each other or of existing notes; see the list at the end.

Each heading is the page slug; the page is at `https://quantquestions.app/questions/jane-street/<slug>`.

---

### clockface-clash | Clockface Clash
Find the degree measure of the angle created by the hour and minute hands at $9:45$ PM on a standard clock.

### clockhand-reunion | Clockhand Reunion
Currently, the time is $12:00$ PM, where the hour and minute hands coincide. In how many hours will they align again? Provide a fractional answer if necessary.

### coin-clash | Coin Clash
Emilia possesses $n+1$ unbiased coins, while Ron has $n$ unbiased coins. What is the likelihood that Emilia flips more heads than Ron when both flip all their respective coins?

### coin-flip-paradox | Coin Flip Paradox
$n$ coins are placed before you. One coin is unbiased, while the other $n-1$ have a chance $0 < \lambda < 1$ of landing on heads. Determine the probability of obtaining an even number of heads when all $n$ coins are tossed.

### concert-mystery-math | Concert Mystery Math
$\displaystyle{\frac{5}{12}}$ of those attending the concert are grown-ups. A bus with $50$ individuals arrives at the venue. Now, $\displaystyle{\frac{11}{25}}$ of the attendees are grown-ups. Determine the minimum count of grown-ups who were present at the concert prior to the bus's arrival.

### corner-cube-conundrum | Corner Cube Conundrum
The surfaces of a $3 \times 3 \times 3$ cube (initially white) are colored red and then divided into $27$ $1 \times 1 \times 1$ miniature cubes. One small cube is chosen at random and is rolled. The face that lands face-up is red. What is the probability that the chosen cube was a corner cube?

### counting-ones-challenge | Counting Ones Challenge
How many times does the digit '1' show up when writing out all the integers from 1 up to 1000?

### crash-watch-probability | Crash Watch Probability
You are positioned at a bus station observing vehicles pass. The chance of witnessing at least one collision during a sixty-minute period is $\frac{3}{4}$. What is the chance of witnessing at least one collision within a half-hour period? Assume the chance of spotting a collision at any point within the sixty-minute period is even.

### crimson-roll | Crimson Roll
Bob coats the surfaces of a $(5 \times 5 \times 5)$ cube in red and subsequently divides this cube into $125$ $(1 \times 1 \times 1)$ smaller cubes. You randomly select one of these cubes and roll it. Determine the likelihood that the cube displays a red face on top.

### cubed-color-chance | Cubed Color Chance
Imagine a 3$\times$3 $\times$3 cube whose external faces are fully painted. The cube is then cut into twenty-seven 1$\times$1 $\times$1 cubes. One of these smaller cubes is chosen at random, and it is rolled once. What is the probability that the face on top after the roll is painted?

### dice-ascendancy-exploration | Dice Ascendancy Exploration
You roll a fair six-sided die three times in succession, and your aim is to determine the probability that the three results strictly increase.

### dice-completion-quest | Dice Completion Quest
Consider repeatedly rolling a fair six-sided die. We have two targets to achieve: $1$ Every face $1, 2, 3, 4, 5, 6$ appears at least once. $2$ Every face appears at least twice. For target $1$, you are asked to determine the expected number of rolls required so that all six faces have appeared at least once. For target $2$, you need to find the expected number of rolls required so that every face has appeared at least twice. Note that rolls contributing to the first appearance of each face may also count as additional (or second) appearances. This means that even before all six faces have been seen once, some faces might already have occurred more than once. Explain why it is incorrect to break the process into two independent phases---first collecting one instance of each face and then waiting for a second instance of each face---and instead justify that the entire sequence of rolls must be considered together (for example, by using the tail--sum formula for expectations).

### dice-delta-dance | Dice Delta Dance
Imagine rolling two fair six-sided dice. Determine the mean value of the absolute difference between the results of these two dice throws.

### dice-difference-dream | Dice Difference Dream
Suppose $X$ and $Y$ represent the top faces from two independent rolls of fair $30$-sided dice, with each side numbered from $1$ to $30$. Determine $\mathbb{E}$ $|X-Y|$.

### dice-dilemma-2 | Dice Dilemma 2
You randomly choose between a fair four-sided die with faces labeled 1 through 4 and a fair six-sided die with faces labeled 1 through 6, then roll your chosen die. The outcome is 2. What is the probability that the four-sided die was selected?

### dice-dilemma-dee | Dice Dilemma Dee
Envision a game involving a standard 100-sided die labeled from 1 to 100. You roll the die and observe the number that appears. You can then either keep that rolled value in dollars or pay $1$ to discard it and roll the die again, this time keeping the second result, no matter what it is. What is the fair price you would pay to play this game if you deploy the optimal strategy?

### dice-duel-dilemma | Dice Duel Dilemma
You have a choice between two games that involve fair standard $6$-sided dice. Which option offers a greater chance of winning? Choose $1$ for the first game, $2$ for the second game, or $3$ if both have equal chances of success. Game 1: You have $4$ attempts with one die and must roll a $6$ at least once. Game 2: You have $24$ attempts with two dice and must roll $66$ at least once.

### dice-duel-dynamics | Dice Duel Dynamics
Four individuals each toss a fair six-sided die. The individual rolling the greatest result teams up with the individual rolling the smallest result. The other two, whose rolls are in the middle, form the second team. The team whose combined total is larger wins, and the payoff (or winning margin) is the difference between these two totals. Determine the probabilities of each possible outcome (team largest+smallest wins, team middle wins, or tie) and the expected value of the payoff.

### dice-fusion-fun | Dice Fusion Fun
You need to replicate the roll of a fair 15-sided die, yet you only have two standard 6-sided dice. How can you generate one of fifteen equally-likely outcomes using these two dice?

### dice-logic-dance | Dice Logic Dance
Suppose you need to generate a uniform random integer from $1$ to $10$ using only the rolls of a fair $6$-sided die. How can you accomplish this? The core idea is to map die rolls onto a binary digit, use multiple rolls to form a binary number, and accept that number if it lies within a target range. Otherwise, you repeat the process so that each valid outcome is equally likely.

### dice-redux-quandary | Dice Redux Quandary
Consider a fair $6$-sided die with numbers $1-6$ displayed on its faces. The number on one randomly chosen face is reduced by $1$. Determine the chance of rolling an even number on this altered die.

### dice-triad-triumph | Dice Triad Triumph
Imagine rolling $5$ typical fair dice and calculating the total of the highest $3$ numbers. Determine the likelihood that this total equals $18$.

### dicey-decisions | Dicey Decisions
A gambling establishment presents you with a game involving a $6$-sided die, where you receive payment equivalent to the number rolled. Initially, you roll the die once. If satisfied with the number, you may collect your payout. Otherwise, you have the option to roll a second time and accept the result of this roll. What is the fair value of this game?

### dicey-dilemma | Dicey Dilemma
Suppose you are given the choice: either roll one fair six-sided die and square the outcome, or roll two fair six-sided dice and multiply their results.

### digit-jigsaw-quest | Digit Jigsaw Quest
Determine the smallest positive integer such that the product of its digits is exactly 10000.

### digit-multiplier-quest | Digit Multiplier Quest
What is the least positive integer whose digits multiply to $10000$?

### double-month-puzzle | Double Month Puzzle
What is the least number of people needed in a group so that at least two of them have their birthday in the same month?

### duel-mowers-dash | Duel Mowers Dash
There are two lawnmowers: Mr. Rabbit can complete mowing a lawn in $1$ hour, while Mr. Turtle takes $1$ hour and $15$ minutes. How long will it take them to finish mowing one lawn if they work simultaneously (in minutes)?

### ending-with-four | Ending with Four
NOT PULLED: the site's daily question limit blocked this page. Open https://quantquestions.app/questions/jane-street/ending-with-four after the limit resets.

### even-odd-duel | Even Odd Duel
Consider a scenario in which you roll two fair dice repeatedly. If the total on the dice is even, you win instantly, and if the total is 7, I win instantly. If the total is odd and not equal to 7, you roll again. Determine the probability that you eventually win.

### ferry-flux | Ferry Flux
A ferry begins with an unknown number of passengers. At the first stop, $\dfrac{3}{4}$ of them disembark, while $7$ new passengers board. This sequence repeats at $2$ additional stops until the ferry reaches its final destination. Determine the minimum number of passengers that could be on the ferry when this sequence is concluded (final stop).

### flip-oddness-quest | Flip Oddness Quest
Suppose you have 10 coins, where 5 of them are fair (landing on heads with probability $1/2$) and 5 of them are biased (landing on heads with some probability not equal to $1/2$). If you toss all 10 coins exactly once, what is the probability that the total number of heads is even?

### flip-symmetry | Flip Symmetry
Suppose you flip four fair coins at once. What is the probability that the total number of heads obtained is an even number?

### handshake-enigma | Handshake Enigma
Suppose there are 30 individuals partitioned into 15 married pairs. Each participant may shake hands with anyone else except their own spouse. It turns out that among these 30 people, 29 have mutually distinct handshake counts. Determine the handshake count of the remaining 30th individual.

### heads-marathon | Heads Marathon
Suppose there are 30 distinct individuals, each of whom flips their own fair coin a total of 162 times. What is the mean value of the greatest unbroken sequence of Heads across all 30 participants?

### heads-prediction-puzzle | Heads Prediction Puzzle
You possess a collection of $100$ coins. Among these, $1$ coin is biased with heads on both sides. The other $99$ coins are standard fair coins. You choose a coin at random from this collection and flip it $10$ times. It shows heads on all $10$ flips. Determine the probability that the coin you have chosen is the biased coin.

### hidden-color-paradox | Hidden Color Paradox
A cube measuring $3 \times 3 \times 3$ consists of $27$ smaller cubes each $1 \times 1 \times 1$, originally all white. Next, every face of the $3 \times 3 \times 3$ cube is painted red, and then the cube is taken apart into its $1 \times 1 \times 1$ units again. You pick a random small cube and observe that the $5$ visible faces are white. What is the likelihood that the unseen face is red? (Note: each cube orientation is equally probable)

### lantern-bridge-dash | Lantern Bridge Dash
David, Emma, Frank, and Grace must traverse a river. The only method available to cross is a bridge with a capacity of $2$ individuals at a time. It is nighttime, so they require a lantern to see, and they have just $1$ lantern. When crossing, pairs must move at the pace of the slower person. The goal is to get everyone across swiftly. The crossing durations are: David needs $10$ minutes, Emma requires $5$ minutes, Frank $2$ minutes, and Grace $1$ minute. Determine the minimum time necessary for everyone to reach the opposite bank.

### light-isolation-puzzle | Light Isolation Puzzle
Consider a $3 \times 3$ grid of lamps, each of which is lit with probability $\frac{1}{2}$. Determine the probability that no two neighboring (grid cells that share a side) lamps are illuminated.

### line-division-puzzle | Line Division Puzzle
Find the greatest number of separate regions that can be formed in a plane using $10$ lines that are not parallel. For example, one line splits the plane into $2$ sections.

### lucky-door-rollers | Lucky Door Rollers
Imagine there are 100 distinct doors, each containing exactly $1$. You repeatedly toss a fair 100-sided die 100 total times. Each time you roll a particular number, you open the corresponding door and collect the $1$ if it has not been opened yet. What is the expected total amount of money that you will collect by the end of the 100 rolls?

### lucky-streak-gamble | Lucky Streak Gamble
You repeatedly roll a fair, six-sided die and accumulate points by adding each roll to your total, provided the result is between 1 and 5. You can stop at any time and keep your sum. However, if you ever roll a 6, your score is instantly reset to 0 and the game ends. What is the optimal stopping rule to maximize your expected score, and what is that maximum expected value?

### odd-coin-flips | Odd Coin Flips
Imagine flipping four fair coins exactly once each. What is the probability that the total number of heads is an odd integer?

### orb-forecast-challenge | Orb Forecast Challenge
You have a bag containing a total of $4$ orbs, with $2$ being blue and $2$ being red. You will draw them one at a time, without putting any back. Before each draw, you can predict the color of the next orb. If your prediction is right, you earn $1$. What is the expected value of your winnings if you use the best possible strategy?

### orbital-reunion | Orbital Reunion
Consider a solar system with three planets revolving around a central star. Assume they move in the same direction and lie on the same orbital plane. The first planet completes an orbit every $40$ years, the second every $60$ years, and another one every $90$ years. Currently, the three planets are aligned with the star. Determine the next occurrence, measured in years, when all three planets will once again align with the star.

### parity-coin-flip-enigma | Parity Coin Flip Enigma
Imagine tossing coins a certain number of times. If the total flips is an odd figure, what is the probability that the overall count of heads is even? Likewise, if the number of flips is even, what is the probability of getting an even count of heads? Finally, how does the answer change if some coins have different probabilities of landing heads?

### parity-probabilities | Parity Probabilities
You toss $100$ unbiased coins at the same time. Determine the likelihood of getting an odd count of heads.

### passenger-puzzle-roll | Passenger Puzzle Roll
Consider two separate questions: (1) A bus starts with a certain whole number of people on board. At each stop, three-quarters of them step off the bus, and then exactly seven new passengers board. This routine repeats the same way until travel ends. What is the smallest possible whole number of passengers that the bus could have had initially, assuming it must remain a whole number of passengers after every stop for an indefinite number of stops? (2) Two fair, six-sided dice are rolled. Their outcomes are multiplied together. What is the probability that their product is a perfect square?

### penny-payout-puzzle | Penny Payout Puzzle
You have $100$ pennies. You can organize these pennies into any number of stacks and place any number of pennies in each stack. Your earnings are the product of the number of pennies in all the stacks. For instance, if you create three stacks with $10$, $20$, and $70$ pennies, your payout is $10 \cdot 20 \cdot 70 = 14000$. The best arrangement of the pennies will result in a payout of the form $a \cdot b^c$, where $a$ and $b$ are coprime. Determine $abc$.

### poison-puzzle | Poison Puzzle
A monarch has $8$ barrels of wine. One barrel contains poison. If anyone consumes any quantity from the poisoned barrel, they will die precisely $1$ month later. There are $3$ servants willing to risk their lives for the monarch to evaluate the barrels. What is the least number of months required to identify the poisoned barrel?

### power-surprise | Power Surprise
Given the function $f(x) = x^x$, determine its derivative with respect to x.

### prime-dice-quest | Prime Dice Quest
You throw a pair of standard $6$-sided dice. The faces of each die are marked with the first $6$ prime numbers. Determine the probability that the total of the numbers on the top faces is a prime number.

### prime-pair-puzzle | Prime Pair Puzzle
Randomly choose two different prime numbers from the range $1$ to $20$, inclusive. Determine the probability that their sum results in an even number.

### prime-quartet-quandary | Prime Quartet Quandary
From the set of the first $16$ positive prime numbers, $4$ distinct integers are chosen. Determine the likelihood that their sum is even.

### quarter-time-twist | Quarter Time Twist
Determine the angle made by the clock hands at $3:15$ PM (in degrees).

### river-rush-riddle | River Rush Riddle
Imagine you are in a river with unknown width and flow speed. When you stay still in the water (not swimming), you take $6$ seconds to get to the other side. In contrast, if you swim with the current at a speed of $3$ feet per second, it takes $4$ seconds to cross. Determine the river's width (in feet).

### roadside-roulette | Roadside Roulette
You are sitting beside a road and note that on average 1 car passes every 20 minutes. Based on this consistent observation, determine the chance that exactly one car will be observed over any 5-minute interval.

### scissor-showdown | Scissor Showdown
You engage in a game of rock, paper, scissors with an adversary who is unable to select rock. Each victory earns you $1$ each defeat costs you $1$ and a tie results in no change. With optimal strategy, what is your anticipated gain per round?

### sock-grab-dilemma | Sock Grab Dilemma
You're running late for work! In your drawer are $2$ black socks, $4$ blue socks, and $5$ grey socks. If you randomly pick socks, what's the least number of socks you need to pick to ensure you have a matching pair of the same color?

### speedy-trio-quest | Speedy Trio Quest
There are $25$ horses, each with a unique constant speed. The track accommodates $5$ lanes, allowing a maximum of $5$ horses to compete at one time. By organizing different groups of horses to race and noting their rankings without using a timer, what is the fewest number of races necessary to distinctly determine the top three fastest horses?

### stamp-sum-limit | Stamp Sum Limit
You have an unlimited number of stamps with values of $5$ and $21$. What is the largest sum that cannot be achieved using these stamp values?

### triple-fastest-race | Triple Fastest Race
Suppose you are given 25 distinct horses, and you can run a race with only 5 horses participating at one time. Determine, in the fewest total races, which 3 horses are the fastest overall.

### triple-ten-toss | Triple Ten Toss
Determine the likelihood of rolling a total of $10$ with three unbiased $6$-sided dice.

### triple-toss-trail | Triple Toss Trail
A fair coin is tossed $5$ times. Determine the probability of getting precisely $3$ heads in a row at some point during the $5$ tosses.

### windy-pedal-puzzle | Windy Pedal Puzzle
A cyclist can cover $1$ mile in $3$ minutes with the wind aiding him, and in $4$ minutes if the wind is opposing him. Determine his speed for $1$ mile when there is no wind.

---

## Near-duplicates

These pairs ask essentially the same thing, so one note can cover both:

- `digit-jigsaw-quest` and `digit-multiplier-quest`: smallest integer whose digits multiply to 10000.
- `speedy-trio-quest` and `triple-fastest-race`: 25 horses, 5 per race, find the top 3.
- `flip-symmetry` and `odd-coin-flips`: parity of heads in 4 fair coins (even vs. odd).
- `ferry-flux` and part (1) of `passenger-puzzle-roll`: 3/4 get off, 7 get on.
- `corner-cube-conundrum`, `cubed-color-chance` and `crimson-roll`: roll a random small cube from a painted cube (3x3x3 twice, 5x5x5 once).
- `hidden-color-paradox` is close to the existing `blue_cube_mystery.md`.
- `heads-prediction-puzzle` is close to the existing `biased_coin_puzzle.md` (100 coins here instead of 1000).
- `double-month-puzzle` is the two-person version of the existing `birthday_bonanza.md`.
- `dicey-decisions` and `dice-dilemma-dee` are one-reroll versions of the existing `optimal_die_strategy.md`.

# Citadel Questions

Source: https://quantquestions.app/questions/citadel (82 questions, list checked 2026-11-30).

Each slug's page is at `https://quantquestions.app/questions/citadel/<slug>`.

Status:

- 72 questions listed below. 5 were pulled from the site; the rest come from `free_citadel_questions.txt`, whose text matches the 5 pulled ones word for word. Its tripled math (rendered text, LaTeX, rendered text) has been reduced to single LaTeX.
- 9 questions are the same pages as Jane Street questions already covered in `../JS/` (see below).
- 1 question still to pull: roots-of-power.

---

## Questions

### chance-meeting | Chance Meeting
Two quants are arranging a meal at Dorsia. Suppose each one independently shows up at a uniformly random time between $8:00$pm and $9:00$pm, staying precisely $10$ minutes before leaving. What is the probability that they will encounter each other and dine together?

### absolute-expectation-twist | Absolute Expectation Twist
Consider $X \sim N(0,1)$ and $Y \sim N(0,4)$, which are independent variables. Determine $\mathbb{E}(|Y - X|)$.

### basketball-decider | Basketball Decider
Alice and Bob engage in basketball. They both start with $0$ points. In every game, Alice has a $30\%$ probability to win, independent of other games. The winner of a game earns $1$ point and the loser loses $1$ point. The first to reach $2$ points wins the match. Determine the probability that Alice wins the match.

### bean-weight-quest | Bean Weight Quest
There are $8$ beans, with one being marginally heavier than the rest. What is the least number of weighings needed with a balance scale to identify the heavier bean?

### blue-overload-quest | Blue Overload Quest
In front of you is a basket with $2$ red orbs and $1$ blue orb. Each turn, an orb is drawn at random and then replaced with a blue orb, no matter its color. Since replacements are always with blue orbs, determine the expected number of draws required until all orbs are blue.

### bread-slice-triangles | Bread Slice Triangles
Gabe possesses 2 loaves of bread, with lengths $5$ and $8$. He cannot decide where to slice the $8$ unit bread, so he slices at a random point along its length. What is the probability that the loaf of length $5$ and the two segments from the cut form a triangle?

### bullseye-odds | Bullseye Odds
An archer targets a dartboard. Given a $\dfrac{3}{4}$ probability of hitting any single shot, determine the likelihood that she hits at least one out of her next three attempts.

### cheesecake-geometry | Cheesecake Geometry
In what manner can a round cheesecake be sliced exactly three times to produce eight identical pieces?

### cinema-seat-shuffle | Cinema Seat Shuffle
You are accompanying your $10$ students to a cinema, consisting of $5$ boys and $5$ girls, all seated in one line. To maintain their attention during the film, the teacher specifies that no two children of the identical gender should sit adjacent to each other. How many different ways can the students be seated?

### circle-eviction-enigma | Circle Eviction Enigma
Around the edge of a circle, the sequence of numbers $1, 2, \dots, 2000$ is arranged in a clockwise manner. Beginning with the number $1$, remove it, then proceed clockwise to $2$ and retain it. Continue this process, alternating between removing and retaining numbers, until you complete a full cycle. Then, start anew by removing the first number in the subsequent cycle, retaining the second, and so on. Determine the final number to be removed from the circle.

### circle-trio-gamble | Circle Trio Gamble
Three distinct points are chosen at random along the circumference of a circle. Determine the probability that all three lie on a single semicircle (a 180-degree arc).

### coin-toss-parity | Coin Toss Parity
A fair coin is tossed $5$ times. Determine the probability that the count of tails in the first $3$ tosses matches the count of tails in the last $2$ tosses.

### colorful-coincidence | Colorful Coincidence
In front of you are three fair dice, each with $6$ sides. Among them, two are blue and one is red. Determine the probability that exactly one of the blue dice has the same number as the red die.

### covariance-conundrum | Covariance Conundrum
Assume that $\sigma_X = 4$, $\sigma_Y = 7$, and $\sigma_{X+Y} = 11$. Determine the value of $\rho(X,Y)$.

### dark-deck-dilemma | Dark Deck Dilemma
You are choosing between two distinct decks of cards. The first deck contains 13 red cards and 13 black cards, while the second deck has 26 red cards and 26 black cards. You will draw two cards from your chosen deck, and you win if both drawn cards are black. Which deck should you pick to maximize your probability of success?

### dialing-dreams | Dialing Dreams
You have a 6-digit phone number where each of the six positions can be taken by any digit from 0 to 9, with no constraints at all. How many unique such telephone numbers can be formed?

### dice-dilemma-delight | Dice Dilemma Delight
You can select between rolling a single fair six-sided die once and taking its top value as your payoff, or rolling one hundred fair six-sided dice and taking the average of the top values of all 100 dice as your payoff. The game costs 4 to enter. Which choice is preferable?

### dice-dilemma | Dice Dilemma
In this game, you roll a standard six-sided die repeatedly until you obtain a $5$ or a $6$ for the first time, at which point the game stops. If the terminating roll is a $5$, your payout is the sum of all the outcomes from the previous rolls (note that these rolls can only be 1, 2, 3, or 4, because rolling a $5$ or a $6$ would have ended the game). If the terminating roll is a $6$, you receive a payout of 0. Calculate the expected value of your payout.

### dice-gamble-quandary | Dice Gamble Quandary
You toss a pair of unbiased dice. If both dice show $6$, you earn $100$. If one die shows a $6$ and the other does not, you incur a loss of $x$. For any other result, you keep rolling both dice until you achieve either double $6$s or a combination of a $6$ and a different number. Determine the highest possible value of $x$ such that the expected value of the game is non-negative.

### dice-ladder-expectation | Dice Ladder Expectation
Ab rolls a standard and fair $6$-sided die. Following this, if he obtains $k$ on the initial roll, Ab then rolls a fair die with $(6+k)$ sides for his second roll, with possible outcomes $1, 2, \dots, 6+k$. Determine the expected outcome that Ab will get on his second roll.

### dice-paradox-puzzle | Dice Paradox Puzzle
A $6-$sided die with numbers $1-6$ is modified such that the chance of rolling the numbers $2,3,4,5,$ and $6$ remains the same whether we roll this die once or roll it two times and sum the results. Let $p_1$ denote the probability of rolling the number $1$ on this die. $p_1$ is the unique positive root of the polynomial equation $\sum_{k=1}^6 c_k p_1^k = 1$ for certain real coefficients $c_1,\dots, c_6$. Determine $\sum_{k=1}^6 c_k$.

### dice-range-quest | Dice Range Quest
You toss three unbiased dice. What is the likelihood that the gap between the highest and lowest numbers rolled is exactly $4$?

### dice-strategy-duel | Dice Strategy Duel
A standard $6$-sided die is cast. You earn the face number if it is odd and double the face number if it is even. You can choose to roll the die one more time and keep the final outcome. Determine the expected earnings of this game using an optimal strategy.

### dice-trio-minima | Dice Trio Minima
You throw three unbiased dice. On average, what will the minimum of the three results be?

### dice-under-fifty | Dice Under Fifty
Alex rolls a pair of dice $n$ times. The chance that the total on the two dice is $4$ or less in at least one of the $n$ rolls is $p$. Determine the largest $n$ for which $p < 0.5$.

### divisor-hunt | Divisor Hunt
It is known that the integer $20$ possesses exactly 6 positive divisors. Using this as a reference point, find the total number of positive divisors of 2160.

### double-dice-delight | Double Dice Delight
What is the average number of times a fair $6$-sided die must be rolled to achieve two consecutive $6$s?

### duo-draw-drama | Duo Draw Drama
Marissa possesses a pack of $40$ cards: $4$ cards with the number $1$, $4$ with the number $2$, continuing up to $4$ with the number $10$. A matching $2$ cards showing the same digit—is taken out from the deck without replacement. What is the chance that Marissa, when drawing $2$ more cards at random, finds another matching duo?

### endless-square-roots | Endless Square Roots
Determine the numerical value of the infinitely continued radical expression $\sqrt{2 + \sqrt{2 + \sqrt{2 + \ldots}}}$.

### equal-growth-riddle | Equal Growth Riddle
A circle's radius grows at a steady, positive pace from $0$. Determine the radius when the rates of change of the circle's circumference and area are identical.

### even-heads-challenge | Even Heads Challenge
Suppose we flip n fair coins. What is the chance that the total number of heads that appear is an even quantity?

### fair-door-hunt | Fair Door Hunt
You've been chosen to participate in a television game show! The presenter informs you that $200$ is hidden behind one of $7$ doors, while the remaining $6$ doors are empty. You are unaware of which door conceals the prize. You will continue to pick doors at random until you locate the money. The cost for opening each door is $x$. For the game to remain equitable, what should $x$ be?

### five-before-fate | Five Before Fate
James repeatedly rolls a fair $6$-sided die until the first occurrence of a $6$. Determine the probability that James rolls the number $5$ precisely four times before stopping.

### fives-roulette | Fives Roulette
Abd persistently rolls a fair $6$-sided die until the first occurrence of a $6$. Determine the expected count of times Abd rolls a $5$ before halting.

### handshake-hoopla | Handshake Hoopla
Imagine 10 individuals seated around a circle. Suppose each pair of distinct people is required to shake hands exactly once. Determine the total number of handshakes that occur.

### handshake-puzzle | Handshake Puzzle
You and your partner invite eight additional pairs to a gathering. Initially, each person greets all the people they know with a handshake, but nobody ever shakes their own hand or their spouse’s. Afterwards, you ask every guest (excluding yourself) how many hands they shook, and you find that each of these guests reports a different number of handshakes.

*The source text ends here without asking a question. It is presumably the classic: how many hands did your partner shake?*

### hat-chaos-calculus | Hat Chaos Calculus
Suppose there are N distinct individuals, each with a unique hat, who place their hats in a common room. Each person then selects one hat at random. What is the probability that nobody ends up with their own hat?

### heads-below-five | Heads Below Five
We repeatedly toss a fair coin ten times. Determine the probability that the total number of heads obtained is no more than four.

### heads-wins | Heads Wins
Contestants $1$ and $2$ start with $1$ and $2$ respectively. A coin is tossed, with heads appearing with a chance of $\dfrac{2}{3}$ on each flip. If it lands on heads, Player $2$ gives $1$ to Player $1$. Otherwise, Player $1$ gives $1$ to Player $2$. Determine the probability that Player $2$ runs out of funds first, meaning Player $1$ prevails.

### hefty-quest | Hefty Quest
You have 14 visually indistinguishable spheres, one of which is strictly heavier than the others. Using a balance scale that can indicate whether the left side is heavier, the right side is heavier, or if both sides weigh the same, what is the least number of weighings needed to be certain of finding the heavier sphere? Also, describe the result in terms of a general formula for an arbitrary number of spheres n.

### height-harmony | Height Harmony
A group of ten students, each with a unique height, is organizing for a photograph. The photographer stipulates that the two tallest individuals must be positioned in the central two spots, with the rest arranged so that their heights decrease as they move outward. Determine the number of possible arrangements for the students.

### high-rollers-expectation | High Rollers Expectation
Suppose X and Y are identically distributed normal random variables. Determine the expected value of X on the condition that X exceeds Y.

### inner-circle-chance | Inner Circle Chance
You aim $3$ darts that hit at random on a circular dartboard made up of three concentric circles with radii $1$ft, $2$ft, and $3$ft. Given that each dart hits the board, what is the likelihood that at least one dart strikes within the inner circle (inside the $1$ft area)?

### intersecting-lines-probability | Intersecting Lines Probability
Assume that $X_1, X_2, X_3, X_4 \sim \text{Unif}(0,1)$ and they are IID. Construct two segments: one connecting $X_1$ to $X_2$ and another joining $X_3$ to $X_4$. Determine the likelihood that these two segments intersect.

### king-flip-countdown | King Flip Countdown
The card dealer deals from a set containing $10$ regular decks of cards. This implies there are $40$ cards of each rank and $520$ cards in total. The dealer conducts a game where he thoroughly shuffles all $10$ decks together, and then he begins flipping over cards from the top of the deck. The game concludes once he reveals $5$ kings. You succeed in the game by being closest to guessing how many cards in total (including the final king) the dealer reveals before the game terminates. What number of cards would you predict to enhance your probability of winning? Note, this differs from calculating the expected value.

### last-number-standing | Last Number Standing
Suppose all integers from 1 to 1000 are arranged in a circle in ascending order. Starting at 1, you eliminate 1, skip the following integer, eliminate the next, skip the following once more, and continue in this alternating fashion until only one integer remains. Identify which integer is left at the end.

### lilypad-countdown | Lilypad Countdown
A pond begins with a single lilypad at time $t = 0$. The quantity of lilypads on the pond doubles every minute: 2 at $t = 1$, 4 at $t = 2$, 8 at $t = 3$, and so forth. By $t = 60$, the entire pond is covered. Determine the fraction of the pond that remains uncovered at $t = 58$.

### logarithmic-wonderland | Logarithmic Wonderland
Assume $\ln(X) \sim N(0, 1)$ Determine $\ln(\mathbb{E}X)$ .

### lucky-even-tosses | Lucky Even Tosses
A fair die with $6$ sides is thrown repeatedly until the total of all outcomes on the top faces is even. Determine the expected count of rolls needed.

### marble-mindgame | Marble Mindgame
Consider a game played by two participants, named $A$ and $B$: Each starts with $100$ marbles and decides to secretly place between $1$ and $100$ marbles into a box. Afterward, two marbles are drawn with replacement from the box. If a marble belongs to $A$, and $A$ placed $a$ marbles, $A$ receives $100-a$ units of currency from a neutral party. If a marble belongs to $B$, and $B$ placed $b$ marbles, $B$ receives $100-b$ units. Assuming both participants use the best possible strategy, determine the expected overall earnings for player $A$.

### max-die-four | Max Die Four
You throw three unbiased dice. What is the probability that the greatest number rolled is a $4$?

### nine-sum-quest | Nine Sum Quest
Determine the number of integers no greater than $100000$ whose digits add up to $9$. Examples include $81$, $144$, and $13212$.

### painted-cubes-quest | Painted Cubes Quest
A large cube, measuring $10$ units on each edge, is composed of 1-by-1-by-1 smaller cubes. The massive cube is dipped in paint so that all external surfaces are covered. Determine the number of little cubes that end up with paint on at least one face.

### pizza-squad-variance | Pizza Squad Variance
A pizza restaurant employs $25$ independent individuals to make pizzas. The standard deviation for the number of pizzas each person makes daily is $60$. Determine the standard deviation of the total daily pizza output for the restaurant.

### prep-odds-mixup | Prep Odds Mixup
$45\%$ of students do not utilize QuantEssential, $25\%$ are extensive prep users, and $30\%$ are mild prep users. If extensive prep users have twice the probability of receiving an offer compared to mild prep users, and mild prep users have twice the probability compared to non-users, what is the probability that someone who received an offer was an extensive prep user of QuantEssential?

### prime-roll-showdown | Prime Roll Showdown
We have a competition involving two participants. The first participant throws a $6$-sided die $10000$ times, while the second participant does it $10001$ times. What is the probability that the second participant rolls more prime numbers than the first?

### roll-gamble-strategy | Roll Gamble Strategy
Two fair $6$-sided dice are thrown. Decide whether to retain the product of the shown numbers or roll both dice again for $4$. What is the expected value of your winnings using an optimal strategy?

### royal-race-earnings | Royal Race Earnings
Eve is involved in a card game where she thoroughly mixes a standard deck of cards. Her stands to gain $100$ if the final queen shows up before the final king. Her friend Jenny inspects the sequence of cards and informs Eve that there are exactly two queens before the initial king in the deck. Based on Jenny's information, what is the expected amount Eve should win?

### safe-code-puzzle | Safe Code Puzzle
An electronic safe is secured with a passcode consisting of three digits. There are three given conditions related to the passcode. First, it is not an odd number. Second, it does not include the digit $6$. Third, at least one digit repeats. How many distinct three-digit combinations meet these conditions?

### sheep-paradox | Sheep Paradox
On this mystical grassland, tigers are logical and put their survival first, with a preference for consuming sheep over grass. Suppose at each moment, a single tiger can consume one sheep, and after doing so, the tiger itself becomes a sheep. There are one hundred tigers and a single sheep on the enchanted grassland. How many sheep remain?

### sock-pair-puzzle | Sock Pair Puzzle
In a drawer, there are $10$ pairs of socks, each pair having a unique color. You randomly pick $2$ socks. Determine the probability that you draw a pair of the same color.

### sphere-encapsulation-challenge | Sphere Encapsulation Challenge
If you choose four distinct random points on the surface of a unit sphere, what is the probability that the tetrahedron they form encloses the center of that sphere?

### spherical-harmony | Spherical Harmony
We want to draw a random point on the 3-dimensional unit sphere. A common way is to take three independent standard normal variables $X_1, X_2, X_3$ and normalize by the Euclidean length $r = \sqrt{X_1^2 + X_2^2 + X_3^2}$. Show that this process yields a point uniformly distributed on the sphere and determine the variance of each coordinate $(X_1/r, X_2/r, X_3/r)$.

### sprout-feast-frenzy | Sprout Feast Frenzy
You and your mom engage in a game. You roll a fair six-sided die, and if the result is at least $3$, you consume that number of Brussels sprouts, concluding the game. If not, you eat that number of Brussels sprouts and roll again until the game concludes. On average, how many Brussels sprouts will you end up consuming?

### stickered-surface-cubes | Stickered Surface Cubes
A Rubik's Cube with dimensions $4 \times 4 \times 4$ consists of smaller $1 \times 1 \times 1$ cubes. The outermost layer of this cube has stickers to indicate its colors. How many of these smaller cubes have at least one sticker attached?

### triangular-ant-trek | Triangular Ant Trek
Three ants each start on a different side of an equilateral triangle. Each ant independently crawls along its side in a random direction (clockwise or counterclockwise). What is the probability that no ant collides with another?

### triangular-square-quest | Triangular Square Quest
Suppose you have a right triangle whose legs measure 15 and 10. Determine the greatest possible area of a square that fits entirely inside this triangle.

### triangular-trisection | Triangular Trisection
A rod of $1$ metre is randomly divided into three parts. Assuming each division point is uniformly distributed along the rod, what is the likelihood that the three parts can form a triangle?

### tripod-balance-challenge | Tripod Balance Challenge
We construct a table using a circular disc and three legs. The legs are attached to the edge of the circular disc. What is the chance that the table remains stable?

### uniform-puzzler | Uniform Puzzler
Suppose $X, Y \sim \text{Unif}(3,4)$ are independent and identically distributed. Determine $\mathbb{E}|X-Y|$.

### unlinked-puzzle | Unlinked Puzzle
If two random variables exhibit no correlation, must they be statistically independent? Provide an illustrative counterexample.

### weighted-dice-duet | Weighted Dice Duet
A $6$-sided die is biased such that the chance of landing on a face with $n$ dots $(1 \leq n \leq 6)$ is directly proportional to the count of dots on that face compared to the total dot count on the die. Calculate the probability that the sum is $7$ when this die is rolled twice.

---

## Notes

Where each question above is covered. Similar questions are grouped as parts of one note; two questions are skipped as duplicates of Jane Street notes.

| Question | Note |
|---|---|
| chance-meeting | `chance_meeting.md` |
| absolute-expectation-twist | `absolute_expectation_twist.md` |
| basketball-decider | `basketball_decider.md` |
| bean-weight-quest | `bean_weight_quest.md` |
| blue-overload-quest | `blue_overload_quest.md` |
| bread-slice-triangles | `bread_slice_triangles.md` |
| bullseye-odds | `bullseye_odds.md` |
| cheesecake-geometry | `cheesecake_geometry.md` |
| cinema-seat-shuffle | `cinema_seat_shuffle.md` |
| circle-eviction-enigma | `circle_eviction_enigma.md` |
| circle-trio-gamble | `circle_trio_gamble.md` |
| coin-toss-parity | `coin_toss_parity.md` |
| colorful-coincidence | `colorful_coincidence.md` |
| covariance-conundrum | `covariance_conundrum.md` |
| dark-deck-dilemma | `dark_deck_dilemma.md` |
| dialing-dreams | `dialing_dreams.md` |
| dice-dilemma-delight | `dice_dilemma_delight.md` |
| dice-dilemma | `dice_dilemma.md` |
| dice-gamble-quandary | `dice_gamble_quandary.md` |
| dice-ladder-expectation | `dice_ladder_expectation.md` |
| dice-paradox-puzzle | `dice_paradox_puzzle.md` |
| dice-range-quest | `dice_range_quest.md` |
| dice-strategy-duel | `dice_strategy_duel.md` |
| dice-trio-minima | `dice_range_quest.md` (part 2) |
| dice-under-fifty | `bullseye_odds.md` (part 3) |
| divisor-hunt | `divisor_hunt.md` |
| double-dice-delight | `double_dice_delight.md` |
| duo-draw-drama | `duo_draw_drama.md` |
| endless-square-roots | `endless_square_roots.md` |
| equal-growth-riddle | `equal_growth_riddle.md` |
| even-heads-challenge | Skipped: same as Flip Symmetry in `../JS/flip_symmetry.md` (any number of fair coins) |
| fair-door-hunt | `fair_door_hunt.md` |
| five-before-fate | `fives_roulette.md` (part 2) |
| fives-roulette | `fives_roulette.md` |
| handshake-hoopla | `handshake_hoopla.md` |
| handshake-puzzle | `handshake_puzzle.md` |
| hat-chaos-calculus | `hat_chaos_calculus.md` |
| heads-below-five | `heads_below_five.md` |
| heads-wins | `basketball_decider.md` (part 2) |
| hefty-quest | `bean_weight_quest.md` (part 2) |
| height-harmony | `height_harmony.md` |
| high-rollers-expectation | `high_rollers_expectation.md` |
| inner-circle-chance | `bullseye_odds.md` (part 2) |
| intersecting-lines-probability | `intersecting_lines_probability.md` |
| king-flip-countdown | `king_flip_countdown.md` |
| last-number-standing | `circle_eviction_enigma.md` (part 2) |
| lilypad-countdown | `lilypad_countdown.md` |
| logarithmic-wonderland | `logarithmic_wonderland.md` |
| lucky-even-tosses | `lucky_even_tosses.md` |
| marble-mindgame | `marble_mindgame.md` |
| max-die-four | `dice_range_quest.md` (part 3) |
| nine-sum-quest | `dialing_dreams.md` (part 3) |
| painted-cubes-quest | `painted_cubes_quest.md` |
| pizza-squad-variance | `covariance_conundrum.md` (part 2) |
| prep-odds-mixup | `prep_odds_mixup.md` |
| prime-roll-showdown | Skipped: same as Coin Clash in `../JS/coin_clash.md` (a roll is prime with probability 1/2) |
| roll-gamble-strategy | `dice_strategy_duel.md` (part 2) |
| royal-race-earnings | `royal_race_earnings.md` |
| safe-code-puzzle | `dialing_dreams.md` (part 2) |
| sheep-paradox | `sheep_paradox.md` |
| sock-pair-puzzle | `sock_pair_puzzle.md` |
| sphere-encapsulation-challenge | `circle_trio_gamble.md` (part 3) |
| spherical-harmony | `spherical_harmony.md` |
| sprout-feast-frenzy | `dice_dilemma.md` (part 2) |
| stickered-surface-cubes | `painted_cubes_quest.md` (part 2) |
| triangular-ant-trek | `triangular_ant_trek.md` |
| triangular-square-quest | `triangular_square_quest.md` |
| triangular-trisection | `bread_slice_triangles.md` (part 2) |
| tripod-balance-challenge | `circle_trio_gamble.md` (part 2) |
| uniform-puzzler | `absolute_expectation_twist.md` (part 2) |
| unlinked-puzzle | `unlinked_puzzle.md` |
| weighted-dice-duet | `weighted_dice_duet.md` |

---

## Already covered by Jane Street notes

These Citadel pages use the same slug as a Jane Street question, so they are the same question and need no new note.

| Citadel slug | Note in `../JS/` |
|---|---|
| biased-flip-picks | `biased_flip_picks.md` |
| coin-clash | `coin_clash.md` |
| coin-flip-paradox | `coin_flip_paradox.md` |
| corner-cube-conundrum | `cubed_color_chance.md` (part 3) |
| crimson-roll | `cubed_color_chance.md` (part 2) |
| dicey-decisions | `dicey_decisions.md` (part 1) |
| heads-prediction-puzzle | `biased_coin_puzzle.md` (variant) |
| hidden-color-paradox | `blue_cube_mystery.md` |
| triple-ten-toss | `triple_ten_toss.md` |

---

## Still to pull (1)

roots-of-power

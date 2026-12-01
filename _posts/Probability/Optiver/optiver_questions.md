# Optiver Questions

Source: https://quantquestions.app/questions/optiver (66 questions, list checked 2026-12-01). The text comes from a file the user supplied; its tripled math (rendered text, LaTeX, rendered text) has been reduced to single LaTeX.

Each slug's page is at `https://quantquestions.app/questions/optiver/<slug>`.

Status:

- 54 questions listed below, covered by notes in this folder (see the Notes table).
- 10 questions are the same as a question already covered by a Jane Street, Citadel or Optiver note (see below).
- 2 questions missing: spin-to-win, token-duel-strategy (not in the supplied file; see the end of this file).

Fixes to the supplied text: the intervals in coin-flip-balance ($[a,b]$) and risky-coin-wager ($(a,1)$) were lost in the source and restored.

---

## Questions

### above-seven-hills | Above Seven Hills
Find the smallest integer $n$ such that $77 \cdot n \ge 700000$. In other words, determine the smallest multiple of $77$ that is at least $700000$. Clearly explain your reasoning and show why no smaller multiple of $77$ meets this requirement.

### ace-probability-playoff | Ace Probability Playoff
Tennis has the following rules: Scores progress as $0-15-30-40$. If Player $1$ achieves $40$ points while Player $2$ has fewer than $40$, Player $1$ wins with the next point. If both players reach $40$, it's deuce. The next point gives a player an advantage, and a subsequent win for the advantaged player secures the game. If the advantaged player loses, it reverts to $40-40$. Consider a match between Novak and Carlos starting at $30-30$. Novak has a $0.6$ probability of winning each serve, calculated independently. Determine the probability that Novak wins the game.

### binary-sibling-puzzle | Binary Sibling Puzzle
Imagine you have two offspring. You are told that at least one is female. What is the probability that the other child is male?

### canoe-clock-conundrum | Canoe Clock Conundrum
A group of friends set out on a canoe adventure. First, they paddle upstream from their camping spot for 3 hours. Then they turn around and paddle downstream for 5 hours, landing at a point that is 32 miles downstream from their original campsite. The following day, they depart from that downstream point and paddle upstream to return, arriving at the campsite by 7:00 PM (i.e. 1900 in military time). Assume that the river's current flows steadily at $2$ mph and that the friends row at a constant speed in still water. Let $x$ (in mph) be their rowing speed in still water, so their effective speed is $x-2$ upstream and $x+2$ downstream. Given these conditions, what time did they leave the downstream point on their return journey? (Express your answer in military time; for example, if the answer were 4:30 PM, you would enter 1630.)

### card-chaos | Card Chaos
There are 2 containers and 100 unique cards labeled $1-100$ Each round, a card is drawn from the deck and placed into a container chosen uniformly at random. Determine the expected value of the card with the smallest number in the container holding card $100$. The solution is expressed as $a(1-a^{-b})$ for integer values $a$ and $b$. Compute $ab$.

### card-select-strategy | Card Select Strategy
Imagine you possess a set of $100$ cards with numbers from $1-100$. The deck is shuffled thoroughly, and the cards are distributed one at a time from the top. For each card distributed, you have the choice to either retain it or discard it. Discarding any card incurs a cost of $1$. At the conclusion, you receive a payout equal to the average of the values of all retained cards. Determine the optimal approach and the expected earnings from this game.

### cash-grab-conundrum | Cash Grab Conundrum
In a container, there is $1$ $100$ bill, $3$ $20$ bills, and $4$ $10$ bills. If you randomly choose $7$ bills from this container without replacement, determine the expected total value of the bills chosen.

### chance-boosting | Chance Boosting
A uniformly random number is produced within the interval $(0, 1)$. You have the option to generate more random numbers as often as you wish, paying $0.02$ for each additional number. This choice can be made using all previously generated values. Your reward is the highest number you generate. Determine the expected reward from this game using the best strategy.

### chasing-aces | Chasing Aces
On average, how many cards must be turned over from a standard deck of $52$ cards to see the first ace?

### circular-puzzle-quandary | Circular Puzzle Quandary
At a round table with $5$ chairs, five individuals labeled $1, 2, 3, 4, 5$ are positioned. $4$ desires to be directly to the right of $2$, and $2$ should be directly to the right of $5$. Furthermore, $1$ prefers not to be adjacent to either $2$ or $5$. Who occupies the seat directly to the left of $5$?

### coin-dice-quest | Coin Dice Quest
We toss a balanced coin repeatedly until the first heads appears. Provided that the initial heads shows up on the $n$th toss, we then throw a fair $6$-sided die $n$ times. Determine the probability that the outcome of $1$ appears in the dice rolls.

### coin-flip-balance | Coin Flip Balance
Bob suggests a challenge in which Alice and Bob each receive a coin. They can choose the probability of landing heads for their respective coins. After making their decision, both flip their coins. If both show $HH$, Alice gives Bob $6$. If both show $TT$, Alice hands over $4$. In any other case, Bob gives Alice $5$. However, Alice must disclose the probability $p_1$ she selects before Bob picks his $p_2$. The range of $p_1$ values where Bob's expected value in the game is non-positive, regardless of his choice, is expressed as $[a,b]$, with $a$ and $b$ as rational numbers. Determine $b-a$.

### coin-flip-dynamics | Coin Flip Dynamics
Consider we need to simulate an event with probability $\dfrac{1}{3}$. This can be done using this approach: Toss a fair coin two times. If the result is $HH$, we consider the event to have occurred. If the result is $HT$ or $TH$, we consider the event not to have occurred. If the result is $TT$, we repeat the $2$ coin toss experiment following the same guidelines. Determine the expected number of coin tosses required to simulate the event.

### coin-flip-synchronicity | Coin Flip Synchronicity
Consider a scenario where $2$ participants each toss a fair coin $4$ times and note their results. Determine the likelihood that both participants end up with the same count of tails.

### conflicted-companions | Conflicted Companions
Jimmy has $8$ companions. He will only ask $5$ to his gathering. Nevertheless, two of his companions are not on good terms and refuse to be present together. What are the possible arrangements of attendees considering this limitation?

### dice-bet-dilemma | Dice Bet Dilemma
A spirit rolls a fair die with $6$ faces. You have the option to wager on whether the result is even or odd. For each $4$ wagered on an even outcome, you will get back $6$ if your prediction is correct. Likewise, for each $6$ wagered on an odd result, you will receive $9$ if you are right. To play with the best strategy, how much should you stake on this game?

### dice-chase-duo | Dice Chase Duo
On average, how many times should a fair $6$-sided die be rolled to achieve a sequence of $5$ followed by $6$?

### dice-climb-challenge | Dice Climb Challenge
A $10$-sided die is rolled $5$ times. The chance that the outcomes are in strictly increasing order can be expressed as: $\frac{x}{10^5}$. Determine the value of $x$.

### dice-deja-vu | Dice Deja Vu
Two fair $6$-sided dice are tossed, and the top faces are noted. Determine the likelihood that if both dice are rolled once more, the results obtained on the second attempt match those from the first.

### dice-delight | Dice Delight
Consider a 6-sided die with face values $1-6$ and respective chances $1/6$, $1/5 - x$, $1/10 + 2x$, $1/5 - x$, $1/6$, and $1/6$. Determine the value of $x$ that optimizes the chance of achieving a total of $7$ when rolling the die twice.

### dice-delight-value | Dice Delight Value
Imagine you have a fair six-sided die and a mechanism that permits you to optionally reroll instead of accepting the result of your initial roll, with the second roll being compulsory. Determine the amount you would value this game. Then consider the scenario of having up to two optional rerolls. What is the game's value in that case?

### dice-dilemma-decision | Dice Dilemma Decision
Imagine you have an unbiased $8$-sided die and you roll it a single time. You can choose to retain the number shown on this die or roll a fair $12$-sided die once. The payout corresponds to the final die you roll. Determine your expected payout with the best strategy.

### dice-duality | Dice Duality
Emma possesses two dice, each with $6$ sides showing numbers $1-6$. One die is unbiased, while the other is biased such that the frequency of each side is proportional to its number. Emma rolls the pair. Determine the likelihood that the total of the results is odd.

### dice-duel | Dice Duel
Dave and Buster each possess a fair $6$-sided die, and they roll them at the same time. Buster emerges victorious if both dice show the same number. If Buster's die displays a number that is strictly greater than Dave's, then Dave claims the win. However, if Dave's number is strictly greater than Buster's, they must roll again until one of the other outcomes occurs. What is the probability that Buster wins this contest?

### dice-duel-balance | Dice Duel Balance
Imagine Alice uses $m$ $(6$-sided dice) while Bob uses $n$ $(8$-sided dice). Let $S_m$ represent the total of the faces showing on all $m$ of Alice's dice, and $T_n$ denote the total of the faces showing on all $n$ of Bob's dice. Determine the product $m^*n^*$, where $m^*$ and $n^*$ are the smallest whole numbers of $m$ and $n$ such that $\mathbb{P}(S_{m^*} < T_{n^*}) = \mathbb{P}(S_{m^*} > T_{n^*})$.

### dice-gamble-spread | Dice Gamble Spread
Consider a basic options chain related to the expected value from multiplying the outcomes of two dice. You establish a $2$ unit spread market on the call at $19$. Provide your answer as the sum of the bid and ask prices. For instance, if your market was $5$ @ $7$, you would submit $12$.

### dice-option-puzzle | Dice Option Puzzle
Imagine you have a basic options chain concerning the expected outcome of multiplying two dice rolls. How would the put option valued at $4$ be evaluated in this scenario?

### dice-profit-anticipation | Dice Profit Anticipation
Consider two unbiased $10$-sided dice, one red and one blue, each with numbers from $1$ to $10$. Both dice are thrown at the same time. The game ends if they land on the same number. If the blue die shows a number at least $3$ more than the red die, you earn $1$ and can roll both dice again. In all other cases, you re-roll without earning anything. The game only concludes when both dice display identical numbers. What is your expected earning from this game?

### dice-strategy-quest | Dice Strategy Quest
Consider a game with a fair 20-sided die. The die starts with a 1 on its top face, and you have 100 moves to accumulate points. In each move, you may choose one of the following actions: 1. Roll: Roll the die, which replaces its current top face with a uniformly random number from 1 to 20. 2. Take: Add the number on the current top face to your total score. Note that after taking, the die's top face does not change, so you may take in subsequent moves without rolling again. A common strategy is to commit to a threshold $n$ (with $1 \le n \le 20$) before the game begins. In each block of play, you continue to roll until the die shows a number that is at least $n$. When you first achieve a roll with a number $\ge n$, that move immediately both performs the roll and takes (collects) the die's value. For example, if it takes $R$ rolls in a block to hit the threshold, the $R$th move counts as both a roll and a take, and you then have a total of $101-R$ moves on which you are effectively taking the same die value (because the die's top face remains unchanged after taking). Your goal is to choose the threshold $n$ that maximizes your expected total score over 100 moves. With an optimal, rational choice of $n$, what is the expected total score of the game?

### dicey-multiples | Dicey Multiples
Consider rolling two unbiased dice. Determine the probability that the product of the outcomes is a multiple of $6$. Recall that a number is divisible by $6$ if it has both $2$ and $3$ as factors. Additionally, there are $36$ equally likely outcomes when rolling two dice.

### die-dilemma | Die Dilemma
A participant tosses a regular fair 6-sided die. If a 6 appears, the session concludes and the participant gains nothing. If a 6 is not rolled, the participant can choose to stop and take $k$, where $k$ is the value shown on the last roll. Alternatively, the participant can opt to roll again following the same rules. Assuming the participant uses the best strategy, what is their expected gain?

### double-trouble-dice | Double Trouble Dice
You possess a fair $6$-sided die and you roll it. You can opt to retain your roll and gain the rolled value in dollars. Alternatively, you have the option to roll again; however, if the total of your two rolls is at least $7$, you incur a cost equal to your initial roll. If the total of both rolls is less than $7$, you receive the total of the two rolled values in dollars. Assuming you play optimally, what is the expected value of your payout?

### egg-drop-challenge | Egg Drop Challenge
You possess two identical eggs and must determine the highest floor (out of 100 possible levels) from which these eggs can be dropped without breaking, using the fewest drops in the worst-case scenario. What is the minimal number of trial drops required?

### equitable-odds-challenge | Equitable Odds Challenge
You are wagering on the result of a football match. Team Alpha has odds of $(2:1)$, which means you receive $3$ upon winning, leading to a net gain of $2$. Team Beta has odds at $(3:1)$, while a draw has odds of $(10:1)$. Let $A$, $B$, and $C$ denote the smallest whole dollar amounts you stake on Team Alpha, Team Beta, and a draw, respectively. If you aim to secure an identical profit regardless of the match's result, how much is your profit? If betting on this match is determined to be unwise, input $0$.

### even-quest-rolls | Even Quest Rolls
You continue to roll a fair $6$-faced die until you achieve a $6$. What is the expected count of rolls made (including the one that results in $6$), given that all the rolls result in even numbers?

### fraction-fibbing | Fraction Fibbing
Consider the fraction series 1/1, 1/2, 1/3, 1/5, 1/8. Determine the fraction that appears next in this pattern.

### fraction-riddle-chain | Fraction Riddle Chain
Consider the following chain of fractions: 3/5, 1/10, 23/30, 1/60, 49/60, -1/60. Determine what fraction appears next in this list.

### heart-value-quest | Heart Value Quest
Imagine each card in a standard deck has a value equal to its rank, where $A = 1$, $J = 11$, $Q = 12$, and $K = 13$. Additionally, any card that is a heart has its value doubled (for instance, Ace of Hearts has a value of $2$). Determine the expected value when a card is randomly selected from the deck.

### last-roll-roulette | Last Roll Roulette
A fair $6$-sided die is rolled repeatedly until the total of all rolls reaches or exceeds $1000$. Which number on the die is most likely to appear on the final roll?

### lucky-card-draw | Lucky Card Draw
Consider a stack of $35$ cards labeled $1-35$. Each card chosen uniformly at random awards you $5$ times its number. Determine the expected reward if you pick $2$ cards from this stack. (cards can be drawn again)

### lunar-launch | Lunar Launch
Find the smallest number that is a multiple of $77$ and is not less than $70,000$.

### million-hunt-challenge | Million Hunt Challenge
You are participating in a game show with $3$ doors presented to you. One door conceals $1$ million, while the other two have nothing. In the final stage, the host allows you to spin a wheel twice, potentially disclosing which door holds the $1$ million. For each spin, this wheel indicates the position of the $1$ million $\frac{3}{5}$ of the time, independently of other spins. Otherwise, it provides no information about the money's location. After two spins, if the wheel hasn't shown you the $1$ million's location, you must make a random guess. What is the likelihood that you find the $1$ million door?

### odd-faces-quest | Odd Faces Quest
Abdelrahman tosses $2$ unbiased coins. For each head obtained, Abdelrahman rolls a fair $6$-sided die. Determine the probability that the total of all visible faces is odd.

### option-dice-value | Option Dice Value
A fair $12$-sided die displays the numbers $1,3,\dots,12$. Determine the fair market value of an option with a strike price of $12$, where the payout in dollars is the face value shown after rolling the die.

### prime-roll-luck | Prime Roll Luck
A typical fair $6$-sided die is rolled $6$ times. We define a successful outcome as rolling a prime number; otherwise, it’s unsuccessful. What is the likelihood of having exactly $3$ successful outcomes?

### prime-rollout-probability | Prime Rollout Probability
When three fair six-sided dice are rolled, what is the probability that the product of their top faces turns out to be a prime number?

### regression-sum-magic | Regression Sum Magic
Consider $X$ and $Y$ as random variables with $E(X)=6$, $V(X)=2$, $E(Y)=8$, $V(Y)=10$, and $Cov(X,Y)=0$. Perform a simple linear regression of $Y$ on $X$ using the model $Y = aX + b$. Calculate the value of $a+b$.

### risky-coin-wager | Risky Coin Wager
Alice and Bob both receive a coin and are able to select the likelihood of flipping heads for their coin. After determining their probabilities, they toss their coins. If both show heads $HH$, Alice gives Bob $6$. If both show tails $TT$, Alice gives Bob $4$. For any other result, Bob gives Alice $5$. However, Alice needs to disclose her chosen probability of success, $p_1$, before Bob chooses his. Given that $p_1 = \frac{3}{4}$, find the interval of probabilities $p_2$ for which Bob has a positive expected return on the game, expressed in the form $(a,1)$, where $a$ is a simplified fraction. Determine $a$.

### roll-dollar-deeds | Roll Dollar Deeds
You roll a standard, unbiased six-sided die and earn in dollars the number that shows up. Determine the amount you should pay to participate in this game, ensuring the expected net outcome is zero.

### shuffled-unions | Shuffled Unions
There are 9 married pairs standing in a row. They shuffle around and form $9$ pairs randomly and uniformly. Determine the expected number of married pairs that end up together. Note that pairs may also include individuals of the same gender (having $9$ males and $9$ females).

### square-lightbulb-game | Square Lightbulb Game
There are 4 lightbulbs placed at the corners of a square labeled A, B, C, and D. Initially, all bulbs are on. A player moves around the square in a fixed clockwise order (A → B → C → D → A → …). Each time the player takes a step from one corner to the next, they look at the bulb they are leaving. If that bulb is on, they flip (toggle) the state of the next bulb (turn it off if it was on, and on if it was off). If the bulb they are leaving is off, they do nothing to the next bulb. For example, starting at A, when moving to B the bulb at B is toggled because A is on. Continuing in this manner, after 4 steps the configuration becomes: A: on, B: off, C: on, D: off.

Determine the configuration of the bulbs after the 1000th step. (Solve this by hand without using a computer.)

### square-quest | Square Quest
Consider the following sequence of integers: 1, 4, 9, 16, 25. Determine the subsequent term in this progression.

### target-tower-takedown | Target Tower Takedown
An archer is aiming at targets. There are $4$ sets of identical targets, with $2$, $3$, $3$, and $4$ targets stacked vertically in each set, respectively. The archer first chooses a set and then shoots at the lowest target in that set that has not been hit. Once a set is fully depleted of targets, it cannot be chosen again. In how many sequences can the archer hit all the targets?

### tilted-coin-rivalry | Tilted Coin Rivalry
Annie and Bob engage in a game involving coin flips where both possess biased coins. The probability of Annie's coin showing heads is $\frac{1}{3}$. While for Bob's coin, it is $\frac{2}{5}$. They alternate turns with Annie starting. The first to flip a heads wins. What is the probability of Annie winning?

---

## Notes

Where each question above is covered. Similar questions are grouped as parts of one note.

| Question | Note |
|---|---|
| above-seven-hills | `above_seven_hills.md` (part 1) |
| ace-probability-playoff | `ace_probability_playoff.md` |
| binary-sibling-puzzle | `binary_sibling_puzzle.md` |
| canoe-clock-conundrum | `canoe_clock_conundrum.md` |
| card-chaos | `card_chaos.md` |
| card-select-strategy | `card_select_strategy.md` |
| cash-grab-conundrum | `roll_dollar_deeds.md` (part 4) |
| chance-boosting | `chance_boosting.md` |
| chasing-aces | `chasing_aces.md` |
| circular-puzzle-quandary | `circular_puzzle_quandary.md` |
| coin-dice-quest | `coin_dice_quest.md` |
| coin-flip-balance | `coin_flip_balance.md` (part 1) |
| coin-flip-dynamics | `coin_flip_dynamics.md` |
| coin-flip-synchronicity | `coin_flip_synchronicity.md` |
| conflicted-companions | `conflicted_companions.md` |
| dice-bet-dilemma | `dice_bet_dilemma.md` |
| dice-chase-duo | `dice_chase_duo.md` |
| dice-climb-challenge | `dice_climb_challenge.md` |
| dice-deja-vu | `dice_deja_vu.md` |
| dice-delight | `dice_delight.md` |
| dice-delight-value | `dice_delight_value.md` (parts 1 and 2) |
| dice-dilemma-decision | `dice_delight_value.md` (part 3) |
| dice-duality | `dice_duality.md` (part 1) |
| dice-duel | `dice_duel.md` (part 1) |
| dice-duel-balance | `dice_duel_balance.md` |
| dice-gamble-spread | `dice_option_puzzle.md` (part 2) |
| dice-option-puzzle | `dice_option_puzzle.md` (part 1) |
| dice-profit-anticipation | `dice_duel.md` (part 2) |
| dice-strategy-quest | `dice_strategy_quest.md` |
| dicey-multiples | `dicey_multiples.md` |
| die-dilemma | `die_dilemma.md` |
| double-trouble-dice | `double_trouble_dice.md` |
| egg-drop-challenge | `egg_drop_challenge.md` |
| equitable-odds-challenge | `equitable_odds_challenge.md` |
| even-quest-rolls | `even_quest_rolls.md` |
| fraction-fibbing | `fraction_fibbing.md` (part 1) |
| fraction-riddle-chain | `fraction_fibbing.md` (part 2) |
| heart-value-quest | `roll_dollar_deeds.md` (part 2) |
| last-roll-roulette | `last_roll_roulette.md` |
| lucky-card-draw | `roll_dollar_deeds.md` (part 3) |
| lunar-launch | `above_seven_hills.md` (part 2) |
| million-hunt-challenge | `million_hunt_challenge.md` |
| odd-faces-quest | `dice_duality.md` (part 2) |
| option-dice-value | `dice_option_puzzle.md` (part 3) |
| prime-roll-luck | `prime_roll_luck.md` (part 1) |
| prime-rollout-probability | `prime_roll_luck.md` (part 2) |
| regression-sum-magic | `regression_sum_magic.md` |
| risky-coin-wager | `coin_flip_balance.md` (part 2) |
| roll-dollar-deeds | `roll_dollar_deeds.md` (part 1) |
| shuffled-unions | `shuffled_unions.md` |
| square-lightbulb-game | `square_lightbulb_game.md` |
| square-quest | `fraction_fibbing.md` (part 3) |
| target-tower-takedown | `target_tower_takedown.md` |
| tilted-coin-rivalry | `tilted_coin_rivalry.md` |

---

## Already covered by other notes

These questions are the same as one already covered, so no new note was written.

| Optiver slug | Covered by |
|---|---|
| aging-circle-spin | Jane Street `age_circle_riddle.md` |
| basketball-decider | Citadel `basketball_decider.md` (part 1) |
| bean-weight-quest | Citadel `bean_weight_quest.md` (part 1) |
| clockface-clash | Jane Street `clockface_clash.md` (part 1) |
| crash-watch-probability | Jane Street `crash_watch_probability.md` |
| dicey-decisions | Jane Street `dicey_decisions.md` (part 1) |
| heads-every-time | Jane Street `biased_coin_puzzle.md` |
| heads-wins | Citadel `basketball_decider.md` (part 2) |
| quarter-time-twist | Jane Street `clockface_clash.md` (part 2) |
| dice-delight-dilemma | Optiver `dice_delight_value.md` (part 2): same three-roll game |

---

## Missing questions (2)

These two questions are on the Optiver list but were not in the supplied file, so they have no text and no note yet.

### spin-to-win | Spin To Win
MISSING: not in the supplied file. Page: https://quantquestions.app/questions/optiver/spin-to-win

### token-duel-strategy | Token Duel Strategy
MISSING: not in the supplied file. Page: https://quantquestions.app/questions/optiver/token-duel-strategy

# Combined Notes Index

This folder combines the notes that were first written per firm, in the Jane Street (`JS/`), Citadel (`Citadel/`) and Optiver (`Optiver/`) folders. Those folders were removed on 2026-12-01 and remain in the git history; this folder is now the only copy. Questions still missing are listed in `../missing_questions.md`.

- **Merged notes (18):** similar questions from different firms are combined into one multi-part note, with each part labeled by firm. Similar means the same method, as in `../agent.md` Section 8.
- **Copied notes (117):** every other note is copied unchanged, with an `Asked at:` line naming the firm or firms. Questions asked at several firms list all of them.
- **Total:** 147 notes: 135 from the 160 firm notes, plus 12 new SIG notes (2026-12-02).

---

## SIG questions (added 2026-12-02)

The 54 SIG questions were checked against every note. Notes that cover a SIG question name SIG in their `Asked at:` line or part labels.

| Outcome | Questions | Where |
|---|---:|---|
| Same as an existing question | 22 | SIG added to the firm label of the existing note |
| Similar to an existing note | 20 | Added as a `Variant (SIG)` to 15 notes |
| New | 12 | 12 new notes |

**Same as an existing question (22):** bean-weight-quest, biased-flip-picks, blue-overload-quest, chance-meeting, coin-clash, coin-conundrum, coin-flip-paradox, coin-flip-synchronicity, crimson-roll, dice-delight-dilemma, dice-gamble-spread, dicey-decisions, duel-mowers-dash, equitable-odds-challenge, ferry-flux, heads-prediction-puzzle, heads-wins, lantern-bridge-dash, last-roll-roulette, prime-dice-quest, royal-race-earnings, triple-toss-trail.

| SIG question | Added as a variant to |
|---|---|
| card-cascade-challenge, rising-hand-probability | `strictly_increasing_rolls` |
| charred-pancake-puzzle, toasty-odds | `bayes_evidence_updates` |
| cluster-count-chaos | `indicator_expectations` |
| coin-chase-duel | `pattern_waiting_times` |
| dice-divisor-duel, dice-duel-dominance | `alternating_first_success` |
| dice-divisors-delight | `dicey_multiples` |
| dice-median-quest | `dice_range_quest` |
| dual-gamble-algebra, market-bet-symmetry | `equitable_odds_challenge` |
| oil-gamble-option | `dice_option_puzzle` |
| painted-cube-puzzle, red-cube-hunt | `painted_cube_puzzles` |
| pond-paradox | `lilypad_countdown` |
| pooling-paradox | `duel_mowers_dash` |
| prime-playoff | `dice_bet_dilemma` |
| ripple-radius-race | `equal_growth_riddle` |
| twin-shuffle | `blue_overload_quest` |

**New notes (12):** `auction_gamble`, `betting_brilliance`, `coin_ratio_chase`, `double_five_quest`, `factorial_zero_quest`, `fishy_mathematics`, `leggy_livestock_logic`, `letter_blitz_strategy`, `odd_first_charm`, `parity_dance`, `tardy_pair_probability`, `unhappy_countdown`.

---

## By difficulty

Each note has a `Difficulty:` line. The rating is a judgment, not the source site’s label:

- **Easy:** one direct idea, such as counting outcomes, a complement or linearity of expectation.
- **Medium:** a standard technique applied in a few steps, such as Bayes’ theorem, conditioning on the first step or a short recursion.
- **Hard:** a non-obvious insight, an optimal-stopping or game argument, or a computation that needs care.

Multi-part notes list a rating for each part (and for any SIG variant) and take the level of their hardest part.

| Difficulty | Notes |
|---|---:|
| Easy | 57 |
| Medium | 64 |
| Hard | 26 |

### Easy (57)

`above_seven_hills`, `age_circle_riddle`, `at_least_once_odds`, `binary_fifteen_quest`, `binary_sibling_puzzle`, `binomial_head_counts`, `canoe_clock_conundrum`, `card_flip_gambit`, `card_gamble_value`, `cheesecake_geometry`, `cinema_seat_shuffle`, `circular_puzzle_quandary`, `clockface_clash`, `clockhand_reunion`, `colorful_coincidence`, `conflicted_companions`, `counting_ones_challenge`, `covariance_conundrum`, `dark_deck_dilemma`, `dice_bet_dilemma`, `dice_deja_vu`, `dice_ladder_expectation`, `dice_redux_quandary`, `dicey_dilemma`, `dicey_multiples`, `digit_jigsaw_quest`, `divisor_hunt`, `duel_mowers_dash`, `endless_square_roots`, `equal_growth_riddle`, `factorial_zero_quest`, `fair_door_hunt`, `fishy_mathematics`, `handshake_hoopla`, `height_harmony`, `leggy_livestock_logic`, `lilypad_countdown`, `lucky_even_tosses`, `million_hunt_challenge`, `passenger_puzzle_roll`, `pigeonhole_guarantees`, `power_surprise`, `prime_dice_quest`, `prime_pair_puzzle`, `regression_sum_magic`, `river_rush_riddle`, `roadside_roulette`, `roll_dollar_deeds`, `sock_pair_puzzle`, `strictly_increasing_rolls`, `tardy_pair_probability`, `target_tower_takedown`, `triangular_ant_trek`, `triple_ten_toss`, `triple_toss_trail`, `weighted_dice_duet`, `windy_pedal_puzzle`

### Medium (64)

`absolute_gap_expectations`, `alice_bob_coin_flips`, `alternating_first_success`, `auction_gamble`, `bayes_evidence_updates`, `bean_weight_quest`, `bearly_catching_five`, `betting_brilliance`, `blue_overload_quest`, `bread_slice_triangles`, `bullet_logic_roulette`, `card_chaos`, `card_select_strategy`, `chance_meeting`, `chasing_aces`, `coin_clash`, `coin_dice_quest`, `coin_flip_balance`, `concert_mystery_math`, `crash_watch_probability`, `deciding_roll_duels`, `dialing_dreams`, `dice_delight`, `dice_dilemma`, `dice_dilemma_delight`, `dice_option_puzzle`, `dice_range_quest`, `dice_triad_triumph`, `double_five_quest`, `double_trouble_dice`, `duo_draw_drama`, `equitable_odds_challenge`, `fives_roulette`, `fraction_fibbing`, `hat_chaos_calculus`, `indicator_expectations`, `intersecting_lines_probability`, `lantern_bridge_dash`, `letter_blitz_strategy`, `light_isolation_puzzle`, `line_division_puzzle`, `logarithmic_wonderland`, `matching_count_odds`, `max_stone_product`, `odd_first_charm`, `orb_forecast_challenge`, `orbital_reunion`, `ordered_triple_comparison`, `painted_cube_puzzles`, `parity_dance`, `pattern_waiting_times`, `poison_puzzle`, `rejection_sampling_tricks`, `reroll_or_keep`, `royal_race_earnings`, `scissor_showdown`, `sheep_paradox`, `speedy_trio_quest`, `square_lightbulb_game`, `stamp_sum_limit`, `triangular_square_quest`, `unhappy_countdown`, `unlinked_puzzle`, `win_by_two`

### Hard (26)

`bacterial_roulette`, `bust_on_six`, `card_flip_maximizer`, `chance_boosting`, `circle_eviction_enigma`, `circle_trio_gamble`, `classical_rabbit_hop`, `coin_ratio_chase`, `dice_completion_quest`, `dice_duel_balance`, `dice_duel_dynamics`, `dice_paradox_puzzle`, `dice_strategy_quest`, `egg_drop_challenge`, `even_quest_rolls`, `ferry_flux`, `handshake_couples`, `heads_marathon`, `high_rollers_expectation`, `king_flip_countdown`, `last_roll_roulette`, `marble_mindgame`, `optimal_die_strategy`, `parity_of_heads`, `spherical_harmony`, `weighted_die_strategy`

---

## Merged notes

| Combined note | Merged from |
|---|---|
| `absolute_gap_expectations.md` (Absolute Gap Expectations) | Jane Street `dice_delta_dance`, Citadel `absolute_expectation_twist` |
| `alternating_first_success.md` (Alternating First Success) | Jane Street `chamber_challenge`, Optiver `tilted_coin_rivalry` |
| `at_least_once_odds.md` (At Least Once Odds) | Jane Street `dice_duel_dilemma`, Citadel `bullseye_odds` |
| `bayes_evidence_updates.md` (Bayes Evidence Updates) | Jane Street `biased_coin_puzzle`, Jane Street `biased_flip_picks`, Jane Street `dice_dilemma_2`, Citadel `prep_odds_mixup` |
| `binomial_head_counts.md` (Binomial Head Counts) | Jane Street `coin_flip_quartet`, Citadel `heads_below_five`, Optiver `prime_roll_luck` |
| `bust_on_six.md` (Bust On Six) | Jane Street `lucky_streak_gamble`, Optiver `die_dilemma` |
| `deciding_roll_duels.md` (Deciding Roll Duels) | Jane Street `even_odd_duel`, Citadel `dice_gamble_quandary`, Optiver `dice_duel` |
| `handshake_couples.md` (Handshake Couples) | Jane Street `handshake_enigma`, Citadel `handshake_puzzle` |
| `indicator_expectations.md` (Indicator Expectations) | Jane Street `lucky_door_rollers`, Optiver `shuffled_unions` |
| `matching_count_odds.md` (Matching Count Odds) | Citadel `coin_toss_parity`, Optiver `coin_flip_synchronicity` |
| `painted_cube_puzzles.md` (Painted Cube Puzzles) | Jane Street `blue_cube_mystery`, Jane Street `cubed_color_chance`, Citadel `painted_cubes_quest` |
| `parity_of_heads.md` (Parity Of Heads) | Jane Street `flip_symmetry`, Jane Street `coin_flip_paradox`, Optiver `dice_duality` |
| `pattern_waiting_times.md` (Pattern Waiting Times) | Citadel `double_dice_delight`, Optiver `dice_chase_duo` |
| `pigeonhole_guarantees.md` (Pigeonhole Guarantees) | Jane Street `birthday_bonanza`, Jane Street `sock_grab_dilemma` |
| `rejection_sampling_tricks.md` (Rejection Sampling Tricks) | Jane Street `dice_fusion_fun`, Optiver `coin_flip_dynamics` |
| `reroll_or_keep.md` (Reroll Or Keep) | Jane Street `dicey_decisions`, Citadel `dice_strategy_duel`, Optiver `dice_delight_value` |
| `strictly_increasing_rolls.md` (Strictly Increasing Rolls) | Jane Street `dice_ascendancy_exploration`, Optiver `dice_climb_challenge` |
| `win_by_two.md` (Win By Two) | Citadel `basketball_decider`, Optiver `ace_probability_playoff` |

---

## Copied notes

### From Jane Street (47)

`age_circle_riddle`, `alice_bob_coin_flips`, `bacterial_roulette`, `bearly_catching_five`, `binary_fifteen_quest`, `bullet_logic_roulette`, `card_flip_gambit`, `card_flip_maximizer`, `card_gamble_value`, `classical_rabbit_hop`, `clockface_clash`, `clockhand_reunion`, `coin_clash`, `concert_mystery_math`, `counting_ones_challenge`, `crash_watch_probability`, `dice_completion_quest`, `dice_duel_dynamics`, `dice_redux_quandary`, `dice_triad_triumph`, `dicey_dilemma`, `digit_jigsaw_quest`, `duel_mowers_dash`, `ferry_flux`, `heads_marathon`, `lantern_bridge_dash`, `light_isolation_puzzle`, `line_division_puzzle`, `max_stone_product`, `optimal_die_strategy`, `orb_forecast_challenge`, `orbital_reunion`, `ordered_triple_comparison`, `passenger_puzzle_roll`, `poison_puzzle`, `power_surprise`, `prime_dice_quest`, `prime_pair_puzzle`, `river_rush_riddle`, `roadside_roulette`, `scissor_showdown`, `speedy_trio_quest`, `stamp_sum_limit`, `triple_ten_toss`, `triple_toss_trail`, `weighted_die_strategy`, `windy_pedal_puzzle`

### From Citadel (41)

`bean_weight_quest`, `blue_overload_quest`, `bread_slice_triangles`, `chance_meeting`, `cheesecake_geometry`, `cinema_seat_shuffle`, `circle_eviction_enigma`, `circle_trio_gamble`, `colorful_coincidence`, `covariance_conundrum`, `dark_deck_dilemma`, `dialing_dreams`, `dice_dilemma`, `dice_dilemma_delight`, `dice_ladder_expectation`, `dice_paradox_puzzle`, `dice_range_quest`, `divisor_hunt`, `duo_draw_drama`, `endless_square_roots`, `equal_growth_riddle`, `fair_door_hunt`, `fives_roulette`, `handshake_hoopla`, `hat_chaos_calculus`, `height_harmony`, `high_rollers_expectation`, `intersecting_lines_probability`, `king_flip_countdown`, `lilypad_countdown`, `logarithmic_wonderland`, `lucky_even_tosses`, `marble_mindgame`, `royal_race_earnings`, `sheep_paradox`, `sock_pair_puzzle`, `spherical_harmony`, `triangular_ant_trek`, `triangular_square_quest`, `unlinked_puzzle`, `weighted_dice_duet`

### From Optiver (29)

`above_seven_hills`, `binary_sibling_puzzle`, `canoe_clock_conundrum`, `card_chaos`, `card_select_strategy`, `chance_boosting`, `chasing_aces`, `circular_puzzle_quandary`, `coin_dice_quest`, `coin_flip_balance`, `conflicted_companions`, `dice_bet_dilemma`, `dice_deja_vu`, `dice_delight`, `dice_duel_balance`, `dice_option_puzzle`, `dice_strategy_quest`, `dicey_multiples`, `double_trouble_dice`, `egg_drop_challenge`, `equitable_odds_challenge`, `even_quest_rolls`, `fraction_fibbing`, `last_roll_roulette`, `million_hunt_challenge`, `regression_sum_magic`, `roll_dollar_deeds`, `square_lightbulb_game`, `target_tower_takedown`

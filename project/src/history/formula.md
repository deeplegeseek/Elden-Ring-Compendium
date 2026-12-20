# Motion Values

> Source: Community [Motion Values Spreadsheet](https://docs.google.com/spreadsheets/d/1j4bpTbsnp5Xsgw9TP2xv6d8R4qk0ErpE9r_5LGIDraU/edit?gid=0#gid=0) (App Ver. 1.16.1)
> Interactive explorer: [Elden Ring Frame Data Explorer](https://er-frame-data.nyasu.business/)

## What Are Motion Values

Motion Values (MVs) are hidden multipliers assigned to every attack in the game. They determine what percentage of your weapon's total Attack Rating (AR) is applied when you land a hit.

```
Damage Input = Attack Rating × (MV ÷ 100)
```

Example: AR 500 with an MV of 120 → `500 × 1.20 = 600` base damage before defense and negation modifiers.

MVs vary by weapon class, specific weapon, and the exact attack used (e.g., 1H R1 chain position, jumping attacks, charged heavies). Heavy slow attacks have higher MVs to compensate for their longer animation time.

## Typical Motion Values by Weapon Class

### 1H Light Attack (R1) Chain

The standard R1 combo — these are the most commonly used attacks.

| Weapon Class | R1 1 | R1 2 | R1 3 | R1 4 | R1 5 | Jump R1 |
|---|---|---|---|---|---|---|
| Dagger | 100 | 101 | 102 | 103 | 104 | 107 |
| Straight Sword | 100 | 101 | 102 | 103 | 110 | 107 |
| Greatsword | 100 | 101 | 102 | 110 | — | 107 |
| Colossal Sword | 100 | 102 | 108 | — | — | 107 |
| Thrusting Sword | 100 | 101 | 102 | 103 | 104 | 107 |
| Curved Sword | 100 | 101 | 102 | 103 | 104 | 107 |
| Katana | 100 | 101 | 102 | 103 | 110 | 110 |
| Twinblade | 100 | 101 | 105 | — | — | 97 |
| Axe | 100 | 101 | 102 | 110 | — | 107 |
| Hammer | 100 | 101 | 102 | 110 | — | 107 |
| Flail | 100 | 101 | 102 | 110 | — | 107 |
| Spear | 100 | 101 | 102 | 103 | — | 107 |
| Halberd | 100 | 101 | 102 | 110 | — | 107 |
| Reaper | 100 | 101 | 102 | 103 | — | 107 |
| Whip | 100 | 101 | 102 | 103 | 110 | 107 |
| Fist | 100 | 101 | 65+65 | — | — | 85 |
| Claw | 100 | 101 | 65+65 | — | — | 90 |
| Light Greatsword | 100 | 101 | 102 | 103 | 70+80 | 107 |
| Backhand Blade | 100 | 101 | 102 | 103 | 104 | 107 |
| Hand-to-Hand | 100 | 92+92 | 60+60+60 | — | — | 92+92 |
| Perfume Bottle | 100 | 101 | 102 | 103 | — | 107 |
| Thrusting Shield | 100 | 101 | 102 | 103 | — | 107 |

### Heavy Attacks (R2 / Charged R2)

| Weapon Class | 1H R2 1 | 1H Ch.R2 1 | 2H R2 1 | 2H Ch.R2 1 |
|---|---|---|---|---|
| Dagger | 120 | 150 | 125 | 155 |
| Straight Sword | 125 | 160 | 130 | 165 |
| Greatsword | 125 | 160 | 130 | 165 |
| Colossal Sword | 125 | 165 | 139 | 178 |
| Thrusting Sword | 125 | 165 | 130 | 170 |
| Curved Sword | 125 | 50+160 | 130 | 50+165 |
| Katana | 125 | 160 | 130 | 165 |
| Axe | 120 | 155 | 130 | 165 |
| Hammer | 120 | 155 | 130 | 165 |
| Spear | 120 | 150 | 125 | 155 |
| Halberd | 120 | 160 | 130 | 165 |

### Two-Handed Bonus

Two-handing typically grants **+3% to +14%** higher MVs on R1 attacks (Colossal weapons get the largest 2H bonus) and larger gains on R2/charged attacks. The 2H multiplier on Strength (1.5×) is separate from and multiplicative with the MV increase.

### Critical Attacks (Riposte / Backstab)

See `CriticalDamage.md` for the full weapon class multipliers. The MV spreadsheet confirms:
- Standard dagger riposte: **546%** (for Dagger with 130 crit)
- Misericorde riposte: **588%** (with 140 crit)
- Colossal sword riposte: 53% + 368% (two-hit)
- Large PvE riposte has separate (higher) multipliers

### Jumping Attacks

Most weapon classes: 1H Jump R1 ≈ **107%**, 2H Jump R1 ≈ **112%**. Jump R2 values are higher (~122–135%). Jumping attacks are efficient because they benefit from both the Claw Talisman (+15%) and Raptor's Black Feathers (+10%).

## Special Weapon Notes

- **Bloodhound's Fang** has unique follow-up R2 MVs (118/142 on 1H, 128/151 on 2H) — higher than the standard Curved Greatsword values
- **Wing of Astel** R2s fire projectiles (150 MV each) in addition to melee hits
- **Erdsteel Dagger** / **Fire Knight's Shortsword** / **Blade of Calling** / **Black Knife** have double-hit R2s (90+90, 110+110 charged)
- **Ruins Greatsword** charged R2s have an AoE component (55 MV)
- **Sword Lance** (Heavy Thrusting Sword) running R2 is triple-hit: 45+45+110

## Other Hidden Multipliers (Same Spreadsheet)

### Stamina Cost per R1 by Weapon Class

| Weapon Class | 1H R1 | 2H R1 | Tier |
|---|---|---|---|
| Hand-to-Hand | 5 | 4+4 | Very light |
| Fist / Claw | 8 | 7+7 | Very light |
| Torch / Sacred Seal | 8 | 10 | Very light |
| Dagger | 9 | 11 | Light |
| Small Shield | 9 | 11 | Light |
| Curved Sword | 10 | 13 | Light |
| Perfume Bottle | 10 | 13+0 | Light |
| Straight Sword / Light Greatsword | 11 | 13–14 | Medium |
| Hammer | 11 | 14 | Medium |
| Katana / Axe / Beast Claw | 12 | 13 | Medium |
| Thrusting Sword | 8 | 10 | Stamina-efficient |
| Heavy Thrusting Sword | 14 | 14 | Medium |
| Greatsword / Curved Greatsword / Great Katana / Halberd / Reaper / Whip | 15 | 18 | Heavy |
| Greataxe / Great Hammer | 16 | 19 | Heavy |
| Colossal Sword / Great Spear | 19 | 22–23 | Very heavy |
| Colossal Weapon | 20 | 24 | Very heavy |

2H R1 costs ~20% more than 1H. Thrusting Swords are notably efficient (8).

### Status Effect Buildup Multipliers per Attack

Source: Status MVs sheet.

| Attack Type | Multiplier |
|---|---|
| 1H R1 (all weapon classes) | **100%** of weapon's listed status value |
| 2H R1 (standard classes) | **100%** — same as 1H |
| 2H R1 (paired weapons: Fist, Claw, Hand-to-Hand, Perfume Bottle) | **65% per hit** (split across 2 hits = 130% total) |
| 2H R1 (Twinblade) | **50% + 100%** (150% total) |
| 2H R1 (Backhand Blade) | **60% + 65%** (125% total) |

**Key**: No weapon class dilutes status buildup on 1H R1. Paired weapons gain extra buildup from multi-hit 2H chains.

### Weapon Buff Multipliers

Source: Weapon Buff MVs sheet.

| Attack Type | Multiplier |
|---|---|
| 1H R1 (all classes) | **100%** — full buff applied |
| 2H R1 (standard classes) | **100%** |
| 2H R1 (paired weapons: Fist/Claw/etc.) | **90% per hit** (split = 180% total) |
| Charged R2 (standard) | **100%** |
| Charged R2 (multi-hit: Curved Sword, Spear, Reaper) | **50% + 100% = 150% total** |

Weapon buffs (spells, greases, resins) are NOT diluted by weapon class — they always apply at 100% per 1H hit.

### Stamina Damage Values

| Weapon Class | Base | 1H MV | 2H MV |
|---|---|---|---|
| Fist | 10 | 100% | 90%+90% |
| Staff / Seal | 20 | 100% | 200% |
| Dagger / Thrusting Sword | 30 | 100% | 120% / 200% |
| Claw / Beast Claw | 36 | 100% | 90%+90% |
| Spear | 40 | 100% | 120% |
| Whip / Perfume Bottle / Torch | 42 | 100% | 120–140% |
| Straight Sword / Curved Sword / Katana / Twinblade / Backhand Blade | 45 | 100% | 120% |
| Heavy Thrusting Sword | 47 | 100% | 200% |
| Hand-to-Hand | 50 | 100% | 90%+90% |
| Hammer | 51 | 100% | 120% |
| Great Katana | 52 | 100% | 120% |
| Light Greatsword / Axe | 53 | 100% | 120–200% |
| Reaper | 55 | 100% | 120% |
| Flail | 56 | 100% | 120% |
| Great Spear / Halberd / Medium Shield | 61 | 100% | 120% |
| Greatshield | 62 | 100% | 120% |
| Colossal Sword | 63 | 100% | 120% |
| Curved Greatsword | 64 | 100% | 120% |
| Greatsword | 66 | 100% | 120% |
| Colossal Weapon | 84 | 100% | 120% |
| Greataxe | 90 | 100% | 120% |

Thrusting weapons (Thrusting Sword, Heavy Thrusting Sword, Axe, Staff) have 200% 2H stamina damage MV — meaning they do double stamina damage when two-handed.

## Community Resources

- **[Full Motion Values Spreadsheet](https://docs.google.com/spreadsheets/d/1j4bpTbsnp5Xsgw9TP2xv6d8R4qk0ErpE9r_5LGIDraU/edit?gid=0#gid=0)** — Every weapon, every attack, App Ver. 1.16.1
- **[Frame Data Explorer](https://er-frame-data.nyasu.business/)** — Interactive web tool for viewing frame data and MVs
- **[Awesome Elden Ring](https://github.com/sovietspaceship/awesome-elden-ring)** — Curated list of all community tools and data resources

## How to Use MVs in Damage Calculation

```
Damage per type = (1 − Negation) × Defense Multiplier × AR × (MV ÷ 100)
```

Where AR already includes stat scaling, weapon upgrades, and buffs. The MV is applied per damage type. See `CalculatingDamage.md` for the full formula chain.

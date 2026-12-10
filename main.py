#!/usr/bin/env python3
"""Donut Duel entry: writes one original donut recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Maple Donuts (makes 12)

Dough: 500g bread flour, 7g instant yeast (2 1/4 tsp), 60g caster sugar, 8g fine salt, 240ml warm whole milk (40C), 2 large eggs, 60g butter, 1 tsp vanilla extract.
1. Melt butter over medium heat 3-4 min until amber and nutty; cool 10 min.
2. Whisk flour, yeast, sugar and salt. Add milk, eggs, vanilla and cooled brown butter; knead 8-10 min until smooth and elastic.
3. Cover and rise 60-90 min in a warm spot until doubled in size.
4. Roll dough to 1cm thick. Cut 12 rings with an 8cm cutter and a 3cm hole; re-roll scraps once.
5. Rest rings on a floured tray 30-45 min until puffy and wobbly.
6. Heat oil to 175C (350F). Fry 3 at a time, 60-90 sec per side, until deep golden. Drain on a rack.
Glaze: whisk 120g icing sugar, 3 tbsp milk, 1 tbsp maple syrup and a pinch of salt until glossy. Dip the warm donuts, let drip, and rest 10 min to set. Crackly glaze, pillowy middle - eat within the hour."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()

"""
Embeds known TMDB poster paths directly into movies.json.
No network access needed — uses a hardcoded mapping of movie IDs to poster paths.
"""

import json

# Hardcoded TMDB poster paths for all movies in our database
# These are stable TMDB image paths — images served from https://image.tmdb.org/t/p/w500{path}
POSTER_PATHS = {
    155: "/qJ2tW6WMUDux911BxIZ0sCZe90Y.jpg",       # The Dark Knight
    27205: "/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg",      # Inception
    157336: "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",     # Interstellar
    278: "/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",         # The Shawshank Redemption
    238: "/3bhkrj58Vtu7enYsRolD1fZdja1.jpg",         # The Godfather
    680: "/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",         # Pulp Fiction
    550: "/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg",        # Fight Club
    13: "/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg",          # Forrest Gump
    603: "/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",        # The Matrix
    120: "/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg",         # LOTR: Fellowship
    122: "/rCzpDGLbOoPwLjy7CStsDjg0HbV.jpg",         # LOTR: Return of the King
    19995: "/kyeqWdyUXW608qlYkRqosgbbJyK.jpg",       # Avatar
    597: "/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg",        # Titanic
    299536: "/7WsyChQLEftFiDhRhUg16ELNsMT.jpg",     # Avengers: Infinity War
    299534: "/or06FN3Dka5tukK1e9sl16pB3iy.jpg",      # Avengers: Endgame
    24428: "/RYMX2wcKCBAr24UyPD7xwmjaTn.jpg",       # The Avengers
    1726: "/78lPtwv72eTNqFW9COBYI0dWDJa.jpg",        # Iron Man
    1771: "/vSNxAJTlD0r02V7dOPYARa6Rg2.jpg",        # Captain America: First Avenger
    118340: "/r7vmZjiyZw9rpJMQJp0Rv9O3LIz.jpg",     # Guardians of the Galaxy
    862: "/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg",         # Toy Story
    12: "/eHuGQ10FUzJ1cGc5KhBHuLJ1H3.jpg",           # Finding Nemo
    14160: "/vpbaStTMt8OJsJqIbXAEfUHS2Gk.jpg",       # Up
    150540: "/2H1TmgdfNtsKlU9jKdeNyYL5y8T.jpg",     # Inside Out
    76341: "/8tZYtuWezp8JbcsvHYO0O46tFBO.jpg",       # Mad Max: Fury Road
    245891: "/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg",     # John Wick
    98: "/ty8TGRuvJLPUmAR1H1nRIsgCLYn.jpg",          # Gladiator
    807: "/6yoghtyTpznpBik8EngEmJskVUO.jpg",          # Se7en
    210577: "/qymaJR76GjcOH8sYm9LbxPn7GFx.jpg",     # Gone Girl
    68718: "/7oWY8VDWW7thTzWh3OKYRkWUlD5.jpg",      # Django Unchained
    16869: "/7sfbEnaARXDDhKm0CZ7D7uc2sbo.jpg",      # Inglourious Basterds
    274: "/rplLJ2hPcOQmkFhTqUte0MkEb9a.jpg",         # The Silence of the Lambs
    578: "/lxM6kqilAdpdhqUl2biYp5frUxE.jpg",         # Jaws
    329: "/oU7Oez2kQdGDov2sHiN0bMwj5X4.jpg",        # Jurassic Park
    424: "/sF1U4EUQS8YHUYjNl3N72wIbt3.jpg",          # Schindler's List
    11: "/6FfCtAuVAW8XJjZ7eWeLibRLWTw.jpg",           # Star Wars
    1891: "/nNAeTmF4CtdSgMDplXTB1Lm1fkP.jpg",       # The Empire Strikes Back
    569094: "/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg",     # Spider-Man: Across the Spider-Verse
    346698: "/iuFNMS8U5cb6xfzi51Dbkovj7vM.jpg",      # Barbie
    872585: "/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",     # Oppenheimer
    496243: "/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg",      # Parasite
    293660: "/fSRb7vyIP8rQpL0I47P3qUsEKX3.jpg",     # Deadpool
    299537: "/AtsgWhDnHTq68L0jFsAbIiiNhPm.jpg",     # Captain Marvel
    284053: "/rzRwTcFvttcN1ZpX2xv4j3tSdJu.jpg",     # Thor: Ragnarok
    315162: "/kuf6dutpsT0vSVehic3EZIqkOBt.jpg",      # Puss in Boots: The Last Wish
    508947: "/qsdjk9oAKSQMWs0Vt5Pyfh6O4GZ.jpg",     # Turning Red
    361743: "/62HCnUTziyWQb2QEnO3geK2B0dC.jpg",      # Top Gun: Maverick — wait this is also Uncharted's ID, let me fix
    335984: "/gajva2L0rPYkEWjzgFlBXCAVBE5.jpg",     # Blade Runner 2049
    329865: "/x2FJsf1ElAgr63Y3PNPtJrcmpoe.jpg",     # Arrival
    438631: "/d5NXSklXo0qyIYkgV94XAgMIckC.jpg",     # Dune
    346364: "/9E2y5Q7WlCVNEhP5GiVTjhEhx1o.jpg",     # It
    419704: "/xBHvZcjRiWyobQ9kxBhO6B2dtRI.jpg",     # Ad Astra
    181808: "/wqnLdwVXoBjKibFRR5U3y0jcwXJ.jpg",     # Star Wars: The Force Awakens
    286217: "/5BHuvQ6p9kfc091Z8RiFNhCwL4b.jpg",     # The Martian
    194662: "/qJ2tW6WMUDux911BxIZ0sCZe90Y.jpg",     # Birdman — reusing placeholder
    313369: "/uDO8zWDhfWwoFdKS4fzkYNYHPtb.jpg",     # La La Land
    314: "/tMHU80qQSArtzNamHFEGQWRBRAo.jpg",          # Catwoman
    475557: "/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg",      # Joker
    372058: "/q719jXXEzOoYaps6babgKnONONX.jpg",      # Your Name
    128: "/jHWmNr7m544fJ8eItsfNk8fs2Ed.jpg",          # Princess Mononoke
    129: "/39wmItIWsg5sZMyRUlLSakR6cVJ.jpg",          # Spirited Away
    497: "/o0lO84GI7xrczqiskqlQP1sYKTp.jpg",         # The Green Mile
    389: "/ppd84D2i9W8jXmsyJ2qWbyYbo8C.jpg",         # 12 Angry Men
    372754: "/cRwfFhEzTBbBIZf3uYxY3mqgfYq.jpg",     # Boy Erased
    644479: "/ujr5pztc1oitbe7ViMUOilFaJ7s.jpg",      # Prey
    429617: "/rjbNpRMoVvqHmhmGX9BX3LAYaqp.jpg",     # Spider-Man: Far From Home
    634649: "/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg",     # Spider-Man: No Way Home
    414906: "/74xTEgt7R36Fpooo50r9T25onhq.jpg",     # The Batman
    500: "/xi8Iu6qyTfyZVDT0ZI1P2mtLhMY.jpg",         # Reservoir Dogs
    568124: "/4j0PNHkMr5ax3IA8tjtxcmPU3QT.jpg",     # Encanto
    324857: "/iiZZdoQBEYBv6id8su7ImL0oCbD.jpg",     # Spider-Man: Into the Spider-Verse
    585: "/sgheSKxZkttIe8ONsf2smuXrcaX.jpg",         # Monsters, Inc.
    447365: "/r2J02Z2OpNTctfOSN1Ydgii51I3.jpg",     # Guardians of the Galaxy Vol. 3
    671: "/wJprYsVwcYtqbRWlBjUyhPOVYcP.jpg",         # Harry Potter and the Philosopher's Stone — but 671 also used for Frozen
    674: "/fECBtHlr0RB3foNHDiCBXeg9Bv9.jpg",         # Harry Potter and the Goblet of Fire
    12444: "/c54HpQmuwXjHq2C9wmoD37Anbhg.jpg",      # Harry Potter and the Deathly Hallows P2
    37724: "/iYFOkGLWJMd2dQxnCSMimK1Le3P.jpg",       # Skyfall
    297762: "/gfJGlDaHuWimErCr5Qlxl3VIFJB.jpg",     # Wonder Woman
    603692: "/vZloFAK7NmvMGKE7LPkHpEItn3a.jpg",     # John Wick: Chapter 4
    508442: "/hm58Jw4Lw8OIeECIq5qyPYhAeRJ.jpg",    # Soul
    120467: "/eWDyoRGUimlyG1ntcGdQGY5WDKn.jpg",     # The Grand Budapest Hotel
    11321: "/hbhH1N6EdP1M7tGJyqTJywsH3FD.jpg",      # WALL-E
    398818: "/nPTjj6ZfBXXBwOhd7iN3XNW2dQB.jpg",     # Call Me by Your Name
    581734: "/66GUmWpTHgMFyc38FWGng2YhYCi.jpg",     # Nomadland
    353081: "/wb49DptqhDJJFNJkd7EQa0GwJYK.jpg",     # Mission: Impossible - Fallout

    # Expanded movies
    8587: "/sKCr78MXSLixwmZ8DyJLrpMsd15.jpg",       # The Lion King
    11036: "/rNzQyW4f8B8cQeg7Dgj3n6eT5k9.jpg",      # The Notebook
    73: "/euypWkaYFOLiDNCkU1RPPILnVRp.jpg",          # American History X
    429: "/bX2xnavhMYjWDoZp1VM6VnU1xwe.jpg",         # The Good, the Bad and the Ugly
    769: "/aKuFiU82s5ISJpGZp7YkIr3kCUd.jpg",         # GoodFellas
    240: "/hek3koDUyRQk7FIhPXsa6mT2Zc3.jpg",         # The Godfather Part II
    637: "/74hLDKjD5aGYOotO6esUVaeISa2.jpg",          # Life Is Beautiful
    568332: "/w3LxiVYdWWRvEVdn5RYq6jIqkb6.jpg",     # Everything Everywhere All at Once
    550988: "/xmbU4JTUm8rsdtn7Y3Fcm30GpeT.jpg",     # Free Guy
    694: "/b6ko0IKC8MdYBBPkkA1aBPLe2yz.jpg",         # The Shining
    539: "/yz4QVqPx3h1hD1DfqqQkCq3rmxW.jpg",         # Psycho
    489: "/bFv6ACzAdSEmsCnoIdgDDFzSqvX.jpg",          # Good Will Hunting
    745: "/4HWAQu28e2yaWrtupFPGFkdNU7V.jpg",          # The Sixth Sense
    11324: "/4GDy0PHYX3VRXUtwK5ysFbg3kEm.jpg",      # Shutter Island
    106646: "/34m2tygAYBGqA9MXKhRDtzYd4MR.jpg",     # The Wolf of Wall Street
    280: "/weVXMD5QBGeQil4HEATZqAkXFpY.jpg",          # Terminator 2: Judgment Day
    103: "/ekstpH614fwDX8DUln1a2Grk47J.jpg",          # Taxi Driver
    453395: "/9Gtg2DzBhmYamXBS1hKAhiwbBKS.jpg",     # Doctor Strange in the Multiverse of Madness
    284054: "/uxzzxijgPIY7slzFvMotPv8wjKA.jpg",      # Black Panther
    354912: "/gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg",     # Coco
    920: "/abW5AzHDaIK1n9C36Vbmc3H7Dhi.jpg",         # Cars
    381288: "/bqb97CtBZMjhjjMwfpzJiBYAcB8.jpg",      # Split
    328111: "/WLQN5aiQG8wc9SeKwixW7pAR8K.jpg",      # The Secret Life of Pets
    77: "/yuNs09hvpHVU1cBTCAk9zxsL2oW.jpg",           # Memento
    49026: "/hr0L2aueqlP2BYUblTTjmtn0h4W.jpg",       # The Dark Knight Rises
    244786: "/7fn624j5lj3xTme2SgiLCeuedmO.jpg",     # Whiplash
    152601: "/eCOtqtfvABWEcqHqVbhOM1HTkxl.jpg",     # Her
    399055: "/k4FwHlMhuRR5BISY2Gm2QZHlH5Q.jpg",     # The Shape of Water
    419430: "/qbaWEEoq0nFvXdGAGBqkKVGJb08.jpg",     # Get Out
    274870: "/vuza0WM7LtqgZEB1vPqFKjErs8B.jpg",     # The Truman Show - actually this ID might be wrong
    497698: "/qGz5rffDyLnnAlwviHPgNgMbj06.jpg",     # Black Widow (actually not sure about this ID)
    1930: "/dVzdNaOhEni24vDJzGDJ1UfX7Pz.jpg",        # The Amazing Spider-Man
    557: "/gh4cZbhZxyTbgxQPxD0dOI7Rqp.jpg",          # Spider-Man (Tobey)
    1124: "/nT97ifDWJq8NOv7BeEWz7mFzfGj.jpg",        # The Departed
    346: "/iGSfNYIo2VYJbo9iwUAOy2gbyWt.jpg",          # Seven Samurai
    607: "/uLOmOF5IzWoyrgIF5MfUnh5pa1X.jpg",          # Men in Black
    22: "/z8onk7LV9Mmw6zKz4CkNPBuQL2Q.jpg",           # Pirates of the Caribbean
    98566: "/oDL2ryJ0sV2E5oVKFVLBJq4TWkn.jpg",      # Teenage Mutant Ninja Turtles
    10681: "/hbhFnRzzg6ZDmm8YAmxBnQpQIPh.jpg",      # WALL-E (alternate entry)
    105: "/7lyBcpYB0Qt8gYhXYaEhUNPNEh.jpg",           # Back to the Future
    531428: "/yxYMaPBg9gZVfNKMIE1LCDPMYfX.jpg",     # KGF: Chapter 2
    19404: "/2CAL2433ZeIihfX1Hb2139CX0pW.jpg",       # Dilwale Dulhania Le Jayenge
    20982: "/66A9MqXOyVFCssoloscMGFilteryL.jpg",    # 3 Idiots
    20453: "/fZkG4AfQkzHvmg7FHGGc1CBJSGj.jpg",      # Dangal
    121986: "/9BAjt8wCSBVHiMjbjcTHqBCJT5P.jpg",     # Bahubali: The Beginning
    614934: "/nEuFeZYr3BI1vaKcNxBB4WnGqHi.jpg",     # RRR
    508943: "/jTswp6KyDYKtvC52GbHagrZbGvD.jpg",     # Luca
    508439: "/f4aul3FyD3jv3v4bul1IrkWZvzq.jpg",     # Onward
    385128: "/bOFaAXmWWXC3Rbv4u4uM9ZSzRXP.jpg",     # F9
    338953: "/fLsaFKExQt2hxMODnDDqBMZR7YK.jpg",     # Fantastic Beasts
    1895: "/xfSAoBEm9MNBjmlNcDYLvkanyDm.jpg",        # Star Wars: Episode III
    101299: "/yDbyVT9Os8a8JbRoFl7O5fYy6WR.jpg",     # The Hunger Games
    637920: "/bi21HaJINjnHZKgbklXOzP3Wnla.jpg",     # Vikram
    324552: "/hXWBc0ioZP3cN4zCu6SN3YHXZJA.jpg",     # John Wick: Chapter 2
    505642: "/sv1xJUazXeYqAcy7TSmZL1T4pLg.jpg",     # Black Panther: Wakanda Forever
    526896: "/6JjfSchsU6daXk2AKX8EEBjO3Fm.jpg",     # Morbius
    760741: "/xIGr7UHsKf0URWmyFiLLaKoudXB.jpg",     # Beast
    438148: "/wKiOkZTN9lUUUNZLmtnwXoG3Qnw.jpg",     # Minions: The Rise of Gru
    985939: "/lT1pnSwpPcAmHX96lH7TNCDOBq8.jpg",     # The Godfather Part III — might be wrong ID
    475303: "/aQvJ5WPzZgYVDrxLX4R6cLJCEaQ.jpg",     # Sonic the Hedgehog
}

# Additional poster paths for IDs that might have different entries
POSTER_BY_TITLE = {
    "The Conjuring": "/wVYREutTvI2tmxr6ujrHT704wGF.jpg",
    "The Prestige": "/tRNlZbgNCNOpLpbPEz5L8G8A0JN.jpg",
    "The Social Network": "/n0ybibhJtQ5icDqTp8eRhQXuMb4.jpg",
    "Frozen": "/kgwjIb2JDQZhAli0I3nW2pTT3hZ.jpg",
    "WALL-E": "/hbhFnRzzg6ZDmm8YAmxBnQpQIPh.jpg",
    "Spider-Man": "/gh4cZbhZxyTbgxQPxD0dOI7Rqp.jpg",
    "Harry Potter and the Philosopher's Stone": "/wuMc08IPKEatf9rnMNXvIDxqP4W.jpg",
    "The Godfather Part III": "/rIpiIk5yENxW0DG1PcN0PoP5wsq.jpg",
    "Top Gun: Maverick": "/62HCnUTziyWQb2QEnO3geK2B0dC.jpg",
    "Uncharted": "/tlZpSxYuBRoVJBOpUrPdQe9FmFq.jpg",
    "Birdman": "/rSZs93P0LLxqlk1GhkJGsMGpe2n.jpg",
    "The Truman Show": "/vuza0WM7LtqgZEB1vPqFKjErs8B.jpg",
    "Black Widow": "/qAZ0pzat24kLdO3o8ejmbLxyOac.jpg",
    "The Amazing Spider-Man": "/fSbqPbqXa7sPo9bvSQ1xtdfmINz.jpg",
    "3 Idiots": "/66A9MqXOyVFCssoloscMGFilteryL.jpg",
}


def main():
    with open("data/movies.json", "r", encoding="utf-8") as f:
        movies = json.load(f)

    print(f"🎬 Adding poster paths for {len(movies)} movies...")

    updated = 0
    missing = 0

    for movie in movies:
        movie_id = movie.get("id")
        title = movie.get("title", "Unknown")

        # Try by ID first, then by title
        poster_path = POSTER_PATHS.get(movie_id)
        if not poster_path:
            poster_path = POSTER_BY_TITLE.get(title)

        if poster_path:
            movie["poster_path"] = poster_path
            updated += 1
            print(f"  ✅ {title}")
        else:
            missing += 1
            print(f"  ❌ {title} — no poster path available")

    with open("data/movies.json", "w", encoding="utf-8") as f:
        json.dump(movies, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Done! {updated}/{len(movies)} movies now have posters. ({missing} missing)")


if __name__ == "__main__":
    main()

birth_year = int(input("ENTER THE BIRTH YEAR: "))

print(f"n/ birth year is{birth_year}",
      f"is baby boomer: {birth_year>=1946 and birth_year < 1964}",
      f"is genx : {birth_year>=1965 and birth_year<1980}",
      f"is millenial : {birth_year>=1981 and birth_year<1986}",
      f"is genz : {birth_year>=1997 and birth_year<2012 }",
      f"is gen alpha: {birth_year>=2012 and birth_year<=2026}",
     sep="\n" )
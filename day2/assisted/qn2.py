total_hours = int(input("ENTER THE TOTAL TIME: "))

hours = total_hours//3600
min = (total_hours % 3600)//60
sec = total_hours % 60

print(f"The total hours: {total_hours}",
      f"in HH:MM:SS formst :{hours:02d}:{min:02d}:{sec:02d}")
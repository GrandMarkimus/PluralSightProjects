showtime = None

current_movies = {'The Grinch': '11:00am',
                  'Equilibrium': '1:00pm',
                  'Poseidon': '4:00pm'}

print("We're showing the following movies:")
for value in current_movies:
    print(value)
    
while(showtime == None):
    movie = input('What movie would you like the showtime for? ')
    showtime = current_movies.get(movie)

print(showtime)

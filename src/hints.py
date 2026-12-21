H={
 (2, 2):(None, ['Check in at 8:40am for the 9:00am session.']),
}
SHORT={
 'Hilton Garden Inn Times Square South': 'Hotel',
 'Back to Hampton Inn Brooklyn Downtown': 'Hotel',
 'Land at LaGuardia (LGA)': 'LGA',
 "Macy's windows": "Macy's",
 'Stella 34 Trattoria': 'Stella 34',
 'Louis Vuitton building': 'Louis Vuitton',
 'Abercrombie & Fitch': 'A&F',
 'NYC Ferry to St. George 🗽': 'NYC Ferry',
 'St. George Ferry Terminal': 'St. George',
 'Staten Island Ferry 🗽': 'Staten Island Ferry',
 'Rockettes at Radio City': 'Rockettes',
 '9/11 Memorial & Museum': '9/11 Museum',
 'SUMMIT One Vanderbilt': 'SUMMIT',
 'Grand Central Terminal': 'Grand Central',
 'The Carnegie Club 🍷': 'Carnegie Club',
 "Mass at St. Patrick's Cathedral": "St. Patrick's",
 'Pier 11 ferry to DUMBO': 'Pier 11',
 'DUMBO ferry landing': 'DUMBO landing',
 'Fraunces Tavern? Devin ai guy?': 'Fraunces Tavern?',
 'Magnolia Bakery at the airport': 'LaGuardia',
}
# Sub-maps per day: (caption, itinerary stop numbers)
SPLIT={
 0:[('Midtown and Fifth Avenue', range(2, 15))],
 1:[('Ferries, Chinatown and SoHo', range(2, 8)), ('Dinner and the Rockettes', [8, 9])],
 2:[('Midtown', [1, 2, 5, 6, 7, 9, 10]), ('Lower Manhattan', [3])],
 3:[('Midtown morning', [1, 2]), ('Brooklyn and Lower Manhattan', range(3, 11))],
 4:[('At the airport', [1, 2])],
}

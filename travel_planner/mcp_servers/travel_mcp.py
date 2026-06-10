import json
def load_flights():
  with open("data/flights.json","r") as file:
    flights= json.load(file)
  return flights


def get_flights(source,destination):
  flights=load_flights()
  matching_flights=[]
  for flight in flights:
     if (
        flight["source"].lower()== source.lower()
        and flight["destination"].lower()== destination.lower()
        ):
           matching_flights.append(flight)
  return matching_flights


def load_hotels():
 with open("data/hotels.json","r") as file:
   hotels=json.load(file)
 return hotels


def get_hotels(city):
 hotels=load_hotels()
 matching_hotels=[]
 for hotel in hotels:
  if hotel["city"].lower()==city.lower():
     matching_hotels.append(hotel)
 return matching_hotels


def generate_time_travel_message(year, destination, cost):
    time_message = f'''
    This message has been generated in {destination} from the year {year}. 
    It cost us ${cost} to produce and send this message. Transmission complete.
    '''
    return time_message

    print(generate_time_travel_message(3345, Fhurnitinopia, 783947))

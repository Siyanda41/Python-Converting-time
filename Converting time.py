num = input("Enter number:")
hour = int(num)//3600
hour1 = int(num)%3600
minutes = hour1//60
seconds = hour1%60

print(hour,'hour', minutes, 'minute', seconds, 'seconds')
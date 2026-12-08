total_second = int(input("Enter video duration in seconds: "))
minutes = total_second // 60
seconds = total_second % 60

print(f"Duration: {minutes} minutes and {seconds} seconds")
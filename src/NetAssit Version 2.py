
import subprocess

print("Welcome to NetAssistance")
print("Your personal network assistant")

print("What problem are you experiencing?")

print("""
          1. No Internet connection
          2. Website not loading
          3. Slow internet
          4. View network configuration
          5. Test internet connectivity
          6. Exit
""")


def no_internet_troubleshoot():
    answer = input(
        "Are other devices connected to the internet: "
    ).lower().strip()

    if answer == "yes":
        print("This might be an isolated device issue.")
    elif answer == "no":
        print("It could be a router, modem or ISP connectivity issue.")
    else:
        print("Invalid")


def website_troubleshoot():
    answer = input(
        "Are other websites loading: "
    ).lower().strip()

    if answer == "yes":
        print("The specific website might be down.")
    elif answer == "no":
        print("There could be internet connectivity problems or DNS problems.")
    else:
        print("Invalid")


def slow_internet_troubleshoot():
    answer = input(
        "Are all devices experiencing slow internet: "
    ).lower().strip()

    if answer == "yes":
        print("The issue could be router performance or ISP connection.")
    elif answer == "no":
        print("The problem could be device performance or weak Wi-Fi signal.")
    else:
        print("Invalid")


def show_network_configuration():
    print("Network Configuration")

    result = subprocess.run(
        ["ipconfig"],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("The network configuration was successfully retrieved.")
        print(result.stdout)
    else:
        print("Unable to retrieve network configuration.")
        print(result.stderr)


def test_internet_connectivity():
    print("Internet connectivity test")

    # Initialise diagnostic values.
    # None means that a measurement is not yet available.
    packet_loss = None
    average_rtt = None

    # Run a ping test against Google's public DNS server.
    result = subprocess.run(
        ["ping", "-n", "4", "8.8.8.8"],
        capture_output=True,
        text=True
    )

    # Find the line containing the packet statistics.
    packet_line = None

    for line in result.stdout.splitlines():
        if "Packets:" in line:
            packet_line = line
            break

    if packet_line is not None:

        # Separate the packet statistics.
        packet_parts = packet_line.split(",")

        # Extract sent, received and lost packet counts.
        sent = int(packet_parts[0].split("=")[1].strip())
        received = int(packet_parts[1].split("=")[1].strip())
        lost = int(
            packet_parts[2].split("=")[1].strip().split()[0]
        )

        print("Packets sent:", sent)
        print("Packets received:", received)
        print("Packets lost:", lost)

        # Calculate packet loss percentage.
        if sent > 0:
            packet_loss = (lost / sent) * 100
            print(f"Packet loss: {packet_loss:.1f}%")

            if packet_loss == 0:
                print("Network packet delivery appears stable.")

            elif packet_loss <= 5:
                print("Minor packet loss detected. Monitor the connection.")

            else:
                print(
                    "Significant packet loss detected. "
                    "Investigate the network connection."
                )

        else:
            print("Packet loss could not be calculated.")

        # Find the line containing the RTT statistics.
        rtt_line = None

        for line in result.stdout.splitlines():
            if "Minimum =" in line:
                rtt_line = line
                break

        if rtt_line is not None:

            # Separate minimum, maximum and average RTT.
            rtt_parts = rtt_line.split(",")

            # Extract numerical RTT values.
            minimum_rtt = int(
                rtt_parts[0].split("=")[1].strip().replace("ms", "")
            )

            maximum_rtt = int(
                rtt_parts[1].split("=")[1].strip().replace("ms", "")
            )

            average_rtt = int(
                rtt_parts[2].split("=")[1].strip().replace("ms", "")
            )

            print("Minimum RTT:", minimum_rtt, "ms")
            print("Maximum RTT:", maximum_rtt, "ms")
            print("Average RTT:", average_rtt, "ms")

            # Interpret average latency.
            if average_rtt <= 50:
                print(
                    "Low latency detected. "
                    "Response times are relatively quick."
                )

            elif average_rtt <= 100:
                print("Moderate latency detected. Monitor response times.")

            else:
                print(
                    "High latency detected. "
                    "Investigate possible network delays."
                )

        else:
            print("Unable to find RTT statistics.")

        # Determine the connectivity status.
        if received == sent:
            print("Connectivity test successful. All packets received.")

        elif received > 0:
            print("Partial connectivity detected. Some packets were lost.")

        else:
            print("No connectivity confirmed. No packets were received.")

        # Check whether the ping command reported an error.
        if result.returncode != 0:
            print("The ping command reported a problem.")

        # Overall connectivity assessment.
        if packet_loss is not None and average_rtt is not None:

            if packet_loss == 0 and average_rtt <= 50:
                print("Overall assessment: Connection appears healthy.")

            elif packet_loss > 5 or average_rtt > 100:
                print(
                    "Overall assessment: "
                    "Network performance problems detected."
                )

            else:
                print(
                    "Overall assessment: "
                    "Connection is functional, but could be improved."
                )

        else:
            print(
                "Overall assessment could not be completed. "
                "Some diagnostic results are unavailable."
            )

    else:
        print("Unable to find packet statistics.")
        print("Overall assessment could not be completed.")

        if result.returncode != 0:
            print("The ping command reported a problem.")


# Main program menu.
while True:

    choice = input("Enter the choice: ")

    if choice == "1":
        print("1. No Internet connection")
        no_internet_troubleshoot()

    elif choice == "2":
        print("2. Website not loading")
        website_troubleshoot()

    elif choice == "3":
        print("3. Slow internet")
        slow_internet_troubleshoot()

    elif choice == "4":
        print("View network configuration")
        show_network_configuration()

    elif choice == "5":
        print("Test connectivity")
        test_internet_connectivity()

    elif choice == "6":
        print("6. Exit")
        break

    else:
        print("Invalid choice")

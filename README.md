Sending Email with Custom HTML Tables using SMTP

I was just curious about how system-generated emails work — like how those structured messages with tables, colors, and formatted text arrive in our inboxes when we get updates, vulnerability alerts, ticket notifications, or release reports from companies.

While exploring that idea, I thought — instead of manually creating emails again and again, why not generate them in a structured and reusable format using HTML tables? That’s how this small project started.

This project demonstrates how to automatically send an email using Python’s SMTP server with a custom HTML table layout. The idea can be expanded in many ways — adding styles, embedding images, or dynamically generating tables for reports, vulnerabilities, or task updates.

💡 What This Project Does

Sends an HTML-formatted email directly from Python.

Includes table-like structures for clean data presentation.

Uses environment variables for secure credential handling.

Can be easily modified to send:

Ticket updates

Daily/weekly reports

Vulnerability scan results

Automated system alerts

🧩 Technologies Used

Python 3

SMTP (Simple Mail Transfer Protocol)

pydantic-settings

python-dotenv

🧠 How It Works

The Settings.py file manages configuration like SMTP credentials.

The send_EmailUtility.py file builds the HTML content and sends it via SMTP.

The app.py script triggers the function to send the email.

Here’s an example of how the email looks — with an embedded HTML table that mimics real system-generated updates. (In the repo, you can find the image of the sample email sent.)

🚀 How to Run
pip install -r requirements.txt
python app.py


<img width="1842" height="691" alt="image" src="https://github.com/user-attachments/assets/450a5d57-2f78-458d-a2ea-e6a98bd08e9a" />


Once executed, it sends a formatted HTML email to the configured recipient.

🔧 Future Enhancements

Add inline CSS styling for a better visual design.

Include embedded images or company logos.

Generate emails for multiple recipients using a loop.

Integrate with APIs to send real-time updates automatically.

📝 Summary

This project started out of curiosity — wondering how those structured system messages are generated and sent automatically. After experimenting with HTML formatting and Python’s SMTP module, I realized that this same concept is what powers system-generated emails — looping through data and sending formatted emails to all recipients.

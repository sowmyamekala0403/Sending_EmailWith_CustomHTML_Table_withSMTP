from send_EmailUtility import send_email
if __name__ == "__main__":
    html_content = """
    <html>
        <body>
            <h2>Employee Details</h2>
            <table border="1" cellspacing="0" cellpadding="8" style="border-collapse: collapse; font-family: Arial, sans-serif;">
                <thead style="background-color: #f2f2f2;">
                    <tr>
                        <th>Name</th>
                        <th>Gender</th>
                        <th>Company</th>
                        <th>Role</th>
                        <th>Skills</th>
                        <th>Experience</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Sowmya Mekala</td>
                        <td>Female</td>
                        <td>TCS</td>
                        <td>Systems Engineer</td>
                        <td>Python,AI,Gen AI,Fast API SQL</td>
                        <td>5 months</td>
                    </tr>
                    <tr>
                        <td>Harshith</td>
                        <td>Male</td>
                        <td>Fission Labs</td>
                        <td>Python Developer</td>
                        <td>FastAPI, Python, PostgreSQL, SQL,Gen AI</td>
                        <td>6 months</td>
                    </tr>
                </tbody>
            </table>
            <br>
            <p>Thanks,<br><b>Your Automation System</b></p>
        </body>
    </html>
    """

    send_email(
        to="harshithharshi443@gmail.com",
        subject="Employee Information Report",
        body=html_content
    )

    print("✅ Email sent successfully!")

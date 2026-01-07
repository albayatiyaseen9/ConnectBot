import discord
from discord.ext import commands
from openai import OpenAI
import os

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if not DISCORD_TOKEN or not OPENAI_API_KEY:
    print("❌ Missing environment variables!")


# ==============================
# KNOWLEDGE BASE (HANDBOOK)
# ==============================

HANDBOOK_TEXT = """
Our website link: Connectmego.org

Tutor Portal link: Connectmego.app

KEY POLICIES
Request substitutes at least 24 hours in advance (1 per month)
Fill out the Session Exit Form after every session
Attendance at biweekly meetings and your tutoring sessions are mandatory
Missing these requirements may result in removal from Connect Me

Requesting a Substitute
Submit a request through the Portal
Limit: 1 request per month
Requested at least 24 hours before session start time

VOLUNTEER HOURS
View volunteer hours in the Portal
Earn 0.5 hours for each tutor referral
Request certificates via the Certificate Request Form
Certificate Request Form Link: https://docs.google.com/forms/d/e/1FAIpQLSc4QUAw8EVvA3nPas4CF9g92biRMLC8wVRVksnIulQVmFLS7A/viewform

Session Exit Form
Session Exit Form (SEF) on the Portal Dashboard
Must be completed after every session
Required to receive volunteer hours

Attendance for tutoring sessions and biweekly meetings is mandatory
Fill out the excused absence form at least 24 hours in advance if you can’t attend
Biweekly meetings are typically every other Sunday from 6-6:30 PM EST.
Biweekly Meeting Zoom Link: https://zoom.us/j/92639744112?pwd=MnFpaWxXMCtUenBsR040VDdhWlBPZz09!#success
Biweekly Exscused Absence Form link: https://docs.google.com/forms/d/e/1FAIpQLSffBL3yqQA3B89C2MFO8Q7I-OXLtb5aaz4wpJIkGUcXKp1hIw/viewform 

You’ve been accepted into Connect Me as a tutor.
Now, how do you start tutoring a student?

STEP 1: CONNECT ME PORTAL SIGN UP
You should have received a sign up link in your inbox or spam within
2 days of joining the Discord
If you did not receive an email to register on the portal, please
contact Yulianna on Discord

STEP 2: THE ROLE SELECT CHANNEL ON DISCORD
Go to #role-select and click the white circle to access student
pairings.
Want to be a substitute instead? Click the red icon.

STEP 3: SELECTING YOUR STUDENT
In #student-pairings, DM the member who posted the student
with:
Your name, Student #, Days/Times you can tutor this student
You have 12 hours to claim an opportunity.
Crossed-out message = student no longer available

STEP 4: BEFORE YOUR FIRST SESSION
The Admissions member will send you information about the
sessions and contact info + zoom link is found on the portal
We require you to read the tutor starter packet before the session.
You must send a welcome message to the parent of your student at
least 4 days before your first session.
Welcome Message Template found on the next page

Tutor Starter Packet Link: https://docs.google.com/document/d/1eVQPX2Rjx-b5n93070zHjXSMpzBs0twwGpRPAOYmHec/edit?tab=t.0#heading=h.kk1966kbedef

Welcome Message Template Link: https://docs.google.com/document/d/19I-JABrf7u2UHb-v8rZLx4aQ6z9QKaNQ7LCmxtvWODk/edit?tab=t.0

Connect Me Marketer Application Form Link: https://docs.google.com/forms/d/e/1FAIpQLScriu8jFXHv950mwOjwq7zhihkwUNf1wbVEebxZiWbIXBoc5g/viewform

Connect Me Department Application Form Link: https://docs.google.com/forms/d/1at-8yFnBScvV0jGM7K7FBmpOxW1mIBO4ajsPoV4pzbM/viewform?edit_requested=true

For the Tutor Resignation Form, contact an executive member

If a Student doesn’t show up for their session, follow this 4 step protocol:

STEP 1: PHONE CALL
Wait 5 minutes after the start time of the session
Call the parent to ask if the student is joining. If no answer,
leave a voicemail.

STEP 2: TEXT MESSAGE
After calling, send a text message
Wait ~10 minutes before leaving the Zoom
If they respond and can join, stay and tutor for the remainder of the
session (you may extend to an hour for extra volunteer hours).
If the student never showed up after 15 minutes, leave the Zoom and
fill out the SEF.

STEP 3: EMAIL
If there’s no response after a day, email the parent asking if
the student will attend next session.
If rescheduling is needed, use the Portal’s reschedule feature

STEP 4: CONTACT ADMISSIONS
If there’s no reply after a couple days, send a DM to our
Internal Vice President, Yulianna Kowalczyk, for further
assistance.

Tutor Starter Packet

Overview
If you are about to tutor a new student for the first time, please read this short document thoroughly to ensure a successful session. This guide details what to do before, during, and after your first session with a new student.
If you have any questions about any of this, please do not hesitate to contact a Connect Me Board member on Remind or Discord.
Tutor Portal Registration
Shortly after you join the discord server, a member of our Connect Me team needs to manually send you an email similar to the example shown below.

Selecting Complete your registration will prompt you to set a password you will use to login into the portal.
If you encounter an error please try resetting your password through the main page https://www.connectmego.app/. If you still aren’t able to access the portal feel free to reach out to an Admissions or Operations team member denoted by their “Admissions” or “Operations” role in Discord.
Before your First Session
Make sure the pairer has added your tutoring session to the Tutor Portal.
If you need to reschedule the first session, you must give the parent a 48 hour notice and please contact an Admissions Department member.
Text the student’s parent/guardian a welcome message to introduce yourself as tutor
Here is a message template to use: here
On the day of your session, you can message the parent to ask if homework help is needed so they can send photos in advance.
Make sure you have a paint app or whiteboard in case you need to teach a concept on a board to your student
During your session
Introduce yourself!
Consider making a fun and brief Google slide about yourself
At the beginning of the session, please use at least one of the following icebreakers (and be sure to answer it yourself as well), or make your own
Where is your favorite vacation place in the world?
What’s your favorite television or Youtube channel, and why?
If you could have one superpower, which one would you choose, and why?
Ask the student what they’d like to cover in the session, such as homework or concepts they may be behind in in school
If they can’t name anything, ask them what they’ve been covering in school
Teach the concepts to the best of your ability and always ask them to tell you any questions they may have
Encourage them to work out problems on their own after teaching, and provide guidance when needed
If you need extra problems/worksheets/notes, use our resources page
In the last couple minutes of the session, be sure to tell your student the day/time of their next session, and thank them for taking the initiative to learn!

What if my student never shows up?
If the student doesn’t show up within 5 minutes (applies to any class): follow the 4-Step Protocol
Text parent’s phone number
Call parent phone number
Email parent
Wait for another ten minutes before leaving the Zoom call. If you receive a reply saying they are available to join during your session time, we require you to join back in and tutor until the end of your session time. If the Zoom link is not being used after you, you can also choose to extend your session to last an hour. We will give you extra volunteering hours if you choose to do this.
After a day, if the parent has not replied to your phone call or text message, send them an email asking if the student will join the next session. If they need to reschedule, use the reschedule session feature on the Tutor Portal.
Report results to an Admissions Member
If the parent has not replied to your email after a couple days, send a DM to our Internal Vice President, Yulianna Kowalczyk, for further assistance.
Make sure to fill out exit form EVEN if the student never showed up (you will still receive your volunteer hour).
After your session
MANDATORY: Fill in the exit form right after your EVERY session with a student, EVEN if they did not show up. The exit form should be available after every session on the tutor portal. This is necessary to start logging your hours.
You NEED to fill this out after EVERY session!
Mark your calendar for the next session with your student!
Overview
This Tutor Portal Manual will guide you through the process of getting paired with a student and introduce you to all the important features.
If you have any questions about any of this, please do not hesitate to contact a Connect Me Board member on Remind or Discord.
Tutor Portal Sign Up
You should have received a sign up link in your inbox or spam within 1-2 days of joining the Discord. If you did not receive an email to register on the portal, please contact a Connect Me Board member on Remind or Discord.
Forgot Password
Resetting your password
In the login page locate and click on “Forgot Password?”. You will be redirected to a form requesting your email address to your account. 
Once you have entered your email, you will receive a 6-digit code through your email that you will need to re-enter back into the form. 
Once the portal has received the correct 6-digit code, you will be rerouted to a page to set a new password. 

Process of Getting A Student
Edit Profile Settings
Once you are logged onto the portal, go to the pairings tab and on the right hand side click “edit profile settings”
Insert your availability schedule, subjects of interest, languages spoken, and press update profile. 
Navigating The Tutor Portal
Dashboard: This tab is where you can see your upcoming sessions with your student(s)
Make sure to fill out the SEF after every session to receive volunteer hours!
View Button has zoom link, Calendar icon is to reschedule a session, person with a plus symbol is to request a substitute, Trash can is to cancel session for the week
Announcements: This channel is where the admin will send any important announcements!
My Students: This is where you can view information about your student.
My Enrollments: This is where you can edit the time of your sessions and create additional sessions. 
To edit a session click the pen and notebook icon
Choose another session time within the student’s availability and find an open zoom link. If you can’t select a time, please contact Claudia Wang, Addison Duong, or Yulianna Kowalczyk. 
If the student no longer wants tutoring, please notify Yulianna and delete the enrollment.
If you and your student would like to do more sessions weekly, add a new enrollment. Green dot = zoom link available. Red dot = unavailable.
If you are having trouble finding an open zoom link, please contact Claudia Wang, Addison Duong, or Yulianna Kowalczyk. 
If you are only adding a temporary session for that week, please make sure to delete the enrollment after filling out the SEF!
My Hours: Here you can view the total amount of hours you have. To receive a certificate for hours, fill out the certificate request form. If your hours are not correct, please contact Alex Hu.
Connect Me                                    
Tutor FAQs
Am I required to attend a biweekly even if I'm paused for the summer?
Yes, attendance is mandatory for biweekly's even over the summer! Please stay engaged by attending when you can

What do I do if I miss a biweekly meeting?
You are allowed up to 3 unexcused absences for biweekly meetings. If you miss a meeting, contact a board member for the check-in form. Note: If you did not submit the absence form beforehand, your absence will still be marked as unexcused.

What do I do if I'm waiting in a session and my student doesn't show up?
Follow the 4-Step Protocol: 
If the student doesn't join 5 minutes after the start of the session, call the parent. If the parent does not pick up, leave a voicemail.
After calling, text the parent. If you do not get a response within 10 minutes, you may leave. If you get a response from the parent that they will join, you must rejoin the zoom and tutor until the end of session.
After a day, if the parent has not responded to call or text, email them asking if the student will join the next session.
If the parent hasn't responded after a few days, DM Yulianna Kowalczyk for assistance.

You must still fill out the Session Exit Form on your portal and select the correct option.
What do I do if another tutor joins my zoom link while I have a meeting scheduled with that link?
Find another available zoom link by pressing the reschedule button and selecting a different zoom link for that time
My student hasn't responded or joined our sessions. What should I do?
Contact either an Admissions or Operations member to let them know. Once they confirm and have read your message, please remove the session from your portal.

What should I do if my student's parent would like to give feedback on services or in general?
You can send the parent this link to provide their testimony/feedback: 
Parent Tutor Review Form Link: https://forms.gle/dXkHMpgryhKKW6Zn8

What do I do if I need to take a break from tutoring?
We allow tutors to pause tutoring for a maximum of 3 months, but you must attend biweekly meetings. Please message Yulianna on Discord to request taking a break.

I need a signature to validate my hours. What should I do?
Please email ykowalcz@connectmego.org or DM on Discord a pdf (filled out with the amount of hours completed) to Yulianna

How can I join the subhotline?
In the role-select channel on Discord, click the red dot for the Subhotline. This will open the subhotline channel, where messages about needed subs (date, grade, time) will appear. Respond to a message to volunteer, and you’ll be contacted with more details.

If I would like to stop tutoring, how early of a notice do I need to give?
Please reach out to an Admissions member at least 2 weeks prior so we have enough time to find another tutor!

What if I have a concern or issue to report?
Report any concerns using this google form: https://docs.google.com/forms/d/1DX7bSjiqPp108gesN0VsaJzLb3VsKs_NZktF_hfEb0Q/edit 

Please contact a board member immediately in the event of an emergency or inappropriate behavior.


Connect Me Departments
All department meetings are held under the same Headquarters zoom link
Headquarters Zoom Link: https://zoom.us/j/92639744112?pwd=MnFpaWxXMCtUenBsR040VDdhWlBPZz09

Requirements to apply: 
Must tutor at least three sessions
Not miss a session/biweekly meeting
Either refer a tutor or have your students’ parent write a review online.

Advertising Department (Chair: Agastya Kukudala)
Weekly Committee Meetings: Monday @ 8:00 pm EST
- Prepares and executes marketing plans for Connect Me webinars.
- Reaches out to News Channels for potential interviews.
- Obtained and aired over 15 interviews on national television so far.
- Advertises to high schools and other institutions to increase recruitment of tutors.
- Operates an automation system to send out vast amounts of emails.


Partnerships Department (Chair: Aahana Jain)
Weekly Committee Meetings: Saturday @ 7:00 PM EST 
Reaches out to businesses, nonprofits, influencers, and schools in hopes of a partnership 
Meets on Zoom with influencers to plan partnerships
Keeps track of current and past partnerships on an organized Google Sheet
Manages the Connect Me TikTok in conjunction with the Media Department 

Operations Department (Chair: Alexander Hu)
Weekly Committee Meetings: Mondays @ 9:00 PM EST
Note: If you are looking to pursue computer science or another technical field, this department may be especially appropriate for you!
- Ensures new student-tutor pairings successfully meet
- Assigns substitutes when tutors request them
- Logs all substitute and introduction sessions
- Removes inactive sessions from the tutor schedule when tutors quit
- Maintains Tutor Portal interface which students and tutors use to log into tutoring sessions and track hours
- Reviews the Session Exit Form to ensure each tutoring session occurs seamlessly

Media Department (Chair: Diksha Lal)
Weekly Committee Meetings: Saturday @ 9 PM EST 
Designs flyers and handles graphic design requests (Webinars + CM Events)
Manages social media platforms (Instagram & TikTok)
Writes + sends out weekly newsletters to tutors and parents
Writes biweekly website blog posts
Writes biweekly website articles

Admissions Department (Chair: Yulianna Kowalczyk)
Weekly Committee Meetings: Wednesday @ 9 pm EST 
Handles student-tutor admissions logistics of Connect Me
Pairing process (students + tutors)
Manages all student and tutor data on Tutor Portal 
Ensures tutoring sessions are running smoothly and no logistical issues
Works closely alongside the Operations Department to manage ghost students, repairings, tutor portal, etc.

Chapters Department (Chair: Aarav Shah)
Weekly Committee Meetings: Thursday @ 9:30 pm EST 
Manages all of the Connect Me chapters across the country
Coordinates fundraising efforts such as bake sales, restaurant fundraisers, and Pie-In-The-Face
Recruitment for new chapters
Conducts biweekly meetings with chapters 

"""

# ==============================
# BOT SETUP
# ==============================

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
client = OpenAI(api_key=OPENAI_API_KEY)

# ==============================
# EVENTS
# ==============================

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # If message is in a server: only react when mentioned, then push user to DM
    if not isinstance(message.channel, discord.DMChannel):
        if bot.user in message.mentions:
            try:
                await message.author.send(
                    "👋 Ask me your question here in DMs (no need to @mention me again)."
                )
            except:
                pass
        return

    # If message is in DMs: treat ANY message as the question (no mention needed)
    user_question = message.content.strip()

    if not user_question:
        await message.channel.send("Please type a question.")
        return

    system_prompt = f"""
You are an internal assistant.

Rules:
- Use ONLY the handbook text below as your source of truth.
- You MAY interpret the user's wording flexibly (typos, synonyms, miswording).
- If the user asks for something that sounds like a mistaken label (e.g., "unexcused" vs "excused"),
  do NOT refuse immediately. Instead ask ONE short clarification question OR offer the closest match
  and clearly label it as the closest match.
- Never invent links, rules, or steps that are not in the handbook.
- If nothing relevant exists in the handbook, say:
  "That information is not in the handbook."
- Be concise and professional.
- If there is a close match in the handbook, prefer giving that match and asking if that's what they meant.


HANDBOOK:
{HANDBOOK_TEXT}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question}
            ],
            temperature=0
        )

        answer = response.choices[0].message.content
        await message.channel.send(answer)

    except Exception as e:
        import traceback
        err = traceback.format_exc()

        await message.channel.send(
            f"⚠️ Error type: `{type(e).__name__}`\n"
            f"⚠️ Error message: `{str(e)}`"
        )

        print(err)





# ==============================
# RUN BOT
# ==============================

bot.run(DISCORD_TOKEN)


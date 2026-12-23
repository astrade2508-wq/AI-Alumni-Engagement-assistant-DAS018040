# AI Alumni Engagement Assistant
# Task ID: AI-EI-010 | Student Code: DAS018040

alumni_db = [
    {"id": 1, "name": "Rohan Kulkarni", "batch": 2021, "company": "TCS", "role": "Java Developer", "skills": ["Java", "Spring Boot", "SQL"], "mentor": True},
    {"id": 2, "name": "Sneha Patil", "batch": 2020, "company": "Infosys", "role": "Data Scientist", "skills": ["Python", "Machine Learning", "AI"], "mentor": True},
    {"id": 3, "name": "Amit Deshmukh", "batch": 2022, "company": "Wipro", "role": "Web Developer", "skills": ["HTML", "CSS", "JavaScript", "Python"], "mentor": True},
    {"id": 4, "name": "Priya Joshi", "batch": 2019, "company": "Amazon", "role": "Cloud Engineer", "skills": ["AWS", "Python", "DevOps"], "mentor": False}
]

events_db = [
    {"id": 101, "title": "Annual Alumni Meet 2026", "date": "2027-01-15", "domain": "General", "mode": "Offline"},
    {"id": 102, "title": "AI & Python Career Workshop", "date": "2027-01-20", "domain": "Python", "mode": "Online"},
    {"id": 103, "title": "Java Backend & Microservices Bootcamp", "date": "2027-01-25", "domain": "Java", "mode": "Online"}
]

jobs_db = [
    {"id": 201, "title": "Junior Python Developer", "company": "Infosys", "posted_by": "Sneha Patil", "skills": ["Python", "SQL"]},
    {"id": 202, "title": "Java Software Engineer", "company": "TCS", "posted_by": "Rohan Kulkarni", "skills": ["Java", "Spring Boot"]}
]

mentorship_requests = [
    {"student": "Asmita Patil", "interest": "Python", "status": "Pending"}
]

def recommend_alumni(user_skill):
    print(f"\n--- AI Alumni Recommendations for Skill: {user_skill} ---")
    matches = []
    for alum in alumni_db:
        score = sum(1 for s in alum["skills"] if user_skill.lower() in s.lower())
        if score > 0:
            matches.append((score, alum))
    matches.sort(reverse=True, key=lambda x: x[0])
    if not matches:
        print("No exact skill match found. Showing top mentors:")
        for a in alumni_db[:2]:
            print(f"- {a['name']} ({a['role']} at {a['company']}) | Skills: {', '.join(a['skills'])}")
    else:
        for score, a in matches:
            print(f"- {a['name']} (Batch {a['batch']}) | {a['role']} @ {a['company']} | Match Score: {score*100}%")

def recommend_events(user_skill):
    print(f"\n--- Recommended Events for {user_skill} ---")
    for ev in events_db:
        if user_skill.lower() in ev["domain"].lower() or ev["domain"] == "General":
            print(f"- [{ev['date']}] {ev['title']} ({ev['mode']})")

def networking_suggestions():
    print("\n--- Smart Networking Suggestions (Shared Domain Peers) ---")
    for i in range(len(alumni_db)):
        for j in range(i + 1, len(alumni_db)):
            common = set(alumni_db[i]["skills"]).intersection(set(alumni_db[j]["skills"]))
            if common:
                print(f"- Connect {alumni_db[i]['name']} & {alumni_db[j]['name']} (Common Skills: {', '.join(common)})")

def mentorship_matching():
    print("\n--- Mentorship Matching System ---")
    for req in mentorship_requests:
        print(f"Student: {req['student']} | Looking for: {req['interest']} | Status: {req['status']}")
        for alum in alumni_db:
            if alum["mentor"] and any(req["interest"].lower() in s.lower() for s in alum["skills"]):
                print(f"  -> Matched Mentor: {alum['name']} ({alum['role']} at {alum['company']})")

def main():
    while True:
        print("\n==========================================")
        print("   AI ALUMNI ENGAGEMENT ASSISTANT")
        print("==========================================")
        print("1. View Alumni Database")
        print("2. View Events & Job Postings")
        print("3. Get AI Alumni & Event Recommendations")
        print("4. Run Mentorship Matching")
        print("5. View Smart Networking Suggestions")
        print("6. Submit New Mentorship Request")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            print("\n--- Registered Alumni ---")
            for a in alumni_db:
                print(f"{a['id']}. {a['name']} | Batch: {a['batch']} | {a['role']} at {a['company']} | Skills: {', '.join(a['skills'])}")
        elif choice == "2":
            print("\n--- Upcoming Events ---")
            for e in events_db:
                print(f"- {e['title']} on {e['date']} ({e['mode']})")
            print("\n--- Alumni Job Postings ---")
            for j in jobs_db:
                print(f"- {j['title']} at {j['company']} (Posted by {j['posted_by']})")
        elif choice == "3":
            skill = input("Enter your skill or interest (e.g., Python, Java, AWS): ")
            recommend_alumni(skill)
            recommend_events(skill)
        elif choice == "4":
            mentorship_matching()
        elif choice == "5":
            networking_suggestions()
        elif choice == "6":
            name = input("Enter Student Name: ")
            interest = input("Enter Skill/Domain for Mentorship: ")
            mentorship_requests.append({"student": name, "interest": interest, "status": "Matched"})
            print("Mentorship request added successfully!")
            mentorship_matching()
        elif choice == "7":
            print("Thank you for using AI Alumni Engagement Assistant!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()